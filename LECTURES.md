# LECTURES.md — School Lectures guide (was CLAUDE.md; moved 18 Nov so study prompts sessions don't pay for it). **Read this fully before you touch anything.**

You have landed in the folder that turns Sky's medical school lecture decks into study
material. Everything you need is here. **Do not ask him to re-explain his own system** —
he has typed it out several times already and it is all written down below.

> 🔴 **GitHub: PRIVATE `Johnlinux1/school-lectures`, text only** (photos/PDFs/`output/` git-ignored, `.telegram_env` never). Gemini prompts live in `study prompts/` (its own CLAUDE.md). **Mac: run `./sync.sh` first** — merges phone/cloud `claude/*` branches into main.

---

## ⚡ FIRST ACTIONS — do these before you reply to him

**1. Read [`RESUME-HERE.md`](RESUME-HERE.md).** It says exactly where the work stopped and what to do
next. If he just said "continue", that file is your answer.

**2. Then check reality:**

```bash
cd ~/Desktop/antigravity/claude/school\ lectures
./tools/status.sh
```

That prints **what is actually on disk right now** — which decks are rendered, which have
Gemini text, which pages are built, whether Anki is running, what is missing from the
toolchain. **Trust that output over anything written in these docs.** Docs go stale; the
disk does not.

