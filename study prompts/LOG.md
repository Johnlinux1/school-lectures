# LOG.md — what each prompt produced and what he said. Newest at the top.

## 12 Nov 2026 — "next" (block 12 done)
- Block 12 done → handed block 13 (Lactation 286–290 · MMR/PNMR 291 to end of book) on master v10. No complaint. Last block; end page unknown, told him to stop at end of perinatal mortality chapter.

## 12 Nov 2026 — "done next" (block 11)
- Block 11 done → handed block 12 (IOL 253–257 · CS 278–283) on master v10. No complaint.

## 12 Nov 2026 — "btw.. you don't have to tell gemini to include everysingle thing.. only important high yield stuff" (after block 11 handed)
- Master v10: COVERAGE, story length and nothing-missed are now HIGH-YIELD ONLY (skip trivia, about half a screen per page). Reverses the v4 "every point" rule for low-yield detail only; important lists still complete. Blocks rebuilt, check ok; fix-timeline.md updated.

## 12 Nov 2026 — "done next" (block 10, after fix-timeline repair)
- Block 10 done → handed block 11 (Physiology 6–9, diagnosis 15–17, high risk/minor ailments/USG 27–34, 3 parts) on master v9. No new complaint.

## 12 Nov 2026 — block 10 answer pasted: "i do not feel satisfactory for this explaination"
- Read it: physiology half = list wearing arrows (HR falls → PR normal → SV rises → CO falls; plasma falls → so Hb stable) = FAKE causes + rows of numbers; care half = to-do list; risk factors got invented reasons; decision path 9 lines; SBA Q1 a number quiz. → master v9 (NO FAKE ARROWS, TIMELINES, ROUTINE CARE, decision path >=12, patient-stem SBAs), blocks rebuilt, check.sh ok. Repair prompt `fix-timeline.md` for the block-10 chat. Blocks 11 and 13 have the same timeline risk and now carry v9.

