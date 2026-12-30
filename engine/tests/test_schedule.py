import importlib.util
from pathlib import Path


MODULE = Path(__file__).parents[1] / "schedule.py"
spec = importlib.util.spec_from_file_location("engine_schedule", MODULE)
schedule = importlib.util.module_from_spec(spec)
spec.loader.exec_module(schedule)


def test_front_matter_reads_simple_fields():
    md = '---\ndate: 2026-12-30\nslot: "12:30"\nimage: media/card.png\n---\n'
    assert schedule.front(md) == {
        "date": "2026-12-30",
        "slot": "12:30",
        "image": "media/card.png",
    }


def test_post_text_stops_before_next_heading():
    md = "# Post\nPrimeira linha\n\nSegunda linha\n# Pinned comment\nComentário\n"
    assert schedule.post_text(md) == "Primeira linha\n\nSegunda linha"


def test_post_text_rejects_empty_section():
    try:
        schedule.post_text("# Post\n\n# Pinned comment\nTexto\n")
    except SystemExit as exc:
        assert "não tem texto" in str(exc)
    else:
        raise AssertionError("post_text deve rejeitar uma seção vazia")
