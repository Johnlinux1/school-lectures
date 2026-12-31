# ME.md — how Sky learns (read before writing any prompt)

Each line: what's true · where it came from. Update it when he teaches you something new.

## Who
- Year 4 medical student, Yangon. English is his second language — Gemini explains in Myanmar,
  medical terms stay in English (the exam is in English).
- Studies from photos of the book / lecture slides + Gemini. It works — treat it as the method.
- Now (Nov 2026): **OG** (book: *Essential OG Notes for Final Part II*, plan in
  `obsidia/Year 4/OG/00 - OG Mock Plan.md`) and **Forensic**.
- OG exam = **OSCE 50%** · SAQ 25% · MCQ 25%. Forensic = definitions word for word.
- 8 Nov: studying for the **OG SAQ paper** from a class topic list (in `LOG.md`) → use
  `prompts/OG-SAQ-topic.md`.
- 11 Nov: SAQ topics done → **OG MCQ (SBA) paper**, 6 hours left → `prompts/OG-SBA-block.md`
  (one reply per block, plan in `LOG.md`).

- 18 Nov: **Child exam ~1.5 months away → NOT cram.** He can read more; teach SAQ and SBA equally, fuller WHY. Child Step-1 prompts built on his OG-SAQ-topic lines.
- 18 Nov: **Child (Paediatrics)** starts — theory book + Pediatric OSCE guide (`CHILD-BOOKS.md`),
  templates `prompts/CHILD-theory-batch.md` and `prompts/CHILD-OSCE-history.md`.

## How he learns best
- 🔴 **One continuous story, in flow.** Not separate sections. Each idea should explain the next
  so he just keeps reading and it makes sense. Numbers, buzzwords, traps, mnemonics, links go
  INSIDE the story where they belong. *(2 Nov, HIV: 13 separate parts = "ineffective as flow
  state learning")*
- 🔴 **Nothing may interrupt the story** — no page numbers, sources, emoji markers, questions
  or "So far" lines inside it. Bold is the only highlight. Each paragraph opens with the "why"
  the last one raised. Every extra (numbers list, traps, questions, page map) goes AFTER the
  story. *(2 Nov: "i don't like those page numbers popping up" → "feels like distruption of flow")*
- **Core idea first, mechanism over lists** — he can't memorize word lists; show WHY so the
  symptoms follow by themselves. *(OG-PROMPT, 29 Sep)*
- Linking flow, Feynman, buzzwords, "Highlight / Exam common idea" on the important parts only.
  *(his own prompt)*
- Wants to remember for **10 days** with little time → recall questions while reading, MCQs and
  SAQs after, Anki cards, Day 1/3/7/10 blank-page recall.
- **Reads the book himself AFTER Gemini** to catch gaps → prompt has Gemini stop, give a book
  checklist, and wait for "MISSED:". Tests come after that, from the complete material. *(2 Nov)*
- Likes visible payoff — things he can tick, a number that moved.

- 🔴 **Zip / unzip memory (8 Nov).** Every list → a short chain of 3–6 keywords linked by WHY
  (time order / cause → effect), which he expands into the full answer. Loose word lists fail.
- 🔴 **Cram mode (Nov, exams close):** one read must teach AND memorize — build the chains
  inside the explanation, not as homework after.

- 🔴 **Anki in every prompt (19 Nov):** *"add anki prompt for future prompts… i want good cards"* → STEP 3 ANKI from `prompts/ANKI-cards.md`: one fact a card, why/vignette/look-alike/trap cards, importable text.
- **Self-tests by covering the answer** — every question comes WITH its answer below a
  "⬇️ ANSWER BELOW" line. Never "answer first and I'll mark it". *(8 Nov)*

- 🔴 **No more book (11 Nov, MCQ cram):** *"i won't be reading the textbook again… gemini's reply gotta
  have every important mcq point… if there are classifications he gotta tell me, not one point
  and skip."* Gemini's reply is his ONLY source → full classifications/lists/doses/numbers, all items,
  + a page-by-page "nothing missed" sweep. Overrides "reads the book after Gemini" for the MCQ blocks.

- 🔴 **Explain, don't list (11 Nov, after Gemini's block-8 story):** *"the explanation part has more facts than
  explanation… i wanna be like ahhh cuz of this, these happen… not this this this happen at this time… that's
  not explanation, that's just telling me the facts."* The story must be CAUSE → EFFECT chains where each sentence
  follows from the last. Facts with no reason go to the reference parts, never into the story. Coverage and
  understanding are two different parts of the reply — don't mix them.

