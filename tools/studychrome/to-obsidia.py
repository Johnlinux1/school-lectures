#!/usr/bin/env python3
"""to-obsidia.py — a finished Gemini study chat -> a note in his Obsidian vault, readable offline.

  to-obsidia.py NAME CHAT.json [BOOK]    write obsidia/Year 4/<Subject>/Gemini/NAME.md + rebuild the hub

CHAT.json comes from `gemini chat URL OUT.json` (kept in study prompts/anki/raw/NAME.chat.json).
Keeps: Gemini's explanations and every message he typed (go, MISSED:, questions).
Drops: the ANKI / INDEX / continue turns (those already live in Anki and the book index) and the long
study prompt itself (it lives in study prompts/prompts/).
Safe to run twice: only the part between %% gemini:start %% and %% gemini:end %% is rewritten; his own
notes under it stay.
"""
__version__ = "1.0"

import re, sys, json, csv, datetime, pathlib

HERE = pathlib.Path(__file__).resolve().parent
SL = HERE.parent.parent                      # school lectures/
SP = SL / "study prompts"
VAULT = SL / "obsidia"                       # symlink to the iCloud vault
START, END = "%% gemini:start — made by school lectures/tools/studychrome/to-obsidia.py, rewritten on every run %%", "%% gemini:end %%"
SKIP_ASKS = ("INDEX — now make", "Now make ANKI CARDS")
SUBJECT = {"child": "Child"}                 # book -> Year 4 folder


def subject_of(book):
    return SUBJECT.get(book, book.title())


def keep_turns(turns):
    """drop the machine follow-ups (ANKI, INDEX, continue) and Gemini's answer to each"""
    out, skip = [], False
    for t in turns:
        if t["who"] == "me":
            txt = t["text"].strip()
            skip = txt.startswith(SKIP_ASKS) or txt.lower() == "continue"
            if not skip:
                out.append(t)
        elif not skip:
            out.append(t)
    return out


def topic_of(turns, name):
    for t in turns:
        if t["who"] == "gemini":
            m = re.match(r"\**Received:?\**\s*(.+?)(\s+—|\s+-\s|,\s*pages|\n|$)", t["md"])
            if m:
                return m.group(1).strip(" *")
    return name.replace("_", " ").title()


def pages_of(url, book):
    f = SP / "index" / ("%s.tsv" % book)
    if not f.exists():
        return "", ""
    rows = [r for r in csv.DictReader(f.open(), delimiter="\t") if r.get("chat", "").split("?")[0] == url]
    nums = sorted({int(r["page"]) for r in rows if r["page"].isdigit()})
    runs, start = [], None
    for i, n in enumerate(nums):           # 101,102,376..384 -> "101–102, 376–384"
        if start is None:
            start = n
        if i + 1 == len(nums) or nums[i + 1] != n + 1:
            runs.append(str(start) if start == n else "%d–%d" % (start, n))
            start = None
    added = min((r["added"] for r in rows if r.get("added")), default="")
    return ", ".join(runs), added


def cards_of(name):
    n, deck = 0, ""
    for kind in ("basic", "cloze"):
        f = SP / "anki" / ("%s.%s.txt" % (name, kind))
        if f.exists():
            for ln in f.read_text().splitlines():
                if ln.startswith("#deck:"):
                    deck = ln[6:].strip()
                elif ln and not ln.startswith("#"):
                    n += 1
    return n, deck


def me_block(t):
    txt, imgs = t["text"].strip(), t.get("images", 0)
    pics = ("📷 %d photo%s" % (imgs, "" if imgs == 1 else "s")) if imgs else ""
    if len(txt) > 600:                     # the study prompt itself
        return "> [!info] Me — %s + the study prompt" % (pics or "no photos")
    body = "\n".join("> " + l for l in txt.splitlines()) if txt else ""
    head = "> [!question] Me" + (" — " + pics if pics else "")
    return head + ("\n" + body if body else "")


