#!/usr/bin/env python3
"""Vision critique and comparison helpers."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:  # Support both `python -m engine.critic` and direct CLI execution.
    from engine.llm import complete
except ModuleNotFoundError:
    from llm import complete

ROOT = Path(__file__).resolve().parents[1]


def _images(reference_dir: str | Path | None) -> list[str]:
    if not reference_dir:
        return []
    p = Path(reference_dir)
    files = sorted((x for x in p.iterdir() if x.is_file() and x.suffix.lower() in {".png", ".jpg", ".jpeg"}), key=lambda x: x.stat().st_mtime, reverse=True)
    return [str(x) for x in files[:4]]


def score(art_png: str, phone_png: str, reference_dir: str | Path | None, rubric_path: str = "engine/prompts/critic.md") -> dict:
    rubric = (ROOT / rubric_path).read_text(encoding="utf-8")
    imgs = [str(Path(art_png).resolve()), str(Path(phone_png).resolve()), *_images(reference_dir)]
    prompt = rubric + "\n\nEvaluate the supplied art image first and phone-size rendering second. Return JSON with score (1-10), issues (array), and stops_scroll (boolean)."
    result = complete("vision", [{"role": "user", "content": prompt}], images=imgs, json_mode=True)
    data = result["json"]
    return {"score": float(data["score"]), "issues": list(data.get("issues", [])), "stops_scroll": bool(data["stops_scroll"]), "provider": result["provider"]}


def _pair(a_png: str, b_png: str) -> dict:
    result = complete("vision", [{"role": "user", "content": "Compare these two images. The first is A, the second B. Choose the stronger LinkedIn visual. Return JSON: {\"winner\":\"a\" or \"b\",\"why\":\"brief reason\"}."}], images=[str(Path(a_png).resolve()), str(Path(b_png).resolve())], json_mode=True)
    d = result["json"]
    return {"winner": "a" if d.get("winner") == "a" else "b", "why": str(d.get("why", ""))}


def pairwise(a_png: str, b_png: str) -> dict:
    first = _pair(a_png, b_png)
    second = _pair(b_png, a_png)
    if first["winner"] == "a" and second["winner"] == "b":
        return first
    if first["winner"] == "b" and second["winner"] == "a":
        return {"winner": "b", "why": first["why"] or second["why"]}
    sa = score(a_png, a_png, None)["score"]
    sb = score(b_png, b_png, None)["score"]
    winner = "a" if sa >= sb else "b"
    return {"winner": winner, "why": f"Empate nas comparações; pontuação individual {sa:g} vs. {sb:g}."}


def tournament(pngs: list[str]) -> list[str]:
    if len(pngs) > 6:
        raise ValueError("tournament accepts at most 6 entries")
    if not pngs:
        return []
    # Seeded single elimination; each winner advances. Return winner followed by eliminated entries.
    active = list(pngs)
    eliminated = []
    while len(active) > 1:
        next_round = []
        for i in range(0, len(active), 2):
            if i + 1 == len(active):
                next_round.append(active[i])
                continue
            a, b = active[i:i + 2]
            winner = pairwise(a, b)["winner"]
            w, loser = (a, b) if winner == "a" else (b, a)
            next_round.append(w)
            eliminated.append(loser)
        active = next_round
    return active + list(reversed(eliminated))


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("score")
    p.add_argument("--art", required=True); p.add_argument("--phone", required=True)
    p.add_argument("--reference-dir")
    rank = sub.add_parser("rank"); rank.add_argument("pngs", nargs="+")
    args = parser.parse_args()
    try:
        result = score(args.art, args.phone, args.reference_dir) if args.command == "score" else tournament(args.pngs)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
