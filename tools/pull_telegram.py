#!/usr/bin/env python3
"""Download photos/files Sky sent to the study bot.

    python3 tools/pull_telegram.py <destination-folder> [prefix]

Sky is often away from the Mac, so this is the only way to get a file off his
phone and onto disk mid-session. Reads the token from .telegram_env.
"""
import json
import os
import sys
import urllib.request

BASE = os.path.join(os.path.expanduser("~"), "Desktop/antigravity/claude/school lectures")


def token():
    for line in open(os.path.join(BASE, ".telegram_env")):
        if line.startswith("TELEGRAM_TOKEN="):
            return line.split("=", 1)[1].strip()
    sys.exit("no TELEGRAM_TOKEN in .telegram_env")


def api(tok, method, **params):
    url = f"https://api.telegram.org/bot{tok}/{method}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: pull_telegram.py <dest-folder> [prefix]")
    dest = os.path.expanduser(sys.argv[1])
    prefix = sys.argv[2] if len(sys.argv) > 2 else "us"
    os.makedirs(dest, exist_ok=True)

    tok = token()
    updates = api(tok, "getUpdates", limit=100)
    if not updates.get("ok"):
        sys.exit("getUpdates failed: " + str(updates))

    # One entry per message: biggest photo size, or the document//video as sent.
    files = []
    for u in updates["result"]:
        msg = u.get("message") or u.get("channel_post") or {}
        if "photo" in msg:
            best = max(msg["photo"], key=lambda p: p.get("file_size", 0))
            files.append((best["file_id"], "jpg", msg.get("caption")))
        elif "document" in msg:
            doc = msg["document"]
            name = doc.get("file_name", "")
            ext = name.rsplit(".", 1)[-1].lower() if "." in name else "bin"
            if ext in ("jpg", "jpeg", "png", "heic"):
                files.append((doc["file_id"], ext, msg.get("caption")))

    if not files:
        print("no photos found in the bot's recent updates.")
        print("note: Telegram only keeps updates ~24h, and they clear once consumed.")
        return

    captions = {}
    for i, (file_id, ext, caption) in enumerate(files, start=1):
        info = api(tok, "getFile", file_id=file_id)
        path = info["result"]["file_path"]
        name = f"{prefix}{i}.{ext}"
        out = os.path.join(dest, name)
        url = f"https://api.telegram.org/file/bot{tok}/{path}"
        with urllib.request.urlopen(url, timeout=60) as r, open(out, "wb") as f:
            f.write(r.read())
        size = os.path.getsize(out)
        print(f"  {name}  {size/1024:.0f} KB")
        if caption:
            captions[f"{prefix}{i}"] = caption

    print(f"\n{len(files)} file(s) -> {dest}")
    if captions:
        print("captions found:")
        for k, v in captions.items():
            print(f'  "{k}": "{v}",')


if __name__ == "__main__":
    import urllib.parse
    main()
