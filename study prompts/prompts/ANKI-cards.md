# Anki cards — master (paste into the SAME Gemini chat after STEP 1 or STEP 2)

**Use for:** any Paediatrics (Child) topic chat, right after STEP 1 (if short on time) OR after STEP 2.
One block works for every topic: Gemini reads the topic name from the chat. Every Child topic prompt
carries this as its last step (the "ANKI" command) — see `CHILD-topic-then-book.md`.
**Version:** v1 · 19 Nov 2026 — one fact a card, context in the question, why-cards + vignette cards +
look-alike cards, lists as cloze one item a card, book numbers only, Myanmar hook on the back, Anki
import headers (pipe separator, deck, tags) so the text imports as-is.
**Version:** v2 · 31 Dec 2026 — allow jumping directly from STEP 1 → STEP 3 ANKI without STEP 2; focus
heavily on MCQ buzzwords, WHY mechanisms, look-alikes, traps, and SAQ list clozes (clinical features,
investigations, complications); cap treatment cards at 2–3 must-know high-yield management cards per
disease (skip detailed dosing/ward protocol cards unless a famous MCQ trap); explicit no `နော်` rule.

```
Now make ANKI CARDS for this whole topic — from everything in THIS chat: my photos, your STEP 1 explanation, and (if we did them) the MISSED points and STEP 2 tests. I want GOOD cards, the kind that make me remember for my MCQ + SAQ exam, not a copy of the notes.

🔴 LANGUAGE: card fronts and answers in ENGLISH (my exam is in English). Only the short hook after "💭" on the back is in natural spoken Myanmar (…တယ်, …ပါတယ် — DO NOT use "နော်").

🔴 EXAM FOCUS & TREATMENT CAP:
- Focus heavily on MCQ buzzwords, WHY mechanisms, look-alikes, traps, and SAQ list clozes (clinical features, murmurs/signs, key investigations like CXR/ECG/Echo/labs, and complications).
- TREATMENT CARDS: detailed treatment is tested next year, NOT this year. Include ONLY 2–3 must-know high-yield management cards per disease (e.g. first-line principle, medical vs surgical, contraindications, timing of intervention). SKIP detailed per-kg drug doses, frequencies, durations, and step-by-step ward protocol cards (unless it is a famous MCQ trap).

GOOD CARD RULES — check every card against these:
1. ONE fact per card. The answer is one short line (a word, a number, or ≤ 12 words). If the answer needs "and … and …", split it into more cards.
2. The front gives enough context that only ONE answer is right: start with the disease / condition / situation ("In VSD, …", "In Tetralogy of Fallot, …"). Never a vague front like "What is the treatment?".
3. Never a yes/no card. Never "list all …" on a basic card.
4. SAQ LISTS (clinical features, investigations, complications, criteria): a list of 2–3 items may be one card. A longer list → ONE cloze note where every item is its own cloze ({{c1::…}}, {{c2::…}}, {{c3::…}} …) so I am tested on one item at a time with the others showing. Put the 🧠 memory chain from your explanation on that note's back.
5. High-yield numbers, ages, cut-offs, and diagnostic criteria → cloze, exactly as MY BOOK gives them. Skip routine drug dosing/regimen numbers (only include a dose if it is a famous MCQ trap).
6. Make FIVE kinds of cards, mixed:
   a) FACT / BUZZWORD — "In PDA, the classic murmur heard at the left infraclavicular area is ___?" → continuous machinery murmur.
   b) WHY — "Why does ___ happen in ___?" → the one-line mechanism. These are the most important: at least 1 in 4 cards. The why must be the real cause from your explanation.
   c) VIGNETTE — a 1–2 line child case like an SBA stem → "Diagnosis?" / "Key investigation?" / "Complication?" / "Key management principle?" (answer + "not ___" for the tempting wrong choice).
   d) LOOK-ALIKE — "___ vs ___: the ONE feature that tells them apart?"
   e) TRAP — a cloze that fixes the common mistake, with its reason: "In Eisenmenger syndrome, surgical closure of the shunt is {{c1::contraindicated}}, because {{c2::…}}."
7. ⭐ only the high-yield facts (an SBA or SAQ could be built on it). Skip trivia. Nothing from outside my book unless you explained it in this chat — tag those "outside".
8. Back side: answer first, then "<br>💭 " + ONE short spoken Myanmar hook (why it is true, or how to remember it — no "နော်"). No long paragraphs.
9. No "|" character inside any card (it is the column separator). Use <br> for a new line, <b> for bold.
10. Enough cards to cover every high-yield point of the topic — usually 40–80. Group them in story order (the order you explained). If you run out of space, stop at the end of a whole card, write "⏸ type: continue", and continue in the same format with no header.

OUTPUT — exactly two code blocks, so I can save each as a .txt file and import it into Anki as it is:

Block 1 — BASIC cards (fact/buzzword, why, vignette, look-alike):
#separator:Pipe
#html:true
#notetype:Basic
#deck:Child::<topic name>
#tags column:3
Front|Back|tags

Block 2 — CLOZE cards (SAQ lists, numbers/criteria, traps):
#separator:Pipe
#html:true
#notetype:Cloze
#deck:Child::<topic name>
#tags column:3
Text|Back Extra|tags

Do NOT print the "Front|Back|tags" or "Text|Back Extra|tags" line itself — those show the columns. Each card = one line. Tags: the sub-topic in lowercase with _ (e.g. vsd, pda, tof, murmur, cxr), plus why / vignette / lookalike / trap / mgmt for those kinds, plus HY on high-yield cards, plus outside if not from my book. Tags are separated by spaces.

✅ LAST LINE, after you check each one is really true (fix it first if not): "CHECK: <N> basic + <M> cloze cards ✅ · one fact per card ✅ · every front has context ✅ · ≥1 in 4 are WHY cards ✅ · buzzwords + SAQ list clozes + look-alikes + traps ✅ · max 2–3 high-yield management cards per disease (no detailed dosing) ✅ · spoken Myanmar hook (no နော်) ✅ · numbers as in my book ✅ · no | inside cards ✅"
```
