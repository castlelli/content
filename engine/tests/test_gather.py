from __future__ import annotations

import datetime as dt
import io
import json
import shutil
import subprocess
import urllib.error
from pathlib import Path
from typing import Any

import pytest

from engine import gather, shoutrr

FIXTURES = Path(__file__).resolve().parent / "fixtures"


class _FakeResponse:
    def __init__(self, body: bytes | str) -> None:
        self._body = body.encode("utf-8") if isinstance(body, str) else body

    def read(self) -> bytes:
        return self._body

    def __enter__(self) -> _FakeResponse:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> bool:
        return False


def _make_config(
    tmp_path: Path,
    *,
    posts_root: Path,
    engine_dir: Path,
    tokens_warn_from: str = "2027-02-06",
) -> Path:
    cfg = {
        "version": 1,
        "timezone": "America/Sao_Paulo",
        "posts_root": str(posts_root),
        "engine_dir": str(engine_dir),
        "trends": {
            "queries": ["AI agents"],
            "rss": ["https://example.org/rss.xml", "https://example.edu/atom.xml"],
        },
        "tokens_warn_from": tokens_warn_from,
    }
    cfg_path = tmp_path / "config.json"
    cfg_path.write_text(json.dumps(cfg), encoding="utf-8")
    return cfg_path


# ---------------------------------------------------------------------------
# shoutrr client tests
# ---------------------------------------------------------------------------


def test_shoutrr_list_posts_auth_and_envelopes(monkeypatch: pytest.MonkeyPatch) -> None:
    captured: list[Any] = []

    def fake_opener(req: Any, timeout: int = 30) -> _FakeResponse:
        captured.append((req.full_url, req.get_method(), req.get_header("Authorization")))
        if "since=2026-12-01" in req.full_url:
            return _FakeResponse(json.dumps({"posts": [{"id": "p1"}]}))
        return _FakeResponse(json.dumps([{"id": "p2"}]))

    monkeypatch.setenv("SHOUTRR_API_KEY", "test-token-value")
    monkeypatch.setenv("SHOUTRR_API", "https://shoutrr.example/api/v1/")

    posts_a = shoutrr.list_posts(since=dt.date(2026, 12, 1), opener=fake_opener)
    posts_b = shoutrr.list_posts(opener=fake_opener)

    assert posts_a == [{"id": "p1"}]
    assert posts_b == [{"id": "p2"}]
    assert captured[0] == (
        "https://shoutrr.example/api/v1/posts?since=2026-12-01",
        "GET",
        "Bearer test-token-value",
    )
    assert captured[1] == (
        "https://shoutrr.example/api/v1/posts",
        "GET",
        "Bearer test-token-value",
    )


def test_shoutrr_post_metrics_unwraps_nested(monkeypatch: pytest.MonkeyPatch) -> None:
    captured_urls: list[str] = []

    def fake_opener(req: Any, timeout: int = 30) -> _FakeResponse:
        captured_urls.append(req.full_url)
        return _FakeResponse(
            json.dumps({"metrics": {"impressions": 321, "reactions": 12, "comments": 4, "reposts": 1}})
        )

    monkeypatch.setenv("SHOUTRR_API_KEY", "test-token-value")
    metrics = shoutrr.post_metrics("abc/123", api_base="https://shoutrr.example/api/v1", opener=fake_opener)

    assert captured_urls == ["https://shoutrr.example/api/v1/posts/abc%2F123/metrics"]
    assert metrics == {"impressions": 321, "reactions": 12, "comments": 4, "reposts": 1}


def test_shoutrr_missing_key_and_http_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("SHOUTRR_API_KEY", raising=False)
    with pytest.raises(shoutrr.ShoutrrConfigError):
        shoutrr.list_posts()

    assert shoutrr.main(["list"]) == 3

    def failing_opener(req: Any, timeout: int = 30) -> _FakeResponse:
        raise urllib.error.HTTPError(
            req.full_url,
            502,
            "Bad Gateway",
            hdrs=None,  # type: ignore[arg-type]
            fp=io.BytesIO(b"upstream down"),
        )

    monkeypatch.setenv("SHOUTRR_API_KEY", "test-token-value")
    with pytest.raises(shoutrr.ShoutrrError, match="502"):
        shoutrr.post_metrics("post-1", opener=failing_opener)


def test_shoutrr_help_exits_zero() -> None:
    with pytest.raises(SystemExit) as exc:
        shoutrr.main(["--help"])
    assert exc.value.code == 0


# ---------------------------------------------------------------------------
# YAML byte-identical updates & metrics
# ---------------------------------------------------------------------------


