import io
import json
import urllib.error

import pytest

from engine import llm


class Response:
    def __init__(self, data): self.data = data
    def __enter__(self): return self
    def __exit__(self, *args): return False
    def read(self): return json.dumps(self.data).encode()


def payload(text):
    return {"choices": [{"message": {"content": text}}]}


def test_fallback_on_429(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "g")
    monkeypatch.setenv("MISTRAL_API_KEY", "h")
    monkeypatch.setattr(llm, "_log", lambda *a: None)
    calls = []
    def open_(req, timeout):
        calls.append(req.full_url)
        if len(calls) == 1: raise urllib.error.HTTPError(req.full_url, 429, "rate", {}, io.BytesIO())
        return Response(payload("ok"))
    monkeypatch.setattr(llm.urllib.request, "urlopen", open_)
    got = llm.complete("draft", [{"role": "user", "content": "hello"}])
    assert got["provider"] == "gemini" and got["text"] == "ok"
    assert len(calls) == 2


def test_skip_missing_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("MISTRAL_API_KEY", "h")
    monkeypatch.setattr(llm, "_log", lambda *a: None)
    calls = []
    def open_(req, timeout): calls.append(req.full_url); return Response(payload("ok"))
    monkeypatch.setattr(llm.urllib.request, "urlopen", open_)
    llm.complete("draft", [{"role": "user", "content": "hello"}])
    assert calls[0].startswith(llm.CONFIG["providers"]["mistral"]["base_url"])


def test_json_retry(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "g")
    monkeypatch.setattr(llm, "_log", lambda *a: None)
    calls = []
    def open_(req, timeout):
        calls.append(json.loads(req.data))
        return Response(payload("not json" if len(calls) == 1 else '```json\n{"ok": true}\n```'))
    monkeypatch.setattr(llm.urllib.request, "urlopen", open_)
    got = llm.complete("bulk", [{"role": "user", "content": "x"}], json_mode=True)
    assert got["json"] == {"ok": True} and len(calls) == 2
    assert "not valid JSON" in calls[1]["messages"][-1]["content"]


def test_privacy_guard(monkeypatch, tmp_path):
    monkeypatch.setenv("NOGO_TERMS", "secret, private")
    with pytest.raises(llm.PrivacyError): llm.complete("draft", [{"role": "user", "content": "a SECRET phrase"}])
    image = tmp_path / "x.png"; image.write_bytes(b"x")
    monkeypatch.delenv("NOGO_TERMS")
    with pytest.raises(llm.PrivacyError): llm.complete("vision", [{"role": "user", "content": "ok"}], [str(image)])
