# -*- coding: utf-8 -*-
"""telegram_cleanup.py — find superseded study-page pushes in a topic and delete them.

    python3 tools/telegram_cleanup.py -t school            # DRY RUN, deletes nothing
    python3 tools/telegram_cleanup.py -t school --delete   # actually delete

Why this exists: push_telegram.sh used to throw away the message_id Telegram returns,
so a re-push could never be cleaned up and Sky was left holding several copies of the
same deck. The pusher now logs ids (TASTE #72); this script recovers the ones sent
BEFORE that fix, and stays useful for any push made outside the pipeline.

🔴 It NEVER deletes a message it has not positively identified as one of OUR OWN
study-page documents. Identification is by forwarding the message to the private chat
and reading it back: it must be a document whose filename ends in -STUDY.html. Anything
else - Sky's messages, photos, text, other files - is left completely alone.
For each deck it keeps the NEWEST copy and lists the older ones.
"""
import sys, os, json, time, urllib.request, urllib.parse, re

BASE = os.path.expanduser("~/Desktop/antigravity/claude/school lectures")
env = {}
for line in open(os.path.join(BASE, ".telegram_env"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
API = f"https://api.telegram.org/bot{env['TELEGRAM_TOKEN']}"

TOPICS = {"school": ("TELEGRAM_GROUP", "TOPIC_SCHOOL"), "tech": ("TELEGRAM_GROUP", "TOPIC_TECH"),
          "coach": ("TELEGRAM_GROUP", "TOPIC_COACH"), "content": ("TELEGRAM_GROUP", "TOPIC_CONTENT")}

def call(method, **params):
    data = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None}).encode()
    try:
        with urllib.request.urlopen(f"{API}/{method}", data=data, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return json.load(e)
    except Exception as e:
        return {"ok": False, "description": str(e)}

def main():
    args = sys.argv[1:]
    do_delete = "--delete" in args
    topic = args[args.index("-t") + 1] if "-t" in args else "school"
    depth = int(args[args.index("--depth") + 1]) if "--depth" in args else 120
    gvar, tvar = TOPICS[topic]
    chat, thread = env[gvar], env[tvar]

    # Anchor: send a probe so we know the current message_id, then remove it.
    probe = call("sendMessage", chat_id=chat, message_thread_id=thread, text=".")
    if not probe.get("ok"):
        sys.exit("could not anchor: " + probe.get("description", "?"))
    top = probe["result"]["message_id"]
    call("deleteMessage", chat_id=chat, message_id=top)

    print(f"scanning back {depth} ids from {top} in {topic} ...\n")
    found = []          # (message_id, filename)
    for mid in range(top - 1, top - 1 - depth, -1):
        # Forward to the private chat purely to READ it, then remove that copy.
        f = call("forwardMessage", chat_id=env["TELEGRAM_CHAT"], from_chat_id=chat, message_id=mid)
        if not f.get("ok"):
            continue
        msg = f["result"]
        call("deleteMessage", chat_id=env["TELEGRAM_CHAT"], message_id=msg["message_id"])
        doc = msg.get("document")
        if not doc:
            continue
        name = doc.get("file_name", "")
        if name.endswith("-STUDY.html"):
            found.append((mid, name))
        time.sleep(0.12)

    if not found:
        print("no study pages found in that range."); return

    # newest id per deck wins
    newest = {}
    for mid, name in found:
        newest[name] = max(newest.get(name, 0), mid)

    stale = sorted([(m, n) for m, n in found if m != newest[n]])
    print(f"{len(found)} study-page messages found · {len(newest)} decks\n")
    for name in sorted(newest):
        olds = [m for m, n in found if n == name and m != newest[name]]
        print(f"  {name:26s} KEEP {newest[name]}   delete {sorted(olds) if olds else '-'}")

    if not stale:
        print("\nnothing superseded — already clean."); return
    if not do_delete:
        print(f"\nDRY RUN — {len(stale)} would be deleted. Re-run with --delete to do it.")
        return
    ok = 0
    for mid, name in stale:
        r = call("deleteMessage", chat_id=chat, message_id=mid)
        if r.get("ok"): ok += 1
        else: print(f"  ! {mid} {name}: {r.get('description')}")
        time.sleep(0.12)
    print(f"\ndeleted {ok}/{len(stale)} superseded copies.")

main()
