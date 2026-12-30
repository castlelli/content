#!/usr/bin/env python3
"""Fetch public visual assets and cache them by request."""
from __future__ import annotations

import argparse
import hashlib
import json
import mimetypes
import re
import subprocess
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]


class _Meta(HTMLParser):
    def __init__(self):
        super().__init__(); self.meta = {}; self.title = ""; self.in_title = False
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "meta" and (d.get("property") or d.get("name")):
            self.meta[d.get("property") or d.get("name")] = d.get("content", "")
        if tag == "title": self.in_title = True
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
    def handle_data(self, data):
        if self.in_title: self.title += data


def _download(url: str, dest: Path) -> None:
    req = urllib.request.Request(url, headers={"User-Agent": "content-engine/1.0 (public asset fetcher)"})
    with urllib.request.urlopen(req, timeout=45) as response:
        dest.write_bytes(response.read())


def _run_shot(args: list[str]) -> None:
    subprocess.run(["node", str(ROOT / "engine/shot.mjs"), *args], check=True, cwd=ROOT)


def fetch(request: dict, out_dir: str | Path) -> dict:
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    request_key = json.dumps(request, sort_keys=True, separators=(",", ":"))
    key = hashlib.sha1(request_key.encode()).hexdigest()
    manifest_path = out / "assets.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    if request_key in manifest and Path(manifest[request_key]["path"]).is_file():
        return manifest[request_key]
    kind = request.get("kind") or ("photo" if request.get("commons_file") else None)
    source = request.get("url", "")
    credit = ""
    if kind == "logo":
        if request.get("slug"):
            slug = quote(str(request["slug"]), safe="")
            source = f"https://cdn.simpleicons.org/{slug}"
        elif request.get("github"):
            source = f"https://github.com/{request['github']}.png?size=256"
        elif not source:
            raise ValueError("logo requires slug, github, or url")
    if kind == "screenshot":
        target = out / f"{key}.png"
        options = {"url": source, "selector": request.get("selector", "article, main, body"), "highlight": request.get("highlight", []), "width": int(request.get("width", 1200)), "output": str(target)}
        _run_shot(["screenshot", json.dumps(options)])
        result = {"path": str(target), "source_url": source, "credit": source, "kind": kind}
    elif kind == "credly":
        page = _fetch_text(source)
        parser = _Meta(); parser.feed(page)
        image_url = parser.meta.get("og:image")
        if not image_url: raise ValueError("page has no og:image")
        ext = Path(image_url.split("?")[0]).suffix or ".jpg"
        target = out / f"{key}{ext}"; _download(image_url, target)
        result = {"path": str(target), "source_url": source, "credit": parser.title, "kind": kind}
    elif kind in {"commons_file", "photo"} and request.get("commons_file"):
        file_name = str(request["commons_file"])
        source = "https://commons.wikimedia.org/wiki/Special:FilePath/" + quote(file_name, safe="") + "?width=1600"
        # Playwright's API request avoids shared-IP rate limits on direct downloads.
        target = out / f"{key}{Path(file_name).suffix or '.jpg'}"
        _run_shot(["download", source, str(target)])
        page_url = "https://commons.wikimedia.org/wiki/File:" + quote(file_name.replace(" ", "_"), safe="_:()")
        page = _fetch_text(page_url); parser = _Meta(); parser.feed(page)
        credit = parser.meta.get("og:title") or parser.title or file_name
        result = {"path": str(target), "source_url": source, "credit": credit, "kind": "photo"}
    elif kind == "pdf_page":
        pdf = out / f"{key}.pdf"; _download(source, pdf)
        prefix = out / f"{key}-page"
        subprocess.run(["pdftoppm", "-f", str(int(request["page"])), "-l", str(int(request["page"])), "-png", "-r", "150", str(pdf), str(prefix)], check=True)
        target = Path(f"{prefix}-{int(request['page'])}.png")
        result = {"path": str(target), "source_url": source, "credit": source, "kind": kind}
    elif kind == "url":
        if not source: raise ValueError("url is required")
        ext = Path(source.split("?")[0]).suffix or mimetypes.guess_extension("application/octet-stream") or ".bin"
        target = out / f"{key}{ext}"; _download(source, target)
        result = {"path": str(target), "source_url": source, "credit": source, "kind": kind}
    elif kind == "logo":
        ext = ".svg" if "simpleicons.org" in source else (Path(source.split("?")[0]).suffix or ".png")
        target = out / f"{key}{ext}"; _download(source, target)
        result = {"path": str(target), "source_url": source, "credit": request.get("name", source), "kind": kind}
    else:
        raise ValueError(f"unsupported asset kind: {kind}")
    manifest[request_key] = result
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


def _fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "content-engine/1.0"})
    with urllib.request.urlopen(req, timeout=45) as response:
        return response.read().decode("utf-8", errors="replace")


def main() -> int:
    p = argparse.ArgumentParser(); p.add_argument("--request", required=True); p.add_argument("--out", required=True)
    args = p.parse_args()
    try:
        result = fetch(json.loads(args.request), args.out)
        print(json.dumps(result, ensure_ascii=False)); return 0
    except (ValueError, KeyError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr); return 2
    except Exception as exc:
        print(str(exc), file=sys.stderr); return 3


if __name__ == "__main__": raise SystemExit(main())
