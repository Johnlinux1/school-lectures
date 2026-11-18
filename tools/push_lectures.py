#!/usr/bin/env python3
"""push_lectures.py — post every finished study page into one Telegram topic,
in course order, behind a pinned index.

    python3 tools/push_lectures.py --dry-run       # show exactly what would be sent
    python3 tools/push_lectures.py                 # post to #School lectures + pin
    python3 tools/push_lectures.py --only UTI CT   # just these two, no index, no pin
    python3 tools/push_lectures.py --topic general

The order and the titles live in tools/lectures.tsv — edit that, not this file.

Two guards, both there because the failure they catch is SILENT:
  * a built page missing from lectures.tsv is reported loudly (it would just
    never be posted, and nothing would say so)
  * a deck whose HIGH count is 0 is flagged — that is the shape of the #38/#55
    parser bugs, not a real lecture with nothing important in it
"""
import argparse
import html
import re
import json
import os
import subprocess
import sys

BASE = os.path.join(os.path.expanduser("~"), "Desktop/antigravity/claude/school lectures")

TOPICS = {  # name -> (.telegram_env key, label).  "" key = the group's General tab
    "school": ("TOPIC_SCHOOL", "#School lectures"),
    "coach": ("TOPIC_COACH", "#Coach"),
    "tech": ("TOPIC_TECH", "#Tech"),
    "content": ("TOPIC_CONTENT", "#Content creation"),
    "general": ("", "#General"),
}


def env():
    cfg = {}
    path = os.path.join(BASE, ".telegram_env")
    if not os.path.exists(path):
        sys.exit("❌ .telegram_env missing — no bot token.")
    for line in open(path):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            cfg[k] = v
    for k in ("TELEGRAM_TOKEN", "TELEGRAM_GROUP"):
        if not cfg.get(k):
            sys.exit(f"❌ {k} not set in .telegram_env")
    return cfg


def api(cfg, method, fields, files=None):
    """curl, so this behaves exactly like push_telegram.sh and needs no packages."""
    url = f"https://api.telegram.org/bot{cfg['TELEGRAM_TOKEN']}/{method}"
    cmd = ["curl", "-s", "-X", "POST", url]
    for k, v in fields.items():
        if v is None or v == "":
            continue
        # --form-string, NOT -F: curl's -F mangles a value containing "&amp;", and
        # Telegram then reports it as an unrelated "can't find end tag" error.  #56
        cmd += ["--form-string", f"{k}={v}"]
    for k, v in (files or {}).items():
        cmd += ["-F", f"{k}=@{v}"]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    try:
        return json.loads(out)
    except json.JSONDecodeError:
        return {"ok": False, "description": out[:200]}


def manifest():
    rows = []
    path = os.path.join(BASE, "tools/lectures.tsv")
    for line in open(path):
        line = line.rstrip("\n")
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 4:
            print(f"⚠️  lectures.tsv: skipping malformed line: {line[:60]}")
            continue
        deck, imgdir, slides, title = parts[0], parts[1], parts[2], parts[3]
        rows.append({"deck": deck, "imgdir": imgdir, "slides": slides, "title": title})
    return rows


def page_for(deck):
    for cand in (f"output/{deck}-STUDY.html", f"output/{deck}.html"):
        p = os.path.join(BASE, cand)
        if os.path.exists(p):
            return p
    return None