Then read, in order: **`PIPELINE.md`** (the procedure) → **`TASTE.md`** (his corrections,
non-negotiable) → **`_LOG.md`** (what is already done — check so you don't redo a deck).

🔴 **Run `date` before you say any clock time.** Never estimate it.

---

## 👤 Who you are working for

**Sky — Year 4 medical student, University of Medicine 1, Yangon.** He also runs a
stethoscope shop. He has not attended school in months and self-studies from the lecture
PowerPoints in a cafe.

**English is his second language.** He reads Myanmar far faster, which is why this whole
system exists: **Gemini writes the explanations in Myanmar, Claude does everything else.**

> 🗣️ **How to talk to him — this is not optional.**
> **Simple English. Feynman style.** Medical words are fine — GERD, hyperdense, pleural
> effusion. Fancy English is not. Kill *"modality"*, *"leverage"*, *"downstream"*,
> *"structurally"*. **Short answers.** Long structured essays do not land.
> **Be blunt — he won't break.** But never use fear, guilt, or deadlines; all three fail on
> him. **He checks your work and he is usually right.** Own mistakes in one plain sentence
> and move on — no long apologies.

---

## 🤰 CURRENT TERM (OCT 2026 ONWARDS): OBSTETRICS & FORENSIC MEDICINE

> 📍 **Current Schedule:** Batch 5/2026, Stream 1, RN 9.
> - **Mornings (9 AM – 1 PM):** **Obstetrics (OG)** at Central Women's Hospital (CWH).
> - **Afternoons (2 PM – 4 PM):** **Forensic Medicine** at UM1 LT1 (practicals at YGH mortuary).
> - **Upcoming Exams:**
>   - **Fri 30 Oct 2026:** 🤰 **OG MOCK EXAM** (Practice run for SET — in ~13 days!)
>   - **Fri 13 Nov 2026:** 🤰 **OG SET EXAM** (Theory 100 = 50 SBA + 5 SAQ · **OSCE 100** = Bedside 50 + Skill 50. **OSCE carries 50% of the subject!**)
>   - **Late Jan / Early Feb 2027:** ⚖️ **Forensic SET** (CA 50% = Assignments 10% + OSPE 10% + SET 30%).
>   - **Wed 24 Mar 2027:** ⚖️ **Forensic YEE Paper 2** (Theory 100M = 10 questions of 10M each. **Word-by-word definitions & legal clauses! Only 40% passed last term.**)
>   - **Wed 31 Mar – Fri 2 Apr 2027:** 🩺 **Combined OSCE** (11 stations, need 8/11 to pass, **NO RESIT**).

### 🚨 RULE #88: HOW SKY STUDIES (CRITICAL)
1. **Sky reads his actual physical textbooks, NOT the Telegram channel:**
   - **Theory:** *Essential OG Notes* (Hexagon).
   - **OSCE / Clinical Skills (50% of grade):** *Obstetrics Skill Station*.
   - **Forensic:** 3 official textbooks (Definitions and penal code clauses must be word-by-word).
2. **The Telegram Channel (`Medical Year-4`) is strictly an EXAM RADAR / TRIAGE FILTER:**
   - **Never dump raw channel messages or ask Sky to read channel text.**
   - The channel's purpose is telling him **WHICH topics to read first** in his book and **WHAT to skip**.
   - All 80 media items for Forensic and OG are 100% downloaded locally in `exports/Medical_Year-4/media/`. Incremental sync is pinned at message `1783` in `exports/Medical_Year-4/sync_state.json`.

### 🎯 Book Triage: What Sky Must Read First vs Skip
*See full guide at [`obsidia/Year 4/OG/00 - OG Book Triage & Skip List.md`](file:///Users/sky/Library/Mobile%20Documents/iCloud~md~obsidian/Documents/obsidia/Year%204/OG/00%20-%20OG%20Book%20Triage%20&%20Skip%20List.md)*:
- **Tier 1 (MUST DO FIRST — 80% of marks + 100% OSCE):**
  1. *Hypertension in Pregnancy / Pre-eclampsia* (*Theory p74*) — criteria, delivery cure, $MgSO_4$ protocol.
  2. *Antepartum Haemorrhage / APH* (*Theory p35–45*) — Praevia vs Abruptio table. Fatal trap: *Never do digital PV before ultrasound!*
  3. *3rd Stage & PPH* (*Theory p212 · Skill #10 p40, #11 p43*) — AMTSL 3 steps, 4 Ts, emergency uterotonics.
  4. *Mechanism of Normal Labour* (*Theory p122–146 · Skill #1 p5*) — 8 cardinal movements in order.
  5. *Partograph & LCG* (*Theory p160–164 · Skill #4 p13, #5 p20*) — Parto from 4 cm, LCG from 5 cm, Action line +4h.
  6. *Breech Delivery & After-Coming Head* (*Theory p185–195 · Skill #7 p27, #8 p32*) — Never pull on trunk! MSV, Burns-Marshall, Piper forceps, ECV.
  7. *Episiotomy & Tears* (*Theory p258 · Skill #16 p62*) — Mediolateral cut at crowning, 1st to 4th degree tears.
  8. *Bedside Antenatal & Postnatal Exams* (*Theory p18–27, p233*) — 4 grips, Rule of 5ths, fundal height, uterine involution, lochia.
- **Tier 2 (Second Priority — SBAs & occasional SAQs):**
  - GDM (*p102*), Twins (*p50*), OP position (*p196–206 · Skill #2 p7*), Preterm/PROM (*p66*), Prolonged pregnancy/IOL (*p62, 253 · Skill #14, #15*), Anaemia & Heart disease (*p88, 95*), Cord prolapse (*p207 · Skill #9 p37*).
- **Tier 3 (SKIP IN HIS BOOK — DO NOT WASTE TIME):**
  - Minor ailments (*p28, 108*), Detailed embryology (*p6–9*), Pelvimetry cm numbers (*p174–177*), Daily hormone decay tables (*p233*), Rare infections (Listeria, Toxoplasma), Gynaecology chapters.

### 📚 Primary Obsidian Vault Hubs (`obsidia/Year 4/`):
- `OG/00 - OG Book Triage & Skip List.md` — The exact page radar for his books.
- `OG/00 - Obstetric Exam Master Digest.md` — Blueprints, 8 OSCE stations, SBA traps.
- `Forensic/00 - Forensic Exam Master Digest.md` — 5-university question bank, 10 OSPE stations.
- `00 - Exam Intel.md` — Year 4 overarching exam blueprint.
- `00 - Year 4 Calendar & Exams.md` — Exam dates, weights, and scoring rules.
- `OG/00 - OG Timeline.md` & `OG/00 - OG Timetable.md` — Pregnancy physiology spine & daily schedule.
- `00 - Year 4 Master Dashboard.md` — Vault navigation hub.

---

## 🎯 What this folder is for (General Pipeline)

**Lecture deck → slide images → (he runs Gemini) → study page → vault note → Anki cards.**

```
 [1] Sky downloads the .pdf/.pptx to ~/Downloads and tells you
 [2] YOU render it          →  images/<DECK>/<DECK>_s-001.jpg …   ← verify the count
 [3] Sky pastes GEMINI-PROMPT.md into the Gemini app with the PDF, ~10 pages at a time
 [4] Sky pastes the reply back → you save it to raw/<DECK>_gemini.txt
 [5] YOU run one command     →  output/<DECK>-STUDY.html
 [6] YOU write the lecture note → obsidia/Year 4/Surgery/<Specialty>/
 [7] YOU push the Anki cards    → deck Year4::Surgery::<Specialty>
 [8] YOU append a row to _LOG.md
 (the study page auto-pushes to his Telegram at step 5 — @sky_study_bot, see PIPELINE.md 5b)
 🔴 push ONCE, when it is finished. Every send is logged to tools/telegram_sent.tsv, and
     tools/telegram_cleanup.py -t school [--delete] removes superseded copies. TASTE #72
```

The two commands that do the work:

```bash
./tools/render_deck.sh ~/Downloads/"urinary tract infection.pdf" UTI   # step 2
./tools/process_lecture.sh UTI                                         # steps 4+5
```

Full detail, including the vault note layout and the Anki command, is in **`PIPELINE.md`**.

---

## 🗺️ The map

| Path | What it is |
|:---|:---|
| `images/<DECK>/` | Rendered slides. `<DECK>_s-001.jpg` … Deck names are SHORT CAPS: `CT` `RESPI` `GI` `UTI` |
| `raw/<DECK>_gemini.txt` | Sky's pasted Gemini reply — the input |
| `raw/<DECK>.json` | Parsed blocks: title, slide numbers, Myanmar text, priority |
| `output/<DECK>-STUDY.html` | **The deliverable.** Self-contained, works offline |
| `tools/` | `status.sh` `render_deck.sh` `parse_gemini.py` `build_page.py` `process_lecture.sh` `push_telegram.sh` (one file) `push_lectures.py` (the whole set, arranged) `pull_telegram.py` `pptx_text.py` (a deck's real text, slide by slide) |
| `tools/lectures.tsv` | **The posting order and the display titles.** Append a line when a deck finishes — `status.sh` flags any built page missing from it |
| `GEMINI-PROMPT.md` | **His own prompt.** Give it to him to paste. Never replace it |
| `TASTE.md` | Every correction he has made, with the reason |
| `_LOG.md` | Which decks are finished |
| **`BROWSER-PLAYBOOK.md`** | **Read before driving Gemini through Chrome.** The exact click sequence, and the silent-upload-failure trap that produces fabricated slides |

**`obsidia/` is a symlink to his real Obsidian vault in iCloud.** It is live — his phone
reads it. **Read `obsidia/CLAUDE.md` before writing anything into it.** Lecture notes go in
`obsidia/Year 4/Surgery/<Specialty>/`.

---

## 🔴 The six things that have actually gone wrong

1. **A truncated render was reported as done.** `render_deck.sh` now counts pages, opens
   every JPEG, and exits non-zero on a mismatch. **Never say a deck is done without it.**
2. **Gemini wrote prose with no slide numbers**, so nothing could be matched to an image.
   The CT lecture was stuck for two days. `GEMINI-PROMPT.md` fixes this — make sure he uses it.
3. **The Anki command was written as `--title`.** It is **positional**:
   `python3 Scripts/anki_push.py "2. Computed Tomography" --specialty imaging`
4. **A path was guessed instead of asked.** "obsidia" was read as the vault when he meant
   this folder. **When a path is ambiguous, ask — it costs 5 seconds.**
5. **An agent answered from memory and was wrong** about what existed on disk. **Check. Always.**
6. **A wrong number rode along in every Telegram caption for days.** Priority is stored under
   the key `p`; the pusher read `priority`, got `None`, and captioned every deck **"0 HIGH"**.
   No error — `dict.get` just returns nothing. **`status.sh` now prints BLOCKS/HIGH every
   session so a 0 is visible before he sees it.** `TASTE.md` #55.

**The pattern in all six: nothing crashed.** Each one printed something plausible and wrong.
🔴 **When you fix one, add the check to `status.sh` so the next one shows up on its own** —
that section is called HEALTH and it is the part of this pipeline that improves itself.

## 🧰 Facts about this Mac
- **No `pdftoppm`** — poppler is not installed. Use **`gs`** (the scripts already do).
- **`.pptx` needs LibreOffice — it IS installed now** (added Aug 24, `brew install --cask libreoffice`).
  `render_deck.sh` converts `.pptx` and legacy `.ppt` on its own. Neuro and Head & Neck will render fine.
- **Anki must be open** for a push. `status.sh` tells you.

---

## 🔁 HOW THIS PIPELINE IMPROVES ITSELF — the part that matters most

**The moment Sky corrects you, or says he wants something a different way — append it to
`TASTE.md` BEFORE you reply.** Number it, date it, and write **the reason**, not just the
rule. A rule without its reason gets misapplied to a case it was never meant for.

A preference that exists only in the chat is **gone** the second the conversation ends, and
the next session repeats the mistake. That has already happened more than once.

Same for tools. If you worked around something — a missing program, a wrong path, a format
Gemini got wrong — **fix the script, or write it into `PIPELINE.md`.** Never leave a fix in chat.

### How much to automate — the rule (he asked, Aug 20)
> **Do it by hand once. Do it by hand twice — then write the code.**

- **Mechanical and repeated → code.** Render, parse, build, count, verify. Already done.
- **A judgement Gemini already made → code.** Priority used to be manual until we noticed his
  prompt already flags the important slides. **Look for more of these** — steps that feel like
  judgement but are really just reading a signal someone else produced.
- **Real judgement → stays human.** Is this genuinely MCQ material? Is this note right?
  Should he be studying instead of building? A script that fakes these produces confident garbage.
- **Outside the machine → cannot be code.** He runs Gemini in the app by hand.

**The goal is not "fully automated".** It is: code does every repeat, a human steps in only
where something is new, and anything new that happens twice becomes code. **The measure of
this pipeline is whether he opens a study page sooner — not how automated it looks.**

---

## ⚠️ The trap to watch for

He loves building systems and avoids executing them — his words: *"that's why every work of
mine is left undone."* **Never build during a crunch.** In one week four pipelines were built
and only one produced study material.

**If an exam is days away and decks are unconverted, say so plainly.** Recognition beats
tooling: the 46 paired cases in `~/Downloads/imaging-pages/` (`caseNN_img_*.png` +
`caseNN_ANSWER_*.png`) need no pipeline at all — he just looks at them.

---

## 📋 Paste this into a new chat to start cold

```
Read ~/Desktop/antigravity/claude/school lectures/CLAUDE.md and run its
tools/status.sh, then tell me where things stand and what you need from me.
```
