#!/usr/bin/env python3
"""Comment on and repost LinkedIn posts as Castelli, through LinkedIn's free
self-serve API (app products "Share on LinkedIn" + "Sign In with LinkedIn
using OpenID Connect", scope w_member_social).

Auth: the access token is never in this repo. In the cloud it is a network
secret for api.linkedin.com (the proxy adds the Authorization header), so this
script sends a placeholder. Elsewhere set LINKEDIN_TOKEN.

Usage:
  li.py whoami                          # checks the token, prints person URN
  li.py resolve <post-url-or-urn>       # activity URN + share/ugcPost URN
  li.py comments <post-url-or-urn>      # public comments on a post (no auth)
  li.py comment <post> "text" [--parent <comment-urn>]
                                        # "@Vinicius Castelli" becomes a real
                                        # clickable mention of his profile
  li.py repost <post> ["commentary"]    # empty commentary = plain repost
  li.py delete-post <post-urn>
  li.py delete-comment <post> <comment-urn>

Every write prints the created URN as JSON on stdout. Stdlib only.
"""
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.linkedin.com"
VERSION = os.environ.get("LINKEDIN_VERSION")  # YYYYMM; auto-picked if unset


def versions():
    """Newest-first LinkedIn-Version candidates (versions live ~1 year)."""
    if VERSION:
        return [VERSION]
    t = datetime.date.today()
    y, m = t.year, t.month
    out = []
    for _ in range(12):
        out.append(f"{y}{m:02d}")
        y, m = (y, m - 1) if m > 1 else (y - 1, 12)
    return out
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")


def token():
    # Placeholder when the proxy injects the real header (network secret).
    return os.environ.get("LINKEDIN_TOKEN", "proxy-injected")


def call(method, path, body=None, rest=False):
    if not rest:
        return _call(method, path, body, None)
    for v in versions():
        try:
            return _call(method, path, body, v)
        except VersionGone:
            continue
    sys.exit("no active LinkedIn-Version found; set LINKEDIN_VERSION")


class VersionGone(Exception):
    pass


def _call(method, path, body, version):
    rest = version is not None
    headers = {
        "Authorization": f"Bearer {token()}",
        "Content-Type": "application/json",
    }
    if rest:  # versioned /rest API; /v2 rejects encoded URNs under restli 2.0
        headers["LinkedIn-Version"] = version
        headers["X-Restli-Protocol-Version"] = "2.0.0"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method,
                                 headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read().decode() or "{}"
            out = json.loads(raw) if raw.strip().startswith("{") else {}
            out["_status"] = r.status
            rid = r.headers.get("x-restli-id") or r.headers.get("x-linkedin-id")
            if rid:
                out["_id"] = rid
            return out
    except urllib.error.HTTPError as e:
        msg = e.read().decode(errors="replace")
        if e.code == 426 and "NONEXISTENT_VERSION" in msg:
            raise VersionGone(version)
        sys.exit(f"LinkedIn API {method} {path} -> {e.code}: {msg[:600]}")