def build(name, chat, book):
    turns = keep_turns(chat["turns"])
    topic = topic_of(turns, name)
    pages, added = pages_of(chat["url"], book)
    n, deck = cards_of(name)
    day = added or datetime.date.today().isoformat()
    meta = {"topic": topic, "subject": subject_of(book), "studied": day, "pages": pages,
            "anki": deck, "cards": n, "chat": chat["url"]}
    lines = ["# " + topic, "",
             "> [!summary] %s · studied %s" % (subject_of(book), day)]
    if pages:
        lines.append("> 📚 Book pages: **%s** — find a heading: `study prompts/book-index.py find %s <word>`" % (pages, book))
    if n:
        lines.append("> 🃏 Anki: **%s** — %d cards" % (deck, n))
    lines += ["> 🌐 [Gemini chat](%s) (needs internet — everything below is offline)" % chat["url"], ""]
    for t in turns:
        if t["who"] == "me":
            lines += [me_block(t), ""]
        else:
            lines += [t["md"], "", "---", ""]
    return meta, "\n".join(lines).rstrip("-\n ") + "\n"


def frontmatter(meta):
    out = ["---"]
    for k, v in meta.items():
        out.append("%s: %s" % (k, json.dumps(v, ensure_ascii=False)))
    out += ["tags: [gemini, %s]" % meta["subject"].lower(), "---", ""]
    return "\n".join(out)


def read_meta(f):
    m = re.match(r"---\n(.*?)\n---\n", f.read_text(), re.S)
    meta = {}
    for ln in (m.group(1).splitlines() if m else []):
        k, _, v = ln.partition(": ")
        try:
            meta[k] = json.loads(v)
        except Exception:
            meta[k] = v
    return meta


def write_note(name, chat, book):
    meta, body = build(name, chat, book)
    folder = VAULT / "Year 4" / meta["subject"] / "Gemini"
    folder.mkdir(parents=True, exist_ok=True)
    f = folder / ("%s.md" % name)
    mine = "\n## ✍️ My notes\n\n"
    if f.exists():                          # keep everything he wrote below the generated block
        old = f.read_text()
        if END in old:
            mine = old.split(END, 1)[1]
    f.write_text(frontmatter(meta) + START + "\n\n" + body + "\n" + END + mine)
    print("note: %s (%d chars, %s)" % (f, f.stat().st_size, meta["topic"]))
    hub(meta["subject"])
    return f


def hub(subject):
    folder = VAULT / "Year 4" / subject / "Gemini"
    rows = []
    for f in sorted(folder.glob("*.md")):
        m = read_meta(f)
        rows.append((m.get("studied", ""), f.stem, m.get("topic", f.stem), m.get("pages", ""), m.get("cards", "")))
    rows.sort(reverse=True)
    h = VAULT / "Year 4" / subject / ("00 - %s Gemini Notes.md" % subject)
    gen = ["# %s — Gemini study notes" % subject, "",
           "Every chat I studied with Gemini, saved here so I can re-read it **offline** (no internet, no Gemini).",
           "Newest first. Made by `school lectures/tools/studychrome/finish` after \"study done\".", "",
           "| Studied | Topic | Book pages | Cards |", "| --- | --- | --- | --- |"]
    gen += ["| %s | [[Year 4/%s/Gemini/%s\\|%s]] | %s | %s |" % (d, subject, s, t.replace("|", "/"), p, c)
            for d, s, t, p, c in rows]
    mine = "\n"
    if h.exists() and END in h.read_text():
        mine = h.read_text().split(END, 1)[1]
    h.write_text(START + "\n" + "\n".join(gen) + "\n" + END + mine)
    print("hub:  %s (%d notes)" % (h, len(rows)))


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return
    if a[0] in ("-v", "--version"):
        print(__version__); return
    if len(a) < 2:
        sys.exit("usage: to-obsidia.py NAME CHAT.json [BOOK]")
    if not (VAULT / "Year 4").is_dir():
        sys.exit("ERROR: vault not found at %s" % VAULT)
    write_note(a[0], json.loads(pathlib.Path(a[1]).read_text()), a[2] if len(a) > 2 else "child")


if __name__ == "__main__":
    main()
