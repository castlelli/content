from __future__ import annotations

import datetime as dt
import json
import shutil
from pathlib import Path

import pytest

from engine import review

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def _make_config(tmp_path: Path, *, posts_root: Path, engine_dir: Path) -> Path:
    cfg = {
        "version": 1,
        "timezone": "America/Sao_Paulo",
        "posts_root": str(posts_root),
        "engine_dir": str(engine_dir),
    }
    cfg_path = tmp_path / "config.json"
    cfg_path.write_text(json.dumps(cfg), encoding="utf-8")
    return cfg_path


def test_parse_iso_week_valid_and_invalid() -> None:
    label, start, end = review.parse_iso_week("2026-W52")
    assert label == "2026-W52"
    assert start == dt.date(2026, 12, 21)
    assert end == dt.date(2026, 12, 27)

    prev_label, prev_start, prev_end = review.previous_iso_week(start)
    assert prev_label == "2026-W51"
    assert prev_start == dt.date(2026, 12, 14)
    assert prev_end == dt.date(2026, 12, 20)

    for bad in ("bad", "2026-W00", "2026-W54", "2025-W53"):
        with pytest.raises(review.ReviewInputError):
            review.parse_iso_week(bad)


def test_generate_review_medians_top_bottom_edits_and_unused_molds(tmp_path: Path) -> None:
    posts_root = tmp_path / "linkedin"
    engine_dir = posts_root / "_engine"
    runs_dir = engine_dir / "runs"
    molds_dir = tmp_path / "molds"

    shutil.copytree(FIXTURES / "review_posts", posts_root)
    shutil.copytree(FIXTURES / "review_runs", runs_dir)
    molds_dir.mkdir(parents=True)
    (molds_dir / "molde-nunca.html").write_text("<html></html>", encoding="utf-8")
    (molds_dir / "README.md").write_text("ignore me", encoding="utf-8")

    cfg_path = _make_config(tmp_path, posts_root=posts_root, engine_dir=engine_dir)
    summary = review.generate_review(
        "2026-W52",
        config_path=cfg_path,
        posts_root=posts_root,
        engine_dir=engine_dir,
        molds_dir=molds_dir,
    )

    assert summary["week"] == "2026-W52"
    assert summary["previous_week"] == "2026-W51"
    assert summary["posts_total"] == 7
    assert summary["posts_with_metrics"] == 6
    assert summary["edit_distance_mean"] == 30.0
    assert summary["edit_distance_prev_mean"] == 60.0
    assert summary["unused_molds"] == ["molde-antigo", "molde-nunca"]

    report_path = Path(summary["report_path"])
    assert report_path == engine_dir / "reviews" / "2026-W52.md"
    report = report_path.read_text(encoding="utf-8")

    # Median tables for all five dimensions
    assert "## Mediana de impressões por Molde" in report
    assert "| molde-b | 2 | 3500 |" in report
    assert "| molde-a | 2 | 2000 |" in report
    assert "| molde-c | 2 | 1000 |" in report

    assert "## Mediana de impressões por Slot" in report
    assert "| 12:30 | 1 | 5000 |" in report
    assert "| 08:00 | 2 | 2000 |" in report
    assert "| 15:30 | 1 | 2000 |" in report
    assert "| 20:30 | 1 | 1500 |" in report
    assert "| 18:30 | 1 | 500 |" in report

    assert "## Mediana de impressões por Objetivo" in report
    assert "| comments | 3 | 2000 |" in report
    assert "| reactions | 3 | 1500 |" in report

    assert "## Mediana de impressões por Tipo de gancho" in report
    assert "| numero | 2 | 2750 |" in report
    assert "| lista | 2 | 2250 |" in report
    assert "| contraste | 1 | 2000 |" in report
    assert "| pergunta | 1 | 1000 |" in report

    assert "## Mediana de impressões por Formato" in report
    assert "| evidence | 1 | 5000 |" in report
    assert "| how-to | 2 | 2000 |" in report
    assert "| data-split | 1 | 2000 |" in report
    assert "| course | 1 | 1500 |" in report
    assert "| resource | 1 | 500 |" in report

    # Top 3 and Bottom 3 sections (impressions_7d=1000 beats impressions_2d=500)
    top_section = report.split("## Top 3 posts")[1].split("## Bottom 3 posts")[0]
    bottom_section = report.split("## Bottom 3 posts")[1].split("## Distância de edição média")[0]
    assert top_section.index("Novo Benchmark") < top_section.index("Checklist Diário") < top_section.index("Divisão de Dados")
    assert bottom_section.index("Recurso Aberto") < bottom_section.index("Guia de Agentes") < bottom_section.index("Curso Gratuito")

    # Edit distance comparison
    assert "| 2026-W52 (atual) | 2 | 30 |" in report
    assert "| 2026-W51 (anterior) | 2 | 60 |" in report
    assert "-30.00" in report

    # Unused molds: molde-recente (10d ago) excluded, molde-antigo (20d ago) and molde-nunca included
    unused_section = report.split("## Moldes sem uso há 14 dias")[1]
    assert "molde-antigo" in unused_section
    assert "2026-12-07" in unused_section
    assert "molde-nunca" in unused_section
    assert "nunca" in unused_section
    assert "molde-recente" not in unused_section


def test_generate_review_empty_week(tmp_path: Path) -> None:
    posts_root = tmp_path / "linkedin"
    engine_dir = posts_root / "_engine"
    posts_root.mkdir(parents=True)
    cfg_path = _make_config(tmp_path, posts_root=posts_root, engine_dir=engine_dir)

    summary = review.generate_review(
        "2026-W01",
        config_path=cfg_path,
        posts_root=posts_root,
        engine_dir=engine_dir,
        molds_dir=tmp_path / "missing_molds",
    )
    assert summary["posts_total"] == 0
    assert summary["posts_with_metrics"] == 0
    assert summary["edit_distance_mean"] is None
    assert summary["edit_distance_prev_mean"] is None
    report = Path(summary["report_path"]).read_text(encoding="utf-8")
    assert "Sem posts com métricas nesta semana." in report
    assert "Todos os moldes conhecidos foram usados nos últimos 14 dias." in report


def test_review_cli_and_help(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        review.main(["--help"])
    assert exc.value.code == 0

    assert review.main(["--week", "2026-W99"]) == 2
    capsys.readouterr()

    posts_root = tmp_path / "linkedin"
    engine_dir = posts_root / "_engine"
    shutil.copytree(FIXTURES / "review_posts", posts_root)
    shutil.copytree(FIXTURES / "review_runs", engine_dir / "runs")
    cfg_path = _make_config(tmp_path, posts_root=posts_root, engine_dir=engine_dir)

    exit_code = review.main(["--week", "2026-W52", "--config", str(cfg_path)])
    assert exit_code == 0
    stdout = capsys.readouterr().out.strip()
    data = json.loads(stdout)
    assert data["week"] == "2026-W52"
    assert Path(data["report_path"]).exists()
