#!/usr/bin/env python3
"""make_prompt.py [--slides] <pdf> "<real chapter/lecture title>" <first> <last> [outfile]

Build a ready-to-paste Gemini prompt that CARRIES THE REAL PAGE TEXT.

Why this exists: Gemini's file-upload path dies after a while (TASTE #32) and an
upload that silently drops produces confident, fabricated slides (TASTE #30).
If the deck has a text layer, we don't need the upload at all - we paste the
actual text of the pages, so Gemini explains the real page or nothing.

--slides  = the source is a LECTURE DECK, not a book chapter (TASTE #27).
            Says SLIDE N instead of PAGE N, and tells Gemini to also look at the
            slide image in the attached PDF - a deck's teaching is half picture,
            so "use ONLY this text" would throw the x-rays away.

Sky opens the file, Cmd+A, Cmd+C, pastes into Gemini. No attachment needed
(book chapters); one PDF attached once per lecture chat for decks (TASTE #34).
"""
import re, subprocess, sys

HEADER = """this is {deck}. i am pasting you the REAL TEXT of pages {a} to {b}, straight from the pdf. each page is marked with ----- PAGE N -----. use ONLY this text. do not use outside knowledge, do not invent anything. do not assume every page is about the same disease - explain what is actually written on each page.

explain in MYANMAR language. tell me buzz words important points. high yield points. commonly asked in exam area stuffs. (explain in Myanmar). write Highlight: or Exam common idea: like that at the end of each page if important, so i know which one to focus and memorize cuz i cannot memorize everything. explain well with background core idea, use linking flow method so i understand and perform the best in mcq focused exam. (explain in myanmar).

FORMAT RULE: start every block with a short English title and the page number in brackets, exactly like this -- Acute Epididymitis (Page {a}). if one explanation covers two pages write: Prostatitis Classification (Pages {a}, {a2}). never skip the bracket, and never invent a number i did not give you. use the SAME page numbers as the ----- PAGE N ----- markers.

HERE IS THE TEXT:
"""

SLIDE_HEADER = """this is the lecture {deck}. i am pasting you the REAL TEXT of slides {a} to {b}, straight from the pdf i attached in this chat. each slide is marked with ----- SLIDE N -----. explain what is actually on each slide - the text below plus the picture on that slide in the pdf. do not invent anything and do not assume every slide is about the same topic.

explain in MYANMAR language. tell me buzz words important points. high yield points. commonly asked in exam area stuffs. (explain in Myanmar). write Highlight: or Exam common idea: like that at the end of each slide if important, so i know which one to focus and memorize cuz i cannot memorize everything. explain well with background core idea, use linking flow method so i understand and perform the best in mcq focused exam. (explain in myanmar).

FORMAT RULE: start every block with a short English title and the slide number in brackets, exactly like this -- Pulmonary Oedema (Slide {a}). if one explanation covers two slides write: Cardiac Chambers (Slides {a}, {a2}). never skip the bracket, and never invent a number i did not give you. use the SAME slide numbers as the ----- SLIDE N ----- markers.

HERE IS THE TEXT:
"""

def page_text(pdf, p):
    out = subprocess.run(
        ["gs","-q","-dNOPAUSE","-dBATCH",f"-dFirstPage={p}",f"-dLastPage={p}",
         "-sDEVICE=txtwrite","-o","-",pdf],
        capture_output=True).stdout.decode("utf-8","ignore")
    keep=[]
    for line in out.split("\n"):
        l=" ".join(line.split())
        if not l: continue
        if re.fullmatch(r"\d{1,3}", l): continue              # bare page number
        if re.match(r"^\d{1,3} CHaPTER", l, re.I): continue   # running head
        if re.fullmatch(r"[A-Za-z’'\- ]+ \d{3}", l): continue # running head + page
        keep.append(l)
    return "\n".join(keep)

def main():
    argv = sys.argv[1:]
    slides = "--slides" in argv
    if slides: argv.remove("--slides")
    pdf, deck, a, b = argv[0], argv[1], int(argv[2]), int(argv[3])
    # TASTE #46: the title must be the source's OWN title, not the filename. Check the
    # running head (gs -sDEVICE=txtwrite) before you pass it - `urinary tract infection.pdf`
    # is really "Chapter 6: Infections and inflammatory conditions", and UTI is one section.
    out = argv[4] if len(argv) > 4 else f"raw/{deck}_prompt_{a}-{b}.txt"
    word = "SLIDE" if slides else "PAGE"
    # An image-only slide extracts to nothing. Left blank, Gemini silently skips it -
    # 29 of CVS's 116 slides are pure radiographs. Say so, so it reads the picture.
    NOTEXT = "(this slide has NO text - it is a picture. look at this slide in the pdf i attached and explain the image itself: what it shows, what to look for, what diagnosis it points to.)"
    def blk(p):
        t = page_text(pdf, p).strip()
        return f"\n----- {word} {p} -----\n{t if t else NOTEXT}\n"
    body = "".join(blk(p) for p in range(a,b+1))
    text = (SLIDE_HEADER if slides else HEADER).format(deck=deck, a=a, b=b, a2=a+1) + body + \
           f"\nTHAT IS THE END OF {word}S {a} TO {b}. now write the Myanmar explanation for every {word.lower()}, in order, using the bracket format i asked for.\n"
    open(out,"w",encoding="utf-8").write(text)
    print(f"{out}  ({len(text):,} chars, {word.lower()}s {a}-{b})")

if __name__ == "__main__":
    main()