def test_update_metrics_keeps_all_other_lines_byte_identical(tmp_path: Path) -> None:
    posts_root = tmp_path / "linkedin"
    shutil.copytree(FIXTURES / "gather_posts", posts_root)

    note_2d = posts_root / "2026-12" / "2026-12-28" / "0800 - Post 2d.md"
    note_no_id = posts_root / "2026-12" / "2026-12-28" / "1230 - Post 2d Sem Id.md"
    note_7d = posts_root / "2026-12" / "2026-12-23" / "1230 - Post 7d.md"

    before_2d = note_2d.read_bytes()
    before_no_id = note_no_id.read_bytes()
    before_7d = note_7d.read_bytes()

    fake_metrics = {
        "post-2d": {"impressions": 2400, "reactions": 88, "comments": 15, "reposts": 7},
        "post-7d": {"views": 5100, "likes": 190, "comments": 33, "shares": 21},
    }

    result = gather.update_metrics(
        posts_root,
        today=dt.date(2026, 12, 30),
        post_metrics_fn=lambda pid: fake_metrics[str(pid)],
    )

    assert result["checked"] == 2
    assert result["updated"] == 2
    assert result["warnings"] == []

    after_2d = note_2d.read_bytes()
    before_2d_lines = before_2d.splitlines(keepends=True)
    after_2d_lines = after_2d.splitlines(keepends=True)
    end_idx_2d = next(i for i in range(1, len(before_2d_lines)) if before_2d_lines[i].rstrip(b"\r\n") == b"---")

    assert after_2d_lines[:end_idx_2d] == before_2d_lines[:end_idx_2d]
    assert after_2d_lines[end_idx_2d:end_idx_2d + 4] == [
        b"impressions_2d: 2400\n",
        b"reactions_2d: 88\n",
        b"comments_2d: 15\n",
        b"reposts_2d: 7\n",
    ]
    assert after_2d_lines[end_idx_2d + 4:] == before_2d_lines[end_idx_2d:]

    after_7d = note_7d.read_bytes()
    before_7d_lines = before_7d.splitlines(keepends=True)
    after_7d_lines = after_7d.splitlines(keepends=True)
    end_idx_7d = next(i for i in range(1, len(before_7d_lines)) if before_7d_lines[i].rstrip(b"\r\n") == b"---")

    assert after_7d_lines[:end_idx_7d] == before_7d_lines[:end_idx_7d]
    assert after_7d_lines[end_idx_7d:end_idx_7d + 4] == [
        b"impressions_7d: 5100\n",
        b"reactions_7d: 190\n",
        b"comments_7d: 33\n",
        b"reposts_7d: 21\n",
    ]
    assert after_7d_lines[end_idx_7d + 4:] == before_7d_lines[end_idx_7d:]

    # Note without shoutrr_id is completely untouched.
    assert note_no_id.read_bytes() == before_no_id


def test_update_front_matter_preserves_crlf_and_comments() -> None:
    raw = (
        b"---\r\n"
        b"date: 2026-12-28\r\n"
        b"impressions_2d: 100  # cached\r\n"
        b"alt: \"Manter acento: \xc3\xa9\"\r\n"
        b"---\r\n"
        b"\r\n"
        b"# Post\r\n"
        b"Linha intacta\r\n"
    )
    updated = gather.update_front_matter_bytes(raw, {"impressions_2d": 0, "reactions_2d": 9})
    assert updated == (
        b"---\r\n"
        b"date: 2026-12-28\r\n"
        b"impressions_2d: 0  # cached\r\n"
        b"alt: \"Manter acento: \xc3\xa9\"\r\n"
        b"reactions_2d: 9\r\n"
        b"---\r\n"
        b"\r\n"
        b"# Post\r\n"
        b"Linha intacta\r\n"
    )


# ---------------------------------------------------------------------------
# Trends, deduplication & filtering
# ---------------------------------------------------------------------------


def test_fetch_hackernews_and_rss_and_atom() -> None:
    hn_bytes = (FIXTURES / "sample_hn.json").read_bytes()
    rss_bytes = (FIXTURES / "sample_rss.xml").read_bytes()
    atom_bytes = (FIXTURES / "sample_atom.xml").read_bytes()

    requested_urls: list[str] = []

    def fake_opener(req: Any, timeout: int = 30) -> _FakeResponse:
        requested_urls.append(req.full_url)
        if "hn.algolia.com" in req.full_url:
            return _FakeResponse(hn_bytes)
        if req.full_url.endswith("rss.xml"):
            return _FakeResponse(rss_bytes)
        if req.full_url.endswith("atom.xml"):
            return _FakeResponse(atom_bytes)
        raise AssertionError(f"Unexpected URL: {req.full_url}")

    now = dt.datetime(2026, 12, 30, 7, 0, tzinfo=dt.timezone.utc)
    hn_items, hn_warnings = gather.fetch_hackernews(now=now, opener=fake_opener)
    rss_items, rss_warnings = gather.fetch_rss(
        ["https://example.org/rss.xml", "https://example.edu/atom.xml"],
        opener=fake_opener,
    )

    assert hn_warnings == []
    assert rss_warnings == []
    assert any(u == "https://hn.algolia.com/api/v1/search?tags=front_page" for u in requested_urls)
    assert any("tags=story" in u and "created_at_i" in u for u in requested_urls)
    assert len(hn_items) == 4  # 2 hits returned for front_page + 2 for top_48h
    assert hn_items[0]["source"] == "hackernews"
    assert hn_items[0]["summary"] == "Fast local runtime for agents."
    assert hn_items[1]["url"] == "https://news.ycombinator.com/item?id=420002"

    assert len(rss_items) == 3
    assert rss_items[0]["source"] == "rss:example.org"
    assert rss_items[0]["summary"] == "Benchmark suite comparing open models."
    assert rss_items[2]["source"] == "rss:example.edu"
    assert rss_items[2]["title"] == "Free University Course on Compilers"
    assert rss_items[2]["summary"] == "Ten weeks of practical lectures."


