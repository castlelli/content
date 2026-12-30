from pathlib import Path

from engine import critic


def test_score_uses_images_and_returns_contract(monkeypatch, tmp_path):
    rubric = tmp_path / "rubric.md"; rubric.write_text("judge clarity")
    art = tmp_path / "art.png"; art.write_bytes(b"art")
    phone = tmp_path / "phone.png"; phone.write_bytes(b"phone")
    seen = {}
    def complete(role, messages, images=None, json_mode=False):
        seen.update(role=role, images=images, json_mode=json_mode)
        return {"provider": "gemini", "json": {"score": 8.5, "issues": ["small type"], "stops_scroll": True}}
    monkeypatch.setattr(critic, "complete", complete)
    result = critic.score(str(art), str(phone), None, str(rubric))
    assert result == {"score": 8.5, "issues": ["small type"], "stops_scroll": True, "provider": "gemini"}
    assert seen["role"] == "vision" and seen["json_mode"] and seen["images"] == [str(art.resolve()), str(phone.resolve())]


def test_references_newest_four(tmp_path):
    for i in range(6):
        p = tmp_path / f"{i}.png"; p.write_bytes(b"x"); p.touch()
    files = critic._images(tmp_path)
    assert len(files) == 4


def test_pairwise_swaps_order_and_resolves_conflict(monkeypatch):
    responses = iter([{"winner": "a", "why": "first"}, {"winner": "a", "why": "second"}])
    calls = []
    def fake(a, b): calls.append((a, b)); return next(responses)
    monkeypatch.setattr(critic, "_pair", fake)
    monkeypatch.setattr(critic, "score", lambda png, phone, ref: {"score": 7 if png == "a" else 8})
    result = critic.pairwise("a", "b")
    assert calls == [("a", "b"), ("b", "a")]
    assert result["winner"] == "b"


def test_tournament_caps_entries():
    import pytest
    with pytest.raises(ValueError): critic.tournament([str(i) for i in range(7)])
