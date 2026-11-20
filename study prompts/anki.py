#!/usr/bin/env python3
"""anki.py — Gemini's ANKI reply -> import files -> straight into Anki (AnkiConnect).

  anki.py save NAME REPLY.txt      write anki/NAME.basic.txt + anki/NAME.cloze.txt (Anki import format)
  anki.py push NAME                add them to Anki via AnkiConnect (localhost:8765); duplicates skipped
  anki.py check                    is Anki open with AnkiConnect?

Reply format = prompts/ANKI-cards.md (two pipe blocks with #notetype / #deck headers).
Safe to run twice: Anki refuses duplicate fronts in a deck, and we ask canAddNotes first.
"""
__version__ = "1.0"

import re, sys, json, pathlib, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "anki"
URL = "http://127.0.0.1:8765"


def parse(text):
    """-> {'Basic': [(f1, f2, tags)], 'Cloze': [...]}, deck"""
    cards = {"Basic": [], "Cloze": []}
    deck, kind = None, None
    for ln in text.splitlines():
        s = ln.strip()
        m = re.match(r"#notetype:\s*(\w+)", s, re.I)
        if m:
            kind = "Cloze" if m.group(1).lower().startswith("cloze") else "Basic"; continue
        m = re.match(r"#deck:\s*(.+)", s, re.I)
        if m:
            deck = deck or m.group(1).strip(); continue
        if s.startswith("#") or "|" not in s or kind is None:
            continue
        if s in ("Front|Back|tags", "Text|Back Extra|tags"):
            continue
        parts = s.split("|")
        if len(parts) < 2:
            continue
        f1, f2 = parts[0].strip(), parts[1].strip()
        tags = " ".join(parts[2:]).strip() if len(parts) > 2 else ""
        if not f1 or (kind == "Cloze" and "{{c" not in f1):
            continue
        cards[kind].append((f1, f2, tags))
    return cards, deck


def header(kind, deck):
    return "#separator:Pipe\n#html:true\n#notetype:%s\n#deck:%s\n#tags column:3\n" % (kind, deck)


def cmd_save(name, reply):
    cards, deck = parse(pathlib.Path(reply).read_text())
    deck = "Child::" + name.replace("_", " ").title()  # predictable, not Gemini's guess
    if not (cards["Basic"] or cards["Cloze"]):
        sys.exit("ERROR: no cards found in %s" % reply)
    OUT.mkdir(exist_ok=True)
    for kind in ("Basic", "Cloze"):
        f = OUT / ("%s.%s.txt" % (name, kind.lower()))
        f.write_text(header(kind, deck) + "".join("%s|%s|%s\n" % c for c in cards[kind]))
    print("saved %d basic + %d cloze -> anki/%s.*.txt  deck %s" % (len(cards["Basic"]), len(cards["Cloze"]), name, deck))


def ac(action, **params):
    req = urllib.request.Request(URL, json.dumps({"action": action, "version": 6, "params": params}).encode())
    r = json.load(urllib.request.urlopen(req, timeout=30))
    if r.get("error"):
        raise RuntimeError("%s: %s" % (action, r["error"]))
    return r["result"]


def cmd_check():
    try:
        print("AnkiConnect", ac("version"), "· decks:", len(ac("deckNames")))
        return True
    except Exception as e:
        print("Anki not reachable (%s) — open Anki on the Mac; AnkiConnect add-on 2055492159 must be installed" % e.__class__.__name__)
        return False


def cmd_push(name):
    if not cmd_check():
        sys.exit(2)
    notes = []
    for kind in ("Basic", "Cloze"):
        f = OUT / ("%s.%s.txt" % (name, kind.lower()))
        if not f.exists():
            continue
        txt = f.read_text()
        deck = re.search(r"#deck:(.+)", txt).group(1).strip()
        cards, _ = parse(txt)
        fields = ("Front", "Back") if kind == "Basic" else ("Text", "Back Extra")
        for f1, f2, tags in cards[kind]:
            notes.append({"deckName": deck, "modelName": kind, "fields": {fields[0]: f1, fields[1]: f2},
                          "tags": tags.split() + ["gemini"], "options": {"allowDuplicate": False, "duplicateScope": "deck"}})
    if not notes:
        sys.exit("ERROR: nothing saved for %s — run save first" % name)
    for d in {n["deckName"] for n in notes}:
        ac("createDeck", deck=d)
    ok = ac("canAddNotes", notes=notes)
    fresh = [n for n, can in zip(notes, ok) if can]
    ids = ac("addNotes", notes=fresh) if fresh else []
    added = len([i for i in ids if i])
    print("Anki: added %d, skipped %d already there (or invalid), of %d" % (added, len(notes) - added, len(notes)))
    try:
        ac("sync"); print("Anki: synced")
    except Exception as e:
        print("Anki: sync skipped (%s)" % e)


def main():
    a = sys.argv[1:]
    if a[:1] == ["save"] and len(a) == 3: cmd_save(a[1], a[2])
    elif a[:1] == ["push"] and len(a) == 2: cmd_push(a[1])
    elif a[:1] == ["check"]: sys.exit(0 if cmd_check() else 2)
    else: print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
