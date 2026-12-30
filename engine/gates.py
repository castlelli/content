#!/usr/bin/env python3
"""Code gates for post text (no AI). The art gates live in render.mjs.

    gates.py --text post.txt [--sources urls.txt]     prints one JSON object

Checks: Castelli's lint (brand-public/lint.py, synced from the vault), the fold (LI-03),
no share ask in the body (LI-09), no placeholder (BRAND-03), length, the private no-go terms
(env NOGO_TERMS) and that every number in the post shows up on one of its source pages.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINT = ROOT / "brand-public" / "lint.py"
BLANK = "\u2800"
SHARE_ASK = re.compile(r"\b(repost|reposte|repostar|compartilh|manda pro amigo|marque (um|alguém))", re.I)
NUMBER = re.compile(r"(?<![\w/])(?:R\$\s?|US\$\s?)?\d[\d.,]*\s?(?:%|mil|milh[õo]es|milh[ãa]o|bilh[õo]es|bi|mi|x)?", re.I)


def lint(text: str, fmt: str = "post") -> dict:
    if not LINT.exists():
        return {"ok": False, "severe": 1, "findings": [{"rule": "lint-missing", "severity": "severe", "excerpt": str(LINT)}]}
    p = subprocess.run([sys.executable, str(LINT), "-", "--format", fmt, "--json"], input=text, capture_output=True, text=True)
    try:
        return json.loads(p.stdout)
    except json.JSONDecodeError:
        return {"ok": False, "severe": 1, "findings": [{"rule": "lint-crashed", "severity": "severe", "excerpt": p.stderr[-300:]}]}


def page_text(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (content-engine fact check)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read(3_000_000).decode("utf-8", "replace")
    raw = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", raw)
    return html.unescape(re.sub(r"<[^>]+>", " ", raw))


def _variants(num: str) -> set[str]:
    core = re.sub(r"^(R\$|US\$)\s?", "", num.strip(), flags=re.I)
    core = re.sub(r"\s?(%|mil|milh[õo]es|milh[ãa]o|bilh[õo]es|bi|mi|x)$", "", core, flags=re.I).strip(".,")
    out = {core, core.replace(",", "."), core.replace(".", ","), core.replace(".", "").replace(",", "")}
    return {v for v in out if v}


def check_numbers(text: str, urls: list[str], fetch=page_text) -> dict:
    nums = []
    for m in NUMBER.finditer(text):
        n = m.group(0).strip()
        digits = re.sub(r"\D", "", n)
        if not digits or (len(digits) <= 1 and "%" not in n):  # single digits are lists, days, counts
            continue
        if re.fullmatch(r"20[0-3]\d", digits):  # years
            continue
        nums.append(n)
    pages, errors = [], []
    for u in urls:
        try:
            pages.append(fetch(u))
        except Exception as e:  # a dead source is itself a finding
            errors.append(f"{u}: {e}")
    blob = " ".join(pages)
    unverified = [n for n in dict.fromkeys(nums) if not any(v in blob for v in _variants(n))]
    return {"numbers": nums, "unverified": unverified, "source_errors": errors}


def check(text: str, urls: list[str] | None = None, goal: str = "reactions", course: bool = False, fetch=page_text) -> dict:
    issues, warns = [], []
    L = lint(text)
    for f in L.get("findings", []):
        (issues if f.get("severity") == "severe" else warns).append(f"lint {f.get('rule')}: {f.get('excerpt', '')}")
    lines = text.split("\n")
    if len(lines) < 4 or lines[1].strip() != BLANK or lines[2].strip() != BLANK:
        issues.append("fold: a primeira linha precisa vir seguida de duas linhas só com U+2800 (LI-03)")
    if lines and len(lines[0].split()) > 14:
        warns.append(f"gancho com {len(lines[0].split())} palavras")
    body = "\n".join(lines[3:])
    if SHARE_ASK.search(body):
        issues.append("pedido de repost/compartilhar no corpo (LI-09)")
    if "[confirmar" in text:
        issues.append("placeholder [confirmar] no texto (BRAND-03)")
    if not course and re.search(r"https?://", body):
        issues.append("link no corpo: vai no comentário de fontes")
    n = len(text)
    if n < 400:
        issues.append(f"texto curto demais ({n} caracteres)")
    elif n > 1900:
        issues.append(f"texto longo demais ({n} caracteres)")
    elif not 900 <= n <= 1300:
        warns.append(f"{n} caracteres (alvo 900 a 1.300)")
    if goal == "comments" and not text.rstrip().endswith("?"):
        warns.append("post de comentários sem pergunta no fim (LI-04)")
    terms = [t.strip().casefold() for t in os.environ.get("NOGO_TERMS", "").split(",") if t.strip()]
    if any(t in text.casefold() for t in terms):
        issues.append("termo da lista privada de no-go")
    facts = check_numbers(text, urls or [], fetch) if urls is not None else {"numbers": [], "unverified": [], "source_errors": []}
    if facts["unverified"]:
        issues.append("números sem confirmação nas fontes: " + ", ".join(facts["unverified"]))
    return {"pass": not issues, "issues": issues, "warns": warns, "chars": n, "facts": facts, "lint": {"severe": L.get("severe"), "mild": L.get("mild")}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--text", required=True)
    ap.add_argument("--sources")
    ap.add_argument("--goal", default="reactions")
    a = ap.parse_args()
    try:
        text = Path(a.text).read_text(encoding="utf-8")
        urls = Path(a.sources).read_text(encoding="utf-8").split() if a.sources else None
    except OSError as e:
        print(e, file=sys.stderr)
        return 2
    r = check(text, urls, a.goal)
    print(json.dumps(r, ensure_ascii=False, indent=2))
    return 0 if r["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