def test_fetch_last30days_skips_when_unset_and_invokes_when_set() -> None:
    items, warnings = gather.fetch_last30days(["AI agents"], last30days_dir="")
    assert items == []
    assert warnings == []

    commands: list[list[str]] = []

    def fake_run(cmd: list[str], **kwargs: Any) -> subprocess.CompletedProcess[str]:
        commands.append(cmd)
        payload = {
            "items": [
                {
                    "title": "Agentic Coding Survey",
                    "url": "https://example.net/survey",
                    "score": 95,
                    "source": "reddit",
                    "summary": "Community discussion.",
                }
            ]
        }
        return subprocess.CompletedProcess(cmd, 0, stdout=json.dumps(payload), stderr="")

    items, warnings = gather.fetch_last30days(
        ["AI agents"],
        last30days_dir="/opt/last30days",
        run_fn=fake_run,
    )
    assert warnings == []
    assert commands == [
        [
            "python3",
            "/opt/last30days/scripts/last30days.py",
            "AI agents",
            "--quick",
            "--auto-resolve",
            "--emit=json",
            "--save-dir",
            "",
        ]
    ]
    assert len(items) == 1
    assert items[0]["source"] == "last30days:reddit"
    assert items[0]["points"] == 95


def test_dedupe_and_30d_source_filter(tmp_path: Path) -> None:
    posts_root = tmp_path / "linkedin"
    shutil.copytree(FIXTURES / "gather_posts", posts_root)

    recent_urls = gather.collect_recent_source_urls(
        posts_root,
        reference_date=dt.date(2026, 12, 30),
        days=30,
    )
    assert gather.normalize_url("https://example.org/already-posted") in recent_urls
    assert gather.normalize_url("https://example.org/old-story-ok-again") not in recent_urls

    raw_items = [
        {"title": "Open Source Agent", "url": "http://www.example.org/agent/?utm_source=x", "points": 10},
        {"title": "Open Source Agent!", "url": "https://example.org/agent#top", "points": 150},
        {"title": "Ação Prática com IA", "url": "https://example.org/acao-1", "points": 50},
        {"title": "Acao Pratica com IA", "url": "https://example.org/acao-2", "points": 20},
        {"title": "Already Published Story", "url": "https://example.org/already-posted", "points": 999},
        {"title": "Old Story Is Allowed", "url": "https://example.org/old-story-ok-again", "points": 30},
    ]

    filtered = gather.dedupe_and_filter(raw_items, recent_urls)
    urls = [item["url"] for item in filtered]
    assert urls == [
        "https://example.org/agent#top",
        "https://example.org/acao-1",
        "https://example.org/old-story-ok-again",
    ]


# ---------------------------------------------------------------------------
# Scoring, ranking, token warnings & end-to-end gather
# ---------------------------------------------------------------------------


