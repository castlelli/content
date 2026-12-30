#!/usr/bin/env python3
"""Write the review packet Claude reads each morning (and the contact sheet Castelli sees).

    packet.py --date AAAA-MM-DD      rebuilds the packet from linkedin/_engine/runs/produce-<date>.json

Output: linkedin/_engine/packets/<date>.md and <date>.png (every finalist at full size and at phone size).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT / "engine/config.json").read_text(encoding="utf-8"))
ENG = ROOT / CFG["engine_dir"]


def rel(p: str | Path, start: Path) -> str:
    return os.path.relpath(Path(p).resolve(), start.resolve()).replace(os.sep, "/")


def contact_sheet(run: dict, out: Path) -> str | None:
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None
    rows = []
    for s in run["slots"]:
        fin = sorted([a for a in s.get("arts", []) if a.get("finalist")], key=lambda a: a["finalist"])
        if fin:
            rows.append((s["slot"], fin))
    if not rows:
        return None
    W, H, PW, PH, pad, lab = 432, 540, 175, 219, 24, 40
    cols = max(len(f) for _, f in rows)
    sheet = Image.new("RGB", (pad + cols * (W + PW + 2 * pad), pad + len(rows) * (H + lab + pad)), "#F3F1EA")
    dr = ImageDraw.Draw(sheet)
    for r, (slot, fin) in enumerate(rows):
        y = pad + r * (H + lab + pad)
        for c, a in enumerate(fin):
            x = pad + c * (W + PW + 2 * pad)
            crit = a.get("critic") or {}
            dr.text((x, y + 8), f"{slot}  finalista {a['finalist']}  {a['mold']}  nota {crit.get('score', '-')}", fill="#16181D")
            sheet.paste(Image.open(a["png"]).convert("RGB").resize((W, H)), (x, y + lab))
            sheet.paste(Image.open(a["phone"]).convert("RGB").resize((PW, PH)), (x + W + pad, y + lab))
    sheet.save(out)
    return str(out)


def write(run: dict) -> str:
    out_dir = ENG / "packets"
    out_dir.mkdir(parents=True, exist_ok=True)
    md_path = out_dir / f"{run['date']}.md"
    sheet = contact_sheet(run, out_dir / f"{run['date']}.png")
    L = [f"# Pacote de revisão {run['date']}", ""]
    if run.get("mock"):
        L += ["> Rodada de teste (--mock): textos e artes de exemplo, sem modelos de verdade.", ""]
    L += ["O Claude lê só isto. Para cada horário: escolha o gancho, reescreva o `# Post` da nota na voz dele (o `# Engine draft` fica como estava),",
          "escolha a arte (finalista 1 já está em `media/`), corrija o que os gates apontaram e mude `stage` para `approved` quando estiver pronto.",
          "Depois rode `python engine/finalize.py --note <nota>` para registrar quanto foi editado.", ""]
    if sheet:
        L += [f"![Folha de contato]({rel(sheet, out_dir)})", ""]
    L += ["| Horário | Situação | Nota |", "| --- | --- | --- |"]
    for s in run["slots"]:
        note = f"[{Path(s['note']).name}]({rel(ROOT / s['note'], out_dir)})" if s.get("note") else s.get("why", "")
        L.append(f"| {s['slot']} | {s['status']} | {note} |")
    L.append("")
    for s in run["slots"]:
        if s.get("status") != "rascunho":
            continue
        L += [f"## {s['slot']}", ""]
        L += ["Ganchos:", *[f"{i + 1}. {h['hook']} (nota {h['score']:.1f})" for i, h in enumerate(s.get("hooks", []))], ""]
        g, j = s.get("text_gates", {}), s.get("judge", {})
        L.append(f"Texto: gates {'ok' if g.get('pass') else 'FALHOU'}, {g.get('chars')} caracteres; juiz {j.get('verdict', '?')} ({j.get('score', '?')}).")
        for x in g.get("issues", []):
            L.append(f"- Corrigir: {x}")
        for x in g.get("warns", []):
            L.append(f"- Atenção: {x}")
        for v in j.get("violations", []) if isinstance(j.get("violations"), list) else []:
            if isinstance(v, dict):
                L.append(f"- Juiz: {v.get('rule')}: \"{v.get('excerpt', '')}\" → {v.get('fix', '')}")
        L += ["", "| Arte | Gates | Crítico | Finalista |", "| --- | --- | --- | --- |"]
        for a in s.get("arts", []):
            crit = a.get("critic") or {}
            gi = a.get("gates", {})
            gtxt = "ok" if gi.get("pass") else "falhou: " + "; ".join(gi.get("issues", [])[:3])
            ctxt = f"{crit.get('score', '-')}" + (f" ({'; '.join(map(str, crit.get('issues', [])[:2]))})" if crit.get("issues") else "")
            name = f"[{a['mold']}]({rel(a['png'], out_dir)})" if a.get("finalist") else a["mold"]
            L.append(f"| {name} | {gtxt} | {ctxt} | {a.get('finalist') or ''} |")
        L.append("")
    md_path.write_text("\n".join(L), encoding="utf-8")
    return str(md_path.relative_to(ROOT))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", required=True)
    a = ap.parse_args()
    run_file = ENG / "runs" / f"produce-{a.date}.json"
    if not run_file.exists():
        print(f"sem rodada: {run_file}", file=sys.stderr)
        return 2
    print(json.dumps({"packet": write(json.loads(run_file.read_text(encoding="utf-8")))}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