## 11 Nov 2026 — "done next" (block 9, no complaint)
- Block 9 done on master v8 with no complaint → handed block 10 Puerperium (233–238 · 239–243). Prompt left as is (trim of duplicates offered, he didn't ask). chart: 233 physio/235 management → 239; 239 disorders/240 pyrexia → 244 ✗ ✓.

## 11 Nov 2026 — "done next"
- Block 8 done (after repair v3) → handed block 9 Infections (rubella, herpes, GBS 111–113 · HIV 114–121) on master v8. Caught on re-read before he used it: backslashes `\"` showing in the CHECK line → fixed; LINKS in blocks 9/11/12/13 claimed MCQ topics (breastfeeding, heart disease, post-term, puerperium, HIV) as SAQ-studied → removed. check.sh ✅; chart: 111 rubella/112 herpes+GBS → 114 HIV; 114–121 → next 122 Process of labour (MCQ, block 2/3) ✓.

## 11 Nov 2026 22:5x — "the 'အဘယ်ကြောင့်ဆိုသော်' makes things longer… overlapping… i love saq explanation type… learn and fix" (pasted a Gemini SAQ diabetes answer + the SBA answers)
- Read his sample: spoken Myanmar, road chain first then walked, one new step per sentence. → master v8 (STYLE line, no-repeat rule, THE ROAD rule copied from OG-SAQ-topic l.44, SBA answers one compact line). `fix-explain.md` v3 (adds style + compact SBA answers).

## 11 Nov 2026 22:3x — pasted the fixed story + decision path/tables: "i don't want '(see part 4)'. i wanna read fully… i don't really read [tables/numbers]… traps if short… decision path: i read if-this-then-this, skip 'do this' — only add what to do for high yield"
- The v6 story WAS the right shape (cause→effect). Mistake: v6 let facts leave the story with "(see part 4)" — he skips part 4. → master v7: story complete (every list item/number/class with its own because, no pointers), numbers part dropped, look-alike tables short, traps = one short sentence, decision path = "If → then", "→ do … (not …)" only on ⭐. Parts 8. `prompts/fix-explain.md` v2 for the block-8 chat.

## 11 Nov 2026 22:2x — pasted Gemini's block-8 answer: "the explanation part has more facts than explanation… i first need to understand… ahhh cuz of this, these happen"
- Read the paste: part 2 paragraphs are fact streams (e.g. the haemodynamics paragraph: CO, HR, SV, BP, murmurs, ECG in a row; the labour paragraph lists autotransfusion + IVC + 2 weeks). Gemini obeyed v5's "every COVERAGE item goes into the story". Parts 3–9 were fine (decision path with RULEs, sweep, SBAs good).
- → master v6 (story = cause→effect chains only, BAN on fact-listing, ≤3 new facts, worked placenta→meconium shape; lists moved into part 4). `prompts/fix-explain.md` = repair for the block-8 chat (and 1–7 if he wants). Test: walked his complaint paragraph through v6 → it must become because→so→which makes.

## 11 Nov 2026 — "done next"
- Block 7 done → handed block 8 Post-term (62–65) + heart disease (95–101). check.sh ✅, page chart read: 62 Post term→66 Preterm(SAQ) ✓, 95 Heart→102 DM(SAQ) ✓.

## 11 Nov 2026 — "high head term is 172. precipitated labour is 170. look.. 3rd title from below = 3rd page number from below.. make a chart so you don't mismatch.. recheck up to down and down to up"
- He was right, I was wrong (and I told him I'd checked). Contents page 3 is tilted: the number column sits ~40px ABOVE its title at the bottom. I paired by height → one row off. Truth: Prolonged 165 · Obstructed 168 · Precipitated 170 · HIGH HEAD 172 ✗ · Pelvic assessment/CPD 174 · VBAC 178 (the cut-off number from 8 Nov). Block 7 labels were wrong; pages 172–173 excluded was luckily right.
- Fix: one source of truth `CONTENTS` in build-sba.py (start page, title, status) → XPAGES / SAQ_DONE / MCQ_PAGES derived, `PAGE-MAP.md` generated, check.sh prints a per-block chart and warns on MCQ pages in no block. Block 7 = 165–171 (prolonged, obstructed, precipitated) + 174–177 (pelvic assessment/CPD); 172–173 high head at term ✗; VBAC = 178. Re-checked every other block against the photos top-down and bottom-up: 1–6, 8–13 correct. Found: pages 217–221 (secondary haemorrhage, retained placenta) are in NO block — counted SAQ-done with PPH; ask him.

## 11 Nov 2026 20:4x — "i don't have to do high head at term pg 172.. didn't i told you? didn't your note have this?"
- Checked his contents photo (IMG_6744): the ✗ is on **Precipitated labour p.172**, not high head at term. High head at term = p.174, Pelvic assessment and CPD = p.178, neither crossed. Block 7 already skips 172–173 (build-sba XPAGES, CUT line, SBA-PLAN). Told him so with the photo evidence; no change to the block.

## 11 Nov 2026 — "done .. next.. i feel like i am not understanding or seeing as we studied in saq.. not understanding the whole flow and i can't make decision and choices.. am i tripping or your prompt need fixing?"
- Block 6 done. Diagnosis: v4 pushed coverage (tables, sweep, 9 parts, story cut to ~1 screen per 4 pages) and took away the SAQ-style flow; MCQ needs DECISIONS (clue → first step → next → why not the other option). → master v5, handing block 7.
- Done: OG-SBA-block v5 (story = clinical journey ~1 screen/2 pages; part 3 = 🧭 DECISION PATH; every SBA answer ends RULE:). check.sh + REVIEW Q10. `prompts/fix-decisions.md` = optional repair for the block-6 chat. check.sh ✅. 20:30.

## 11 Nov 2026 18:2x — "done next.. i won't be reading the textbook again.. gemini's reply gotta have every important mcq point.. classifications in FULL, not one point and skip.. you think and update the prompt"
- Block 5 done. New rule from him: the Gemini reply is his ONLY source now (no book re-read). Master → v4: full classifications/lists/criteria, nothing-missed sweep. Rebuilt; handing block 6.
- Done: OG-SBA-block v4 (COVERAGE rule, part 4 = all classifications in full, part 7 = NOTHING MISSED page sweep before the SBAs, SBAs 15→10, ~30 min). check.sh needs the new phrases, REVIEW Q9, ME.md 🔴 entry, `prompts/fix-sweep.md` (optional gap-fill for old chats 1–5). check.sh ✅. Time 19:22 — block 5 took ~65 min; 6–13 = 8 blocks left, behind plan.

## 11 Nov 2026 — "done.. next"
- Block 4 done → handed block 5 Face/brow/transverse/unstable lie (p.192–200, one part). check.sh ✅, REVIEW walked.

## 11 Nov 2026 — "done next."
- Block 3 done → handed block 4 Fetal monitoring + partograph (p.151–164, two parts). check.sh ✅, REVIEW walked.

## 11 Nov 2026 16:34 — "studyprompt: 2/13 done. next"
- Block 2 done → handed block 3 Labour part 2 (p.132–146, two parts). No heading given, START left empty. check.sh ✅, REVIEW walked.

## 11 Nov 2026 — he'll type "studyprompt: 2/13 done. next" (no heading)
- Block 3 no longer needs the cut-off heading: START optional, default = start top of p.132, teach a split section whole. SBA-PLAN says: just hand the next block, no questions.

## 11 Nov 2026 — "i should move to the next chat … how do i say … you prepare for it"
- Pre-built blocks 4–13 from the master (BLOCKS table in build-sba.py); 3 waits for the heading block 2 cut off at.
- check.sh now checks every part ≤10 photos, no ✗ page, no SAQ-done page, no page in two blocks (sets in build-sba.py; spot-tested 46/172/185 are caught).
- `SBA-PLAN.md` = handover (loop, status, blocks); CLAUDE.md top line points to it. Told him what to type in the new session, opened in `study prompts/`.

## 11 Nov 2026 — "checkpoint is for YOU … u sure that's the prompt or u still wanna change it?"
- Reviewed the master honestly; found 7 flaws (story "NO questions" vs opening why-question; English sentence shapes pull to English; Burmese reply too long → cut mid-SBA; no ⭐ most-asked; SBA mix asked drug/dose for anatomy pages; "6 hours" goes stale; next/fast/mixed useless with one chat per block).
- Master OG-SBA-block.md → v3 template with {FIELDS}; `build-sba.py` builds blocks 01, 02; `check.sh` now builds + checks parts cover the range with no gap and ≤10 each (negative-tested); `REVIEW.md` = my 8-question walk. Handed block 2 rebuilt.

## 11 Nov 2026 — "give me the new prompt" → handed OG-SBA-02-Labour1 v2 whole (check.sh ✅).

## 11 Nov 2026 — Labour 1 came back in ENGLISH. His words: "didn't you tell to explain in myanmar? … make checkpoints … log after each message"
- Cause: Myanmar was only in brackets + rules; the prompt is English-heavy (English SBA stems) and Gemini followed that.
- Fix: 🔴 LANGUAGE line right after his opening lines + a CHECK line Gemini prints last. OG-SBA-block v2, 01-APH v3, 02-Labour1 v2. `prompts/fix-myanmar.md` for the open chat.
- Checkpoints for me: `prompts/check.sh` (must ✅ before any SBA prompt goes out); CLAUDE.md now says log after every message.

## 11 Nov 2026 — APH done → 2/13 Labour part 1 p.122–131
- Changed split to fit 10 photos: block 2 = 122–131 (one message), block 3 = 132–146 (two parts). `prompts/OG-SBA-02-Labour1.md` v1.

## 11 Nov 2026 — Gemini only takes 10 photos at a time
- APH prompt → v2: part 1 p.35–39, part 2 p.40–45. Every later block: split ≤10 by topic.

## 11 Nov 2026 — SBA one by one (his call): block 1/13 APH p.35–45
- He wants it like SAQ: one tailored prompt per block, new chat, "done next". → `prompts/OG-SBA-01-APH.md` v1 (no "next/mixed" commands; "more" only). Next: 2/13 labour p.122–134.

## 11 Nov 2026 (14:40) — SAQ done → MCQ (SBA) paper, 6 hours left
- Contents photos IMG_6744/6745. ✗ = not taught: 10, 46, 108, 147, 172, 244–250, 284. Minus SAQ topics → ~150 pages left.
- Corrected map (from page 4 tilt): Breech 185, ECV 187, vaginal breech 191, Face 192, Brow 195, Transverse 196, Unstable lie 198, OP 201, Cord prolapse 207.
- `prompts/OG-SBA-block.md` v1: one reply per block (no MISSED stop), why-story short, stem→answer, look-alikes, numbers, traps, 15 SBAs with answers below. Commands: next / fast / more / mixed.
- 13 blocks by MCQ yield: 1 APH 35–45 · 2 labour 122–134 · 3 labour 135–146 · 4 CTG+partograph 151–164 · 5 face/brow/lie 192–200 · 6 OP+cord prolapse 201–211 · 7 abnormal progress 165–171 + high head/CPD 174–VBAC · 8 heart 95–101 + post term 62–65 · 9 infections 111–121 · 10 puerperium 233–243 · 11 physiology 6–9, diagnosis 15–17, high risk 27, minor ailments 28–30, USG 31–34 · 12 IOL 253–257 + CS 278–283 · 13 lactation 286–290 + vital stats 291–end.
- Didn't know what his slash ticks mean (not ✗, not "done") — asked.

## 11 Nov 2026 — Scar/VBAC done → all 14 topics studied → REVISE
- VBAC start page was cut off in his contents photo; told him p.179–184 (find the heading). Own it next time: check a range is readable before handing it out.
- `prompts/OG-SAQ-revise.md` v1: all chains on one page in topic order, mock SAQ paper (10 Q, answers below), 20 numbers, 15 traps; "next" = new paper, "weak: <topic>" = 3 more.

## 11 Nov 2026 — Episiotomy/Forceps/Vacuum done → LAST: One scar + VBAC + rupture
- `prompts/OG-SAQ-Scar-VBAC.md` v1 (two batches: VBAC pages, then 228–232). After this all 14 SAQ topics have a prompt.

## 11 Nov 2026 — Breech done → Episiotomy + Forceps + Vacuum (p.258–277)
- `prompts/OG-SAQ-Episiotomy-Forceps-Vacuum.md` v1 (three batches by topic). Next, last: One LSCS scar + VBAC (p.~180–184) + uterine rupture p.228–232.

## 11 Nov 2026 — PPH + inversion done → Breech (p.185–191)
- `prompts/OG-SAQ-Breech.md` v1 (one batch). Next: Episiotomy p.258–265 + Forceps 266–271 + Vacuum 272–277.

## 11 Nov 2026 — Twin done → PPH + inversion (p.212–227)
- `prompts/OG-SAQ-PPH.md` v1 (two batches 212–221, 222–227; one story, own SAQs each). Next: Breech p.185–191.

## 10 Nov 2026 — Preterm done → Twin (p.50–61)
- `prompts/OG-SAQ-Twin.md` v1 (template v3; two batches 50–59, 60–61). Next: PPH p.212–216 + inversion p.222–227.

## 9 Nov 2026 — DM done → Preterm/PROM (p.66–73)
- `prompts/OG-SAQ-Preterm.md` v1 (template v3; one batch, 8 pages). Next: Twin p.50–61.

## 9 Nov 2026 — Anaemia done → DM (p.102–107)
- `prompts/OG-SAQ-DM.md` v1 (template v3; one batch, 6 pages). Next: Preterm/PROM p.66–73.

## 9 Nov 2026 — PE + eclampsia done → Anaemia (p.88–94)
- He finished PE/eclampsia (no feedback on the v3 prompt — assume it worked). Next by the
  order: Anaemia → `prompts/OG-SAQ-Anaemia.md` v1 (template v3; one batch, 7 pages; links to
  AN care + PE + PPH). Then DM p.102–107.

## 8 Nov 2026 — AN care: "YOUR TURN" came without an answer
- Gemini gave the own-try SAQ (one-scar booking visit, 3+3+4) and waited. He: *"i want it to
  include answer as i won't look at it and i'll try to answer it myself... also for the mcq"*.
- → template v3 + PE v3: question → "⬇️ ANSWER BELOW" → full answer with chain/unzip; MCQ
  answers in the same reply. New `prompts/fix-give-answers.md` for the open chat.
- Pattern: he self-tests by covering — never make him wait on Gemini for an answer.

## 8 Nov 2026 — AN care Gemini answer → memory chains ("zip / unzip")
- Model SAQ answers + Teacher's Note were good, but the note left lists ("birth plan,
  complication readiness, breastfeeding") = "a bunch of list which i def can't think in flow".
- He wants: a short ".rar" chain of keywords, each LINKED to the next (so he can walk it and
  nothing is missed), then the unzip = each keyword → its full points. And memorizing taught
  WHILE explaining, from the start: *"i don't have anytime left to chill and read.. i gotta
  read and cram fast"*.
- → `OG-SAQ-topic.md` v2 (🧠 chain + 📂 unzip after every model answer, chains written inside
  the story at each list, cheat sheet = all chains). `OG-SAQ-PE.md` v2. New
  `add-memory-chains.md` for the AN care chat already open.
- ❓ Next: are Gemini's arrows real reasons, or just words with arrows between them?

## 8 Nov 2026 — OG · SAQ list · AN care first
- Class SAQ list (Telegram, 8 Nov): One LSCS scar, VBAC, Twin, Breech, PE, AN care, Preterm
  labour, Uterine inversion, PPH, Episiotomy, Forceps, Vacuum, Anaemia in pregnancy, DM in
  pregnancy. He studies all from the Essential theory book, AN care first.
- New template `prompts/OG-SAQ-topic.md` v1 (from OG-book-chapter v6): same flow story +
  MISSED:, then "how they ask it", SAQ skeletons, model answers written like exam handwriting
  with marks, one SAQ he writes himself for Gemini to mark. MCQs cut to 8, OSCE dropped.
- Book contents (his photos, 8 Nov) → SAQ list pages: PE 74–87 · Anaemia 88–94 · DM 102–107 ·
  Preterm/PROM 66–73 · Twin 50–61 · PPH 212–216 · Inversion 222–227 · Breech 185–191 ·
  Episiotomy 258–265 · Forceps 266–271 · Vacuum 272–277 · VBAC after p178 (number cut off in
  photo)–184 + uterine rupture 228–232 for scar. Order chosen: PE → Anaemia → DM → Preterm →
  Twin → PPH + inversion → Breech → Episiotomy/Forceps/Vacuum → LSCS scar/VBAC.
- AN care done → next PE: `prompts/OG-SAQ-PE.md` (two batches 74–83, 84–87; links back to AN care).
- ❓ Next: did the story flow (v6 rules)? Were the model answers the length his paper wants?

## 2 Nov 2026 — OG · HIV in pregnancy (Essential p.114–119)
- v1 (13 numbered parts) → he will read the book after Gemini → v2 added page refs + stop for
  "MISSED:" → he: *"i don't wanna edit"* → full block.
- Gemini's answer was accurate with page refs, but **13 separate sections broke his flow**:
  *"i keeps reading and everyting makes sense… not 13 seperate sessions."* → flow-story format.
- Gemini forced the mnemonic "CARS" (R = "Risks reduced by safer infant feeding"). → rule:
  only famous/real mnemonics.
- Good catch by Gemini worth keeping: four-pronged approach (p.115) ≠ four PMTCT
  interventions (p.116).
- Merged into `prompts/OG-book-chapter.md` v4 on top of his own prompt + OG-PROMPT v3 (the
  coach had first written one from scratch and ignored his — fixed).
- Rescue prompt run → story came back, but **(p.114) after every sentence, 🔑/🔗 markers,
  "So far" + bare "Q3, Q4" labels** between steps. He: *"i don't like those page numbers
  popping up"* · *"feels like distruption of flow."* → v6: story is plain sentences only,
  each paragraph opens with the last one's "why", all extras after the story, pages only in
  the book checklist. Rescue prompt → v2.
- ❓ Next: does v6 finally read in flow? Does Gemini still add its IMG_xxxx source chips
  (its own feature — may not be switchable off)?

## 18 Nov 2026 — Child (Paediatrics) starts
- 10:06 He sent the contents pages of his two Child books (theory "Child SIO new" + "Pediatric
  OSCE" guide). Saved to `CHILD-BOOKS.md`. Asked which exam / where to start. No prompt yet.
- 10:2x "both at the same time" → two new templates: `prompts/CHILD-theory-batch.md` v1 (one chat per
  chapter, ≤10 photos a batch, paste the whole block each batch; OG-SBA v10 rules + 2 SAQs with chain/unzip;
  child numbers = timelines, doses per kg) and `prompts/CHILD-OSCE-history.md` v1 (one case a message:
  why-story of the history, script English | spoken Myanmar for the mother, 1-min English presentation,
  8 viva Qs below the line, "mother" role-play + marking). Exam format not told yet → theory teaches for
  SAQ + SBA together.
- ❓ Next: is the mother really spoken to in Myanmar in his OSCE? Which exam paper first? Which chapter?
- 18 Nov — Child · Immunization: "understand in flow first, answer SAQ + SBA, I'll re-read the textbook after."
  → new `prompts/CHILD-topic-then-book.md` v1: photos until GO → one story from the immune system up
  (schedule as one road, live vs killed, contraindications, AEFI, catch-up, clinic journey) → book
  checklist → STOP for "MISSED:" → 10 SBAs + 3 SAQs below the line + chains. Book's own schedule only.
  ❓ Next: does the story read in flow? Pages of immunization in the book (Community Pediatrics p.111–121?) unknown.
- 18 Nov — Child · Viral infections next → `prompts/CHILD-viral-then-book.md` v1 (copy of the Immunization
  prompt: shared base story → disease by disease linked by questions, rash/dengue look-alikes, 15 SBAs + 3 SAQs).
- 18 Nov — He asked: "did you make sure it flows natively, not a bunch of facts… famous mnemonics tell me."
  Honest: rules were there, but the viral coverage list could push Gemini into fact dumps (his 11 Nov complaint).
  → both CHILD-*-then-book.md v2: 🔴 FLOW, NOT FACTS (each disease grows from what the virus attacks, BAD/GOOD
  shape example, bridge sentence between diseases, "movable sentence = loose fact" self-check) + 🔴 FAMOUS
  MNEMONICS given inside the story, never invented. CHECK line extended.
- 18 Nov — He showed his OG-SAQ-topic lines ("you have this too right?" — yes) + "teach both SBA and SAQ… exam in
  1.5 months, I can read more." He said don't give the prompt yet. → both CHILD-*-then-book.md v3: not cram
  (fuller WHY), SAQ = SBA weight, his SAQ lines added (traps/tips inside the story, real-life order, closing tie,
  headings), new part 6 ✍️ SAQ MAP, 5 SAQs. Block not handed yet.

## 19 Nov 2026
- He asked: do the Child prompts include Anki? No (I dropped the OG "15 Anki cards" line — my miss). He: "add anki
  for future prompts… for the 2 above give me only the anki prompt… good cards." → new master `prompts/ANKI-cards.md`
  v1 (one block for any topic chat: 1 fact/card, context in front, ≥¼ WHY cards, vignette/look-alike/trap, long lists
  as one cloze per item, Myanmar 💭 hook, Anki import headers: pipe, deck Child::<topic>, tags). Both CHILD-*-then-book
  → v4 with STEP 3 ANKI. Rule in CLAUDE.md + ME.md.
  ❓ Next: does the pipe .txt import cleanly in his Anki (phone or Mac)?

## 20 Nov 2026
- "studyprompt: i am studying coma today (child)" → new `prompts/CHILD-coma-then-book.md` v1 (copy of
  CHILD-topic-then-book v4: base idea = ARAS + both hemispheres, structural vs metabolic, emergency steps as one road,
  ER clinical journey, coma look-alikes, coma SBA/SAQ examples, ANKI step kept). Pages assumed CNS ch. 12 (p.369–384) — Gemini reads them off the photos.
- "studying (Respiration – ARI, Fever with Cough) and (Fever with Cough, Bronchiolitis, BPN) day 1 and 2, prompt for each"
  → `prompts/CHILD-ARI-day1-then-book.md` v1 (base = small airway, low reserve → work of breathing grades the child;
  ARI/IMCI classification as one road) + `prompts/CHILD-bronchiolitis-BPN-day2-then-book.md` v1 (base = where it sits:
  bronchioles trap air vs alveoli fill; contrast kept all through). Both copies of CHILD-coma v1, ANKI step kept.
- He: Child theory book contents give only 16 chapter titles, 400+ pages — "note down the subtitles and their pages
  so when I search you can help." → new master `prompts/INDEX-pages.md` v1 (Gemini lists every heading/table/fig/box +
  printed page, one `p N | TYPE | text` line) sent as a follow-up in the same chat; `book-index.py` merges into
  `index/child.tsv` (key page+type+text, safe twice) → generated `index/CHILD-INDEX.md`, chapters from CHILD-BOOKS.md.
  Run on his coma chat: 69 entries, p.101–102 + 376–384. Study prompts themselves unchanged (index is a separate step).

## 21 Nov 2026
- He: "do anki and indexing at the end, that's for you, not me." → `../tools/studychrome/finish <url> <name>` = ANKI
  master → `anki.py` (files in `anki/`, deck Child::<Name>, AnkiConnect push) → INDEX → book-index. Ran on all three
  studied Child chats: coma 50+30 cards, viral (branch chat) 42+31, immunization 37+25 — counts match Gemini's CHECK.
  Index now 168 entries, 31 pages. ❗ AnkiConnect NOT on the Mac (addons21 empty) → cards wait in `anki/` until he adds 2055492159.
  → He installed AnkiConnect: 215 notes pushed (434 cards: Coma 173, Viral 145, Immunization 116); re-push adds 0.
  → He signed in to AnkiWeb: first sync DOWNLOADED his collection (Year3/Year4 decks), wiping the Mac-only Child
    decks; re-pushed from anki/*.txt (215 notes) and synced. finish now syncs every time.
  Also: Study Chrome now hidden (no pop-up), dark mode kept, extensions off.
- He: "capture gemini's explanation and its response to obsidia so I can re-study anytime without internet… smart link between
  studyprompt, school lecture and obsidia, combining costs more tokens." → `gemini chat` (1.1) saves the whole chat as Markdown,
  `tools/studychrome/to-obsidia.py` writes obsidia `Year 4/Child/Gemini/<name>.md` + hub `00 - Child Gemini Notes.md`;
  `finish` does it first. Back-filled coma, viral, immunization. Projects stay separate: one pointer line per CLAUDE.md,
  map in `tools/studychrome/README.md`. Prompts unchanged.

## 22 Nov 2026
- Sky asked for `studyprompt` on his phone while the Mac sleeps. Added Cloud routing in the existing private repo and made `prompts/check.sh` portable. All 13 SBA blocks passed locally. Phone requests return the full Gemini block in Codex.


## 2 Dec 2026
- Sky asked for a Gemini prompt for Forensic Volume 2 wounds Part 1. Gave one reusable prompt in four photo groups, with exact legal language, wound interpretation and mark-matched English answers.
- Sky asked whether each numbered subsection needs a new Gemini chat. Clarified one chat for Chapter 7 Part 1, one subsection per sitting, with photos added as he goes.
- Sky prefers focused fresh Gemini chats for wounds. Revised the chapter plan to one chat per related exam-question group, keeping comparisons together and identifying unmapped topics by their printed headings.
- Sky asked for eight copy-ready “For…” lines to use above the same forensic master prompt. Supplied one per study chat, scoped to its exam questions.

- Sky asked for first-read context before exam depth. Updated the forensic master to v2 for all eight topic lines, with a connected foundation-first explanation.

- Sky asked to open the study browser. Opened Study Chrome and verified the Gemini tab.

- Sky asked for a searchable Study Chrome app in the Dock. Created the launcher for the study profile and pinned it.
- Sky asked for eight revised “For this chat” lines to pair with the foundation-first master. Gave each topic a first-read starting point and its Telegram exam focus.

- Sky shared p. 101 of Growth and Development and asked for a Gemini prompt to remember, understand and reason through child development. Gave one copy-ready prompt for the four milestone domains and basic emotional needs, with an age-by-age story, two-way retrieval, child vignettes and the ANKI master.

## 5 Dec 2026
- Sky asked for a fun Myanmar preview of Grade 12 Biology Chapter 1 (pp. 1–5) to tell his younger brother, using his study-prompt style. Gave a linked spoken explanation in Codex after checking the ChatGPT model comparison.
- Sky said the organization example jumped topics and matter, Archaea, and Eukarya needed grounding. Rewrote the spoken preview around one rice plant and defined each of those terms where it enters the story.

## 8 Dec 2026
- Sky asked for one reusable forensic medicine prompt he can personalize directly in Gemini. Gave a foundation-first Myanmar tutor prompt with an optional free-form focus, exact English wording, TEST and ANKI.

## 16 Dec 2026
- Sky asked for a Gemini prompt for Mom's math presentation/paper using his study prompt project style. Created `prompts/MOM-math-presentation.md` v1 (warm spoken Myanmar, flow-state cause→effect story, concrete examples, bridges, Burmese phonetic pronunciation for hard English math terms, simple English speaking lines, comparison tables, subtle math traps, and professor Q&A; no private paper data stored in repo).

## 17 Dec 2026
- Sky asked for his Forensic study prompt for Law and Law Courts. Gave a copy-ready Gemini prompt using one doctor-to-court example, spoken Myanmar teaching, exact English wording from his photos, a book check, TEST, and Anki.
- Sky shared the forensic prompt upgrade he developed while studying. Updated the local Law and Law Courts prompt to v2 with day-to-day Myanmar, no “နော်”, first-use abbreviation expansions and plain Myanmar term explanations, and the strict English exam material. Recorded the teaching preferences in ME.md.

## 30 Dec 2026
- Sky upgraded his Forensic Medicine prompt into a reusable general prompt (`prompts/FORENSIC-general.md` v3): opens with a super informal, everyday spoken Myanmar big-picture story (no formal/legal jargon, no sentence-by-sentence translation, relaxed precision for intuition before textbook reading), weaves in real-life interesting forensic cases and funny fun facts to make dry concepts stick, followed by the strict English Exam Layer, TEST, and ANKI.
- Updated `prompts/FORENSIC-general.md` to v3.1: added mandatory priority scan first (detect handwritten stars, 5-mark/10-mark notes, or user-selected important titles) and restricted deep casual stories, real-life cases, fun facts, TEST, and ANKI strictly to those important titles so low-yield parts never waste time or brain space.
- Updated `prompts/FORENSIC-general.md` to v3.2: added unmarked-page priority fallback, banned hallucinated case names (real verified cases or clearly labeled everyday examples only), added 1–2 cut micro-session pacing with "next" stop points (for 6–10 quick sessions/day), and tightened the Step 3 Anki block.
- Updated `prompts/FORENSIC-general.md` to v3.3: added strict MCP vs non-MCP memorization rule (ONLY titles/sections with "MCP" are 100% word-for-word by heart; other important titles are not word-for-word, allowing cleaner/reordered sentence structure for memorization while keeping every single textbook fact/detail/point).

## 31 Dec 2026
- Sky updated his Paediatrics (Child) study prompt (`prompts/CHILD-topic-then-book.md` v5) and master Anki prompt (`prompts/ANKI-cards.md` v2) for MCQ (SBA) + SAQ focus, minimal/high-yield-only treatment (detailed treatment tested next year; no per-kg doses/ward protocols unless a famous MCQ trap), direct STEP 1 → STEP 3 ANKI jump, 2–3 high-yield management cards/disease cap, and explicit no "နော်". Updated `ME.md`.
