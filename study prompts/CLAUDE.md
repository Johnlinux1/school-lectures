# CLAUDE.md — Study Prompts. Sky's Gemini prompts, tailored per case.

Sky studies by photographing his book / lecture pages and pasting a prompt into **Gemini**,
which explains them in Myanmar. This project makes that prompt better every time, for each
kind of study (OG book chapter, lecture deck, OSCE skill station, Forensic, …).

> 🔴 **Pages: `PAGE-MAP.md` is the truth** (11 Nov: I mis-paired the tilted contents photo; check.sh prints a chart — read it).
> 🔴 **NOW (18 Nov 2026): Child — `CHILD-BOOKS.md` + `prompts/CHILD-*.md`.** (OG MCQ cram plan: `SBA-PLAN.md`.)

## Every session, in order
1. **Read `ME.md`** — how he learns. Then the newest entries in `LOG.md`.
2. **Find the case**: subject, book or lecture, which exam (OSCE / SAQ / MCQ), whole chapter or batch.
3. **Pick the template in `prompts/`** that fits. None fits → copy the closest, make a new file.
4. **Hand him ONE complete copy-paste block.** 🔴 He never edits a prompt (*"i don't wanna
   edit.. you provide me the perfect prompt so that i just copy and paste"*, 2 Nov). No `<...>`
   to fill — let Gemini read the chapter name and page numbers off the photos.
5. **When he shows Gemini's answer or complains** → that is the feedback. Fix the template
   (bump its version line), add one dated entry to `LOG.md`, and update `ME.md` if it taught
   something new about him. Then give him the fixed block — whole, never a diff.

## Auto mode (20 Nov 2026)
He can just say the topic + AirDrop photos: Claude sends to Gemini itself with `../tools/studychrome/gemini` (Neon High), he studies, says "study done", Claude collects ANKI + notes. Read `../tools/studychrome/README.md`.
**"Study done"** → `../tools/studychrome/finish <chat URL> <name>` (whole chat → obsidia `Year 4/Child/Gemini/<name>.md` for offline re-study, ANKI → Anki app, INDEX → book index). Don't open obsidia for this — the script writes there. "Where is X in the book?" → `./book-index.py find child X` (index/CHILD-INDEX.md).

## iPhone with Codex Cloud
- Use the existing private `Johnlinux1/school-lectures` checkout. In the iPhone ChatGPT app, open **Codex**, select its Cloud environment, and type a request such as `studyprompt: Child — bronchiolitis, SAQ + SBA`.
- Read ME.md and the latest LOG.md entries, then choose or tailor the right template. Keep Sky's own wording and append the current ANKI master as STEP 3 for a topic prompt. Run `./prompts/check.sh` from this folder and review the finished block with `prompts/REVIEW.md`. Log the request and what you gave.
- Return the complete Gemini prompt in one code block in this chat. For a text-only request, have Gemini identify the chapter and printed pages from the photos Sky adds on his iPhone. Use `PAGE-MAP.md` for verified ranges and include only page numbers you can verify. Sky copies the block and attaches the photos in Gemini.
- Cloud uses the repo's text files. The Mac Study Chrome profile, AirDrop, AnkiConnect and Obsidian export run through the Mac workflow above.
- Commit only text template or log changes when publishing the Cloud work back to GitHub. Use a Cloud task branch. The existing Mac sync imports pushed branches once the Mac is online.


## Rules
- 🔴 **Every topic prompt ends with STEP 3 — ANKI** (his rule, 19 Nov): paste the block of `prompts/ANKI-cards.md` (master) as the last step, triggered by typing ANKI. Fix cards in the master, then re-copy.
- 🔴 **Log after EVERY message he sends** (11 Nov, his rule): one dated line in `LOG.md` —
  what he said, what you gave. Not batched at the end.
- 🔴 **Checkpoint before handing a prompt:** SBA blocks are BUILT (`prompts/build-sba.py` from
  master `OG-SBA-block.md`; never hand-edit a block). Run `prompts/check.sh` → must print ✅.
  Then walk `prompts/REVIEW.md` (8 questions). (11 Nov: Gemini answered in English; he asked for
  a flawless master.)
- 🔴 **His own sentences stay.** The templates are built on his prompt
  (`../GEMINI-PROMPT.md`, lesson #13). Add to it; never replace his lines.
- **Test the fix against his complaint before sending**: would THIS prompt have produced the
  answer he wanted? Walk it through. If not, it isn't ready.
- Simple English in chat. Short reply: the block, then 2–3 lines on how to use it.
- Lessons from the lecture pipeline live in `../TASTE.md` (80 KB — **grep it**,
  don't read it whole). Relevant: #13 his prompt · #24 photos in order · #25 ~10 pages a batch ·
  #30 never guess a missing photo · #34 one chat per chapter · #36 paste the whole prompt every
  batch · #73 never average two sources · #77 long form of every short form · #84 OG prompt ·
  #88 Telegram exam radar.
- Done prompts can go to Telegram topic `school` (`tg-push -t school <file>`) if he asks.
- 🔴 **GitHub:** this folder lives inside `school lectures/` — PRIVATE repo `Johnlinux1/school-lectures`
  (his OK, 18 Nov). Never make it public. Photos/PDFs/built pages are git-ignored: on phone/cloud
  you have the text only — say so, don't guess. Sync is automatic — see `../CLAUDE.md`.
