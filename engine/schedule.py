#!/usr/bin/env python3
"""Agenda no Shoutrr um post aprovado, direto da nota, sem IA.

Uso: schedule.py "linkedin/AAAA-MM/AAAA-MM-DD/HHMM - Título.md" [--dry]

Lê da nota: `# Post` (o texto), `date` e `slot` (horário de Brasília) e `image`
(arte em media/, relativa à nota) com o `alt`. Sobe a arte para o Shoutrr
(POST /media, multipart; vídeo .mp4 pelo upload-url), cria o post com a conta do
LinkedIn e agenda em UTC com Z. Grava o shoutrr_id e stage: scheduled na nota.
Carrossel: a arte deve ser o PDF (post de documento); o Shoutrr decide pelo tipo.

Ambiente: SHOUTRR_API_KEY (segredo), SHOUTRR_API (padrão abaixo),
SHOUTRR_ACCOUNT (id da conta do LinkedIn no Shoutrr; variável do repositório).
"""
import datetime as dt, json, mimetypes, os, re, sys, uuid, urllib.request

API = os.environ.get("SHOUTRR_API", "https://shoutrrr.tail1f5fca.ts.net/api/v1")
BRT = dt.timezone(dt.timedelta(hours=-3))
POSTS_ROOT = os.environ.get("POSTS_ROOT", "linkedin")


def call(method, path, body=None, ctype="application/json", raw=None):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    req = urllib.request.Request(API + path, data=data, method=method, headers={
        "Authorization": "Bearer " + os.environ["SHOUTRR_API_KEY"],
        "Accept": "application/json", **({"Content-Type": ctype} if data else {})})
    with urllib.request.urlopen(req, timeout=120) as r:
        txt = r.read().decode()
        return json.loads(txt) if txt else {}


def front(md):
    m = re.match(r"^---\n(.*?)\n---\n", md, re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        if ":" in line and not line.startswith((" ", "#")):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"')
    return out


def post_text(md):
    m = re.search(r"^# Post[^\n]*\n(.*?)(?=^#\s|\Z)", md, re.S | re.M)
    if not m or not m.group(1).strip():
        sys.exit("a nota não tem texto em # Post")
    return m.group(1).strip()


def upload(path, alt):
    ctype = mimetypes.guess_type(path)[0] or "application/octet-stream"
    if ctype.startswith("video/"):
        up = call("POST", "/media/video/upload-url", {"content_type": ctype})
        req = urllib.request.Request(up["url"], data=open(path, "rb").read(), method="PUT",
                                     headers={"Content-Type": ctype})
        urllib.request.urlopen(req, timeout=300).read()
        return call("POST", "/media/video", {"url": up["key"], "alt_text": alt})
    b = uuid.uuid4().hex
    parts = [f'--{b}\r\nContent-Disposition: form-data; name="alt_text"\r\n\r\n{alt}\r\n'.encode(),
             f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="{os.path.basename(path)}"\r\n'
             f"Content-Type: {ctype}\r\n\r\n".encode(), open(path, "rb").read(), f"\r\n--{b}--\r\n".encode()]
    return call("POST", "/media", raw=b"".join(parts), ctype=f"multipart/form-data; boundary={b}")


def main(argv):
    note, dry = argv[1], "--dry" in argv
    md = open(note, encoding="utf-8").read()
    fm, text = front(md), post_text(md)
    hh, mm = fm["slot"].split(":")
    when = dt.datetime.fromisoformat(f'{fm["date"]}T{hh}:{mm}:00').replace(tzinfo=BRT).astimezone(dt.timezone.utc)
    if when <= dt.datetime.now(dt.timezone.utc):
        sys.exit(f"o horário {when:%Y-%m-%dT%H:%MZ} já passou")
    img = os.path.join(os.path.dirname(note), fm["image"]) if fm.get("image") else None
    if img and not os.path.exists(img):
        sys.exit(f"arte não encontrada: {img}")
    print(f"post: {text.splitlines()[0]!r}\nhorário: {when:%Y-%m-%dT%H:%MZ}\narte: {img}")
    if fm.get("shoutrr_id"):
        sys.exit(f"a nota já tem shoutrr_id {fm['shoutrr_id']}; nada feito")
    if dry:
        print("dry: nada enviado")
        return
    media = [upload(img, fm.get("alt", ""))["id"]] if img else []
    acc = os.environ["SHOUTRR_ACCOUNT"]
    post = call("POST", "/posts", {"base_text": text, "destination": {"kind": "account", "id": acc},
                                   "targets": [{"connected_account_id": acc}], "media_ids": media})
    post = post.get("post", post)
    call("POST", f"/posts/{post['id']}/schedule", {"scheduled_at": when.strftime("%Y-%m-%dT%H:%M:%SZ")})
    md = re.sub(r"^stage: .*$", "stage: scheduled", md, count=1, flags=re.M)
    md = re.sub(r"^shoutrr_id:.*$", f"shoutrr_id: {post['id']}", md, count=1, flags=re.M) if re.search(
        r"^shoutrr_id:", md, re.M) else md.replace("\ntags:", f"\nshoutrr_id: {post['id']}\ntags:", 1)
    open(note, "w", encoding="utf-8").write(md)
    print(f"agendado: {post['id']}")


if __name__ == "__main__":
    main(sys.argv)
