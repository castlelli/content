#!/usr/bin/env python3
"""Generate a weekly no-AI performance review report from post notes and edit logs."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import statistics
import sys
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG_PATH = REPO_ROOT / "engine" / "config.json"
DEFAULT_TIMEZONE = "America/Sao_Paulo"
WEEK_REGEX = re.compile(r"^(\d{4})-W(\d{2})$")
ISO_DATE_REGEX = re.compile(r"(\d{4}-\d{2}-\d{2})")
FILENAME_SLOT_PREFIX_REGEX = re.compile(r"^\d{4}\s*-\s*")

DIMENSIONS: tuple[tuple[str, str], ...] = (
    ("mold", "Molde"),
    ("slot", "Slot"),
    ("goal", "Objetivo"),
    ("hook_type", "Tipo de gancho"),
    ("format", "Formato"),
)


class ReviewInputError(ValueError):
    """Raised on invalid CLI arguments or malformed local configuration."""


def _log(message: str) -> None:
    print(f"[review] {message}", file=sys.stderr)


def _get_tz(tz_name: str = DEFAULT_TIMEZONE) -> dt.tzinfo:
    try:
        return ZoneInfo(tz_name)
    except ZoneInfoNotFoundError:
        if tz_name == "America/Sao_Paulo":
            return dt.timezone(dt.timedelta(hours=-3), name="BRT")
        return dt.timezone.utc


def _load_config(config_path: Path) -> dict[str, Any]:
    if not config_path.exists():
        return {}
    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ReviewInputError(f"Falha ao ler configuração {config_path}: {exc}") from exc
    return data if isinstance(data, dict) else {}


def _resolve_path(raw: str | Path, base: Path = REPO_ROOT) -> Path:
    path = Path(raw)
    return path if path.is_absolute() else base / path


def parse_iso_week(week_str: str) -> tuple[str, dt.date, dt.date]:
    """Parse AAAA-Www into (normalized_label, monday_date, sunday_date)."""
    match = WEEK_REGEX.match((week_str or "").strip())
    if not match:
        raise ReviewInputError(f"Semana inválida: '{week_str}'. Use AAAA-Www (ex: 2026-W52).")
    year = int(match.group(1))
    week = int(match.group(2))
    try:
        start = dt.date.fromisocalendar(year, week, 1)
        end = dt.date.fromisocalendar(year, week, 7)
    except ValueError as exc:
        raise ReviewInputError(f"Semana ISO inexistente: '{week_str}'.") from exc
    return f"{year:04d}-W{week:02d}", start, end


def previous_iso_week(week_start: dt.date) -> tuple[str, dt.date, dt.date]:
    prev_start = week_start - dt.timedelta(days=7)
    prev_end = prev_start + dt.timedelta(days=6)
    iso = prev_start.isocalendar()
    return f"{iso.year:04d}-W{iso.week:02d}", prev_start, prev_end


def _split_inline_comment(value_part: str) -> str:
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
            return value_part[:idx].rstrip(" \t")
    return value_part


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


def parse_front_matter(text: str) -> dict[str, Any]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}

    meta: dict[str, Any] = {}
    for line in lines[1:end_idx]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[0] in (" ", "\t") or ":" not in line:
            continue
        key, rest = line.split(":", 1)
        key = key.strip()
        if key:
            meta[key] = _parse_yaml_scalar(_split_inline_comment(rest))
    return meta


def _parse_iso_date(value: Any) -> dt.date | None:
    if isinstance(value, dt.datetime):
        return value.date()
    if isinstance(value, dt.date):
        return value
    if not isinstance(value, str):
        return None
    text = value.strip()
    if len(text) >= 10 and re.match(r"^\d{4}-\d{2}-\d{2}", text):
        try:
            return dt.date.fromisoformat(text[:10])
        except ValueError:
            return None
    return None


def _to_number(value: Any) -> float | None:
    if value is None or isinstance(value, bool):
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _pick_metric(meta: dict[str, Any], base: str) -> tuple[float | None, str]:
    for suffix, label in (("_7d", "7d"), ("_2d", "2d"), ("", "")):
        num = _to_number(meta.get(f"{base}{suffix}"))
        if num is not None:
            return num, label
    return None, ""


def _clean_title(path: Path) -> str:
    return FILENAME_SLOT_PREFIX_REGEX.sub("", path.stem).strip() or path.stem


def _escape_cell(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


def _format_num(value: float | None, decimals: int = 1) -> str:
    if value is None:
        return "—"
    if abs(value - round(value)) < 1e-9:
        return str(int(round(value)))
    return f"{value:.{decimals}f}"


def load_post_records(posts_root: Path) -> list[dict[str, Any]]:
    """Load metadata and best available metrics from all post notes under posts_root."""
    if not posts_root.exists():
        return []
    records: list[dict[str, Any]] = []
    for path in sorted(posts_root.rglob("*.md")):
        try:
            rel_parts = path.relative_to(posts_root).parts
        except ValueError:
            continue
        if any(part in ("_engine", "media", "fonte") for part in rel_parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        meta = parse_front_matter(text)
        note_date = _parse_iso_date(meta.get("date"))
        if note_date is None:
            continue

        impressions, window = _pick_metric(meta, "impressions")
        reactions, _ = _pick_metric(meta, "reactions")
        comments, _ = _pick_metric(meta, "comments")
        reposts, _ = _pick_metric(meta, "reposts")

        records.append(
            {
                "path": str(path),
                "name": path.name,
                "title": _clean_title(path),
                "date": note_date,
                "slot": str(meta.get("slot") or "").strip(),
                "goal": str(meta.get("goal") or "").strip(),
                "mold": str(meta.get("mold") or "").strip(),
                "format": str(meta.get("format") or "").strip(),
                "hook_type": str(meta.get("hook_type") or "").strip(),
                "stage": str(meta.get("stage") or "").strip(),
                "impressions": impressions,
                "reactions": reactions,
                "comments": comments,
                "reposts": reposts,
                "metric_window": window,
            }
        )
    return records


def discover_known_molds(molds_dir: Path, records: list[dict[str, Any]], up_to: dt.date) -> set[str]:
    known: set[str] = set()
    if molds_dir.exists() and molds_dir.is_dir():
        for entry in molds_dir.iterdir():
            name = entry.name
            if name.startswith(".") or name.startswith("_"):
                continue
            if entry.is_dir():
                known.add(name)
            elif entry.is_file() and entry.suffix.lower() in (".html", ".mjs", ".js", ".json", ".md"):
                if entry.stem.lower() != "readme":
                    known.add(entry.stem)
    for rec in records:
        if rec["date"] <= up_to and rec["mold"]:
            known.add(rec["mold"])
    return known


def compute_unused_molds(
    records: list[dict[str, Any]],
    molds_dir: Path,
    week_end: dt.date,
    days: int = 14,
) -> list[dict[str, str]]:
    cutoff = week_end - dt.timedelta(days=days - 1)
    known = discover_known_molds(molds_dir, records, up_to=week_end)
    last_used: dict[str, dt.date] = {}
    used_recently: set[str] = set()

    for rec in records:
        mold = rec["mold"]
        note_date = rec["date"]
        if not mold or note_date > week_end:
            continue
        if mold not in last_used or note_date > last_used[mold]:
            last_used[mold] = note_date
        if note_date >= cutoff:
            used_recently.add(mold)

    unused: list[dict[str, str]] = []
    for mold in sorted(known - used_recently):
        last = last_used.get(mold)
        unused.append(
            {
                "mold": mold,
                "last_used": last.isoformat() if last else "nunca",
            }
        )
    return unused


def _infer_edit_date(entry: dict[str, Any], jsonl_path: Path, note_dates: dict[str, dt.date]) -> dt.date | None:
    direct = _parse_iso_date(entry.get("date"))
    if direct is not None:
        return direct
    name_match = ISO_DATE_REGEX.search(jsonl_path.name)
    if name_match:
        parsed = _parse_iso_date(name_match.group(1))
        if parsed is not None:
            return parsed
    note_ref = str(entry.get("note") or "")
    note_match = ISO_DATE_REGEX.search(note_ref)
    if note_match:
        parsed = _parse_iso_date(note_match.group(1))
        if parsed is not None:
            return parsed
    if note_ref:
        base = Path(note_ref).name
        if base in note_dates:
            return note_dates[base]
    return None


def load_edit_distances(
    runs_dir: Path,
    records: list[dict[str, Any]],
    week_start: dt.date,
    week_end: dt.date,
    prev_start: dt.date,
    prev_end: dt.date,
) -> dict[str, Any]:
    note_dates = {rec["name"]: rec["date"] for rec in records}
    this_week: list[float] = []
    last_week: list[float] = []

    if runs_dir.exists() and runs_dir.is_dir():
        for jsonl_path in sorted(runs_dir.glob("edits-*.jsonl")):
            try:
                content = jsonl_path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                _log(f"Falha ao ler {jsonl_path}: {exc}")
                continue
            for line_no, raw_line in enumerate(content.splitlines(), start=1):
                line = raw_line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError as exc:
                    _log(f"Linha inválida em {jsonl_path.name}:{line_no}: {exc}")
                    continue
                if not isinstance(entry, dict):
                    continue
                distance = _to_number(entry.get("edit_distance"))
                if distance is None:
                    continue
                entry_date = _infer_edit_date(entry, jsonl_path, note_dates)
                if entry_date is None:
                    continue
                if week_start <= entry_date <= week_end:
                    this_week.append(distance)
                elif prev_start <= entry_date <= prev_end:
                    last_week.append(distance)

    this_mean = round(statistics.mean(this_week), 2) if this_week else None
    last_mean = round(statistics.mean(last_week), 2) if last_week else None
    delta = (
        round(this_mean - last_mean, 2)
        if this_mean is not None and last_mean is not None
        else None
    )
    return {
        "this_count": len(this_week),
        "this_mean": this_mean,
        "last_count": len(last_week),
        "last_mean": last_mean,
        "delta": delta,
    }


def compute_medians(
    records: list[dict[str, Any]],
    field: str,
) -> list[dict[str, Any]]:
    groups: dict[str, list[float]] = {}
    for rec in records:
        imp = rec["impressions"]
        if imp is None:
            continue
        key = rec.get(field) or "(vazio)"
        groups.setdefault(key, []).append(imp)

    rows = [
        {
            "value": key,
            "count": len(vals),
            "median": statistics.median(vals),
        }
        for key, vals in groups.items()
    ]
    rows.sort(key=lambda r: (-r["median"], -r["count"], r["value"]))
    return rows


def _render_median_section(title: str, rows: list[dict[str, Any]]) -> list[str]:
    lines = [f"## Mediana de impressões por {title}", ""]
    if not rows:
        lines.extend(["Sem posts com métricas nesta semana.", ""])
        return lines
    lines.append(f"| {title} | Posts | Mediana de impressões |")
    lines.append("| --- | ---: | ---: |")
    for row in rows:
        lines.append(
            f"| {_escape_cell(row['value'])} | {row['count']} | {_format_num(row['median'])} |"
        )
    lines.append("")
    return lines


def _render_posts_table(heading: str, posts: list[dict[str, Any]]) -> list[str]:
    lines = [f"## {heading}", ""]
    if not posts:
        lines.extend(["Sem posts com métricas nesta semana.", ""])
        return lines
    lines.append("| # | Data | Slot | Título | Molde | Formato | Impressões | Reações | Comentários |")
    lines.append("| ---: | --- | --- | --- | --- | --- | ---: | ---: | ---: |")
    for idx, post in enumerate(posts, start=1):
        lines.append(
            "| "
            + " | ".join(
                [
                    str(idx),
                    post["date"].isoformat(),
                    _escape_cell(post["slot"] or "—"),
                    _escape_cell(post["title"]),
                    _escape_cell(post["mold"] or "—"),
                    _escape_cell(post["format"] or "—"),
                    _format_num(post["impressions"], decimals=0),
                    _format_num(post["reactions"], decimals=0),
                    _format_num(post["comments"], decimals=0),
                ]
            )
            + " |"
        )
    lines.append("")
    return lines


def render_report(
    week_label: str,
    week_start: dt.date,
    week_end: dt.date,
    prev_label: str,
    week_posts: list[dict[str, Any]],
    with_metrics: list[dict[str, Any]],
    medians_by_dim: dict[str, list[dict[str, Any]]],
    top_posts: list[dict[str, Any]],
    bottom_posts: list[dict[str, Any]],
    edits: dict[str, Any],
    unused_molds: list[dict[str, str]],
) -> str:
    lines: list[str] = [
        f"# Revisão semanal — {week_label}",
        "",
        f"Período: **{week_start.isoformat()}** a **{week_end.isoformat()}**",
        "",
        f"- Posts na semana: **{len(week_posts)}**",
        f"- Posts com métricas: **{len(with_metrics)}**",
        f"- Posts sem métricas: **{len(week_posts) - len(with_metrics)}**",
        "",
    ]

    for key, label in DIMENSIONS:
        lines.extend(_render_median_section(label, medians_by_dim[key]))

    lines.extend(_render_posts_table("Top 3 posts", top_posts))
    lines.extend(_render_posts_table("Bottom 3 posts", bottom_posts))

    lines.extend(
        [
            "## Distância de edição média",
            "",
            "| Semana | Registros | Distância de edição média |",
            "| --- | ---: | ---: |",
            f"| {week_label} (atual) | {edits['this_count']} | {_format_num(edits['this_mean'], decimals=2)} |",
            f"| {prev_label} (anterior) | {edits['last_count']} | {_format_num(edits['last_mean'], decimals=2)} |",
            "",
        ]
    )
    if edits["delta"] is not None:
        sign = "+" if edits["delta"] > 0 else ""
        lines.append(f"Variação vs semana anterior: **{sign}{edits['delta']:.2f}**")
        lines.append("")

    lines.extend(["## Moldes sem uso há 14 dias", ""])
    if not unused_molds:
        lines.extend(["Todos os moldes conhecidos foram usados nos últimos 14 dias.", ""])
    else:
        lines.append("| Molde | Último uso |")
        lines.append("| --- | --- |")
        for entry in unused_molds:
            lines.append(f"| {_escape_cell(entry['mold'])} | {entry['last_used']} |")
        lines.append("")

    return "\n".join(lines)


def generate_review(
    week_str: str,
    *,
    config_path: Path = DEFAULT_CONFIG_PATH,
    posts_root: Path | None = None,
    engine_dir: Path | None = None,
    molds_dir: Path | None = None,
) -> dict[str, Any]:
    """Generate the weekly Markdown review report and return summary metadata."""
    week_label, week_start, week_end = parse_iso_week(week_str)
    prev_label, prev_start, prev_end = previous_iso_week(week_start)

    config = _load_config(config_path)
    resolved_posts_root = posts_root or _resolve_path(
        os.environ.get("POSTS_ROOT") or str(config.get("posts_root", "linkedin"))
    )
    resolved_engine_dir = engine_dir or _resolve_path(str(config.get("engine_dir", "linkedin/_engine")))
    resolved_molds_dir = molds_dir or (REPO_ROOT / "engine" / "molds")

    all_records = load_post_records(resolved_posts_root)
    week_posts = [rec for rec in all_records if week_start <= rec["date"] <= week_end]
    with_metrics = [rec for rec in week_posts if rec["impressions"] is not None]

    medians_by_dim = {
        key: compute_medians(with_metrics, key)
        for key, _ in DIMENSIONS
    }

    sorted_desc = sorted(
        with_metrics,
        key=lambda r: (-r["impressions"], r["date"], r["title"]),
    )
    top_posts = sorted_desc[:3]
    bottom_posts = sorted(
        with_metrics,
        key=lambda r: (r["impressions"], r["date"], r["title"]),
    )[:3]

    edits = load_edit_distances(
        resolved_engine_dir / "runs",
        all_records,
        week_start,
        week_end,
        prev_start,
        prev_end,
    )
    unused_molds = compute_unused_molds(
        all_records,
        resolved_molds_dir,
        week_end,
        days=14,
    )

    markdown = render_report(
        week_label,
        week_start,
        week_end,
        prev_label,
        week_posts,
        with_metrics,
        medians_by_dim,
        top_posts,
        bottom_posts,
        edits,
        unused_molds,
    )

    reviews_dir = resolved_engine_dir / "reviews"
    reviews_dir.mkdir(parents=True, exist_ok=True)
    report_path = reviews_dir / f"{week_label}.md"
    report_path.write_text(markdown, encoding="utf-8")

    return {
        "week": week_label,
        "start": week_start.isoformat(),
        "end": week_end.isoformat(),
        "previous_week": prev_label,
        "report_path": str(report_path),
        "posts_total": len(week_posts),
        "posts_with_metrics": len(with_metrics),
        "unused_molds": [item["mold"] for item in unused_molds],
        "edit_distance_mean": edits["this_mean"],
        "edit_distance_prev_mean": edits["last_mean"],
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Gera revisão semanal (sem IA) a partir das métricas e logs de edição."
    )
    parser.add_argument(
        "--week",
        default=None,
        help="Semana ISO no formato AAAA-Www (padrão: última semana ISO).",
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
        if args.week:
            week_str = args.week
        else:
            today = dt.datetime.now(_get_tz(DEFAULT_TIMEZONE)).date()
            iso = (today - dt.timedelta(days=7)).isocalendar()
            week_str = f"{iso.year:04d}-W{iso.week:02d}"
        summary = generate_review(week_str, config_path=Path(args.config))
    except ReviewInputError as exc:
        _log(str(exc))
        return 2
    except OSError as exc:
        _log(str(exc))
        return 3

    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
