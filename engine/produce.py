#!/usr/bin/env python3
"""Produce tomorrow's posts with free models, then leave a review packet for Claude.

    produce.py --date AAAA-MM-DD [--slots 08:00,12:30] [--mock] [--force]

Per slot: picks a ranked idea (linkedin/_engine/ideas/<date>.json, from gather.py), writes 30 hooks and keeps
the top 3 (judge from another model family), drafts the post until the code gates pass (lint, fold, facts),
fills 4 to 6 molds with real assets, renders them (render.mjs gates), scores them with the vision critic,
keeps the best 2 and writes a post note at stage `drafted` with `engine: true`. Then packet.py writes the
packet. It never schedules or publishes anything.

--mock uses canned model answers and local sample assets, so the whole pipeline can run with no keys.
Exit codes: 0 ok (even if some slots ended without a post: the packet says why), 2 bad input, 3 failure.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))
import gates  # noqa: E402

CFG = json.loads((ROOT / "engine/config.json").read_text(encoding="utf-8"))
POSTS = ROOT / CFG["posts_root"]
ENG = ROOT / CFG["engine_dir"]
PROMPTS = ROOT / "engine/prompts"
BLANK = "\u2800"
PINNED = ("Reposte ♻️ pra mais gente ver isso no feed.\n"
          "Manda pro amigo que sempre pergunta onde você acha essas coisas.\n"
          "Siga @Vinicius Castelli: todo dia um post de tecnologia, carreira e ciência que vale o seu tempo.")
GOAL_HINT = {"comments": "o post termina com uma pergunta e quer conversa", "reactions": "o post quer reações e reposts, termina numa frase que fecha"}


def log(*a):
    print("[produce]", *a, file=sys.stderr, flush=True)


def prompt(name: str, **kw) -> str:
    s = (PROMPTS / name).read_text(encoding="utf-8")
    for k, v in kw.items():
        s = s.replace("{{" + k + "}}", str(v))
    return s


def slugify(s: str, n: int = 40) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].strip("-")


def front(md: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", md, re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        if ":" in line and not line.startswith((" ", "#", "-")):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"')
    return out


def section(md: str, name: str) -> str:
    m = re.search(rf"^# {re.escape(name)}\s*\n(.*?)(?=^# |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else ""


def day_dir(d: dt.date) -> Path:
    return POSTS / f"{d:%Y-%m}" / f"{d:%Y-%m-%d}"


def notes_of(d: dt.date) -> list[tuple[Path, dict, str]]:
    folder = day_dir(d)
    out = []
    for p in sorted(folder.glob("[0-2][0-9][0-5][0-9] - *.md")) if folder.exists() else []:
        md = p.read_text(encoding="utf-8")
        out.append((p, front(md), md))
    return out


def examples(n: int = 4) -> str:
    """His most recent published posts (the voice to follow)."""
    picked = []
    for month in sorted(POSTS.glob("20[0-9][0-9]-[0-1][0-9]"), reverse=True):
        for day in sorted(month.glob("20*"), reverse=True):
            for p in sorted(day.glob("[0-2]*.md")):
                md = p.read_text(encoding="utf-8")
                if front(md).get("stage") == "published" and (post := section(md, "Post")):
                    picked.append(post)
                if len(picked) >= n:
                    return "\n\n---\n\n".join(picked)
    return "\n\n---\n\n".join(picked)


# ---------------------------------------------------------------- models (real or mock)
class Models:
    def __init__(self, mock: bool):
        self.mock = mock
        if not mock:
            import llm  # noqa: F401
            import critic  # noqa: F401
            self.llm, self.critic = llm, critic

    def json(self, role: str, text: str, max_tokens: int = 1800) -> dict:
        if self.mock:
            return mock_answer(role, text)
        r = self.llm.complete(role, [{"role": "user", "content": text}], json_mode=True, max_tokens=max_tokens)
        return r["json"] if isinstance(r.get("json"), dict) else {}

    def score_art(self, png: str, phone: str) -> dict:
        if self.mock:
            return {"score": 8.5, "issues": [], "stops_scroll": True, "provider": "mock"}
        ref = ROOT / "engine/reference-board"
        return self.critic.score(png, phone, ref if any(ref.glob("*.png")) else None)

    def rank_arts(self, pngs: list[str]) -> list[str]:
        if self.mock or len(pngs) < 2:
            return pngs
        return self.critic.tournament(pngs[:6])


def mock_answer(role: str, text: str) -> dict:
    if '"hooks"' in text:
        return {"hooks": [f"Gancho de teste número {i} sobre a pauta." for i in range(10)]}
    if '"scores"' in text:
        n = text.count("\n- ")
        return {"scores": [{"i": i, "score": 9 - i * .1, "why": "teste"} for i in range(max(n, 3))]}
    if '"post"' in text:
        hook = re.search(r"Gancho: (.*)", text).group(1)
        body = ("Esse é um texto de teste do motor, escrito sem nenhum modelo de verdade.\n\n"
                "Ele existe só para provar que cada etapa roda do começo ao fim, com as travas de código ligadas.\n\n"
                "A arte, as notas e o pacote de revisão saem iguais ao que sai com os modelos grátis.\n\n"
                "Quando as chaves estiverem no repositório, este texto some e entra o rascunho de verdade, que o Claude revisa e assina.\n\n"
                "Até lá, nada aqui vai para o LinkedIn. O agendamento continua parado e só roda quando alguém dispara.\n\n"
                "O que você testaria primeiro num motor assim?")
        return {"post": f"{hook}\n{BLANK}\n{BLANK}\n{body}", "sources": [], "facts": []}
    if '"verdict"' in text:
        return {"score": 8.0, "violations": [], "sounds_like_ai": False, "verdict": "pass"}
    if "Molde:" in text:
        mid = re.search(r"\(([a-z0-9-]+)\)", text).group(1)
        return json.loads((ROOT / "engine/molds" / mid / "sample.json").read_text(encoding="utf-8")) | {"_sample": True}
    return {}


# ---------------------------------------------------------------- steps
def pick_ideas(ideas: list[dict], slot: dict, used: set[str], k: int) -> list[dict]:
    want = set(slot.get("formats", []))
    pool = [i for i in ideas if i.get("url") not in used]
    if slot.get("course"):
        pool = [i for i in pool if i.get("format") == "course"]
    pool.sort(key=lambda i: (i.get("format") in want, i.get("score", 0)), reverse=True)
    return pool[:k]


def best_hooks(M: Models, ideas: list[dict], goal: str) -> list[dict]:
    pc = CFG["produce"]
    hooks = []
    for idea in ideas:
        desc = f"{idea.get('title')} ({idea.get('url')}). {idea.get('summary', '')}"
        r = M.json("draft", prompt("hooks.md", idea=desc, goal=goal, goal_hint=GOAL_HINT[goal], n=pc["hooks_per_idea"]))
        for h in r.get("hooks", [])[: pc["hooks_per_idea"]]:
            h = str(h).strip()
            if h and len(h.split()) <= 14:
                hooks.append({"hook": h, "idea": idea})
    if not hooks:
        return []
    listing = "\n".join(f"- [{i}] {h['hook']}" for i, h in enumerate(hooks))
    r = M.json("judge", prompt("hook-judge.md", hooks=listing))
    scores = {int(s.get("i", -1)): float(s.get("score", 0)) for s in r.get("scores", []) if isinstance(s, dict)}
    for i, h in enumerate(hooks):
        h["score"] = scores.get(i, 0.0)
        h["lint"] = gates.lint(h["hook"], "any").get("severe", 1)
    hooks.sort(key=lambda h: (h["lint"] == 0, h["score"]), reverse=True)
    return hooks[: pc["finalist_hooks"]]


def draft_post(M: Models, hook: dict, goal: str, course: bool) -> dict:
    idea = hook["idea"]
    sources = [idea.get("url")] if idea.get("url") else []
    fix, last = "", None
    for rnd in range(CFG["produce"]["lint_rounds"]):
        r = M.json("draft", prompt("post.md", hook=hook["hook"], goal=goal, idea=f"{idea.get('title')}. {idea.get('summary', '')}",
                                     sources="\n".join(sources) or "(nenhuma)", examples=examples(), fix=fix), max_tokens=2500)
        text = str(r.get("post", "")).strip()
        if not text:
            continue
        lines = text.split("\n")
        if lines and lines[0].strip() != hook["hook"]:  # the hook is fixed
            lines[0] = hook["hook"]
        while len(lines) > 1 and lines[1].strip() in ("", BLANK):
            lines.pop(1)
        text = "\n".join([lines[0], BLANK, BLANK] + lines[1:])
        used = [u for u in r.get("sources", []) if isinstance(u, str) and u.startswith("http")] or sources
        g = gates.check(text, used if not M.mock else None, goal, course)
        last = {"text": text, "sources": used, "facts": r.get("facts", []), "gates": g, "rounds": rnd + 1}
        if g["pass"]:
            break
        fix = "Corrija estes problemas da versão anterior, sem mudar o que está certo:\n- " + "\n- ".join(g["issues"])
    if last:
        j = M.json("judge", prompt("judge.md", rubric=(ROOT / "brand-public/voice/rubric.md").read_text(encoding="utf-8"), post=last["text"]))
        last["judge"] = j
    return last or {}


def yesterday_molds(d: dt.date, slot: str) -> set[str]:
    out = set()
    for _, fm, _ in notes_of(d - dt.timedelta(days=1)):
        if fm.get("slot") == slot and fm.get("mold"):
            out.add(fm["mold"])
    return out


def choose_molds(goal: str, used_today: set[str], avoid: set[str], n: int) -> list[dict]:
    molds = json.loads(subprocess.run(["node", str(ROOT / "engine/render.mjs"), "--list"], capture_output=True, text=True, check=True).stdout)
    ok = [m for m in molds if m["id"] not in used_today and m["id"] not in avoid]
    ok.sort(key=lambda m: (goal in m.get("goal", []), -m.get("_uses", 0)), reverse=True)
    picked, heroes = [], set()
    for m in ok:  # different heroes first
        if m.get("hero") not in heroes:
            picked.append(m); heroes.add(m.get("hero"))
        if len(picked) == n:
            break
    for m in ok:
        if len(picked) == n:
            break
        if m not in picked:
            picked.append(m)
    return picked


def resolve_assets(spec: dict, work: Path, mock: bool) -> tuple[dict, list[dict]]:
    """Replace every {"asset": {...}} with a fetched local file. Returns the spec and the credits."""
    credits = []
    if mock:
        return spec, credits
    import assets

    def walk(v):
        if isinstance(v, dict) and "asset" in v and isinstance(v["asset"], dict):
            r = assets.fetch(v["asset"], work / "assets")
            credits.append(r)
            return r["path"]
        if isinstance(v, dict):
            return {k: walk(x) for k, x in v.items()}
        if isinstance(v, list):
            return [walk(x) for x in v]
        return v
    return walk(spec), credits


def make_arts(M: Models, post: dict, goal: str, slot: str, used_today: set[str], d: dt.date, work: Path) -> list[dict]:
    pc = CFG["produce"]
    arts = []
    for m in choose_molds(goal, used_today, yesterday_molds(d, slot), pc["art_variants"]):
        slots = json.dumps(m.get("slots", {}), ensure_ascii=False, indent=1)
        spec = M.json("draft", prompt("spec.md", mold_name=m["name"], mold_id=m["id"], fits=m.get("fits", ""), slots=slots,
                                      post=post["text"], sources="\n".join(post.get("sources", [])) or "(nenhuma)"), max_tokens=1500)
        if not spec or spec.get("skip"):
            log(slot, m["id"], "pulado:", spec.get("skip") if spec else "sem resposta")
            continue
        try:
            spec, credits = resolve_assets(spec, work, M.mock)
        except Exception as e:
            log(slot, m["id"], "asset falhou:", e)
            continue
        spec_dir = (ROOT / "engine/molds" / m["id"]) if spec.pop("_sample", False) else work
        sp = spec_dir / f"spec-{m['id']}.json" if spec_dir == work else work / f"spec-{m['id']}.json"
        sp.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
        cmd = ["node", str(ROOT / "engine/render.mjs"), "--mold", m["id"], "--spec", str(sp), "--out", str(work / m["id"])]
        if spec_dir != work:  # mock: the sample's relative image paths resolve from the mold folder
            shutil.copy(sp, spec_dir / "_mock-spec.json")
            cmd[cmd.index(str(sp))] = str(spec_dir / "_mock-spec.json")
        p = subprocess.run(cmd, capture_output=True, text=True)
        if spec_dir != work:
            (spec_dir / "_mock-spec.json").unlink(missing_ok=True)
        if p.returncode not in (0, 1):
            log(slot, m["id"], "render falhou:", p.stderr.strip()[-300:])
            continue
        g = json.loads(p.stdout)
        art = {"mold": m["id"], "png": g["png"], "phone": g["phone"], "gates": g, "credits": credits}
        if g["pass"]:
            try:
                art["critic"] = M.score_art(g["png"], g["phone"])
            except Exception as e:
                art["critic"] = {"score": 0, "issues": [f"crítico falhou: {e}"]}
        arts.append(art)
    good = [a for a in arts if a["gates"]["pass"] and a.get("critic", {}).get("score", 0) >= pc["critic_cut"]]
    order = M.rank_arts([a["png"] for a in sorted(good, key=lambda a: -a["critic"]["score"])])
    rank = {p: i for i, p in enumerate(order)}
    good.sort(key=lambda a: rank.get(a["png"], 99))
    for i, a in enumerate(good[: pc["finalist_arts"]]):
        a["finalist"] = i + 1
    return arts


def write_note(d: dt.date, slot: dict, hooks: list[dict], post: dict, arts: list[dict]) -> Path:
    folder = day_dir(d)
    (folder / "media").mkdir(parents=True, exist_ok=True)
    hhmm = slot["time"].replace(":", "")
    hook = hooks[0]["hook"]
    slug = slugify(hook)
    fin = sorted([a for a in arts if a.get("finalist")], key=lambda a: a["finalist"])
    image = ""
    if fin:
        image = f"media/{hhmm}-{slug}.png"
        shutil.copy(fin[0]["png"], folder / image)
        fdir = folder / "fonte" / f"{hhmm}-{slug}"
        fdir.mkdir(parents=True, exist_ok=True)
        for a in fin:
            shutil.copy(a["png"], fdir / f"finalista-{a['finalist']}-{a['mold']}.png")
            shutil.copy(a["phone"], fdir / f"finalista-{a['finalist']}-{a['mold']}.phone.png")
            a["png"], a["phone"] = str(fdir / f"finalista-{a['finalist']}-{a['mold']}.png"), str(fdir / f"finalista-{a['finalist']}-{a['mold']}.phone.png")
            if (html := Path(a["gates"]["png"]).with_suffix(".html")).exists():
                shutil.copy(html, fdir / f"finalista-{a['finalist']}-{a['mold']}.html")
            for c in a.get("credits", []):
                if Path(c["path"]).exists():
                    shutil.copy(c["path"], fdir / Path(c["path"]).name)
    title = re.sub(r"[\\/:*?\"<>|]", "", hook).strip().rstrip(".")[:80]
    path = folder / f"{hhmm} - {title}.md"
    credits = [c for a in fin for c in a.get("credits", [])]
    src = "\n".join(f"Fonte: {u}" for u in post.get("sources", [])) or "Fonte: [confirmar: link]"
    if credits:
        src += "\nImagens: " + "; ".join(sorted({c.get("credit") or c.get("source_url", "") for c in credits}))
    j = post.get("judge", {})
    g = post.get("gates", {})
    lines = [
        "---", "type: post", "channel: linkedin", "stage: drafted", "engine: true", "language: pt",
        f"date: {d:%Y-%m-%d}", f'slot: "{slot["time"]}"', f"goal: {slot['goal']}",
        f'format: "{hooks[0]["idea"].get("format", "")}"', f'pillar: "{hooks[0]["idea"].get("pillar", "")}"',
        f'hook: "{hook}"', f"mold: {fin[0]['mold'] if fin else ''}", f'image: "{image}"', 'alt: ""',
        "shoutrr_id:", "url:", "tags: [linkedin]", "---",
        f"![[{image}]]" if image else "", "", "# Post", "", post["text"], "", "# Pinned comment", "", PINNED, "",
        "# Source comment", "", src, "", "# Engine draft", "", post["text"], "",
        "## Hooks considered", "", *[f"- {h['hook']} (nota {h['score']:.1f})" for h in hooks], "",
        "## Gates", "", f"- Código: {'passou' if g.get('pass') else 'falhou'} ({g.get('chars')} caracteres, {post.get('rounds')} rodadas)",
        *[f"- {x}" for x in g.get("issues", []) + g.get("warns", [])],
        f"- Juiz ({j.get('verdict', '?')}, nota {j.get('score', '?')}): " + "; ".join(f"{v.get('rule')}: {v.get('fix')}" for v in j.get("violations", []) if isinstance(v, dict)), "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def produce(d: dt.date, slots_only: list[str] | None, mock: bool, force: bool) -> dict:
    M = Models(mock)
    ideas_file = ENG / "ideas" / f"{d:%Y-%m-%d}.json"
    if ideas_file.exists():
        data = json.loads(ideas_file.read_text(encoding="utf-8"))
        ideas = data if isinstance(data, list) else data.get("ideas", data.get("items", []))
    elif mock:
        ideas = [{"title": f"Pauta de teste {i}", "url": f"https://example.com/{i}", "score": 9 - i, "format": "surprising", "summary": "teste"} for i in range(12)]
    else:
        raise SystemExit(f"sem ideias para {d}: rode gather.py antes ({ideas_file})")
    existing = {fm.get("slot"): (p, fm) for p, fm, _ in notes_of(d)}
    used_urls, used_molds, report = set(), {fm.get("mold") for _, fm in existing.values() if fm.get("mold")}, []
    for slot in CFG["slots"]:
        t = slot["time"]
        if slots_only and t not in slots_only:
            continue
        if t in existing and existing[t][1].get("stage") in ("approved", "scheduled", "published") and not force:
            report.append({"slot": t, "status": "já aprovado", "note": str(existing[t][0].relative_to(ROOT))})
            continue
        work = ENG / "work" / f"{d:%Y-%m-%d}" / t.replace(":", "")
        work.mkdir(parents=True, exist_ok=True)
        try:
            picked = pick_ideas(ideas, slot, used_urls, CFG["produce"]["ideas_per_slot"])
            if not picked:
                report.append({"slot": t, "status": "sem pauta", "why": "nenhuma ideia serve para este horário (o Claude produz este)"})
                continue
            hooks = best_hooks(M, picked, slot["goal"])
            if not hooks:
                report.append({"slot": t, "status": "sem gancho", "why": "nenhum gancho passou no lint"}); continue
            post = draft_post(M, hooks[0], slot["goal"], bool(slot.get("course")))
            if not post:
                report.append({"slot": t, "status": "sem texto", "why": "o modelo não devolveu texto"}); continue
            used_urls.add(hooks[0]["idea"].get("url"))
            arts = make_arts(M, post, slot["goal"], t, used_molds, d, work)
            fin = [a for a in arts if a.get("finalist")]
            used_molds.update(a["mold"] for a in fin)  # a mold appears once a day, finalist 2 included (LI-06)
            note = write_note(d, slot, hooks, post, arts)
            report.append({"slot": t, "status": "rascunho", "note": str(note.relative_to(ROOT)), "hooks": [{"hook": h["hook"], "score": h["score"]} for h in hooks],
                           "text_gates": post["gates"], "judge": post.get("judge", {}), "arts": [{k: a.get(k) for k in ("mold", "png", "phone", "finalist", "critic")} | {"gates": {k: a["gates"].get(k) for k in ("pass", "issues", "warns")}} for a in arts]})
        except Exception as e:  # one slot failing never stops the others
            log(t, "falhou:", repr(e))
            report.append({"slot": t, "status": "falhou", "why": repr(e)[:300]})
    out = {"date": f"{d:%Y-%m-%d}", "mock": mock, "slots": report}
    (ENG / "runs").mkdir(parents=True, exist_ok=True)
    (ENG / "runs" / f"produce-{d:%Y-%m-%d}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    import packet
    out["packet"] = packet.write(out)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", required=True)
    ap.add_argument("--slots")
    ap.add_argument("--mock", action="store_true")
    ap.add_argument("--force", action="store_true", help="refaz até horários já aprovados")
    a = ap.parse_args()
    try:
        d = dt.date.fromisoformat(a.date)
    except ValueError:
        print("data inválida", file=sys.stderr)
        return 2
    out = produce(d, a.slots.split(",") if a.slots else None, a.mock, a.force)
    print(json.dumps({"date": out["date"], "packet": out["packet"], "slots": [{k: s.get(k) for k in ("slot", "status", "note")} for s in out["slots"]]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
