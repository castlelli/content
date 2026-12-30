#!/usr/bin/env python3
"""Gather post metrics, trend signals, and scored ideas for a production day."""

from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import html
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Callable
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

try:
    from engine import shoutrr
except ImportError:
    import shoutrr  # type: ignore[no-redef]

try:
    from engine import llm
except ImportError:
    try:
        import llm  # type: ignore[no-redef]
    except ImportError:
        llm = None  # type: ignore[assignment]

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = REPO_ROOT / "engine" / "config.json"
DEFAULT_PROMPT_PATH = REPO_ROOT / "engine" / "prompts" / "idea-score.md"
DEFAULT_TIMEZONE = "America/Sao_Paulo"
DEFAULT_TIMEOUT = 30
MAX_IDEAS = 40
USER_AGENT = "content-engine/1.0"
HN_FRONT_PAGE_URL = "https://hn.algolia.com/api/v1/search?tags=front_page"
HN_SEARCH_URL = "https://hn.algolia.com/api/v1/search"

METRIC_FIELD_ALIASES: dict[str, tuple[str, ...]] = {
    "impressions": ("impressions", "impression_count", "views", "unique_impressions"),
    "reactions": ("reactions", "reaction_count", "likes", "like_count"),
    "comments": ("comments", "comment_count"),
    "reposts": ("reposts", "repost_count", "shares", "share_count"),
}

TRACKING_QUERY_PARAMS = {
    "ref",
    "fbclid",
    "gclid",
    "mc_cid",
    "mc_eid",
    "igshid",
    "si",
}

URL_REGEX = re.compile(r"https?://[^\s<>)\"']+")
TAG_REGEX = re.compile(r"<[^>]+>")
SOURCE_HEADING_REGEX = re.compile(r"^#\s+Source comment\s*$", re.IGNORECASE)
ANY_H1_REGEX = re.compile(r"^#\s+\S")

DEFAULT_SCORE_PROMPT = (
    "Você avalia ideias de posts para LinkedIn.\n"
    "Responda SOMENTE com um objeto JSON no formato:\n"
    '{"spread": 0-10, "value": 0-10, "polemic_ok": true/false, '
    '"pillar": "...", "format": "..."}\n'
    "Marque polemic_ok=false se a ideia exigir tomar lado político."
)


class GatherInputError(ValueError):
    """Raised on invalid CLI arguments or malformed local configuration."""


class GatherExternalError(RuntimeError):
    """Raised when an essential external dependency fails completely."""


def _log(message: str) -> None:
    print(f"[gather] {message}", file=sys.stderr)


def _get_tz(tz_name: str = DEFAULT_TIMEZONE) -> dt.tzinfo:
    try:
        return ZoneInfo(tz_name)
    except ZoneInfoNotFoundError:
        if tz_name == "America/Sao_Paulo":
            return dt.timezone(dt.timedelta(hours=-3), name="BRT")
        return dt.timezone.utc


def _load_config(config_path: Path) -> dict[str, Any]:
    if not config_path.exists():
        raise GatherInputError(f"Arquivo de configuração não encontrado: {config_path}")
    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise GatherInputError(f"Falha ao ler configuração {config_path}: {exc}") from exc
    if not isinstance(data, dict):
        raise GatherInputError("config.json deve conter um objeto JSON.")
    return data


def _resolve_path(raw: str | Path, base: Path = REPO_ROOT) -> Path:
    path = Path(raw)
    return path if path.is_absolute() else base / path


def _parse_iso_date(value: Any) -> dt.date | None:
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    if not isinstance(value, str):
        return None
    text = value.strip()
    if not text:
        return None
    if len(text) >= 10 and re.match(r"^\d{4}-\d{2}-\d{2}", text):
        try:
            return dt.date.fromisoformat(text[:10])
        except ValueError:
            return None
    return None


def _require_iso_date(raw: str, label: str = "data") -> dt.date:
    try:
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", raw):
            raise ValueError("formato inválido")
        return dt.date.fromisoformat(raw)
    except ValueError as exc:
        raise GatherInputError(f"{label} inválida: '{raw}'. Use AAAA-MM-DD.") from exc


