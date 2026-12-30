#!/usr/bin/env python3
"""Deterministic linter for text written as Vinicius Castelli.

Usage:
    python3 lint.py FILE [--format post|comment|cta|email|any]   (cta = the pinned repost comment) [--json]
    cat draft.txt | python3 lint.py - --format post

Exit code 0 = no severe findings, 1 = severe findings, 2 = usage error.
Severe findings block publishing. Mild findings are worth fixing.
Standard library only, so any agent on any machine can run it.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata

SEVERE, MILD = "severe", "mild"

BANNED_PT = [
    "protagonismo", "empoderamento", "empoderar", "transformar vidas", "potencializar",
    "ecossistema", "jornada", "inovador", "inovadora", "disruptivo", "disruptiva", "sinergia",
    "mindset", "insight", "alinhar", "deadline", "alavancar", "revolucionar", "apaixonado",
    "apaixonada", "na interseção entre", "lapidar", "desvendar",
]
BANNED_EN = [
    "empower", "passionate", "leverage", "game-changer", "game changer", "make a difference",
    "synergy", "disruptive", "innovative", "journey", "delve", "tapestry", "unlock",
    "at the intersection of", "seamless", "cutting-edge", "groundbreaking",
]
# "impacto"/"impact" are banned as empty nouns; allowed in technical phrases is rare, so flag mild.
SOFT_BANNED = ["impacto", "impact"]
CLICHES = [
    "in today's fast-paced world", "let's dive in", "i'm thrilled to announce", "thrilled to announce",
    "here's the thing", "unpopular opinion", "gratidão", "bora!", "spoiler:", "thread 🧵",
    "estou feliz em anunciar", "tenho o prazer de", "é com muita alegria", "no mundo de hoje",
    "vamos mergulhar", "sem mais delongas", "as a student who", "as a professional who",
    "como estudante que", "como profissional que", "ai killed", "a ia matou",
]
BAIT = [
    r"\bconcorda\?", r"\bagree\?", r"\bcomenta (sim|eu quero)", r"\bcomment (yes|below)",
    r"\bdeixa (seu|sua) (like|opinião)", r"\bwhat do you think\?\s*$", r"\bo que vocês acham\?\s*$",
]
NEG_PARALLEL = [
    r"\bnão é (só |apenas |sobre )?[^.!?\n]{1,60}[,.]\s*(é|são|mas)\b",
    r"\bnão se trata de\b",
    r"\bnão é sobre\b",
    r"\bmais do que (um|uma|só|apenas)\b[^.\n]{0,40}[,.]\s*é\b",
    r"\b(it'?s|it is|this is|that'?s) not (just |only |about )?[^.!?\n]{1,60}[,.;]\s*(it'?s|it is|but)\b",
    r"\bisn'?t (just |only )?about\b",
    r"\bnot (just|only) [^.!?\n]{1,40}, but\b",
    r"\bisn'?t (a|an|the) [^.!?\n]{1,40}[,.]\s*it'?s\b",
]
GERUNDS = [
    r",\s*(destacando|reforçando|evidenciando|ressaltando|pavimentando|consolidando|garantindo|"
    r"sublinhando|demonstrando|refletindo|contribuindo)\b",
    r",\s*(highlighting|underscoring|showcasing|emphasizing|reflecting|ensuring|paving|"
    r"cementing|demonstrating|contributing)\b",
]

# --- AI tells (Castelli, 2026-12-22: "Não deve ter uma palavra indicadora de IA sequer") ---
# Based on linkedin-humanizer V3 (scrub-rules.md, audit-ai-tells.md), extended to Portuguese.
# Single hit = severe. These phrases never appear in his writing.
AI_PHRASES = [
    # PT reveal bridges, framing, sincerity markers, filler
    r"\bvale (ressaltar|destacar|lembrar|mencionar)\b", r"\bé importante (destacar|ressaltar|lembrar|notar)\b",
    r"\bem um mundo (onde|em que)\b", r"\bnum mundo (onde|em que)\b", r"\bno cenário atual\b",
    r"\bnos dias (de hoje|atuais)\b", r"\bdivisor de águas\b", r"\bfaz toda a diferença\b",
    r"\bo segredo (é|está)\b", r"\b(o que )?ninguém (te )?(conta|fala|diz)\b", r"\ba (dura |grande )?verdade é que\b",
    r"\bsejamos (honestos|sinceros|francos)\b", r"\bvou ser (sincero|honesto|direto|franco)\b", r"\bsendo (sincero|honesto)\b",
    r"\bsimples assim\b", r"\be (tá|está) tudo bem\b", r"\bpense nisso\b", r"\bfica a dica\b", r"\be você\?",
    r"\bsem enrolação\b", r"\bplot twist\b", r"(?m)^\s*(o|a) (resultado|lição|verdade|resposta|pegadinha|moral)\?",
    r"\bmoral da história\b", r"\bem resumo\b", r"(?m)^\s*resumindo\b", r"\bno fim do dia\b", r"\bno fim das contas\b",
    r"\bno final das contas\b", r"\bem última análise\b", r"(?m)^\s*aqui (está|estão|vai|vão)\b", r"\bdeixa eu te contar\b",
    r"\bleia de novo\b", r"\breleia\b", r"\bvirada de chave\b", r"\bvirar a chave\b", r"\bmudou o jogo\b",
    r"\bvocê sabia que\b", r"\bjá parou pra pensar\b", r"\bjá parou para pensar\b", r"\bo pulo do gato\b",
    r"\bnesse sentido\b", r"\bnão à toa\b", r"\bpor que isso importa\b", r"\bisso importa\b", r"\bé aqui que\b",
    r"\bferramenta poderosa\b", r"\bcada vez mais\b", r"\bo melhor de tudo\b", r"\bpasso a passo completo\b",
    # EN reveal bridges, framing, LinkedIn 2026 layer, sincerity markers
    r"(?m)^\s*here'?s (what|how|why|the thing|the kicker)\b", r"(?m)^\s*the (result|outcome|answer|lesson|catch|kicker|truth)\?",
    r"\blet that sink in\b", r"\bread that again\b", r"\bfull stop\b", r"\bin a world where\b", r"\bat the end of the day\b",
    r"\bthe (harsh|hard|uncomfortable) (truth|reality)\b", r"(?m)^\s*honestly\?", r"\breal talk\b", r"\bquietly\b",
    r"\bbuilt different\b", r"\bload-bearing\b", r"\bheavy lifting\b", r"\bthat'?s the real story\b",
    r"\blet me be (honest|real|clear|direct)\b", r"\bi'?ll be (honest|real)\b", r"\bnot gonna lie\b",
    r"\bin today'?s\b", r"\bhave you ever\b", r"\bmost people don'?t realize\b", r"\bgame[- ]chang", r"\bdeep dive\b",
    r"\bmove the needle\b", r"\bparadigm shift\b", r"\btestament to\b", r"\bin conclusion\b", r"\bin summary\b",
    r"(?m)^\s*to summarize\b", r"\blooking ahead\b", r"\bwhy this matters\b", r"\bthis matters\b", r"\bdoes the heavy\b",
    r"\bplay(s|ing)? a (crucial|key|vital|pivotal) role\b", r"\bthe best part\?",
]
# Density-scored vocabulary: 1 per paragraph is fine, 2 = mild, 3+ = severe (rewrite the paragraph).
AI_VOCAB = [
    # EN durable 2026 markers
    "significant", "significantly", "crucial", "notably", "particularly", "comprehensive", "insights", "robust",
    "foster", "fostering", "landscape", "nuanced", "multifaceted", "holistic", "streamline", "streamlined",
    "elevate", "elevated", "utilize", "facilitate", "harness", "navigate", "navigating", "ecosystem",
    "fundamentally", "essentially", "ultimately", "arguably", "certainly", "definitely", "undoubtedly",
    "powerful", "valuable", "vital", "pivotal", "key", "realm", "intricate", "showcase", "underscore",
    "compound", "compounding", "signal",
    # PT equivalents
    "crucial", "fundamental", "fundamentais", "essencial", "essenciais", "significativo", "significativa",
    "significativamente", "robusto", "robusta", "abrangente", "holístico", "holística", "otimizar", "aprimorar",
    "elevar", "cenário", "panorama", "trajetória", "verdadeiro", "verdadeira", "genuíno", "genuína", "poderoso",
    "poderosa", "valioso", "valiosa", "incrível", "incríveis", "transformador", "transformadora", "catalisador",
    "alicerce", "pilar", "chave", "certamente", "definitivamente", "notavelmente", "particularmente",
    "essencialmente", "fundamentalmente", "de fato", "realmente", "simplesmente", "literalmente", "extremamente",
    "aprendizado", "aprendizados", "estratégico", "estratégica", "eficiente", "eficaz", "explorar", "navegar",
]
SHARE_BAIT = [
    r"\bmanda (esse post |isso )?(pra|para) (um|uma|aquele|aquela|quem)\b", r"\bmarca (um|uma|aquele|aquela|quem)\b",
    r"\bsalva (esse|este) post\b", r"\btag (someone|a friend)\b", r"\bsave this (post|for)\b", r"\bshare this with\b",
    r"\bsend this to\b",
]
STACCATO = [
    r"(?im)^\s*(sem|nada de) \w+\. (sem|nada de) \w+\. (só|apenas)\b", r"(?im)^\s*no \w+\. no \w+\. (just|only)\b",
    r"(?im)^\s*(\w+\. ){2,}\w+\.\s*$",
]
APHORISM = [
    r"\b(vale|pesa|conta|ensina) mais (do )?que\b", r"\bbeats\b", r"\bmatters more than\b", r"\bé o novo\b",
    r"\bis the new\b",
]

GREETING = re.compile(r"^\s*(olá|oi|hi|hello|hey|bom dia|boa tarde|boa noite)\b[^\n]{0,40}!\s*$", re.I)
ALLOWED_CLOSER = re.compile(r"^\s*♻️\s*Salva pra não perder", re.I)
# Repost CTA line in his pinned comment (Castelli, 2026-12-22): the one emoji allowed in comments.
ALLOWED_CTA = re.compile(r"^\s*(>\s*)?(♻️\s*)?(Repost[ae]|Republi(ca|que))\b", re.I)
CTA_SEND = re.compile(r"^\s*(>\s*)?(Mand[ae]|Envi[ae])\b", re.I)
CTA_FOLLOW = re.compile(r"^\s*(>\s*)?Sig[ao]\s+@Vinicius Castelli\b", re.I)
CTA_WEAK = re.compile(r"\b(compartilh\w*|marca (aqui|algu[ée]m)|comenta (sim|eu quero)|por favor|se fizer sentido|sua rede)\b", re.I)


def is_emoji(ch: str) -> bool:
    cp = ord(ch)
    return (
        0x1F000 <= cp <= 0x1FAFF or 0x2600 <= cp <= 0x27BF or 0x1F900 <= cp <= 0x1F9FF
        or cp in (0x2B50, 0x2B06, 0x2194, 0x2195, 0x203C, 0x2049, 0xFE0F)
    ) and unicodedata.category(ch) in ("So", "Sk", "Mn", "Cf")


def lint(text: str, fmt: str = "post") -> dict:
    findings: list[dict] = []
    lines = text.splitlines()

    def add(rule, severity, line_no, excerpt):
        findings.append({"rule": rule, "severity": severity, "line": line_no, "excerpt": excerpt[:120]})

    for i, line in enumerate(lines, 1):
        low = line.lower()
        closer = bool(ALLOWED_CLOSER.match(line)) or (fmt in ("comment", "cta") and bool(ALLOWED_CTA.match(line)))
        if "—" in line:
            add("em-dash", SEVERE, i, line)
        if re.search(r"\s–\s", line):
            add("en-dash-as-dash", SEVERE, i, line)
        if ";" in line and not re.search(r"https?://", line):
            add("semicolon", SEVERE, i, line)
        if "…" in line or re.search(r"(?<!\.)\.\.\.(?!\.)", line):
            add("ellipsis", SEVERE, i, line)
        if not closer and any(is_emoji(c) for c in line):
            add("emoji", SEVERE, i, line)
        if "!" in line and not GREETING.match(line) and not re.search(r"https?://\S*!", line):
            add("exclamation", SEVERE, i, line)
        for w in BANNED_PT + BANNED_EN:
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low):
                add(f"banned-word:{w}", SEVERE, i, line)
        for w in SOFT_BANNED:
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low):
                add(f"empty-word:{w}", MILD, i, line)
        for c in CLICHES:
            if c in low:
                add(f"cliche:{c}", SEVERE, i, line)
        for b in BAIT:
            if re.search(b, low):
                add("engagement-bait", SEVERE, i, line)
        for p in NEG_PARALLEL:
            if re.search(p, low):
                add("not-x-its-y", SEVERE, i, line)
        for p in GERUNDS:
            if re.search(p, low):
                add("trailing-gerund", MILD, i, line)
        for word in re.findall(r"\b[A-ZÁÉÍÓÚÃÕÇ]{5,}\b", line):
            if not re.search(r"\d", word) and word.isupper() and word not in KNOWN_ACRONYMS:
                add(f"all-caps:{word}", MILD, i, line)

    for i, line in enumerate(lines, 1):
        low = line.lower()
        if ALLOWED_CLOSER.match(line):
            continue
        for p in AI_PHRASES:
            if re.search(p, low):
                add(f"ai-phrase:{p[:40]}", SEVERE, i, line)
        for p in SHARE_BAIT:
            if re.search(p, low):
                add("share-bait", SEVERE, i, line)
        for p in STACCATO:
            if re.search(p, line):
                add("staccato", SEVERE, i, line)
        for p in APHORISM:
            if re.search(p, low):
                add("aphorism", MILD, i, line)

    # Vocabulary density per paragraph
    for pi, para in enumerate(re.split(r"\n\s*\n", text)):
        low = para.lower()
        hits = [w for w in AI_VOCAB if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", low)]
        line_no = text[: text.find(para)].count("\n") + 1 if para else 0
        if len(hits) >= 3:
            add("ai-vocab-density:" + ",".join(hits), SEVERE, line_no, para)
        elif len(hits) == 2:
            add("ai-vocab-pair:" + ",".join(hits), MILD, line_no, para)

    # Standalone fragments (< 4 words) used for drama: more than 2 per post = severe
    sentences = [x.strip() for x in re.split(r"(?<=[.?!])\s+|\n+", text) if x.strip()]
    frags = [x for x in sentences if len(x.split()) < 4 and not re.match(r"^\d+\.?$", x) and not GREETING.match(x)
             and not ALLOWED_CLOSER.match(x) and not re.match(r"^(https?://|[A-Z][\w-]+:)", x)]
    if len(frags) > 2:
        add("fragment-stacking", SEVERE, 0, " | ".join(frags[:5]))

    # Templated lists: 4+ numbered items that all open with "Name. Sentence." read machine-made
    items = re.findall(r"(?m)^\s*\d+[.)]\s+(.+)$", text)
    templ = [x for x in items if re.match(r"^[^.]{1,45}\.\s+\S", x)]
    if len(items) >= 4 and len(templ) >= len(items) - 1:
        add("templated-list", SEVERE, 0, f"{len(templ)}/{len(items)} items are 'Title. Sentence.'")

    # Triads: 3+ "X, Y e Z" / "X, Y and Z" in one post
    triads = re.findall(r"\b\w+, \w+,? (e|and) \w+", text, re.I)
    if len(triads) >= 3:
        add("triad-density", MILD, 0, f"{len(triads)} triads")

    # Rhetorical question lines used as transitions (not the opener)
    for i, line in enumerate(lines[1:], 2):
        if re.match(r"^\s*[^\n]{1,50}\?\s*$", line) and fmt == "post":
            add("rhetorical-question-line", MILD, i, line)

    # Cross-sentence negative parallelism: "Não é X." followed by "É Y."
    for m in re.finditer(r"(não é|it'?s not|isn'?t)[^.!?\n]{1,60}[.!?]\s+(é|são|it'?s|it is)\b", text.lower()):
        add("not-x-its-y:cross-sentence", SEVERE, text[: m.start()].count("\n") + 1, m.group(0))

    body = [l for l in lines if l.strip()]
    first = body[0].strip() if body else ""
    stats = {"chars": len(text.strip()), "first_line_chars": len(first), "paragraphs": len(body)}

    if fmt == "post":
        if first.endswith("?"):
            add("question-opener", SEVERE, 1, first)
        if len(first) > 140:
            add("long-first-line", MILD, 1, first)
        head = text.strip()[:210]
        if "\n" not in head and len(text.strip()) > 210 and len(first) > 210:
            add("hook-past-210-chars", MILD, 1, first)
        if re.search(r"https?://", text):
            add("link-in-body", SEVERE, 0, "links go in the first comment")
        n = stats["chars"]
        if n > 3000:
            add("over-3000-chars", SEVERE, 0, f"{n} chars")
        elif n > 1900:
            add("over-1900-chars", MILD, 0, f"{n} chars")
        elif n < 300:
            add("under-300-chars", MILD, 0, f"{n} chars")
        hashtags = re.findall(r"(?<!\w)#\w+", text)
        if len(hashtags) > 3:
            add("too-many-hashtags", SEVERE, 0, " ".join(hashtags))
    if re.search(r"\[(confirmar|confirm|link|número|number|todo)[^\]]*\]", text, re.I):
        add("placeholder", SEVERE, 0, "a placeholder is still in the text")

    if fmt == "cta":
        # Castelli 2026-12-23: pinned comment = exactly 3 short lines, Reposte / Mande / Siga @Vinicius Castelli
        nonempty = [l for l in lines if l.strip()]
        if len(nonempty) != 3:
            add("cta:not-three-lines", SEVERE, 0, f"{len(nonempty)} non-empty lines, want 3")
        if not any(ALLOWED_CTA.match(l) for l in lines):
            add("cta:no-repost-line", SEVERE, 0, "needs a line starting with 'Reposte' (or Reposta/Republique)")
        if not any(CTA_SEND.match(l) for l in lines):
            add("cta:no-send-line", SEVERE, 0, "needs a line starting with 'Mande' / 'Manda'")
        if not any(CTA_FOLLOW.match(l) for l in lines):
            add("cta:no-follow", SEVERE, 0, "needs a line starting with 'Siga @Vinicius Castelli'")
        for i, l in enumerate(lines):
            if len(l.split()) > 18:
                add("cta:long-line", SEVERE, i, f"{len(l.split())} words, keep each line short")
        m = CTA_WEAK.search(text)
        if m:
            add("cta:weak-ask", SEVERE, 0, m.group(0))
        if sum(is_emoji(c) for c in text if c != "\ufe0f") > 1:
            add("cta:extra-emoji", SEVERE, 0, "at most one emoji")

    severe = [f for f in findings if f["severity"] == SEVERE]
    return {"ok": not severe, "severe": len(severe), "mild": len(findings) - len(severe),
            "findings": findings, "stats": stats}


KNOWN_ACRONYMS = {
    "ROTIFER", "FAPESP", "CEPID", "ANVISA", "LEEP", "CNPQ", "UNESP", "UNICAMP", "FUVEST",
    "IGEM", "OBECON", "SHARP", "BRAFITEC", "AUCANI", "MBZUAI", "ASTAR", "EMBRAER",
}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="path to the text, or - for stdin")
    ap.add_argument("--format", default="post", choices=["post", "comment", "cta", "email", "any"])
    ap.add_argument("--json", action="store_true", help="print JSON (default prints a short report)")
    a = ap.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    res = lint(text, a.format)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        print(f"{'PASS' if res['ok'] else 'FAIL'}: {res['severe']} severe, {res['mild']} mild, {res['stats']['chars']} chars")
        for f in res["findings"]:
            print(f"  [{f['severity']}] line {f['line']}: {f['rule']}: {f['excerpt']}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
