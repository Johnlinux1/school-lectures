#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pptx_text.py — dump the real text of a .pptx, slide by slide.

    python3 tools/pptx_text.py "~/Downloads/cardiac-stream/5. Valve surgery.pptx"
    python3 tools/pptx_text.py <file> --range 1-10

WHY THIS EXISTS (Aug 24): Sky forwarded 22 cardiac/vascular decks from his phone and
went out. Normally HE feeds the PDF to Gemini and Gemini writes the Myanmar. With him
away, Claude writes it instead — and Claude must write from the SLIDES' OWN WORDS, not
from memory. CLAUDE.md failure #5: "an agent answered from memory and was wrong."

Reads ppt/slides/slideN.xml straight out of the zip. No dependencies, no LibreOffice.
Legacy .ppt is NOT supported here (binary format) - use the LibreOffice-made PDF for those.
"""
import re, sys, zipfile, os, html

A_T = re.compile(r'<a:t>(.*?)</a:t>', re.S)
P_END = re.compile(r'</a:p>')

def slide_text(xml):
    """Text of one slide, one line per <a:p> paragraph, in document order."""
    lines, buf = [], []
    for tok in re.split(r'(</a:p>)', xml):
        if tok == '</a:p>':
            s = "".join(buf).strip()
            if s: lines.append(html.unescape(s))
            buf = []
        else:
            buf += A_T.findall(tok)
    return lines

def deck_slides(path):
    z = zipfile.ZipFile(path)
    names = [n for n in z.namelist() if re.match(r'ppt/slides/slide\d+\.xml$', n)]
    names.sort(key=lambda n: int(re.search(r'(\d+)', n).group(1)))
    out = []
    for n in names:
        out.append(slide_text(z.read(n).decode("utf-8", "replace")))
    return out

def main():
    path = os.path.expanduser(sys.argv[1])
    lo = hi = None
    if "--range" in sys.argv:
        r = sys.argv[sys.argv.index("--range") + 1]
        lo, hi = (int(x) for x in r.split("-")) if "-" in r else (int(r), int(r))
    slides = deck_slides(path)
    print(f"# {os.path.basename(path)} — {len(slides)} slides\n")
    for i, lines in enumerate(slides, 1):
        if lo and not (lo <= i <= hi): continue
        print(f"─── SLIDE {i} " + "─" * 50)
        print("\n".join(lines) if lines else "(no text — image-only slide)")
        print()

if __name__ == "__main__":
    main()
