#!/usr/bin/env python3
"""OpenAI-compatible provider router for the content engine."""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "engine/config.json").read_text(encoding="utf-8"))


class AllProvidersFailed(RuntimeError):
    pass


class PrivacyError(ValueError):
    pass


def _guard(messages: list[dict], images: list[str] | None) -> None:
    terms = [x.strip().casefold() for x in os.environ.get("NOGO_TERMS", "").split(",") if x.strip()]
    for message in messages:
        content = message.get("content", "")
        if isinstance(content, list):
            content = " ".join(str(x.get("text", "")) for x in content if isinstance(x, dict))
        if any(term in str(content).casefold() for term in terms):
            raise PrivacyError("message blocked by NOGO_TERMS")
    allowed = (ROOT / "linkedin").resolve(), (ROOT / "engine").resolve(), (ROOT / "brand-public").resolve()
    for item in images or []:
        p = Path(item).resolve()
        if not any(p == root or root in p.parents for root in allowed):
            raise PrivacyError("image path is outside approved public folders")
        if p.suffix.casefold() not in {".png", ".jpg", ".jpeg"}:
            raise PrivacyError("images must be PNG or JPG")
        if not p.is_file():
            raise PrivacyError("image file does not exist")


def _messages(messages: list[dict], images: list[str] | None) -> list[dict]:
    result = [dict(m) for m in messages]
    if images:
        idx = next((i for i in range(len(result) - 1, -1, -1) if result[i].get("role") == "user"), None)
        if idx is None:
            result.append({"role": "user", "content": ""})
            idx = len(result) - 1
        old = result[idx].get("content", "")
        content = [{"type": "text", "text": old}] if isinstance(old, str) else list(old)
        for name in images:
            mime = "image/png" if Path(name).suffix.casefold() == ".png" else "image/jpeg"
            data = base64.b64encode(Path(name).read_bytes()).decode("ascii")
            content.append({"type": "image_url", "image_url": {"url": f"data:{mime};base64,{data}"}})
        result[idx]["content"] = content
    return result


def _request(provider: str, model: str, key: str, messages: list[dict], json_mode: bool, max_tokens: int) -> str:
    info = CONFIG["providers"][provider]
    body: dict[str, Any] = {"model": model, "messages": messages, "max_tokens": max_tokens}
    if json_mode:
        body["response_format"] = {"type": "json_object"}
    req = urllib.request.Request(info["base_url"].rstrip("/") + "/chat/completions",
        data=json.dumps(body).encode(), headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=45) as response:
        data = json.loads(response.read().decode("utf-8"))
    return data["choices"][0]["message"].get("content", "")


def _parse_json(text: str) -> Any:
    cleaned = re.sub(r"^\s*```(?:json)?\s*|\s*```\s*$", "", text, flags=re.I)
    return json.loads(cleaned)


def _log(role: str, provider: str, model: str, ms: int, ok: bool) -> None:
    directory = ROOT / "linkedin/_engine/runs"
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"llm-{dt.date.today().isoformat()}.jsonl"
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"role": role, "provider": provider, "model": model, "ms": ms, "ok": ok}, ensure_ascii=False) + "\n")


def complete(role: str, messages: list[dict], images: list[str] | None = None, json_mode: bool = False, max_tokens: int = 1500) -> dict:
    _guard(messages, images)
    candidates = CONFIG["roles"].get(role)
    if not candidates:
        raise ValueError(f"unknown role: {role}")
    prepared = _messages(messages, images)
    errors = []
    for candidate in candidates:
        provider, model = candidate.split(":", 1)
        info = CONFIG["providers"][provider]
        key = os.environ.get(info["key_env"], "").strip()
        if not key:
            continue
        start = time.monotonic()
        try:
            text = _request(provider, model, key, prepared, json_mode, max_tokens)
            parsed = None
            if json_mode:
                try:
                    parsed = _parse_json(text)
                except (ValueError, TypeError) as first:
                    retry_messages = prepared + [{"role": "user", "content": f"The previous response was not valid JSON ({first}). Return only a valid JSON object."}]
                    text = _request(provider, model, key, retry_messages, True, max_tokens)
                    parsed = _parse_json(text)
            ms = int((time.monotonic() - start) * 1000)
            _log(role, provider, model, ms, True)
            result = {"text": text, "provider": provider, "model": model, "ms": ms}
            if json_mode:
                result["json"] = parsed
            return result
        except urllib.error.HTTPError as exc:
            ms = int((time.monotonic() - start) * 1000)
            _log(role, provider, model, ms, False)
            if exc.code != 429 and not 500 <= exc.code <= 599:
                raise
            errors.append(f"{provider}: HTTP {exc.code}")
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            ms = int((time.monotonic() - start) * 1000)
            _log(role, provider, model, ms, False)
            errors.append(f"{provider}: {exc}")
        except (ValueError, TypeError, KeyError) as exc:
            ms = int((time.monotonic() - start) * 1000)
            _log(role, provider, model, ms, False)
            errors.append(f"{provider}: {exc}")
    raise AllProvidersFailed("all configured providers failed" + (": " + "; ".join(errors) if errors else " (no provider key configured)"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", required=True)
    parser.add_argument("--prompt-file", required=True)
    parser.add_argument("--system-file")
    parser.add_argument("--image", action="append", default=[])
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    messages = []
    if args.system_file:
        messages.append({"role": "system", "content": Path(args.system_file).read_text(encoding="utf-8")})
    messages.append({"role": "user", "content": Path(args.prompt_file).read_text(encoding="utf-8")})
    try:
        print(json.dumps(complete(args.role, messages, args.image, args.json), ensure_ascii=False))
        return 0
    except (ValueError, AllProvidersFailed) as exc:
        print(str(exc), file=sys.stderr)
        return 3 if isinstance(exc, AllProvidersFailed) else 2


if __name__ == "__main__":
    raise SystemExit(main())
