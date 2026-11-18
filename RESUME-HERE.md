# ▶️ RESUME HERE — read this first, then `LECTURES.md`

> 🤰 **Sat 17 Oct 2026 — Sky is currently in OBSTETRICS & FORENSIC MEDICINE.**
> - **Batch:** Year 4 (5/2026), Stream 1, RN 9.
> - **Mornings (9 AM – 1 PM):** Obstetrics (CWH).
> - **Afternoons (2 PM – 4 PM):** Forensic Medicine (UM1 LT1 / YGH mortuary).
> - **Next Deadlines:** **Fri 30 Oct 2026** = OG Mock Exam · **Fri 13 Nov 2026** = OG SET Exam.

---

## 🔴 THE ONE THING TO KNOW NOW (RULE #88)

1. **Sky reads his actual physical textbooks, NOT the Telegram channel:**
   - **Theory Book:** *Essential OG Notes* (Hexagon).
   - **OSCE / Skill Book (50% of marks):** *Obstetrics Skill Station*.
   - **Forensic:** 3 official textbooks (definitions & penal code clauses word-by-word).
2. **The Telegram Channel is strictly his EXAM RADAR / TRIAGE FILTER:**
   - 100% of Forensic (41/41) and OG (39/39) assets are downloaded on disk in `exports/Medical_Year-4/media/`.
   - The channel's job is telling him **WHICH topics to read first** in his book and **WHAT to skip**.
   - Primary guide: **`obsidia/Year 4/OG/00 - OG Book Triage & Skip List.md`**.
   - Master Digests: **`obsidia/Year 4/OG/00 - Obstetric Exam Master Digest.md`** & **`obsidia/Year 4/Forensic/00 - Forensic Exam Master Digest.md`**.

---

## 📜 ARCHIVE: SURGERY / RADIOLOGY PIPELINE (AUG–SEP 2026)

