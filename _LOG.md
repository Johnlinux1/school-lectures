# _LOG.md — decks processed. Check before starting; append when finished.

| Deck | Slides | Rendered | Gemini | Study page | Vault note | Anki | Date |
|:--|:--:|:--:|:--:|:--|:--|:--:|:--|
| L1 Diagnostic Radiology | 45 | ✅ | ✅ MM 1–30, EN 31–45 | `output/RADIOLOGY-BASICS.html` | ✅ `1. Diagnostic Radiology.md` | 27 | Aug 18 |
| CT (L2 Computed Tomography) | 46 | ✅ | ✅ full, Myanmar | `output/CT-STUDY.html` | ✅ `2. Computed Tomography.md` | 22 | Aug 20 |
| **UTI** *(Oxford Handbook Ch.6 — Infections & inflammatory conditions)* | 55 | ✅ | ✅ **full, all Myanmar** | `output/UTI-STUDY.html` | ✅ `6. Infections and Inflammatory Conditions.md` | 77 | Aug 24 |
| **RESPI (Respiratory)** | 100 | ✅ | ✅ full, Myanmar | `output/RESPI-STUDY.html` | ✅ `5. Respiratory Radiology.md` | 32 | Aug 21 |
| **GI Radiology** | 109 | ✅ | ✅ full, Myanmar | `output/GI-STUDY.html` | ✅ `3. GI Radiology.md` | 44 | Aug 21 |
| **HEPATOBILIARY** | 49 | ✅ | ✅ full, Myanmar (Claude drove Gemini) | `output/HEPATOBILIARY-STUDY.html` | ✅ `4. Hepatobiliary Radiology.md` | 31 | Aug 21 |
| CVS | 116 | ✅ **rendered Aug 22** | ⬜ | ⬜ | ⬜ | ⬜ | — |
| **CARDANAT** (Cardiac Anatomy) | 18 | ✅ | ⚠️ **Claude-written, not Gemini** | `output/CARDANAT-STUDY.html` | ✅ `7. Cardiac Anatomy.md` | 10 | Aug 24 |
| **CVSEXAM** (Hx, Exam & Assessment of CVS) | 61 | ✅ | 🟡 **Gemini, slides 1–40 only** | `output/CVSEXAM-STUDY.html` | ✅ `8. History, Examination & Assessment of the CVS.md` | 12 | Aug 24 |
| **VALVE** (Valve Surgery) | 25 | ✅ | ⚠️ **Claude-written, not Gemini** | `output/VALVE-STUDY.html` | ✅ `9. Valve Surgery.md` | 10 | Aug 24 |
| **VASCANAT** (Vascular Anatomy) | 24 | ✅ | ⚠️ **Claude-written, not Gemini** | `output/VASCANAT-STUDY.html` | ✅ `10. Vascular Anatomy.md` | 10 | Aug 24 |
| PVEXAM · ATHERO · ISCHLIMB · ULCER · AORTA · ANEURYSM · VTE · VARICOSE · VARIEXAM · AVM · AVF · VASCTRAUMA | 443 | ✅ **all rendered Aug 24** | ⬜ | ⬜ | ⬜ | ⬜ | — |
| **EMINTRO** (Emergency Medicine — Introduction) | 19 | ✅ | ⚠️ **Claude-written Myanmar, not Gemini** (TASTE #67) | `output/EMINTRO-STUDY.html` | ✅ `Emergency/1. Emergency Medicine - Introduction.md` | 14 ⬜ not pushed (Anki closed) | Sep 4 |
| **TRIAGE** (Hospital Triage) | 28 | ✅ | ⚠️ **Claude-written Myanmar, not Gemini** (TASTE #67) | `output/TRIAGE-STUDY.html` | ⬜ | ⬜ | Sep 4 |
| **SERIOUSILL** (Approach to Seriously Ill Patient) | 46 | ✅ | ⚠️ **Claude-written Myanmar, not Gemini** (TASTE #67) | `output/SERIOUSILL-STUDY.html` | ⬜ | ⬜ | Sep 4 |
| **BLS** (Basic Life Support) | 57 | ✅ | ⚠️ **Claude-written Myanmar, not Gemini** (TASTE #67) | `output/BLS-STUDY.html` | ⬜ | ⬜ | Sep 4 |
| MSK | 105 + 62 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | — |
| GU / Women / Breast | 139 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | — |
| Neuro | ? `.pptx` | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | — |
| Head & Neck | ? `.pptx` | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | — |

**Order was chosen deliberately:** Respiratory → GI → Hepatobiliary. Chest X-ray is the most
examined film and underpins the CVS cases; barium studies run through the case deck; hepatobiliary
is short and leans on GI anatomy.

**The 46-case recognition deck (`~/Downloads/imaging-pages/`) is already split and paired** —
`case01_img_*.png` + `case01_ANSWER_*.png`. It needs no pipeline at all.

---

## UTI — ✅ CLOSED, Aug 24

All 55 pages in. 44 blocks, no gaps, 10 HIGH (22%), 77 Anki cards.
Pages 11–20 came back in English and were rewritten into Myanmar; everything else came
from Gemini. Page numbering was verified against the book's own running heads.

**The chapter is not all UTI** — it is Oxford Handbook of Urology Ch.6 *Infections and
inflammatory conditions*. `UTI` remains the deck code. See `TASTE.md` #47.

---

## Cardiac + Vascular stream — opened Aug 24

Sky forwarded **22 decks** into the Telegram "Claude" group (General topic) on 24 Aug.
All are downloaded to `~/Downloads/cardiac-stream/` and **all 16 unstudied ones are rendered —
571 slides, 0 corrupt.** LibreOffice was installed this session, so `.pptx`/`.ppt` now convert
normally and `render_deck.sh` works unchanged.

**Six decks were already studied** and have vault notes from July/August: Intro to Cardiac
Surgery, Cardiac Physiology, CABG, Pericardial Effusion, Cardiac Injury, Congenital.

**Gemini went unreliable partway through** — it began silently dropping sends (message goes,
no chat created, no error). CVSEXAM 41–50 failed three times in a row. Remaining batches are
written out ready to paste in **`NEXT-CARDIAC-BATCHES.md`**.

---

## Emergency Medicine stream — ✅ 4 DECKS CLOSED, 4 Sep 2026

Sky asked for four decks in one go and said **Claude writes the Myanmar, not Gemini**
(`TASTE.md` #67) — the Gemini paste loop was costing him a whole evening per deck.
All four PDFs had **no text layer**, so every slide was read by vision before writing.

| Deck | Slides | Blocks | HIGH | Page | Note |
|:--|--:|--:|--:|:--|:--|
| **EMINTRO** | 19 | 17 | 5 (29%) | ✅ `EMINTRO-STUDY.html` | history compressed per #69 |
| **TRIAGE** | 28 | 27 | 9 (33%) | ✅ `TRIAGE-STUDY.html` | rebuilt after the #70 parser fix |
| **SERIOUSILL** | 46 | 31 | 9 (29%) | ✅ `SERIOUSILL-STUDY.html` | ABCDE — highest clinical yield |
| **BLS** | 57 | 34 | 11 (32%) | ✅ `BLS-STUDY.html` | rebuilt after the #70 parser fix |

**All four: Myanmar by Claude, read off the slides.** Every page says so in its own footer,
and content added beyond the lecturer's slides is marked with a green **➕** line (#68).
All four pushed to Telegram **#School lectures** and added to `tools/lectures.tsv`.

**Three pipeline changes came out of this session:**
- `build_page.py` — `md()` now renders `**bold**` and `` `code` `` (they were leaking as literal
  asterisks into the 5-minute review) and tints `➕` lines green.
- `parse_gemini.py` — the 5-minute review now lives in **`raw/<DECK>_summary.txt`** (with a
  leading `# Title` line) instead of being hand-injected after the parse, where every rebuild
  silently discarded it.
- `parse_gemini.py` — bullet-as-heading guard + a SKIP>25% warning. `TASTE.md` #70.
- `clean()` + `md()` — bold now survives the pipeline and renders. It had been **deleted** from
  every block body and leaked as literal `**` into every summary. Three tangled faults, and two
  only became visible after the first was fixed. `TASTE.md` #71.

**Final built state — all four re-pushed after the fixes:**

| Deck | Blocks | HIGH | bold | ➕ added | stray `**` | Size |
|:--|--:|--:|--:|--:|--:|--:|
| EMINTRO | 17 | 5 (29%) | 240 | 3 | 0 | 2 MB |
| TRIAGE | 27 | 9 (33%) | 438 | 22 | 0 | 5 MB |
| SERIOUSILL | 31 | 9 (29%) | 622 | 27 | 0 | 11 MB |
| BLS | 33 | 11 (33%) | 556 | 30 | 0 | 11 MB |

**05 covers:** the 10 hepatobiliary modalities, Couinaud's 8 surgical segments (and them on CT),
ERCP vs PTC vs T-tube cholangiogram, fatty liver on US and CT, HCC in a cirrhotic liver, cirrhosis,
**haemochromatosis vs haemosiderosis on T2w MRI — the spleen is the discriminator**, liver abscess
(US · CT · MRI), haemangioma with **centripetal infilling on delayed CT**, the **CT phase timings
(25 / 35 / 60–70 / 180 s, triple = HCC, delayed 5 & 10 min = haemangioma)**, cholangitis on ERCP,
normal biliary anatomy on T-tube cholangiogram, gallstones vs the normal neck fold, gallbladder
polyps and carcinoma, acute cholecystitis with perforation, **double duct sign**, MRCP, CBD filling
defects, pancreatic calcification, normal pancreas on US/CT, acute pancreatitis, pancreatic abscess
and pseudocyst, chronic pancreatitis, pancreatic trauma, splenomegaly, polysplenia, splenic artery
aneurysm and calcification.

Two slides carry **no readable caption** (19 and 21 — the presenter's overlay boxes cover them) and
the page says so on those slides instead of guessing. Slide 49 is labelled MRI but looks like CT —
also flagged on the page. Four pairs are the presenter's duplicates: 3/4, 11/12, 22/23, 33/34.

**06 covers:** the four modalities, fracture types (path of the # line, anatomical classification,
the 9-type summary table), greenstick/plastic/distraction, delayed/non-/malunion, the 3 healing
phases with their week numbers, dislocation vs subluxation, **Salter-Harris I–V**, osteomyelitis
acute and chronic (**sequestrum · involucrum · cloaca · Brodie abscess**), **Lodwick's patterns with
their percentages**, **Edeikin's periosteal reactions**, tumour matrix, border of the lesion, the
7-step tumour checklist, septic arthritis vs rheumatoid arthritis, osteoarthritis (**Ahlbäck 1–5**,
**Kellgren–Lawrence 0–4**), Charcot's joint, the benign lesions (simple bone cyst, **GCT 3E sign**,
chondroblastoma, enchondroma, osteochondroma, osteoma, osteoid osteoma) and the malignant ones
(**OGS**, **Ewing**, **chondrosarcoma**, **multiple myeloma**, lytic and blastic metastasis).

🔴 **This deck is where TASTE #78, #79 AND #80 came from — and #79 was wrong.**
The first build padded every photo slide with exam boxes (#78). The second build swung too far and
**retyped the slide captions** — he saw the Salter-Harris page repeating "Type I — Physis fracture"
and said *"you are not explaining me... just rewriting from the picture."* **#80 is the correction:
explain the slide, never retype it.** Decks 06 and 07 were both rebuilt from scratch under #80.

(original note) Half of it is uncaptioned photographs — an
X-ray machine, a fluoroscopy room, bare radiographs. The first draft gave every one of them a 🌟
Exam box of added knowledge; he stopped it mid-build. **The page now carries only what is on the
slide**, and the ~50 picture-only slides get one line saying what they are. Roughly 30 slides carry
no caption at all and say so.

**07 covers:** the four modalities again, arthrograms (shoulder, hip), the machines (64/128 slice
CT, 1.5 Tesla MRI, angiography, open vs closed MRI), **x-ray vs MR for density and soft tissue**,
ultrasound of soft-tissue layers, **MR is NOT sensitive to small calcification**, plain radiograph
advantages, **the 7 signs of bone disease in plain x-ray**, decreased/increased bone density split
localize vs generalize (giant cell tumor · osteoporosis · osteosarcoma · osteopetrosis), periosteal
reaction, trabecular pattern, **"One view is No view"**, **the rule of two — all 20**, two-view and
extra-view examples (posterior dislocation, radial head Fx, scaphoid Fx), ultrasound indications and
tendon studies, CT advantages and its fracture/dislocation/coalition examples, MRI advantages,
**long bone normal anatomy**, and **DDH with its numbers and the four hip lines**.

**08 covers:** three lectures in one deck. **Breast** — screening ages, CC/MLO views, malignant vs
benign calcification, cyst vs fibroadenoma on US, **BI-RADS 0–6**, and the MRI indications.
**Obstetric & gynae** — pregnancy scan timings, omphalocele vs gastroschisis, incomplete abortion,
**ectopic (A-B-P)**, placenta praevia/accreta, TVS for fibroid/polyp/endometrium, ovarian pathology,
dermoid, **SIS vs HSG**, Ca cervix and endometrial staging, uterine anomalies, and **MRI = local /
CT = distant**. **Uroradiology** — the obstruction map, KUB, stag-horn, nephrocalcinosis, US for
hydronephrosis, **IVU timings**, MCUG and VUR, urethral stricture, CT KUB for colic, **AML vs RCC**,
**RCC vs TCC**, TB autonephrectomy, DSA, **RAS**, MRI contraindications, renogram, and the request
form / patient preparation checklists.

🔴 **This deck produced TASTE #82.** Two repeat photographs were not given their own entries, so
everything from slide 18 on was written one — then two — numbers early and the text sat beside the
wrong picture. Every count in the self-check passed; only opening the page caught it. The content
file now carries a **remap block** that fixes the keys and every "slide N" cross-reference — keep it
as the worked example.

**09 covers:** the four modalities, head US (why it only works in neonates, its indications, and
the sagittal/coronal anatomy), CT brain (advantages, indications, the anatomy at basal-ganglia level,
the cisterns, axial/coronal/sagittal), **the six varieties of ICH** with EDH vs SDH by shape, SAH in
the cisterns, MCA territorial infarct, metastasis, encephalitis, skull-base sutures, then MRI —
**T1 vs T2 vs FLAIR**, BRAVO, **TOF MRA**, contrast T1, **DWI + ADC**, SWAN and microbleeds.

🔴 **Deck 09 is where the MCQ box came back (TASTE #83).** #78 and #79 had stripped it out entirely;
he asked for it back mid-build. It now sits on **20 of 48 slides** — the ones with a testable fact —
carrying the discriminator an exam actually asks (EDH lucid interval, DWI+ADC pairing, WW2 for T2,
thunderclap headache → non-contrast CT). **Decks 06, 07 and 08 do NOT have it yet** — they were
built under #78/#79. Ask him before rebuilding them (TASTE #81).

**Still to do for all nine:** vault notes, Anki cards.

---

## 🩻 Radiology decks — the imaging-page pipeline (no Gemini, TASTE #75)

`montage_deck.sh` → Claude reads the sheets → `imaging-content/<deck>.py` → `build_imaging_page.py`.
From 13 Sep the page is a **slide viewer**, not a scroll — TASTE #76.

| Deck | Slides | Key 🌟 | Page | Size | Pushed |
|:--|--:|--:|:--|--:|:--|
| 01 Respiratory | 100 | 58 | `output/imaging/01-RESPIRATORY-STUDY.html` | 11 MB | 13 Sep (rebuilt as viewer, re-pushed) |
| 02 Respiratory Part 2 | 31 | 13 | `output/imaging/02-RESPIRATORY-PART2-STUDY.html` | 3.4 MB | 13 Sep |
| 03 Cardiovascular | 116 | 51 | `output/imaging/03-CARDIOVASCULAR-STUDY.html` | 9.7 MB | 13 Sep |
| 04 GI | 109 | 41 | `output/imaging/04-GI-STUDY.html` | 8.4 MB | 13 Sep |
| 05 Hepatobiliary | 49 | 14 | `output/imaging/05-HEPATOBILIARY-STUDY.html` | 5.2 MB | 13 Sep |
| 06 MSK | 105 | 49 | `output/imaging/06-MSK-STUDY.html` | 7.0 MB | 13 Sep — **rebuilt under TASTE #80 and re-pushed** |
| 07 MSK Part 2 | 62 | 26 | `output/imaging/07-MSK-PART2-STUDY.html` | 4.9 MB | 13 Sep — **rebuilt under TASTE #80 and re-pushed** |
| 08 GU · Women · Breast | 139 | 63 | `output/imaging/08-GU-WOMEN-BREAST-STUDY.html` | 14.8 MB | 13 Sep |
| 09 Neuro Imaging | 48 | 20 | `output/imaging/09-NEURO-STUDY.html` | 4.0 MB | 13 Sep — **first deck with the MCQ box back (TASTE #83)** |

**02 covers:** lung CA + mediastinal nodes, brain mets, CT-guided biopsy, fibrosing alveolitis,
silhouette sign, aspiration pneumonia, bronchogenic carcinoma, mucous bronchogram / obstructive
collapse, PE (CTPA · saddle · DVT source), lung abscess air-fluid level, benign nodule, the four
emphysemas, bronchiectasis, honeycomb lung, pleural calcification, the **4 T's of the anterior
mediastinum**, pleural effusion on US, LUL atelectasis.

**03 covers:** PA/AP technique, the 6 modalities, chamber borders on PA and lateral, CTR, the
**5-step approach to congenital heart disease** (situs → aortic arch side → chamber enlargement →
pulmonary vascularity → bone/soft tissue), cardiomyopathy, pericardial effusion, Ebstein's,
Kerley lines, pulmonary oedema, pulmonary hypertension, aortic dissection, **acyanotic vs cyanotic
with high/low pulmonary vascularity**, ASD · VSD · PDA · TOF · coarctation, and the valve lesions
(MS, MR, PS, AS). ⚠️ Slide 116 of the deck says "rib notching in PDA" — the deck's own slides 89–92
put rib notching under coarctation; the page flags the contradiction in a red box.

**04 covers:** the 5 patterns of an abnormal barium study, intrinsic vs extrinsic by angle, the four
fluoroscopy studies and what each one reaches, barium enema contraindications, oesophagus (CA, varices,
leiomyoma, corrosive, Candida/herpes, achalasia, hiatus hernia, foreign body), stomach (benign vs
malignant ulcer, Carman meniscus, linitis plastica), small vs large bowel obstruction, Crohn's vs TB,
scleroderma, colonic polyps, apple core, UC vs Crohn's, and intussusception.

**05 covers:** the 10 hepatobiliary modalities, Couinaud's 8 surgical segments (and them on CT),
ERCP vs PTC vs T-tube cholangiogram, fatty liver on US and CT, HCC in a cirrhotic liver, cirrhosis,
**haemochromatosis vs haemosiderosis on T2w MRI — the spleen is the discriminator**, liver abscess
(US · CT · MRI), haemangioma with **centripetal infilling on delayed CT**, the **CT phase timings
(25 / 35 / 60–70 / 180 s, triple = HCC, delayed 5 & 10 min = haemangioma)**, cholangitis on ERCP,
normal biliary anatomy on T-tube cholangiogram, gallstones vs the normal neck fold, gallbladder
polyps and carcinoma, acute cholecystitis with perforation, **double duct sign**, MRCP, CBD filling
defects, pancreatic calcification, normal pancreas on US/CT, acute pancreatitis, pancreatic abscess
and pseudocyst, chronic pancreatitis, pancreatic trauma, splenomegaly, polysplenia, splenic artery
aneurysm and calcification.

Two slides carry **no readable caption** (19 and 21 — the presenter's overlay boxes cover them) and
the page says so on those slides instead of guessing. Slide 49 is labelled MRI but looks like CT —
also flagged on the page. Four pairs are the presenter's duplicates: 3/4, 11/12, 22/23, 33/34.

**06 covers:** the four modalities, fracture types (path of the # line, anatomical classification,
the 9-type summary table), greenstick/plastic/distraction, delayed/non-/malunion, the 3 healing
phases with their week numbers, dislocation vs subluxation, **Salter-Harris I–V**, osteomyelitis
acute and chronic (**sequestrum · involucrum · cloaca · Brodie abscess**), **Lodwick's patterns with
their percentages**, **Edeikin's periosteal reactions**, tumour matrix, border of the lesion, the
7-step tumour checklist, septic arthritis vs rheumatoid arthritis, osteoarthritis (**Ahlbäck 1–5**,
**Kellgren–Lawrence 0–4**), Charcot's joint, the benign lesions (simple bone cyst, **GCT 3E sign**,
chondroblastoma, enchondroma, osteochondroma, osteoma, osteoid osteoma) and the malignant ones
(**OGS**, **Ewing**, **chondrosarcoma**, **multiple myeloma**, lytic and blastic metastasis).

🔴 **This deck is where TASTE #78, #79 AND #80 came from — and #79 was wrong.**
The first build padded every photo slide with exam boxes (#78). The second build swung too far and
**retyped the slide captions** — he saw the Salter-Harris page repeating "Type I — Physis fracture"
and said *"you are not explaining me... just rewriting from the picture."* **#80 is the correction:
explain the slide, never retype it.** Decks 06 and 07 were both rebuilt from scratch under #80.

(original note) Half of it is uncaptioned photographs — an
X-ray machine, a fluoroscopy room, bare radiographs. The first draft gave every one of them a 🌟
Exam box of added knowledge; he stopped it mid-build. **The page now carries only what is on the
slide**, and the ~50 picture-only slides get one line saying what they are. Roughly 30 slides carry
no caption at all and say so.

**07 covers:** the four modalities again, arthrograms (shoulder, hip), the machines (64/128 slice
CT, 1.5 Tesla MRI, angiography, open vs closed MRI), **x-ray vs MR for density and soft tissue**,
ultrasound of soft-tissue layers, **MR is NOT sensitive to small calcification**, plain radiograph
advantages, **the 7 signs of bone disease in plain x-ray**, decreased/increased bone density split
localize vs generalize (giant cell tumor · osteoporosis · osteosarcoma · osteopetrosis), periosteal
reaction, trabecular pattern, **"One view is No view"**, **the rule of two — all 20**, two-view and
extra-view examples (posterior dislocation, radial head Fx, scaphoid Fx), ultrasound indications and
tendon studies, CT advantages and its fracture/dislocation/coalition examples, MRI advantages,
**long bone normal anatomy**, and **DDH with its numbers and the four hip lines**.

**08 covers:** three lectures in one deck. **Breast** — screening ages, CC/MLO views, malignant vs
benign calcification, cyst vs fibroadenoma on US, **BI-RADS 0–6**, and the MRI indications.
**Obstetric & gynae** — pregnancy scan timings, omphalocele vs gastroschisis, incomplete abortion,
**ectopic (A-B-P)**, placenta praevia/accreta, TVS for fibroid/polyp/endometrium, ovarian pathology,
dermoid, **SIS vs HSG**, Ca cervix and endometrial staging, uterine anomalies, and **MRI = local /
CT = distant**. **Uroradiology** — the obstruction map, KUB, stag-horn, nephrocalcinosis, US for
hydronephrosis, **IVU timings**, MCUG and VUR, urethral stricture, CT KUB for colic, **AML vs RCC**,
**RCC vs TCC**, TB autonephrectomy, DSA, **RAS**, MRI contraindications, renogram, and the request
form / patient preparation checklists.

🔴 **This deck produced TASTE #82.** Two repeat photographs were not given their own entries, so
everything from slide 18 on was written one — then two — numbers early and the text sat beside the
wrong picture. Every count in the self-check passed; only opening the page caught it. The content
file now carries a **remap block** that fixes the keys and every "slide N" cross-reference — keep it
as the worked example.

**09 covers:** the four modalities, head US (why it only works in neonates, its indications, and
the sagittal/coronal anatomy), CT brain (advantages, indications, the anatomy at basal-ganglia level,
the cisterns, axial/coronal/sagittal), **the six varieties of ICH** with EDH vs SDH by shape, SAH in
the cisterns, MCA territorial infarct, metastasis, encephalitis, skull-base sutures, then MRI —
**T1 vs T2 vs FLAIR**, BRAVO, **TOF MRA**, contrast T1, **DWI + ADC**, SWAN and microbleeds.

🔴 **Deck 09 is where the MCQ box came back (TASTE #83).** #78 and #79 had stripped it out entirely;
he asked for it back mid-build. It now sits on **20 of 48 slides** — the ones with a testable fact —
carrying the discriminator an exam actually asks (EDH lucid interval, DWI+ADC pairing, WW2 for T2,
thunderclap headache → non-contrast CT). **Decks 06, 07 and 08 do NOT have it yet** — they were
built under #78/#79. Ask him before rebuilding them (TASTE #81).

**Still to do for all nine:** vault notes, Anki cards.

---

## Medical Year-4 Telegram Channel Export — ✅ EXPORTED, Oct 17, 2026
Target: `https://t.me/+xPtFzuVuClQyYTU1` (Channel ID: `-1002743949962`, "Medical Year-4").
Retrieved all **1,620 messages** using existing terminal session (`tools/telethon_export_channel.py`).
- Raw export: `exports/Medical_Year-4/result.json` (631 KB).
- Attachment manifest: `exports/Medical_Year-4/ATTACHMENTS_MANIFEST.csv` (213 docs/PDFs indexed).
- Clean study batches: `exports/Medical_Year-4/clean_study_batches/` (batch_01.md, batch_02.md with 93 exam/discussion posts).
- Vault summary: `obsidia/Year 4/00 - Channel Index.md`.