def _split_inline_comment(value_part: str) -> tuple[str, str]:
    """Split a YAML scalar value from a trailing '# comment' outside quotes."""
    quote: str | None = None
    escaped = False
    for idx, ch in enumerate(value_part):
        if escaped:
            escaped = False
            continue
        if quote == '"' and ch == "\\":
            escaped = True
            continue
        if quote is not None:
            if ch == quote:
                quote = None
            continue
        if ch in ('"', "'"):
            quote = ch
            continue
        if ch == "#" and idx > 0 and value_part[idx - 1] in (" ", "\t"):
            content = value_part[:idx]
            ws_stripped = content.rstrip(" \t")
            comment = content[len(ws_stripped):] + value_part[idx:]
            return ws_stripped, comment
    return value_part, ""


def _parse_yaml_scalar(raw: str) -> Any:
    value = raw.strip()
    if not value or value in ("null", "Null", "NULL", "~"):
        return None
    if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
        inner = value[1:-1]
        return (
            inner.replace('\\"', '"')
            .replace("\\n", "\n")
            .replace("\\t", "\t")
            .replace("\\\\", "\\")
        )
    if len(value) >= 2 and value[0] == "'" and value[-1] == "'":
        return value[1:-1].replace("''", "'")
    lower = value.lower()
    if lower == "true":
        return True
    if lower == "false":
        return False
    if re.fullmatch(r"-?\d+", value):
        try:
            return int(value)
        except ValueError:
            pass
    if re.fullmatch(r"-?\d+\.\d+", value):
        try:
            return float(value)
        except ValueError:
            pass
    return value


def _format_yaml_scalar(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value)
    if not text or any(ch in text for ch in (":", "#", "\n", "\r", '"', "'")):
        escaped = text.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return text


