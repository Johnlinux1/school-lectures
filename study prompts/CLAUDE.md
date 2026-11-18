# CLAUDE.md — Study Prompts. Sky's Gemini prompts, tailored per case.

Sky studies by photographing his book / lecture pages and pasting a prompt into **Gemini**,
which explains them in Myanmar. This project makes that prompt better every time, for each
kind of study (OG book chapter, lecture deck, OSCE skill station, Forensic, …).

> 🔴 **Pages: `PAGE-MAP.md` is the truth** (11 Nov: I mis-paired the tilted contents photo; check.sh prints a chart — read it).
> 🔴 **NOW (11 Nov 2026): OG MCQ cram — read `SBA-PLAN.md` first.** It has the loop, status and blocks.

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

## Rules
- 🔴 **Log after EVERY message he sends** (11 Nov, his rule): one dated line in `LOG.md` —
  what he said, what you gave. Not batched at the end.
- 🔴 **Checkpoint before handing a prompt:** SBA blocks are BUILT (`prompts/build-sba.py` from
  master `OG-SBA-block.md`; never hand-edit a block). Run `prompts/check.sh` → must print ✅.
  Then walk `prompts/REVIEW.md` (8 questions). (11 Nov: Gemini answered in English; he asked for
  a flawless master.)
- 🔴 **His own sentences stay.** The templates are built on his prompt
  (`../school lectures/GEMINI-PROMPT.md`, lesson #13). Add to it; never replace his lines.
- **Test the fix against his complaint before sending**: would THIS prompt have produced the
  answer he wanted? Walk it through. If not, it isn't ready.
- Simple English in chat. Short reply: the block, then 2–3 lines on how to use it.
- Lessons from the lecture pipeline live in `../school lectures/TASTE.md` (80 KB — **grep it**,
  don't read it whole). Relevant: #13 his prompt · #24 photos in order · #25 ~10 pages a batch ·
  #30 never guess a missing photo · #34 one chat per chapter · #36 paste the whole prompt every
  batch · #73 never average two sources · #77 long form of every short form · #84 OG prompt ·
  #88 Telegram exam radar.
- Done prompts can go to Telegram topic `school` (`tg-push -t school <file>`) if he asks.
- 🔴 **GitHub: PRIVATE repo `Johnlinux1/study-prompts` only (his OK, 18 Nov). Never make it public.**
  On phone/cloud: commit + push your branch; `../school lectures/` and `obsidia/` are NOT there — say so, don't guess.
  On the Mac: run `./sync.sh` first — merges cloud `claude/*` branches into main, pushes, deletes them.