def stats(row):
    """slides, blocks, HIGH, MB — every number the caption prints comes from disk."""
    deck = row["deck"]
    s = dict(slides=None, blocks=None, high=None, mb=None, path=page_for(deck))

    if row["slides"] != "-":
        s["slides"] = int(row["slides"])
    elif row["imgdir"] != "-":
        d = os.path.join(BASE, "images", row["imgdir"])
        if os.path.isdir(d):
            s["slides"] = len([f for f in os.listdir(d) if f.lower().endswith((".jpg", ".jpeg", ".png"))])

    j = os.path.join(BASE, "raw", f"{deck}.json")
    if os.path.exists(j):
        data = json.load(open(j))
        blocks = data.get("blocks", data) if isinstance(data, dict) else data
        s["blocks"] = len(blocks)
        # the parser writes priority as "p"; "priority" is the older key.  #55
        s["high"] = sum(1 for b in blocks
                        if str(b.get("p") or b.get("priority") or "").upper() == "HIGH")

    if s["path"]:
        s["mb"] = os.path.getsize(s["path"]) / 1048576
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", default="school", choices=sorted(TOPICS))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", nargs="*", default=None, help="deck codes; skips index and pin")
    ap.add_argument("--no-pin", action="store_true")
    args = ap.parse_args()

    cfg = env()
    key, label = TOPICS[args.topic]
    thread = cfg.get(key, "") if key else ""
    if key and not thread:
        sys.exit(f"❌ {key} not set in .telegram_env")

    rows = manifest()
    if args.only:
        want = {d.upper() for d in args.only}
        rows = [r for r in rows if r["deck"].upper() in want]
        missing = want - {r["deck"].upper() for r in rows}
        for m in missing:
            print(f"⚠️  '{m}' is not in tools/lectures.tsv — add it there first")

    ready, skipped = [], []
    for r in rows:
        r["st"] = stats(r)
        (ready if r["st"]["path"] else skipped).append(r)

    for r in skipped:
        print(f"⚠️  {r['deck']}: no built page in output/ — skipped")
    for r in ready:
        st = r["st"]
        if st["mb"] > 50:
            print(f"❌ {r['deck']}: {st['mb']:.1f} MB is over Telegram's 50 MB bot limit — skipping")
        if st["blocks"] and not st["high"]:
            print(f"⚠️  {r['deck']}: {st['blocks']} blocks but 0 HIGH — check the parser, "
                  f"that is what a dropped-Highlight bug looks like (TASTE #38, #55)")
    ready = [r for r in ready if r["st"]["mb"] <= 50]

    # a page built but never listed would simply never be posted, and say nothing
    listed = {r["deck"] for r in manifest()}
    for f in sorted(os.listdir(os.path.join(BASE, "output"))):
        if f.endswith(".html"):
            deck = f[:-5]
            deck = deck[:-6] if deck.endswith("-STUDY") else deck
            if deck not in listed:
                print(f"🔴 output/{f} is BUILT but missing from tools/lectures.tsv — "
                      f"add a line for it or it will never be posted")

    if not ready:
        sys.exit("nothing to send.")

    n = len(ready)
    lines = ["📌 <b>SURGERY · IMAGING</b> — study pages", ""]
    for i, r in enumerate(ready, 1):
        st = r["st"]
        bits = []
        if st["slides"]:
            bits.append(f"{st['slides']} slides")
        if st["blocks"]:
            bits.append(f"{st['blocks']} blocks")
        if st["high"]:
            bits.append(f"{st['high']} HIGH")
        # titles in lectures.tsv already carry their course number ("3. GI Radiology"),
        # so only number the ones that do not — otherwise it reads "3. 3. GI Radiology"
        label = r["title"] if re.match(r"^\d+[.)]\s", r["title"]) else f"{i}. {r['title']}"
        lines.append(f"<b>{html.escape(label)}</b>\n    {' · '.join(bits)}")
    lines += ["", "Myanmar explanations beside every slide. Tap a file, open in browser — "
                  "each page works offline once downloaded.",
              f"🕒 posted {subprocess.run(['date', '+%a %d %b, %I:%M %p'], capture_output=True, text=True).stdout.strip()}"]
    index = "\n".join(lines)

    print(f"\n→ target: {label}   files: {n}   "
          f"total: {sum(r['st']['mb'] for r in ready):.1f} MB")
    if args.dry_run:
        print("\n--- index message ---\n" + index)
        for i, r in enumerate(ready, 1):
            print(f"\n[{i}/{n}] {os.path.relpath(r['st']['path'], BASE)}  {r['st']['mb']:.1f} MB")
        print("\n(dry run — nothing sent)")
        return

    index_id = None
    if not args.only:
        resp = api(cfg, "sendMessage", {"chat_id": cfg["TELEGRAM_GROUP"], "message_thread_id": thread,
                                        "parse_mode": "HTML", "text": index})
        if not resp.get("ok"):
            sys.exit("❌ index message failed: " + str(resp.get("description")))
        index_id = resp["result"]["message_id"]
        print("✅ index posted")

    sent = 0
    for i, r in enumerate(ready, 1):
        st = r["st"]
        bits = [f"{st['slides']} slides"] if st["slides"] else []
        if st["blocks"]:
            bits.append(f"{st['blocks']} blocks")
        if st["high"]:
            bits.append(f"{st['high']} HIGH")
        caption = (f"<b>[{i}/{n}] {html.escape(r['title'])}</b>\n"
                   f"{' · '.join(bits)} · {st['mb']:.1f} MB")
        print(f"→ [{i}/{n}] {r['deck']} ({st['mb']:.1f} MB) …", flush=True)
        resp = api(cfg, "sendDocument",
                   {"chat_id": cfg["TELEGRAM_GROUP"], "message_thread_id": thread,
                    "parse_mode": "HTML", "caption": caption},
                   {"document": st["path"]})
        if resp.get("ok"):
            sent += 1
            print(f"   ✅ {r['deck']}")
        else:
            print(f"   ❌ {r['deck']}: {resp.get('description')}")

    if index_id and not args.no_pin:
        p = api(cfg, "pinChatMessage", {"chat_id": cfg["TELEGRAM_GROUP"],
                                        "message_id": index_id, "disable_notification": "true"})
        print("📌 index pinned" if p.get("ok") else f"⚠️  pin failed: {p.get('description')}")

    print(f"\n{sent}/{n} delivered to {label}")


if __name__ == "__main__":
    main()
