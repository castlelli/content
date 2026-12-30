#!/usr/bin/env python3
"""Posta os comentários de cada post do LinkedIn assim que ele sai, sem IA.

Roda no GitHub Actions do castellismind (.github/workflows/linkedin-comments.yml),
3 e 13 minutos depois de cada horário de post.
Fluxo:
  1. Pergunta à API do Shoutrr quais posts foram publicados nas últimas horas
     e pega a URL do post no LinkedIn (targets[].url).
  2. Acha a nota do horário (content/linkedin/AAAA-MM/AAAA-MM-DD/HHMM - *.md,
     na main ou na branch mais recente) e confere que o texto bate.
  3. Posta pelo li.py o que falta: fixado, fontes e os bônus "(+N min)" quando
     chega a hora. O comments-ledger.tsv evita repetir.

Uso:
  autocomments.py [--dry] [--hours 6] [--now 2026-12-28T15:40:00Z]
                  [--posts-json arquivo.json]   # posts do Shoutrr já baixados (teste)

Ambiente:
  SHOUTRR_API_KEY   chave da API do Shoutrr (segredo do repositório)
  SHOUTRR_API       padrão https://shoutrrr.tail1f5fca.ts.net/api/v1
  LINKEDIN_TOKEN    token do LinkedIn, usado pelo li.py (segredo do repositório)
  COMMENTS_ENABLED  precisa ser "true" pra postar de verdade (trava da pausa)
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))  # raiz do vault
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from ensure_comments import FIXED_PINNED, section, norm  # noqa: E402

LI = os.environ.get("LI_PY", os.path.join(ROOT, "ai-prompts", "skills", "linkedin-engage", "scripts", "li.py"))
LEDGER = os.environ.get("LEDGER", os.path.join(HERE, "comments-ledger.tsv"))
API = os.environ.get("SHOUTRR_API", "https://shoutrrr.tail1f5fca.ts.net/api/v1")
BRT = dt.timezone(dt.timedelta(hours=-3))  # São Paulo, sem horário de verão
BONUS_LATE = 90  # minutos de tolerância depois do horário de um bônus


def utc(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(dt.timezone.utc)


def shoutrr(path):
    req = urllib.request.Request(API + path, headers={
        "Authorization": "Bearer " + os.environ["SHOUTRR_API_KEY"],
        "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def recent_posts(now, hours):
    """Posts publicados nas últimas `hours` horas, com os targets completos."""
    out = []
    page = shoutrr("/posts?status=published&per_page=20")
    for p in page.get("data", []):
        if not p.get("published_at") or now - utc(p["published_at"]) > dt.timedelta(hours=hours):
            continue
        out.append(shoutrr("/posts/" + p["id"]))
    return out


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=false", "-C", ROOT, *args], capture_output=True, text=True).stdout


def find_post_md(day, hhmm, first_line):
    """Texto da nota do horário: main primeiro, senão a branch mais recente.
    Se o texto do horário não bate com o post, procura no dia todo pela 1ª linha."""
    refs = ["origin/main"] + [b.strip() for b in git("branch", "-r").splitlines()
                              if "HEAD" not in b and b.strip() != "origin/main"]
    by_slot, by_text = [], []
    for ref in refs:
        folder = f"content/linkedin/{day[:7]}/{day}/"
        for f in git("ls-tree", "--name-only", ref, folder).splitlines():
            if not re.search(r"/\d{4} - [^/]+\.md$", f):
                continue
            md = git("show", f"{ref}:{f}")
            same_text = first_line and norm(first_line) == norm(post_first_line(md))
            ts = int(git("log", "-1", "--format=%ct", ref, "--", f).strip() or 0)
            prio = 1 if ref == "origin/main" else 0
            if re.search(rf"/{hhmm} - [^/]+\.md$", f):
                by_slot.append(((same_text, prio, ts), f"{ref}:{f}", md))
            elif same_text:
                by_text.append(((True, prio, ts), f"{ref}:{f}", md))
    for cands in (by_slot, by_text):
        cands.sort(key=lambda c: c[0], reverse=True)
        if cands and (cands[0][0][0] or not first_line):
            return cands[0][1], cands[0][2]
    if by_slot:  # horário certo, texto diferente: melhor avisar do que comentar errado
        print(f"  aviso: {by_slot[0][1]} não bate com o texto publicado; pulando")
    return None, None


def post_first_line(md):
    body = section(md, ["Post"]) or ""
    for line in body.splitlines():
        if line.strip():
            return line.strip()
    return ""


def plan(md):
    """[(tipo, minutos depois do post, texto)] na ordem de postagem."""
    pinned = section(md, ["Pinned comment", "Comentário fixado"])
    if not pinned or "reposte" not in pinned.lower() or "siga" not in pinned.lower():
        pinned = FIXED_PINNED
    items = [("pinned", 0, pinned)]
    source = section(md, ["Comentário de fontes", "Source comment", "First comment", "Primeiro comentário"])
    if source:
        items.append(("source", 0, source))
    for m in re.finditer(r"^#[ \t]+([^\n]*?)\(\+(\d+)\s*min\)[^\n]*\n(.*?)(?=^#\s|\Z)", md, re.S | re.M):
        title, mins, text = m.group(1).lower(), int(m.group(2)), m.group(3).strip()
        if mins == 0 or not text or any(k in title for k in ("source", "fonte", "pinned", "fixado", "first")):
            continue
        items.append((f"bonus+{mins}", mins, text))
    return items


def ledger_kinds(url):
    kinds = set()
    if os.path.exists(LEDGER):
        for line in open(LEDGER, encoding="utf-8"):
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2 and parts[0] == url:
                kinds.add(parts[1])
    return kinds


def public_mine(url):
    """Comentários do Castelli na página pública (instável, só reforço do ledger)."""
    out = subprocess.run([sys.executable, "-I", LI, "comments", url], capture_output=True, text=True)
    try:
        return [c.get("text", "") for c in json.loads(out.stdout or "[]")
                if c.get("author") == "Vinicius Castelli"]
    except ValueError:
        return []


def already(kind, text, done, mine):
    if kind in done:
        return True
    if kind == "pinned":
        return any("reposte" in t.lower() and "siga" in t.lower() for t in mine)
    if kind == "source":
        return any("http" in t for t in mine)
    return any(norm(text)[:40] and norm(text)[:40] in norm(t) for t in mine)


def main(argv):
    dry = "--dry" in argv
    opt = lambda name, default=None: argv[argv.index(name) + 1] if name in argv else default
    now = utc(opt("--now")) if opt("--now") else dt.datetime.now(dt.timezone.utc)
    hours = float(opt("--hours", 6))
    if not dry and os.environ.get("COMMENTS_ENABLED") != "true":
        print("pausado: COMMENTS_ENABLED não é true, nada a fazer")
        return 0
    if opt("--posts-json"):
        posts = json.load(open(opt("--posts-json"), encoding="utf-8"))
        posts = posts if isinstance(posts, list) else [posts]
        posts = [p for p in posts if p.get("published_at")
                 and now - utc(p["published_at"]) <= dt.timedelta(hours=hours)]
    else:
        posts = recent_posts(now, hours)
    failed = 0
    for p in posts:
        for t in p.get("targets", []):
            if t.get("platform") != "linkedin" or t.get("status") != "published" or not t.get("url"):
                continue
            url = t["url"]
            slot = utc(p.get("scheduled_at") or p["published_at"]).astimezone(BRT)
            pub = utc(p["published_at"])
            age = (now - pub).total_seconds() / 60
            if age < 0:
                continue
            day, hhmm = slot.strftime("%Y-%m-%d"), slot.strftime("%H%M")
            first = (p.get("base_text") or "").strip().splitlines()[0] if p.get("base_text") else ""
            print(f"{day} {hhmm} {url} (há {age:.0f} min)")
            where, md = find_post_md(day, hhmm, first)
            if not md:
                print("  sem nota pra esse post; pulando")
                continue
            print(f"  usando {where}")
            done = ledger_kinds(url)
            due = [(k, m, x) for k, m, x in plan(md)
                   if k not in done and m <= age and (m == 0 or age <= m + BONUS_LATE)]
            mine = public_mine(url) if due else []
            for kind, mins, text in due:
                if already(kind, text, done, mine):
                    print(f"  {kind}: já está lá")
                    continue
                print(f"  {kind}: {'postaria' if dry else 'postando'}: {text[:70]!r}")
                if dry:
                    continue
                r = subprocess.run([sys.executable, "-I", LI, "comment", url, text],
                                   capture_output=True, text=True)
                if r.returncode != 0:
                    failed += 1
                    print("  erro:", (r.stderr or r.stdout)[-400:])
                    continue
                with open(LEDGER, "a", encoding="utf-8") as f:
                    f.write(f"{url}\t{kind}\t{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n")
                time.sleep(20)
    if not posts:
        print("nenhum post publicado na janela")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