def fetch_public(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf8", errors="ignore")


def me():
    info = call("GET", "/v2/userinfo")
    return f"urn:li:person:{info['sub']}", info


ACT = re.compile(r"(?:urn:li:activity:|activity[-:])(\d{15,})")
POST = re.compile(r"urn:li:(share|ugcPost):(\d{15,})")


def resolve(ref):
    """Return (activity_urn or None, post_urn) for a URL or URN."""
    ref = urllib.parse.unquote(ref)
    m = POST.search(ref)
    if m and "activity" not in ref:
        return None, m.group(0)
    a = ACT.search(ref)
    if not a:
        sys.exit(f"can't find a post id in {ref!r}")
    act = f"urn:li:activity:{a.group(1)}"
    html = fetch_public(f"https://www.linkedin.com/feed/update/{act}/")
    # The card for this activity carries the underlying share/ugcPost URN.
    for card in re.finditer(r"<article[^>]+>", html):
        tag = card.group(0)
        if act in tag:
            att = re.search(r'data-attributed-urn="([^"]+)"', tag)
            if att and POST.match(att.group(1)):
                return act, att.group(1)
    m = POST.search(html)
    if m:
        return act, m.group(0)
    # Many activity ids equal the share id; the API accepts activity URNs
    # for comments, so fall back to it.
    return act, act


def public_comments(ref):
    act, post = resolve(ref)
    html = fetch_public(f"https://www.linkedin.com/feed/update/{act or post}/")
    out = []
    for m in re.finditer(
            r'data-semaphore-content-urn="(urn:li:comment:\([^"]+\))"', html):
        urn = m.group(1)
        seg = html[m.end():m.end() + 6000]
        before = html[max(0, m.start() - 4000):m.start()]
        names = re.findall(r'class="[^"]*author[^"]*"[^>]*>\s*([^<]+?)\s*<',
                           before)
        text = re.search(r'comment__text[^>]*>(.*?)</', seg, re.S)
        out.append({
            "urn": urn,
            "author": names[-1] if names else None,
            "text": re.sub(r"<[^>]+>|\s+", " ",
                           text.group(1)).strip() if text else None,
        })
    return out


def with_mentions(text, person, name):
    """Turn "@Name" for the author into a real, clickable profile mention."""
    attrs = []
    tag = "@" + name
    while tag in text:
        i = text.index(tag)
        text = text[:i] + name + text[i + len(tag):]
        # LinkedIn (Java) counts offsets in UTF-16 units, not code points.
        u16 = lambda t: len(t.encode("utf-16-le")) // 2
        attrs.append({"start": u16(text[:i]), "length": u16(name), "value": {
            "com.linkedin.common.MemberAttributedEntity": {"member": person}}})
    msg = {"text": text}
    if attrs:
        msg["attributes"] = attrs
    return msg


def comment(ref, text, parent=None):
    person, info = me()
    act, post = resolve(ref)
    target = act or post
    body = {"actor": person, "object": target,
            "message": with_mentions(text, person, info.get("name", ""))}
    if parent:
        body["parentComment"] = parent
    path = "/v2/socialActions/" + urllib.parse.quote(target, safe="") + "/comments"
    return call("POST", path, body)


def repost(ref, commentary=""):
    person, _ = me()
    _, post = resolve(ref)
    body = {
        "author": person,
        "commentary": commentary,
        "visibility": "PUBLIC",
        "distribution": {"feedDistribution": "MAIN_FEED",
                         "targetEntities": [],
                         "thirdPartyDistributionChannels": []},
        "lifecycleState": "PUBLISHED",
        "isReshareDisabledByAuthor": False,
        "reshareContext": {"parent": post},
    }
    return call("POST", "/rest/posts", body, rest=True)


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    cmd, args = argv[1], argv[2:]
    if cmd == "whoami":
        person, info = me()
        res = {"person": person, "name": info.get("name")}
    elif cmd == "resolve":
        act, post = resolve(args[0])
        res = {"activity": act, "post": post}
    elif cmd == "comments":
        res = public_comments(args[0])
    elif cmd == "comment":
        parent = None
        if "--parent" in args:
            i = args.index("--parent")
            parent = args[i + 1]
            args = args[:i] + args[i + 2:]
        res = comment(args[0], args[1], parent)
    elif cmd == "repost":
        res = repost(args[0], args[1] if len(args) > 1 else "")
    elif cmd == "delete-post":
        # /rest/posts/{urn} DELETE answers "Syntax exception in path
        # variables" from here; the /v2 endpoints work (tested 2026-12-23).
        urn = args[0]
        if urn.startswith("urn:li:share:"):
            res = call("DELETE", "/v2/shares/" + urn.rsplit(":", 1)[1])
        else:
            res = call("DELETE", "/v2/ugcPosts/" +
                       urllib.parse.quote(urn, safe=""))
    elif cmd == "delete-comment":
        act, post = resolve(args[0])
        cid = re.search(r",(\d+)\)$", args[1]).group(1)
        person, _ = me()
        res = call("DELETE", "/v2/socialActions/" +
                   urllib.parse.quote(act or post, safe="") + "/comments/" +
                   cid + "?actor=" + urllib.parse.quote(person, safe=""))
    else:
        sys.exit(__doc__)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv)
