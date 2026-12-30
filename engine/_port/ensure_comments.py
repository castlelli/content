#!/usr/bin/env python3
"""Garante o comentário fixado e o de fontes num post já publicado.

Uso: ensure_comments.py <url-do-post> <nota-do-post.md> [--dry]
Lê "# Pinned comment" e o primeiro bloco de fontes ("# Comentário de fontes",
"# Source comment" ou "# First comment") do post.md, olha os comentários do
Castelli no post (li.py comments) e posta só o que falta, fixado primeiro.
"""
import json, re, subprocess, sys, time, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
LI = os.environ.get("LI_PY", os.path.join(ROOT, "ai-prompts", "skills", "linkedin-engage", "scripts", "li.py"))

FIXED_PINNED = ("Reposte \u267b\ufe0f pra mais gente ver isso no feed.\n"
                "Manda pro amigo que sempre pergunta onde você acha essas coisas.\n"
                "Siga @Vinicius Castelli: todo dia um post de tecnologia, carreira e ciência que vale o seu tempo.")

def section(md, names):
    for n in names:
        m = re.search(r"^#\s*" + n + r"[^\n]*\n(.*?)(?=^#\s|\Z)", md, re.S | re.M | re.I)
        if m and m.group(1).strip():
            return m.group(1).strip()
    return None

def norm(s):
    return re.sub(r"\W+", "", s.lower())[:60]

def main():
    url, path = sys.argv[1], sys.argv[2]
    dry = "--dry" in sys.argv
    md = open(path, encoding="utf-8").read()
    pinned = section(md, ["Pinned comment", "Comentário fixado"])
    # O fixado é sempre o texto aprovado (Castelli, 23/12). Se a seção traz um aviso
    # tipo "Fixo, aprovado (ver ...)" em vez do texto, usa o texto aprovado.
    if not pinned or "reposte" not in pinned.lower() or "siga" not in pinned.lower():
        pinned = FIXED_PINNED
    source = section(md, ["Comentário de fontes", "Source comment", "First comment", "Primeiro comentário"])
    # The public page is flaky (sometimes lists no comments), so read it 3 times
    # and also check the ledger of comments this script already posted.
    mine = []
    for _ in range(3):
        out = subprocess.run([sys.executable, "-I", LI, "comments", url], capture_output=True, text=True)
        try:
            mine += [c.get("text", "") for c in json.loads(out.stdout or "[]") if c.get("author") == "Vinicius Castelli"]
        except ValueError:
            pass
        time.sleep(3)
    ledger = os.environ.get("LEDGER", os.path.join(HERE, "comments-ledger.tsv"))
    if os.path.exists(ledger):
        for line in open(ledger, encoding="utf-8"):
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 3 and parts[0] == url:
                mine.append("Reposte Siga" if parts[1] == "pinned" else "http")
    have = {norm(t) for t in mine}
    todo = []
    if pinned and norm(pinned.replace("@Vinicius Castelli", "Vinicius Castelli")) not in have and norm(pinned) not in have \
       and not any("reposte" in t.lower() and "siga" in t.lower() for t in mine):
        todo.append(("pinned", pinned))
    if source and not any("http" in t for t in mine):
        todo.append(("source", source))
    for kind, text in todo:
        print(f"posting {kind}")
        if not dry:
            r = subprocess.run([sys.executable, "-I", LI, "comment", url, text], capture_output=True, text=True)
            print(r.stdout[-300:], r.stderr[-300:])
            if r.returncode == 0:
                with open(ledger, "a", encoding="utf-8") as f:
                    f.write(f"{url}\t{kind}\t{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n")
            time.sleep(20)
    if not todo:
        print("ok: comments already there")

if __name__ == "__main__":
    main()