def test_score_ideas_filters_polemic_ranks_and_caps_at_40() -> None:
    items = [
        {"title": f"Idea {i}", "url": f"https://example.org/i{i}", "source": "hn", "points": i, "published": "", "summary": ""}
        for i in range(45)
    ]
    items.append(
        {"title": "Political Take", "url": "https://example.org/pol", "source": "hn", "points": 500, "published": "", "summary": ""}
    )

    calls: list[str] = []

    def fake_complete(role: str, messages: list[dict[str, str]], **kwargs: Any) -> dict[str, Any]:
        assert role == "bulk"
        assert kwargs.get("json_mode") is True
        payload = json.loads(messages[1]["content"])
        calls.append(payload["title"])
        if payload["title"] == "Political Take":
            return {"json": {"spread": 10, "value": 10, "polemic_ok": False, "pillar": "news", "format": "trend"}}
        idx = int(payload["title"].split()[1])
        spread = min(10, idx % 11)
        value = min(10, (idx * 2) % 11)
        if idx == 44:
            # Verify fallback parsing from raw text JSON without "json" key
            return {
                "text": json.dumps(
                    {"spread": 10, "value": 10, "polemic_ok": True, "pillar": "ia", "format": "evidence"}
                )
            }
        return {"json": {"spread": spread, "value": value, "polemic_ok": True, "pillar": "ia", "format": "how-to"}}

    ranked, warnings = gather.score_ideas(items, prompt_path=Path("/nonexistent/prompt.md"), complete_fn=fake_complete)
    assert warnings == []
    assert len(calls) == 46
    assert len(ranked) == 40
    assert all(item["title"] != "Political Take" for item in ranked)
    assert ranked[0]["title"] == "Idea 44"
    assert ranked[0]["score"] == 10.0

    # Verify exact weighting formula: spread*0.6 + value*0.4
    for entry in ranked:
        assert entry["score"] == round(entry["spread"] * 0.6 + entry["value"] * 0.4, 2)
        assert set(entry.keys()) == {
            "title",
            "url",
            "source",
            "points",
            "published",
            "score",
            "spread",
            "value",
            "pillar",
            "format",
            "summary",
        }


def test_gather_end_to_end_and_token_warning(tmp_path: Path) -> None:
    posts_root = tmp_path / "linkedin"
    engine_dir = posts_root / "_engine"
    shutil.copytree(FIXTURES / "gather_posts", posts_root)

    hn_bytes = (FIXTURES / "sample_hn.json").read_bytes()
    rss_bytes = (FIXTURES / "sample_rss.xml").read_bytes()
    atom_bytes = (FIXTURES / "sample_atom.xml").read_bytes()

    def fake_opener(req: Any, timeout: int = 30) -> _FakeResponse:
        if "hn.algolia.com" in req.full_url:
            return _FakeResponse(hn_bytes)
        if req.full_url.endswith("rss.xml"):
            return _FakeResponse(rss_bytes)
        return _FakeResponse(atom_bytes)

    def fake_metrics(post_id: str | int) -> dict[str, int]:
        return {"impressions": 1000, "reactions": 50, "comments": 10, "reposts": 5}

    def fake_llm(role: str, messages: list[dict[str, str]], **kwargs: Any) -> dict[str, Any]:
        return {"json": {"spread": 8, "value": 7, "polemic_ok": True, "pillar": "ia", "format": "evidence"}}

    # 1. Before tokens_warn_from -> no warnings key
    cfg_no_warn = _make_config(
        tmp_path,
        posts_root=posts_root,
        engine_dir=engine_dir,
        tokens_warn_from="2027-02-06",
    )
    summary_1 = gather.gather(
        dt.date(2026, 12, 31),
        config_path=cfg_no_warn,
        today=dt.date(2026, 12, 30),
        post_metrics_fn=fake_metrics,
        complete_fn=fake_llm,
        opener=fake_opener,
        last30days_dir="",
    )
    ideas_data_1 = json.loads(Path(summary_1["ideas_file"]).read_text(encoding="utf-8"))
    assert "warnings" not in ideas_data_1
    assert summary_1["metrics_updated"] == 2
    assert len(ideas_data_1["ideas"]) == 4  # 2 HN + 1 RSS (1 dropped as published) + 1 Atom
    assert ideas_data_1["ideas"][0]["score"] == 7.6

    # 2. On/after tokens_warn_from -> warnings key present
    cfg_warn = _make_config(
        tmp_path,
        posts_root=posts_root,
        engine_dir=engine_dir,
        tokens_warn_from="2026-12-30",
    )
    summary_2 = gather.gather(
        dt.date(2026, 12, 31),
        config_path=cfg_warn,
        today=dt.date(2026, 12, 30),
        post_metrics_fn=fake_metrics,
        complete_fn=fake_llm,
        opener=fake_opener,
        last30days_dir="",
    )
    ideas_data_2 = json.loads(Path(summary_2["ideas_file"]).read_text(encoding="utf-8"))
    assert "warnings" in ideas_data_2
    assert any("2026-12-30" in w for w in ideas_data_2["warnings"])
    assert "warnings" in summary_2


def test_gather_cli_validation_and_help(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    with pytest.raises(SystemExit) as exc:
        gather.main(["--help"])
    assert exc.value.code == 0

    assert gather.main(["--date", "31-12-2026"]) == 2
    capsys.readouterr()

    monkeypatch.setattr(
        gather,
        "gather",
        lambda target_date, config_path: {"date": target_date.isoformat(), "ideas_count": 3},
    )
    exit_code = gather.main(["--date", "2026-12-31", "--config", str(tmp_path / "config.json")])
    assert exit_code == 0
    stdout = capsys.readouterr().out.strip()
    assert json.loads(stdout) == {"date": "2026-12-31", "ideas_count": 3}
