#!/usr/bin/env python3
"""test-to-obsidia.py — checks the NOTES (the output), not the code. Exit 0 = all good.
Runs on every saved chat in study prompts/anki/raw/*.chat.json, writing to a temp vault."""
import sys, re, json, shutil, tempfile, pathlib, importlib.util
HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("t2o", HERE / "to-obsidia.py"); t2o = importlib.util.module_from_spec(spec); spec.loader.exec_module(t2o)
RAW = t2o.SP / "anki" / "raw"
fails, checks = [], 0
def check(ok, what):
    global checks; checks += 1
    if not ok: fails.append(what)

tmp = pathlib.Path(tempfile.mkdtemp()); (tmp / "Year 4").mkdir()
t2o.VAULT = tmp
chats = sorted(RAW.glob("*.chat.json"))
check(len(chats) > 0, "no saved chats to test")
for cj in chats:
    name = cj.name[:-len(".chat.json")]
    chat = json.loads(cj.read_text())
    f = t2o.write_note(name, chat, "child")
    s = f.read_text()
    check(s.count(t2o.START) == 1 and s.count(t2o.END) == 1, name + ": markers not exactly once")
    m = t2o.read_meta(f)
    check(m.get("topic") and m.get("chat", "").startswith("https://gemini.google.com/app/"), name + ": frontmatter unreadable")
    check("#separator:Pipe" not in s and "INDEX-START" not in s, name + ": ANKI/INDEX turn leaked into the note")
    check("🔴 LANGUAGE" not in s, name + ": the long study prompt leaked into the note")
    n_rep = sum(t["who"] == "gemini" for t in t2o.keep_turns(chat["turns"]))
    check(s.count("\n---\n") >= n_rep - 1, name + ": a reply is missing")
    check(len(s) > 5000, name + ": note suspiciously short")
    # every Markdown table has the same number of columns on every row
    for tbl in re.findall(r"(?:^\|.*\|\n)+", s, re.M):
        widths = {len(re.findall(r"(?<!\\)\|", r)) for r in tbl.strip().split("\n")}
        check(len(widths) == 1, name + ": ragged table: " + tbl.split("\n")[0][:60])
    check(not re.search(r"\*\*\s+\*\*|\*\*\*\*", s), name + ": empty bold")
    # his notes survive a rerun
    f.write_text(s + "my own line 123\n")
    t2o.write_note(name, chat, "child")
    check("my own line 123" in f.read_text(), name + ": rerun ate his notes")
    check(f.read_text().count(t2o.START) == 1, name + ": rerun duplicated the block")
hub = tmp / "Year 4" / "Child" / "00 - Child Gemini Notes.md"
hs = hub.read_text() if hub.exists() else ""
check(all(("Gemini/%s\\|" % c.name[:-len(".chat.json")]) in hs for c in chats), "hub misses a note")
shutil.rmtree(tmp)
for x in fails: print("❌", x)
print("%s %d checks, %d failed" % ("✅" if not fails else "❌", checks, len(fails)))
sys.exit(1 if fails else 0)