def parse_front_matter(text: str) -> tuple[dict[str, Any], str]:
    """Parse YAML front matter from a Markdown note and return (meta, body)."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        return {}, text
    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].rstrip("\r\n") == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, text

    meta: dict[str, Any] = {}
    for line in lines[1:end_idx]:
        stripped = line.rstrip("\r\n")
        if not stripped.strip() or stripped.lstrip().startswith("#"):
            continue
        if stripped[0] in (" ", "\t"):
            continue
        if ":" not in stripped:
            continue
        key, rest = stripped.split(":", 1)
        key = key.strip()
        if not key:
            continue
        scalar_text, _ = _split_inline_comment(rest)
        meta[key] = _parse_yaml_scalar(scalar_text)
    body = "".join(lines[end_idx + 1:])
    return meta, body


def update_front_matter_bytes(raw_bytes: bytes, updates: dict[str, Any]) -> bytes:
    """Update YAML front matter keys while keeping every other line byte-identical."""
    if not updates:
        return raw_bytes
    text = raw_bytes.decode("utf-8")
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].rstrip("\r\n") != "---":
        return raw_bytes

    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].rstrip("\r\n") == "---":
            end_idx = idx
            break
    if end_idx is None:
        return raw_bytes

    default_eol = "\r\n" if lines[0].endswith("\r\n") else "\n"
    remaining = dict(updates)
    new_fm_lines: list[str] = []

    for line in lines[1:end_idx]:
        if line.endswith("\r\n"):
            content, eol = line[:-2], "\r\n"
        elif line.endswith("\n"):
            content, eol = line[:-1], "\n"
        else:
            content, eol = line, ""

        if content and content[0] not in (" ", "\t", "#") and ":" in content:
            candidate_key, rest = content.split(":", 1)
            if candidate_key in remaining:
                _, comment = _split_inline_comment(rest)
                formatted = _format_yaml_scalar(remaining.pop(candidate_key))
                if formatted:
                    line = f"{candidate_key}: {formatted}{comment}{eol}"
                else:
                    line = f"{candidate_key}:{comment}{eol}"
        new_fm_lines.append(line)

    for key, value in remaining.items():
        formatted = _format_yaml_scalar(value)
        if formatted:
            new_fm_lines.append(f"{key}: {formatted}{default_eol}")
        else:
            new_fm_lines.append(f"{key}:{default_eol}")

    rebuilt = "".join([lines[0], *new_fm_lines, *lines[end_idx:]])
    return rebuilt.encode("utf-8")


def iter_post_notes(posts_root: Path) -> list[Path]:
    """Return sorted Markdown note paths under posts_root, excluding engine/media/fonte."""
    if not posts_root.exists():
        return []
    notes: list[Path] = []
    for path in sorted(posts_root.rglob("*.md")):
        try:
            rel_parts = path.relative_to(posts_root).parts
        except ValueError:
            continue
        if any(part in ("_engine", "media", "fonte") for part in rel_parts):
            continue
        notes.append(path)
    return notes


def _extract_metric_int(metrics: dict[str, Any], aliases: tuple[str, ...]) -> int | None:
    for key in aliases:
        if key in metrics and metrics[key] is not None and not isinstance(metrics[key], bool):
            raw = metrics[key]
            try:
                return int(round(float(raw)))
            except (TypeError, ValueError):
                continue
    return None


def update_metrics(
    posts_root: Path,
    today: dt.date,
    *,
    post_metrics_fn: Callable[[str | int], dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Fetch and write 2-day and 7-day metrics into matching post notes."""
    windows = {
        today - dt.timedelta(days=2): "_2d",
        today - dt.timedelta(days=7): "_7d",
    }
    fetch_fn = post_metrics_fn or shoutrr.post_metrics
    updated_files: list[str] = []
    warnings: list[str] = []
    checked = 0

    for note_path in iter_post_notes(posts_root):
        raw_bytes = note_path.read_bytes()
        try:
            text = raw_bytes.decode("utf-8")
        except UnicodeDecodeError:
            continue
        meta, _ = parse_front_matter(text)
        note_date = _parse_iso_date(meta.get("date"))
        if note_date not in windows:
            continue
        shoutrr_id = meta.get("shoutrr_id")
        if shoutrr_id is None or str(shoutrr_id).strip() == "":
            continue

        checked += 1
        suffix = windows[note_date]
        try:
            metrics = fetch_fn(str(shoutrr_id).strip())
        except shoutrr.ShoutrrConfigError as exc:
            msg = f"Métricas ignoradas: {exc}"
            _log(msg)
            warnings.append(msg)
            break
        except Exception as exc:
            msg = f"Falha ao buscar métricas de {shoutrr_id} ({note_path.name}): {exc}"
            _log(msg)
            warnings.append(msg)
            continue

        if not isinstance(metrics, dict):
            continue

        updates: dict[str, Any] = {}
        for field, aliases in METRIC_FIELD_ALIASES.items():
            val = _extract_metric_int(metrics, aliases)
            if val is not None:
                updates[f"{field}{suffix}"] = val

        if not updates:
            continue

        new_bytes = update_front_matter_bytes(raw_bytes, updates)
        if new_bytes != raw_bytes:
            note_path.write_bytes(new_bytes)
            updated_files.append(str(note_path))

    return {
        "checked": checked,
        "updated": len(updated_files),
        "files": updated_files,
        "warnings": warnings,
    }


