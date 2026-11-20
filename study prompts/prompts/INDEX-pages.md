# Book index — master (Claude sends it into the SAME Gemini chat after STEP 1/ANKI)

**Use for:** books whose contents page gives only chapter titles (the Child theory book: 16 chapters,
400+ pages, no sub-topic page numbers). Every studied batch adds its headings to
`../index/<book>.tsv` via `../book-index.py add`, so over the term Claude builds the full map.
Sky never types this — in auto mode Claude sends it (`gemini ask`). He can also paste it by hand.
**Version:** v1 · 20 Nov 2026 — he asked: "note down the subtitles and their pages… so when I want
to search about something you can help me."

```
INDEX — now make a PAGE INDEX of ONLY the book photos I sent in THIS chat. This is for my own search later, so be exact and boring. No explanation, no Myanmar, no emoji.

Read each photo top to bottom. Use the PRINTED book page number on the page (not the photo number). If a page number is cut off or unreadable, work it out from the pages next to it and add (?) after the number; if you cannot, write p ?.

Write ONE line per item, in page order, exactly in this form:
p <page> | <TYPE> | <text>

TYPE is one of:
H1 = chapter or main topic title
H2 = sub-heading
H3 = sub-sub-heading
TABLE = a table: its title or what it shows
FIG = a figure, photo, diagram or chart: its caption or what it shows
BOX = a box, algorithm, flowchart or "key points" box: its title
KEY = up to 8 exam keywords on that page that are NOT already in a heading (drug names, scores, signs, cut-offs), separated by ;

Rules:
- Headings EXACTLY as printed in the book (same words and spelling; fix only ALL CAPS to normal case). Never invent a heading or merge two.
- Every heading, table, figure and box on every photo — miss nothing. A heading that continues from the page before is not repeated.
- One KEY line per page at most.
- Put the whole list between a line INDEX-START and a line INDEX-END, inside one code block, and write nothing else.
```