🔴 **Read `TASTE.md` #74, #75, #76 and #77 before you touch anything.** The rules that matter:
- **#75 — Claude reads the slides and writes the Myanmar. NO Gemini. He pastes nothing.**
  *(This REVERSES #59. He changed his mind on 13 Sep and said so directly. Do not "fix" it back.)*
- **#74 — Slide image LEFT, explanation RIGHT. Two columns. Never stacked.**
- **#76 — The page is a SLIDE VIEWER, not a scroll.** One slide per screen, arrow keys / next
  button / swipe. Scrolling two uneven columns past each other makes him dizzy. Already built into
  `build_imaging_page.py` — you get it for free. **He studies on the Mac**, so the base CSS is the
  desktop one; the phone media query is the fallback, not the target.
- **#77 — every short form gets its long form in ( ) on first use.** `tools/abbrev.py` does it
  automatically. **After every build, read the expansion list** (the grep is in the self-check
  below) — it produced two confident wrong ones on its first run. Ambiguous abbreviations stay
  OUT of the glossary and get spelled out by hand. A deck may add its own safe short forms in an
  **`"abbrev"` block in its content file** — that is how `LA` `LV` `RA` `RV` are expanded in the
  cardiac deck without risking them anywhere else. Deck 03 still needed **three hand fixes** where
  `PA` meant the pulmonary artery, not the film view.

His instruction, verbatim:
> *"he has to do the core mcq ideas and teach me core idea.. mcq focused.. do 01respiratory first
> and then 02 and then 03.. like that.. do a self check after each one.. do it gradually until 11.
> u do the myanmar explaination yourself.. i am not pasting any gemini link or reply"*

---

## ✅ THE PROCEDURE — deck 01 proved it works. Four steps.

### 1. Make contact sheets (so you read 4 slides per image, not 1)
```bash
./tools/montage_deck.sh "radiology pic for gemini/10 Head and Neck"
```
Prints where the sheets are. **Read every sheet with the Read tool.** 4-up at 1000px stays legible —
even small table text. 100 slides → 25 reads instead of 100.

### 2. Write the teaching as a Python file in `imaging-content/`
Copy **`imaging-content/09-neuro.py`** — it is the only one written under the CURRENT rules
(#80 explain + #82 numbering + #83 MCQ box). 06–08 have no MCQ box; 01–05 are the old verbose format.
Shape per slide:
```python
s(50,"Pneumothorax vs Obstructive Atelectasis", key=True,
  core="one-line core idea in Myanmar",
  points=["bullet", "bullet"],          # what is ON the slide
  high=["🌟 exam point"],                # green box
  trap=["⚠️ the trap"])                  # red box
```
`key=True` marks it high-yield (green left border + jump link). `**bold**` works inside any string.
Run the file — it writes the matching `.json`.

### 3. Build the page
```bash
python3 tools/build_imaging_page.py "radiology pic for gemini/10 Head and Neck" \
        imaging-content/10-head-neck.json \
        output/imaging/10-HEAD-NECK-STUDY.html
```
Self-contained, offline, images embedded at 1100px/q78. 100 slides ≈ 11 MB.

### 4. 🔴 SELF-CHECK, then push ONCE
He asked for a self-check after **every** deck. Run these and **report the numbers**:
```bash
F=output/imaging/10-HEAD-NECK-STUDY.html
grep -o 'data:image/jpeg' $F | wc -l          # must equal the .jpg count on disk
grep -c '<section class="row' $F              # must equal it too
grep -c 'သီးသန့် ရှင်းပြချက် မထည့်' $F        # slides left with no teaching
grep -o '\*\*' $F | wc -l                     # must be 0 — literal ** means bold broke
grep -o '[A-Z][A-Za-z/-]\{1,6\} ([A-Z][a-z][^)]\{3,45\})' $F | sort -u   # READ THIS LIST (TASTE #77)

# 🔴 TASTE #79 — grep cannot catch the resume bug. In the browser, set a saved
# position, RELOAD, and assert exactly ONE pane is showing:
#   localStorage.setItem('pos:<slug>', 39); location.reload();
#   var v=[]; document.querySelectorAll('.pane').forEach(p=>{if(!p.hidden)v.push(p.id)}); v
# must return exactly one id. Two = the intro is painting under the slide.
grep -o 'grid-template-columns:[^;]*' $F      # must be 2-col in BOTH the base and the @media rule
```
Then **look at it in a browser** — grep is not proof it renders. Check on a **desktop-width**
window (that is where he studies): press **→** a few times, confirm the slide actually changes,
the image is big and sharp, and the text column scrolls on a long slide.
Then push once: `tg-push -t school <file>`

---

## 🧰 Gotchas already hit and solved — do not rediscover these

| Trap | What to do |
|:---|:---|
| `magick montage` dies with *"unable to read font"* | Already worked around — the sheet is built with `+append`/`-append`. **Do not "simplify" back to montage.** |
| macOS bash 3.2 has **no `mapfile`** | The array is filled with a `while read` loop. Leave it. |
| `**bold**` printed literally | `esc()` escapes HTML **then** converts `**` → `<b>`. **Order matters** — never swap it. |
| Screenshot of the page comes back blank | Fixed by #76 — images now load on demand for the current slide ± 1. Still **wait ~3 s** after changing slides before a screenshot. |
| `file://` URLs won't open in the browser tool | `cd output/imaging && python3 -m http.server 8899`, then `http://localhost:8899/<file>` |
| `tools/telegram_cleanup.py` hangs | It sat for 2+ min with no output on 13 Sep and had to be killed. Old copies are harmless — the newest is the last one in the topic. Don't block a study push on it. |
| Driving the viewer from the browser tool | `document.getElementById('next').click()` in `javascript_tool` is the fast way to jump N slides. `localStorage.clear()` first or it resumes mid-deck. |
| The Read tool can read these slides fine | They are photos of a projector screen / Keynote window. Perfectly legible at 4-up. |

---

## ⚠️ The honesty rule for this work — it matters more now than it did before

With Gemini gone, **Claude is the only reader of the slide.** So:
- **Write only what is actually on the slide.** Added context goes in the 🌟 Exam box so he can tell
  the two apart.
- **Never invent a finding on an X-ray.** If a slide is unreadable, say so next to that image.
- **Every slide image goes on the page**, teaching or not. He is studying the pictures.

---

## 📁 Radiology decks — `radiology pic for gemini/`

| Folder | Slides | Status |
|:---|---:|:---|
| `01 Respiratory` | 100 | ✅ **DONE** — pushed 13 Sep, rebuilt as a viewer and re-pushed |
| `02 Respiratory Part 2` | 31 | ✅ **DONE** — pushed 13 Sep, `output/imaging/02-RESPIRATORY-PART2-STUDY.html` |
| `03 Cardiovascular` | 116 | ✅ **DONE** — pushed 13 Sep, `output/imaging/03-CARDIOVASCULAR-STUDY.html` |
| `04 GI` | 109 | ✅ **DONE** — pushed 13 Sep, `output/imaging/04-GI-STUDY.html` |
| `05 Hepatobiliary` | 49 | ✅ **DONE** — pushed 13 Sep, `output/imaging/05-HEPATOBILIARY-STUDY.html` |
| `06 MSK` | 105 | ✅ **DONE** — pushed 13 Sep, `output/imaging/06-MSK-STUDY.html` |
| `07 MSK Part 2` | 62 | ✅ **DONE** — pushed 13 Sep, `output/imaging/07-MSK-PART2-STUDY.html` |
| `08 GU Women Breast` | 139 | ✅ **DONE** — pushed 13 Sep, `output/imaging/08-GU-WOMEN-BREAST-STUDY.html` |
| `09 Neuro Imaging` | 48 | ✅ **DONE** — pushed 13 Sep, `output/imaging/09-NEURO-STUDY.html` |
| `10 Head and Neck` | 30 | ⬜ **NEXT** |
| `11 Imaging Review` | 119 | ⬜ |

**908 slides total · 759 done · 149 to go.**

⚠️ **Two decks never reached his Mac:** `202606081510.pdf` (90.7 MB) and `202606081511.pdf` (95.3 MB),
forwarded 13 Aug in the Radiology topic. He downloads them, then `./tools/render_deck.sh`.

---

## 📚 Other subjects — rendered, not started

| Folder | Decks | Slides |
|:---|---:|---:|
| `cardio pic for gemini/` | 22 | 728 |
| `anasthesia pic for gemini/` | 10 | 373 |
| `emergency pic for gemini/` | 8 | 263 |

Cardio keeps the class numbering — **#17 is missing from his group's list**, ask Jay Mmill.
⚠️ **`Questions.pdf` + `Answer Keys.docx`** (Cardiac Surgery topic, 22 July) are **not on his Mac**.
For an MCQ exam, past questions beat any lecture deck. Worth one reminder.

---

## ✅ Anaesthetics — finished 12–13 Sep, for reference

Nine notes in `obsidia/Year 4/Surgery/Anaesthetics/`. Every lecture has an **English** note and a
**🇲🇲 Myanmar summary-with-dropdowns** note (`Nb.` suffix) — one-line summary visible, full
explanation behind a collapsed callout he taps open. **That format was his idea and he likes it.**

Still open there: **note 12 ICU Admission & Discharge is empty (20 slides)**; ICU Introduction is
missing slides 21–23; ICU Setup is missing 20–24. Also missing from arluu: oxygen therapy **part 1**
and the **airway management** deck.

---

## 🔴 The trap, from `LECTURES.md`

He said *"i don't know anyting yet yet exam is tmr."* **That is a cue to get material in front of
him, not to build tooling.** The tooling is done. Take the next deck, read it, write it, push it.

Verify anything here yourself: `./tools/status.sh`
