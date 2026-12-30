import json
import shutil
import subprocess
from pathlib import Path

import pytest

from engine import assets


def test_url_download_and_cache(monkeypatch, tmp_path):
    calls = []
    def download(url, dest): calls.append(url); dest.write_bytes(b"image")
    monkeypatch.setattr(assets, "_download", download)
    result = assets.fetch({"kind": "url", "url": "https://example.test/image.png"}, tmp_path)
    again = assets.fetch({"kind": "url", "url": "https://example.test/image.png"}, tmp_path)
    assert result == again and Path(result["path"]).read_bytes() == b"image"
    assert len(calls) == 1
    assert json.loads((tmp_path / "assets.json").read_text())


def test_logo_uses_simple_icons_slug(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(assets, "_download", lambda url, dest: (calls.append(url), dest.write_bytes(b"svg")))
    item = assets.fetch({"kind": "logo", "name": "Example", "slug": "example"}, tmp_path)
    assert calls == ["https://cdn.simpleicons.org/example"]
    assert item["path"].endswith(".svg")


def test_credly_uses_og_image(monkeypatch, tmp_path):
    monkeypatch.setattr(assets, "_fetch_text", lambda url: '<meta property="og:image" content="https://cdn.test/badge.png"><title>Badge</title>')
    monkeypatch.setattr(assets, "_download", lambda url, dest: dest.write_bytes(b"png"))
    item = assets.fetch({"kind": "credly", "url": "https://credly.test/x"}, tmp_path)
    assert item["credit"] == "Badge" and Path(item["path"]).read_bytes() == b"png"


def test_shot_local_html(tmp_path):
    if not shutil.which("node"):
        pytest.skip("node unavailable")
    try:
        subprocess.run(["node", "-e", "import('playwright').then(()=>process.exit(0)).catch(()=>process.exit(1))"], cwd=assets.ROOT, check=True, capture_output=True)
    except subprocess.CalledProcessError:
        pytest.skip("Playwright is not installed")
    html = tmp_path / "page.html"; html.write_text('<main><h1>Public title</h1></main>')
    output = tmp_path / "shot.png"
    assets._run_shot(["screenshot", json.dumps({"url": html.as_uri(), "selector": "main", "width": 500, "output": str(output), "highlight": ["Public"]})])
    assert output.read_bytes().startswith(b"\x89PNG")