- 🔴 **What he actually reads (11 Nov):** the STORY (all of it, slowly), the "If this → then this" lines, and traps IF
  each is one short sentence. He skips tables, number lists, "do this" parts and anything marked "see part 4".
  So everything he must learn goes INSIDE the story, each fact with its own because; the decision path is short
  "If → then", with "→ do … (not …)" only for ⭐ high-yield scenarios; traps are one short sentence.

- 🔴 **Gemini's SAQ explanation style is the one he LOVES (11 Nov, diabetes sample):** spoken Myanmar (…တယ်/ပါတယ်), a
  "road" chain announced first then walked step by step, plain spoken questions, each sentence adds ONE new step.
  He dislikes formal "အဘယ်ကြောင့်ဆိုသော်" (longer) and repeating the previous sentence's reason ("…များလာသောကြောင့်
  ဖြစ်သည်။ …များလာသောကြောင့်"). SBA answers: one compact line.

## How he wants the prompt
- 🔴 **Myanmar must be a hard rule near the top**, not a bracket — with a long English-heavy
  prompt Gemini answered in English (11 Nov). Every prompt: the 🔴 LANGUAGE line + Gemini prints
  a CHECK line at the end.
- 🔴 **Gemini takes max 10 photos per message** (11 Nov) → any block over 10 pages gets a
  "PHOTOS COME IN N PARTS" line, split by topic, "Got part 1 — send part 2" in between.
- 🔴 **Copy-paste only. Never make him edit or fill blanks.** *(2 Nov)*
- One whole block. Never "add this line here".
- Page numbers only in the book checklist after the story — never inside the explanation.
- Mnemonics: give the FAMOUS ones (he asked, 18 Nov) inside the story; never invent — Gemini forced "CARS" for PMTCT. *(2 Nov)*

- 2 Dec: For a first read of forensic medicine, Sky wants a sense of the whole selected section and its vocabulary before the detailed exam questions.
- 5 Dec: In a casual first look at Grade 12 biology, Sky wanted one example carried through the explanation. Show why an example belongs, and explain a new term through something concrete before using it in a summary or classification.
- 17 Dec: For forensic first reads, teach in day-to-day spoken Myanmar, like a friend explaining over tea. Avoid stiff or office Burmese and “နော်”. Expand every abbreviation on first use and explain unfamiliar legal or medical terms in plain Myanmar as soon as they appear. Carry one concrete medical example through the story. Keep exam definitions, legal clauses, and written model answers in accurate English. Use the same relaxed spoken Myanmar for case explanations and Anki hooks.

- 31 Dec: Paediatrics (Child) exam is MCQ (SBA) + SAQ ONLY; detailed treatment is tested next year, NOT this year. Prioritize pathophysiology/WHY, classifications, diagnostic criteria, clinical features (buzzwords, murmurs, signs), key investigations (CXR, ECG, Echo, labs), complications, and look-alikes/traps. Keep treatment brief and high-yield only (principles, first-line drug class, timing, classic contraindications/traps — no detailed per-kg doses/ward protocols unless a famous MCQ trap). Allow jumping directly from STEP 1 → STEP 3 ANKI without STEP 2 when short on time; cap Anki treatment cards at 2–3 high-yield management cards per disease; no "နော်".