def _strip_html(raw: str) -> str:
    cleaned = TAG_REGEX.sub(" ", raw or "")
    cleaned = html.unescape(cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return re.sub(r"\s+([.,;:!?])", r"\1", cleaned)


def _normalize_published(raw: str) -> str:
    text = (raw or "").strip()
    if not text:
        return ""
    if re.match(r"^\d{4}-\d{2}-\d{2}", text):
        return text
    try:
        parsed = email.utils.parsedate_to_datetime(text)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.isoformat()
    except (TypeError, ValueError, IndexError):
        return text


def _fetch_url_bytes(
    url: str,
    *,
    opener: Callable[..., Any] | None = None,
    timeout: int = DEFAULT_TIMEOUT,
) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    open_fn = opener or urllib.request.urlopen
    with open_fn(req, timeout=timeout) as resp:
        data = resp.read()
    return data if isinstance(data, bytes) else str(data).encode("utf-8")


def _extract_last30days_items(payload: Any, query: str) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []

    def walk(node: Any) -> None:
        if isinstance(node, list):
            for entry in node:
                walk(entry)
            return
        if not isinstance(node, dict):
            return
        title = node.get("title") or node.get("headline") or node.get("text")
        url = node.get("url") or node.get("link")
        if isinstance(title, str) and title.strip() and isinstance(url, str) and url.strip():
            raw_points = node.get("points") or node.get("score") or node.get("upvotes") or 0
            try:
                points = int(raw_points)
            except (TypeError, ValueError):
                points = 0
            summary = node.get("summary") or node.get("snippet") or node.get("description") or ""
            source = str(node.get("source") or node.get("platform") or "last30days")
            published = str(node.get("published") or node.get("date") or node.get("created_at") or "")
            items.append(
                {
                    "title": title.strip()[:240],
                    "url": url.strip(),
                    "source": source if source.startswith("last30days") else f"last30days:{source}",
                    "points": points,
                    "published": _normalize_published(published),
                    "summary": _strip_html(str(summary))[:400],
                    "query": query,
                }
            )
            return
        for value in node.values():
            if isinstance(value, (list, dict)):
                walk(value)

    walk(payload)
    return items


def fetch_last30days(
    queries: list[str],
    last30days_dir: str | None = None,
    *,
    run_fn: Callable[..., subprocess.CompletedProcess[str]] | None = None,
    timeout: int = 120,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Run last30days.py for each query when LAST30DAYS_DIR is configured."""
    base_dir = last30days_dir if last30days_dir is not None else os.environ.get("LAST30DAYS_DIR", "")
    base_dir = base_dir.strip()
    if not base_dir:
        return [], []

    script_path = Path(base_dir) / "scripts" / "last30days.py"
    runner = run_fn or subprocess.run
    python_bin = "python3"
    items: list[dict[str, Any]] = []
    warnings: list[str] = []

    for query in queries:
        q = str(query).strip()
        if not q:
            continue
        cmd = [
            python_bin,
            str(script_path),
            q,
            "--quick",
            "--auto-resolve",
            "--emit=json",
            "--save-dir",
            "",
        ]
        try:
            proc = runner(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            msg = f"Falha ao executar last30days para '{q}': {exc}"
            _log(msg)
            warnings.append(msg)
            continue

        if proc.returncode != 0:
            detail = (proc.stderr or "").strip()[:200]
            msg = f"last30days retornou {proc.returncode} para '{q}'"
            if detail:
                msg = f"{msg}: {detail}"
            _log(msg)
            warnings.append(msg)
            continue

        try:
            payload = json.loads(proc.stdout or "{}")
        except json.JSONDecodeError as exc:
            msg = f"JSON inválido do last30days para '{q}': {exc}"
            _log(msg)
            warnings.append(msg)
            continue

        items.extend(_extract_last30days_items(payload, q))

    return items, warnings


def _parse_hn_hits(payload: dict[str, Any]) -> list[dict[str, Any]]:
    hits = payload.get("hits")
    if not isinstance(hits, list):
        return []
    items: list[dict[str, Any]] = []
    for hit in hits:
        if not isinstance(hit, dict):
            continue
        title = (hit.get("title") or hit.get("story_title") or "").strip()
        if not title:
            continue
        url = (hit.get("url") or hit.get("story_url") or "").strip()
        if not url:
            object_id = str(hit.get("objectID") or "").strip()
            if not object_id:
                continue
            url = f"https://news.ycombinator.com/item?id={object_id}"
        try:
            points = int(hit.get("points") or 0)
        except (TypeError, ValueError):
            points = 0
        items.append(
            {
                "title": title,
                "url": url,
                "source": "hackernews",
                "points": points,
                "published": _normalize_published(str(hit.get("created_at") or "")),
                "summary": _strip_html(str(hit.get("story_text") or ""))[:400],
            }
        )
    return items


def fetch_hackernews(
    *,
    now: dt.datetime | None = None,
    opener: Callable[..., Any] | None = None,
    timeout: int = DEFAULT_TIMEOUT,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Fetch Hacker News front page and top stories from the last 48 hours."""
    current = now or dt.datetime.now(dt.timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=dt.timezone.utc)
    cutoff_48h = int((current - dt.timedelta(hours=48)).timestamp())
    top_48h_url = (
        f"{HN_SEARCH_URL}?"
        f"{urllib.parse.urlencode({'tags': 'story', 'numericFilters': f'created_at_i>{cutoff_48h}'})}"
    )

    items: list[dict[str, Any]] = []
    warnings: list[str] = []
    for label, url in (("front_page", HN_FRONT_PAGE_URL), ("top_48h", top_48h_url)):
        try:
            raw = _fetch_url_bytes(url, opener=opener, timeout=timeout)
            payload = json.loads(raw.decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            msg = f"Falha ao buscar Hacker News ({label}): {exc}"
            _log(msg)
            warnings.append(msg)
            continue
        if isinstance(payload, dict):
            items.extend(_parse_hn_hits(payload))
    return items, warnings


def _local_tag(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def parse_feed_xml(xml_bytes: bytes, source_label: str) -> list[dict[str, Any]]:
    """Parse RSS 2.0 or Atom XML bytes into normalized trend items."""
    root = ET.fromstring(xml_bytes)
    root_tag = _local_tag(root.tag).lower()
    items: list[dict[str, Any]] = []

    if root_tag == "feed":
        # Atom feed
        for entry in root:
            if _local_tag(entry.tag).lower() != "entry":
                continue
            title = ""
            url = ""
            published = ""
            summary = ""
            fallback_url = ""
            for child in entry:
                tag = _local_tag(child.tag).lower()
                if tag == "title" and child.text:
                    title = child.text.strip()
                elif tag == "link":
                    href = (child.attrib.get("href") or "").strip()
                    rel = (child.attrib.get("rel") or "alternate").lower()
                    if href:
                        if rel == "alternate" and not url:
                            url = href
                        elif not fallback_url:
                            fallback_url = href
                elif tag in ("published", "updated") and child.text and not published:
                    published = child.text.strip()
                elif tag in ("summary", "content") and child.text and not summary:
                    summary = _strip_html(child.text)[:400]
            link = url or fallback_url
            if title and link:
                items.append(
                    {
                        "title": title,
                        "url": link,
                        "source": source_label,
                        "points": 0,
                        "published": _normalize_published(published),
                        "summary": summary,
                    }
                )
        return items

    # RSS 2.0 / RSS-like feed
    channel = None
    for child in root:
        if _local_tag(child.tag).lower() == "channel":
            channel = child
            break
    container = channel if channel is not None else root

    for elem in container:
        if _local_tag(elem.tag).lower() != "item":
            continue
        title = ""
        url = ""
        published = ""
        summary = ""
        for child in elem:
            tag = _local_tag(child.tag).lower()
            if tag == "title" and child.text:
                title = child.text.strip()
            elif tag == "link" and child.text and not url:
                url = child.text.strip()
            elif tag in ("pubdate", "date", "published", "updated") and child.text and not published:
                published = child.text.strip()
            elif tag in ("description", "summary", "encoded") and child.text and not summary:
                summary = _strip_html(child.text)[:400]
        if title and url:
            items.append(
                {
                    "title": title,
                    "url": url,
                    "source": source_label,
                    "points": 0,
                    "published": _normalize_published(published),
                    "summary": summary,
                }
            )
    return items


def fetch_rss(
    feed_urls: list[str],
    *,
    opener: Callable[..., Any] | None = None,
    timeout: int = DEFAULT_TIMEOUT,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Fetch and parse all configured RSS/Atom feeds."""
    items: list[dict[str, Any]] = []
    warnings: list[str] = []
    for feed_url in feed_urls:
        url = str(feed_url).strip()
        if not url:
            continue
        host = urllib.parse.urlsplit(url).netloc.lower()
        if host.startswith("www."):
            host = host[4:]
        source_label = f"rss:{host}" if host else "rss"
        try:
            raw = _fetch_url_bytes(url, opener=opener, timeout=timeout)
            items.extend(parse_feed_xml(raw, source_label))
        except (urllib.error.URLError, TimeoutError, OSError, ET.ParseError) as exc:
            msg = f"Falha ao ler RSS {url}: {exc}"
            _log(msg)
            warnings.append(msg)
    return items, warnings


def normalize_url(url: str) -> str:
    """Return a canonical, scheme-agnostic URL key for deduplication."""
    raw = (url or "").strip()
    if not raw:
        return ""
    parts = urllib.parse.urlsplit(raw)
    host = parts.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = re.sub(r"/{2,}", "/", parts.path or "/")
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    query_pairs = [
        (k, v)
        for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=False)
        if not k.lower().startswith("utm_") and k.lower() not in TRACKING_QUERY_PARAMS
    ]
    query_pairs.sort()
    query = urllib.parse.urlencode(query_pairs)
    if not host:
        return raw.lower()
    return f"{host}{path}?{query}" if query else f"{host}{path}"


def normalize_title(title: str) -> str:
    """Normalize a title for fuzzy-free exact deduplication."""
    raw = unicodedata.normalize("NFKD", title or "")
    ascii_like = "".join(ch for ch in raw if not unicodedata.combining(ch))
    lowered = ascii_like.lower()
    alnum = re.sub(r"[^a-z0-9]+", " ", lowered)
    return re.sub(r"\s+", " ", alnum).strip()


def extract_source_urls(body: str) -> list[str]:
    """Extract URLs from the '# Source comment' section of a post note."""
    lines = body.splitlines()
    in_source = False
    section_lines: list[str] = []
    for line in lines:
        if SOURCE_HEADING_REGEX.match(line.strip()):
            in_source = True
            continue
        if in_source:
            if ANY_H1_REGEX.match(line.strip()):
                break
            section_lines.append(line)

    urls: list[str] = []
    for match in URL_REGEX.findall("\n".join(section_lines)):
        cleaned = match.rstrip(".,;:)")
        if cleaned:
            urls.append(cleaned)
    return urls


def collect_recent_source_urls(
    posts_root: Path,
    reference_date: dt.date,
    *,
    max_date: dt.date | None = None,
    days: int = 30,
) -> set[str]:
    """Collect normalized '# Source comment' URLs from notes in the last N days."""
    cutoff = reference_date - dt.timedelta(days=days)
    upper = max_date if max_date is not None else reference_date
    seen: set[str] = set()

    for note_path in iter_post_notes(posts_root):
        try:
            text = note_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        meta, body = parse_front_matter(text)
        note_date = _parse_iso_date(meta.get("date"))
        if note_date is None or note_date < cutoff or note_date > upper:
            continue
        for url in extract_source_urls(body):
            norm = normalize_url(url)
            if norm:
                seen.add(norm)
    return seen


def dedupe_and_filter(
    items: list[dict[str, Any]],
    published_urls: set[str],
) -> list[dict[str, Any]]:
    """Dedupe items by normalized URL and title, dropping recently published URLs."""
    # Pick highest-points representative when duplicates appear.
    ordered = sorted(
        items,
        key=lambda x: (
            int(x.get("points") or 0),
            1 if str(x.get("summary") or "").strip() else 0,
        ),
        reverse=True,
    )
    seen_urls: set[str] = set()
    seen_titles: set[str] = set()
    result: list[dict[str, Any]] = []

    for item in ordered:
        title = str(item.get("title") or "").strip()
        url = str(item.get("url") or "").strip()
        if not title or not url:
            continue
        norm_url = normalize_url(url)
        norm_title = normalize_title(title)
        if not norm_url or norm_url in published_urls:
            continue
        if norm_url in seen_urls or (norm_title and norm_title in seen_titles):
            continue
        seen_urls.add(norm_url)
        if norm_title:
            seen_titles.add(norm_title)
        result.append(item)
    return result


def _strip_code_fences(text: str) -> str:
    stripped = text.strip()
    if stripped.startswith("```"):
        stripped = re.sub(r"^```(?:json)?\s*", "", stripped, flags=re.IGNORECASE)
        stripped = re.sub(r"\s*```$", "", stripped)
    return stripped.strip()


def _parse_bool(value: Any, default: bool = True) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        lower = value.strip().lower()
        if lower in ("false", "0", "no", "nao", "não"):
            return False
        if lower in ("true", "1", "yes", "sim"):
            return True
    return default


def _default_llm_complete(
    role: str,
    messages: list[dict[str, str]],
    images: list[str] | None = None,
    json_mode: bool = False,
    max_tokens: int = 1500,
) -> dict[str, Any]:
    mod = llm
    if mod is None:
        try:
            from engine import llm as mod  # type: ignore[no-redef]
        except ImportError:
            import llm as mod  # type: ignore[no-redef]
    return mod.complete(
        role,
        messages,
        images=images,
        json_mode=json_mode,
        max_tokens=max_tokens,
    )


def _clamp_score(raw: Any) -> float:
    try:
        value = float(raw)
    except (TypeError, ValueError):
        return 0.0
    return max(0.0, min(10.0, value))


def score_ideas(
    items: list[dict[str, Any]],
    prompt_path: Path = DEFAULT_PROMPT_PATH,
    *,
    complete_fn: Callable[..., dict[str, Any]] | None = None,
    max_ideas: int = MAX_IDEAS,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Score candidate ideas via llm.complete('bulk', ...) and return ranked top list."""
    if not items:
        return [], []

    if prompt_path.exists():
        system_prompt = prompt_path.read_text(encoding="utf-8").strip()
    else:
        _log(f"Prompt não encontrado em {prompt_path}; usando fallback interno.")
        system_prompt = DEFAULT_SCORE_PROMPT

    call_llm = complete_fn or _default_llm_complete
    scored: list[dict[str, Any]] = []
    warnings: list[str] = []
    failures = 0

    for item in items:
        user_payload = {
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "source": item.get("source", ""),
            "points": item.get("points", 0),
            "published": item.get("published", ""),
            "summary": item.get("summary", ""),
        }
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": json.dumps(user_payload, ensure_ascii=False)},
        ]
        try:
            response = call_llm(
                "bulk",
                messages,
                json_mode=True,
                max_tokens=300,
            )
        except Exception as exc:
            failures += 1
            msg = f"Falha ao pontuar ideia '{item.get('title', '')[:60]}': {exc}"
            _log(msg)
            warnings.append(msg)
            continue

        parsed = response.get("json") if isinstance(response, dict) else None
        if not isinstance(parsed, dict):
            raw_text = str((response or {}).get("text", "")) if isinstance(response, dict) else ""
            try:
                parsed = json.loads(_strip_code_fences(raw_text))
            except json.JSONDecodeError as exc:
                failures += 1
                msg = f"JSON inválido ao pontuar '{item.get('title', '')[:60]}': {exc}"
                _log(msg)
                warnings.append(msg)
                continue

        if not isinstance(parsed, dict):
            failures += 1
            continue

        if not _parse_bool(parsed.get("polemic_ok", True), default=True):
            continue

        spread = round(_clamp_score(parsed.get("spread", 0)), 2)
        value = round(_clamp_score(parsed.get("value", 0)), 2)
        total = round(spread * 0.6 + value * 0.4, 2)

        scored.append(
            {
                "title": str(item.get("title") or ""),
                "url": str(item.get("url") or ""),
                "source": str(item.get("source") or ""),
                "points": int(item.get("points") or 0),
                "published": str(item.get("published") or ""),
                "score": total,
                "spread": spread,
                "value": value,
                "pillar": str(parsed.get("pillar") or ""),
                "format": str(parsed.get("format") or ""),
                "summary": str(item.get("summary") or ""),
            }
        )

    if failures == len(items) and items:
        raise GatherExternalError("Falha ao pontuar todas as ideias via LLM.")

    scored.sort(key=lambda x: (x["score"], x["points"], x["title"]), reverse=True)
    return scored[:max_ideas], warnings


def gather(
    target_date: dt.date,
    *,
    config_path: Path = DEFAULT_CONFIG_PATH,
    today: dt.date | None = None,
    posts_root: Path | None = None,
    engine_dir: Path | None = None,
    prompt_path: Path = DEFAULT_PROMPT_PATH,
    post_metrics_fn: Callable[[str | int], dict[str, Any]] | None = None,
    complete_fn: Callable[..., dict[str, Any]] | None = None,
    opener: Callable[..., Any] | None = None,
    run_fn: Callable[..., subprocess.CompletedProcess[str]] | None = None,
    last30days_dir: str | None = None,
    now: dt.datetime | None = None,
) -> dict[str, Any]:
    """Run the full gather pipeline and persist linkedin/_engine/ideas/AAAA-MM-DD.json."""
    config = _load_config(config_path)
    tz = _get_tz(str(config.get("timezone") or DEFAULT_TIMEZONE))
    current_dt = now or dt.datetime.now(tz)
    current_date = today or current_dt.date()

    resolved_posts_root = posts_root or _resolve_path(
        os.environ.get("POSTS_ROOT") or str(config.get("posts_root", "linkedin"))
    )
    resolved_engine_dir = engine_dir or _resolve_path(str(config.get("engine_dir", "linkedin/_engine")))

    all_warnings: list[str] = []

    # Token expiry check
    warn_from = _parse_iso_date(config.get("tokens_warn_from"))
    if warn_from is not None and current_date >= warn_from:
        all_warnings.append(
            f"Aviso de expiração de tokens: hoje ({current_date.isoformat()}) >= "
            f"tokens_warn_from ({warn_from.isoformat()}). Verifique e renove os tokens."
        )

    # 1. Metrics
    metrics_result = update_metrics(
        resolved_posts_root,
        current_date,
        post_metrics_fn=post_metrics_fn,
    )
    all_warnings.extend(metrics_result["warnings"])

    # 2. Trends
    trends_cfg = config.get("trends") if isinstance(config.get("trends"), dict) else {}
    queries = [str(q) for q in (trends_cfg.get("queries") or [])]
    rss_feeds = [str(u) for u in (trends_cfg.get("rss") or [])]

    raw_items: list[dict[str, Any]] = []
    l30_items, l30_warnings = fetch_last30days(
        queries,
        last30days_dir=last30days_dir,
        run_fn=run_fn,
    )
    raw_items.extend(l30_items)
    all_warnings.extend(l30_warnings)

    hn_items, hn_warnings = fetch_hackernews(now=current_dt, opener=opener)
    raw_items.extend(hn_items)
    all_warnings.extend(hn_warnings)

    rss_items, rss_warnings = fetch_rss(rss_feeds, opener=opener)
    raw_items.extend(rss_items)
    all_warnings.extend(rss_warnings)

    # 3. Dedupe and exclude URLs published in last 30 days
    published_urls = collect_recent_source_urls(
        resolved_posts_root,
        current_date,
        max_date=max(current_date, target_date),
        days=30,
    )
    candidates = dedupe_and_filter(raw_items, published_urls)

    # 4. Score and rank
    ideas, score_warnings = score_ideas(
        candidates,
        prompt_path=prompt_path,
        complete_fn=complete_fn,
        max_ideas=MAX_IDEAS,
    )
    all_warnings.extend(score_warnings)

    # 5. Write output JSON
    ideas_dir = resolved_engine_dir / "ideas"
    ideas_dir.mkdir(parents=True, exist_ok=True)
    ideas_path = ideas_dir / f"{target_date.isoformat()}.json"

    output_payload: dict[str, Any] = {
        "date": target_date.isoformat(),
        "generated_at": current_dt.isoformat(),
        "ideas": ideas,
    }
    if all_warnings:
        output_payload["warnings"] = all_warnings

    ideas_path.write_text(
        json.dumps(output_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    summary: dict[str, Any] = {
        "date": target_date.isoformat(),
        "ideas_file": str(ideas_path),
        "ideas_count": len(ideas),
        "candidates_raw": len(raw_items),
        "candidates_filtered": len(candidates),
        "metrics_checked": metrics_result["checked"],
        "metrics_updated": metrics_result["updated"],
    }
    if all_warnings:
        summary["warnings"] = all_warnings
    return summary


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Coleta métricas, tendências e pontua ideias para o dia de produção."
    )
    parser.add_argument(
        "--date",
        default=None,
        help="Dia de produção no formato AAAA-MM-DD (padrão: amanhã em BRT).",
    )
    parser.add_argument(
        "--config",
        default=str(DEFAULT_CONFIG_PATH),
        help="Caminho para engine/config.json.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        config_path = Path(args.config)
        tz = _get_tz(DEFAULT_TIMEZONE)
        if args.date:
            target_date = _require_iso_date(args.date, label="--date")
        else:
            target_date = dt.datetime.now(tz).date() + dt.timedelta(days=1)

        summary = gather(target_date, config_path=config_path)
    except GatherInputError as exc:
        _log(str(exc))
        return 2
    except (GatherExternalError, shoutrr.ShoutrrError, OSError) as exc:
        _log(str(exc))
        return 3

    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
