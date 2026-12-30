#!/usr/bin/env python3
"""Record how much Claude changed an engine draft (the learning loop).

    finalize.py --note "linkedin/AAAA-MM/AAAA-MM-DD/HHMM - Título.md"

Compares `# Engine draft` with the final `# Post` and appends
{note, chars_free, chars_final, edit_distance, ratio} to linkedin/_engine/runs/edits-AAAA-MM.jsonl,
which review.py reads every week. Run it after the final pass, before scheduling.
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def section(md: str, name: str) -> str:
    m = re.search(rf"^# {re.escape(name)}\s*\n(.*?)(?=^# |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else ""


def distance(a: str, b: str) -> int:
    """Levenshtein distance on characters (fine for posts of ~1,300 chars)."""
    if a == b:
        return 0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--note", required=True)
    a = ap.parse_args()
    p = (ROOT / a.note) if not Path(a.note).is_absolute() else Path(a.note)
    if not p.exists():
        print(f"nota não encontrada: {p}", file=sys.stderr)
        return 2
    md = p.read_text(encoding="utf-8")
    free, final = section(md, "Engine draft"), section(md, "Post")
    if not free or not final:
        print("a nota precisa das seções # Engine draft e # Post", file=sys.stderr)
        return 2
    d = distance(free, final)
    row = {"note": str(p.relative_to(ROOT)), "chars_free": len(free), "chars_final": len(final), "edit_distance": d,
           "ratio": round(1 - difflib.SequenceMatcher(None, free, final).ratio(), 3), "at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
    out = ROOT / "linkedin/_engine/runs" / f"edits-{dt.date.today():%Y-%m}.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(json.dumps(row, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
