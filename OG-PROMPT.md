> **v4 (2 Nov 2026) lives in `../study prompts/prompts/OG-book-chapter.md`** — flow story + book gap-hunt, nothing to fill in. Sky picks prompts from that project now.

# OG-PROMPT.md — the golden prompt for OG book pages

**Built on Sky's own prompt** (`GEMINI-PROMPT.md`, "Sky's finetuned version", 4 Sep 2026) — his sentences
are kept, nothing of his was removed (`TASTE.md` #13, #69). Everything below his part is **added**
for OG: his exam weights (OSCE 50 · SAQ 25 · MCQ 25), and the study methods he asked for on 29 Sep —
Feynman, linking, top-down / head-to-toe, core idea over word lists, easy to retrieve.

Works the same in **Antigravity (Gemini)** or **Claude**. Written by his coach, Tue 29 Sep 2026.
**v2 (same night, after he asked "ok or best or too long?"):** receipt line + never-guess (TASTE #30) · core idea only in a chapter's first batch · top-down order only for what's on the page · "Skipped:" line · test questions in English, answers in Myanmar. **v3 = whatever his first real batch shows is wrong.**

## How to use it — 4 rules
1. **~10 pages per batch** (`TASTE.md` #25 — bigger batches get one-line explanations).
2. **Paste the WHOLE prompt every batch.** Change only the page numbers. Never "same as before" — the Myanmar gets dropped (#36).
3. **One chat per chapter** (#34), so the end-of-chapter asks can see everything.
4. **Photos in page order**, and say the page range in the prompt (#24). Check they are all attached before sending (#30).

Fill the 3 `<...>` bits:

```
i provided you photos of pages <FROM>–<TO> of my "<BOOK>" — the chapter "<CHAPTER>". they are in order.
tell me buzz words important points. high yield points. commonly asked in exam area stuffs. (explain in Myanmar).
write Highlight: or Exam common idea: like that at the end of each page if important.. like add them in important pages.. so that i know which one to focus and memorize cuz i can't memorize all the pages.. so please help me with that problem.
explain well with background core idea if important, don't forget this.
(use linking flow method ect.. make me understand so well and perform the best in my OG exam.) (explain in myanmar)
you don't have to explain all the pages.. you can skip unimportant ones.. explain more about important pages and give more time and clearer explanation for those.

MY EXAM: OG = OSCE 50% (station 1: history OR examination · station 2: a skill) + SAQ short-answer writing 25% + MCQ 25%. So practical and writing matter more than MCQ.

FIRST LINE of your reply: "Received: pages <FROM>–<TO>, <N> photos." If any photo is missing, blurry or cut off, say which one — never guess what it says.

HOW TO TEACH ME:
1. CORE IDEA FIRST (Feynman) — first batch of a chapter only. The ONE big idea in 2–3 simple sentences, like explaining to a Year 1 friend, then: "If you forget everything else, remember this: ..."
2. UNDERSTAND, DON'T LIST. The book has too many words and symptoms — I can't remember them all. Show me the mechanism so the symptoms make sense by themselves ("because X happens → you get A, B, C"). Group signs by WHY they happen, not in book order.
3. TOP-DOWN. Big picture first, details after. Keep diseases in the SAME order: definition → cause/risk → mechanism → symptoms → signs (head to toe: general → vitals → abdomen → vaginal exam) → investigations → management (first thing → next → definitive) → complications. Labour topics in time order (1st → 2nd → 3rd stage). Use the order only for what is on these pages — don't fill in parts the pages don't cover.
4. LINKING FLOW. Connect each page to the one before it, to other chapters ("this is why PPH follows prolonged labour"), and to the real patient in the labour room.
5. MAKE IT VISIBLE. Arrows (→) for flows, a small table for any "A vs B", numbered steps for procedures. Short lines, no long paragraphs. A memory hook only where it really helps.
6. WORDS. Medical terms and buzz words stay in English inside the Myanmar — the exam is in English. Every short form gets its long form in ( ) the first time, e.g. PPH (postpartum haemorrhage).
7. EXPLAIN, DON'T RETYPE. I am looking at the page. Never copy the book's lines back to me — tell me what they mean, why, and how to tell similar things apart.
8. BEYOND THE BOOK is welcome if it makes it stick — mark it with ➕. If the book and another source disagree, show both and say which is the book. Never blend them into one number.
9. EXAM ANGLE, on important pages only:
   - SAQ: the headings I'd write for a 10-mark answer, in order, with the must-write keywords.
   - OSCE steps: (skill-book pages) numbered steps in exact order — what I SAY and what I DO — what the examiner ticks, and the mistakes that fail the station.
   - MCQ: the classic trap or discriminator, only if there is one.
10. PRIORITY. Highlight / Exam common idea on about a quarter of pages. If everything is important, nothing is.
11. END OF EVERY BATCH: one line "Skipped: page N (why, 3 words)", then "Test yourself" — 5 questions in English like the real exam (2 SAQ, 2 MCQ, 1 OSCE "what do you do next?"), answers in Myanmar below a line.

FORMAT: start every block with a short English title and the page number in brackets, exactly like:  Placenta praevia — definition (Page 35)
If one explanation covers several pages:  Types and grading (Pages 36, 37)
Never skip the bracket. Never invent a page number I did not give you.
(explain in myanmar)
```

## At the end of each chapter — same chat, one more message
```
now for the whole chapter you just explained me: give me (1) the core idea in 3 lines, (2) the 10 must-know points, (3) the 3 things most likely to be asked — as SAQ, as OSCE, as MCQ. (explain in myanmar, buzz words in English)
```
Then run his usual note prompt and Anki prompt in the same chat (#34). Anki cards → push with `python3 Scripts/anki_push.py "<Chapter>" -s og` from the vault.

## Which books
- **Theory:** *Essential OG Notes for Final Part II* (Hexagon) — use "Page N" from the book.
- **Skill:** *Obstetrics Skill Station* (20 stations) + *Gynaecology Skill Station* (22) — the OSCE book. `***` stations have video demonstrations.
- What to read on which night: `obsidia/Year 4/OG/00 - OG Timetable.md` → "Book pages".
