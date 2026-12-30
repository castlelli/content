#!/usr/bin/env python3
"""Read-only client for the Shoutrr REST API."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable

DEFAULT_API_BASE = "https://shoutrrr.tail1f5fca.ts.net/api/v1"
DEFAULT_TIMEOUT = 30
USER_AGENT = "content-engine/1.0"


class ShoutrrError(RuntimeError):
    """Raised when a Shoutrr API request fails."""


class ShoutrrConfigError(ShoutrrError):
    """Raised when Shoutrr configuration (such as the API key) is missing."""


def _get_config(
    api_base: str | None = None,
    api_key: str | None = None,
) -> tuple[str, str]:
    base = (api_base or os.environ.get("SHOUTRR_API") or DEFAULT_API_BASE).strip().rstrip("/")
    key = api_key if api_key is not None else os.environ.get("SHOUTRR_API_KEY", "")
    key = key.strip()
    if not base:
        raise ShoutrrConfigError("SHOUTRR_API está vazia.")
    if not key:
        raise ShoutrrConfigError("Variável de ambiente SHOUTRR_API_KEY não definida.")
    return base, key


def _format_since(since: dt.date | dt.datetime | str | None) -> str | None:
    if since is None:
        return None
    if isinstance(since, dt.datetime):
        return since.isoformat()
    if isinstance(since, dt.date):
        return since.isoformat()
    value = str(since).strip()
    return value or None


def _request_json(
    path: str,
    params: dict[str, str | None] | None = None,
    *,
    api_base: str | None = None,
    api_key: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    opener: Callable[..., Any] | None = None,
) -> Any:
    base, key = _get_config(api_base=api_base, api_key=api_key)
    url = f"{base}/{path.lstrip('/')}"
    if params:
        filtered = {k: v for k, v in params.items() if v is not None and v != ""}
        if filtered:
            url = f"{url}?{urllib.parse.urlencode(filtered)}"

    req = urllib.request.Request(
        url,
        method="GET",
        headers={
            "Authorization": f"Bearer {key}",
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        },
    )
    open_fn = opener or urllib.request.urlopen
    try:
        with open_fn(req, timeout=timeout) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            body = exc.read()
            if body:
                detail = body.decode("utf-8", errors="replace").strip()[:300]
        except Exception:
            detail = ""
        msg = f"Shoutrr HTTP {exc.code} em {path}"
        if detail:
            msg = f"{msg}: {detail}"
        raise ShoutrrError(msg) from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise ShoutrrError(f"Falha de conexão com Shoutrr em {path}: {exc}") from exc

    try:
        text = raw.decode("utf-8") if isinstance(raw, (bytes, bytearray)) else str(raw)
        return json.loads(text)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ShoutrrError(f"Resposta JSON inválida do Shoutrr em {path}: {exc}") from exc


def list_posts(
    since: dt.date | dt.datetime | str | None = None,
    *,
    api_base: str | None = None,
    api_key: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    opener: Callable[..., Any] | None = None,
) -> list[dict[str, Any]]:
    """List posts published since the given date/timestamp (read-only)."""
    since_value = _format_since(since)
    data = _request_json(
        "posts",
        params={"since": since_value} if since_value else None,
        api_base=api_base,
        api_key=api_key,
        timeout=timeout,
        opener=opener,
    )
    if isinstance(data, list):
        return [item for item in data if isinstance(item, dict)]
    if isinstance(data, dict):
        for key in ("posts", "data", "items"):
            value = data.get(key)
            if isinstance(value, list):
                return [item for item in value if isinstance(item, dict)]
    raise ShoutrrError("Resposta inesperada ao listar posts no Shoutrr.")


def post_metrics(
    post_id: str | int,
    *,
    api_base: str | None = None,
    api_key: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    opener: Callable[..., Any] | None = None,
) -> dict[str, Any]:
    """Fetch read-only metrics for a single post ID."""
    pid = str(post_id).strip()
    if not pid:
        raise ValueError("post_id não pode ser vazio.")
    encoded_id = urllib.parse.quote(pid, safe="")
    data = _request_json(
        f"posts/{encoded_id}/metrics",
        api_base=api_base,
        api_key=api_key,
        timeout=timeout,
        opener=opener,
    )
    if not isinstance(data, dict):
        raise ShoutrrError(f"Resposta inesperada ao buscar métricas de {pid}.")
    for key in ("metrics", "data"):
        nested = data.get(key)
        if isinstance(nested, dict) and not any(
            k in data for k in ("impressions", "reactions", "comments", "reposts")
        ):
            return dict(nested)
    return dict(data)


def _log(message: str) -> None:
    print(f"[shoutrr] {message}", file=sys.stderr)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Cliente somente leitura para a API REST do Shoutrr."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    list_parser = sub.add_parser("list", help="Lista posts publicados.")
    list_parser.add_argument(
        "--since",
        default=None,
        help="Filtra posts a partir de AAAA-MM-DD ou timestamp ISO.",
    )

    metrics_parser = sub.add_parser("metrics", help="Busca métricas de um post.")
    metrics_parser.add_argument("post_id", help="Identificador do post no Shoutrr.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "list":
            posts = list_posts(since=args.since)
            print(json.dumps({"posts": posts}, ensure_ascii=False))
            return 0
        if args.command == "metrics":
            pid = args.post_id.strip()
            if not pid:
                _log("post_id não pode ser vazio.")
                return 2
            metrics = post_metrics(pid)
            print(json.dumps({"post_id": pid, "metrics": metrics}, ensure_ascii=False))
            return 0
    except ValueError as exc:
        _log(str(exc))
        return 2
    except ShoutrrError as exc:
        _log(str(exc))
        return 3

    _log(f"Comando desconhecido: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
