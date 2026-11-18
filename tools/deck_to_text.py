#!/usr/bin/env python3
"""
deck_to_text.py — flatten a deck's content JSON into a plain-text file.

    python3 tools/deck_to_text.py imaging-content/06-msk.json output/text/06-MSK.txt

Sky pastes the result into Gemini and asks it to explain — he follows Gemini's
Myanmar explanations more easily than anyone's (TASTE #78). So this file is the
INPUT to that: titles, what is on each slide, and the exam points, in the order
they appear, with the high-yield ones marked. No HTML, no images — plain text
that survives a copy-paste into a chat box.

Key slides are listed twice: once as an index at the top, once in place.
"""
import json, sys, os, re

src, out = sys.argv[1], sys.argv[2]
C = json.load(open(src, encoding="utf-8"))
S = C["slides"]
os.makedirs(os.path.dirname(out), exist_ok=True)

def clean(x):
    """Strip the **bold** markers — they are noise once this leaves the page."""
    return re.sub(r"\*\*(.+?)\*\*", r"\1", x)

order = sorted(S, key=lambda k: int(k))
keys = [k for k in order if S[k].get("key")]
L = []

L.append("=" * 70)
L.append(C["title"])
L.append(C.get("subtitle", ""))
L.append("=" * 70)
L.append("")
L.append("HOW TO USE THIS FILE")
L.append("Paste it into Gemini and ask it to explain the topics in Myanmar.")
L.append("Slides marked [KEY] are the high-yield ones — start there.")
L.append("")

if C.get("top"):
    L.append("-" * 70)
    L.append("IF YOU HAVE NO TIME, LEARN ONLY THESE")
    L.append("-" * 70)
    for i, t in enumerate(C["top"], 1):
        L.append("%2d. %s" % (i, clean(t)))
    L.append("")

L.append("-" * 70)
L.append("HIGH-YIELD SLIDE INDEX  (%d of %d slides)" % (len(keys), len(order)))
L.append("-" * 70)
for k in keys:
    L.append("  slide %-4s %s" % (k, clean(S[k].get("t", ""))))
L.append("")

L.append("-" * 70)
L.append("EVERY SLIDE, IN ORDER")
L.append("-" * 70)
L.append("")
for k in order:
    d = S[k]
    flag = "  [KEY]" if d.get("key") else ""
    L.append("### Slide %s — %s%s" % (k, clean(d.get("t", "")), flag))
    if d.get("core"):
        L.append("Core idea: " + clean(d["core"]))
    for p in d.get("points", []):
        L.append("  - " + clean(p))
    for h in d.get("high", []):
        L.append("  * EXAM POINT: " + clean(h))
    for t in d.get("trap", []):
        L.append("  ! TRAP: " + clean(t))
    L.append("")

if C.get("foot"):
    L.append("-" * 70)
    L.append(clean(C["foot"]))

text = "\n".join(L)
open(out, "w", encoding="utf-8").write(text)
print("wrote", out, "|", len(order), "slides,", len(keys), "key |",
      len(text), "chars,", os.path.getsize(out) // 1024, "KB")
