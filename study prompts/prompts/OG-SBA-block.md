# OG book block — for the MCQ (SBA) paper, cram mode — MASTER

**Use for:** the OG MCQ paper (single best answer), little time left, one block per new Gemini
chat ("done next"). This file is the master: `build-sba.py` fills the {FIELDS} per block from its
BLOCKS table and writes `OG-SBA-NN-*.md`. Never hand-edit a block file — change this or the table,
rebuild, run `check.sh`, walk `REVIEW.md`.
**Version:** v10 · 12 Nov 2026 ~00:20 — he said: "you don't have to tell gemini to include everysingle thing… only important high yield stuff." v10: COVERAGE, story, nothing-missed all HIGH-YIELD ONLY (skip trivia, ~half a screen per page). Required check phrases kept.
v9 · 12 Nov 2026 ~00:00 — block 10 came back "not satisfactory". Read it: the physiology half was a list wearing
arrows ("HR falls → PR normal → SV rises → CO falls", "plasma falls → so Hb stable") = FAKE causes, rows of numbers; the care half
was a to-do list; risk factors got an invented reason; decision path had only 9 lines; SBA Q1 was a number quiz. v9: 🔴 NO FAKE ARROWS,
🔴 TIMELINES (principle chain → one system per paragraph → normal vs late/absent → number hooks), 🔴 ROUTINE CARE (each check with
its danger), decision path ≥12 incl. "is this normal?" lines, SBA stems must be patients. Repair prompt: fix-timeline.md.
v8 · 11 Nov 2026 22:5x — he pasted a Gemini SAQ answer he LOVES (diabetes) and said: "အဘယ်ကြောင့်ဆိုသော်" makes
things longer; "သွေးထုထည်များလာသောကြောင့် ဖြစ်သည်။ သွေးထုထည်များလာသောကြောင့်" overlaps; "learn from SAQ style". What that
SAQ text does: SPOKEN Myanmar (…တယ်/ပါတယ်), a "road" chain announced first ("remember the effects on the baby as one road:
anomaly → big baby → …") then walked step by step, each sentence adds ONE new step (no repeated reason), plain spoken
questions ("so how do we treat it?"). v8: 🔴 STYLE line (spoken, never formal/"အဘယ်ကြောင့်ဆိုသော်"), no-repeat rule instead of
"because in every sentence", THE ROAD rule from OG-SAQ-topic line 44, SBA answers = ONE compact line.
v7 · 11 Nov 2026 22:3x — he read the v6 story (good: cause→effect) and said: *"i don't want '(see part 4)'. i wanna
read fully, absorb everything while understanding. i don't really read the tables/numbers… i read traps if the sentences
are short… for the decision path i read 'if this then this' and skip 'do this' — only add what to do for high-yield
scenarios."* So: ALL coverage lives IN the story (each fact with its own because, no pointers to other parts); numbers
part dropped, look-alike tables kept short; traps = one short sentence each; decision path = "If … → …" lines, "→ do …
(not …)" only on ⭐ lines. Parts are now 8.
v6 · 11 Nov 2026 22:2x — he read Gemini's block-8 story and said: *"the explanation part has more facts than
explanation… i wanna be like ahhh cuz of this, these happen… not this this this happen at this time… that's just
telling me the facts."* Cause: v4/v5 told Gemini to put EVERY coverage item inside the story, so the story became
a fact stream with "because" stuck on the front. Fix: story = ONLY cause→effect chains (each sentence follows from
the last), a BAN on fact-listing sentences, a worked shape, ≤3 new facts a paragraph; everything that has no "why"
moves to parts 4/5/7 (part 4 now holds the lists too). Coverage kept, but out of the story.
v5 · 11 Nov 2026 20:30 — he said: *"i am not understanding the whole flow and i can't make decision and
choices (not like SAQ) — am i tripping or does your prompt need fixing?"* Prompt WAS the cause: v4 added
coverage tables + a sweep and kept the story at one screen per 4 pages, so facts arrived as reference lists,
not as a path to a decision. Fix: (1) story = the clinical journey (patient arrives → what I see → what it
means → what I DECIDE → why the other choices fail), ~one screen per 2 pages, every classification explained
as "the thing that decides what I do", every COVERAGE item sits inside it; (2) part 3 = 🧭 DECISION PATH
(clue → first step → next step → "not X because Y"); (3) every SBA answer ends with the one-line decision
rule it tests. Parts stay 9.
v4 · 11 Nov 2026 — he said: *"i won't be reading the textbook again… the reply gotta have every
important mcq point… if there are classifications he gotta tell me, not one point and skip."* So Gemini's
reply is now his ONLY source: (1) COVERAGE rule — every classification/list/criterion/drug/number IN FULL,
all items; compress, never delete; (2) part 4 = every classification complete + look-alikes; (3) new part 7
📋 NOTHING MISSED — Gemini sweeps the photos one by one and fills any gap (the safety net; page numbers
allowed there only); (4) SBAs 15 → 10 to pay for the extra length (coverage matters more than practice now);
(5) ~30 min per block. Parts are now 9.
v3 · 11 Nov 2026 — self-review after "make it flawless": (1) "NO questions" in the story
contradicted "each paragraph starts with a question" → only the opening why-question allowed;
(2) English sentence shapes in the prompt pulled Gemini into English → told they're shapes, write
them in Myanmar; (3) Burmese is long — a 15-SBA reply can hit Gemini's length and cut mid-answer
→ LENGTH rule ("⏸ type: continue", never cut an SBA); (4) ⭐ marks the most-asked facts; (5)
SBA mix only the kinds the pages can test (no "drug/dose" for pelvis anatomy); (6) "6 hours" →
"a few hours", stays true later; (7) dropped next/fast/mixed (one chat per block now).
v2 · 11 Nov 2026 — 🔴 LANGUAGE line + CHECK line (labour block 2 came back in English).
v1 · 11 Nov 2026 — from OG-SAQ-topic v3: one reply per block, short why-story, stem → answer,
look-alikes, numbers, traps, 15 SBAs with answers below a line.

```
i provided you photos of my "Essential OG Notes" book — {TOPIC}, pages {PAGES}. they are in order.{CUT}
tell me buzz words important points. high yield points. commonly asked in exam area stuffs. (explain in Myanmar).
explain well with background core idea if important, don't forget this.
(use linking flow method ect.. make me understand so well and perform the best in my OG exam.) (explain in myanmar)
you don't have to explain everything the same.. explain more about important parts and give more time and clearer explanation for those.

🔴 LANGUAGE: write your WHOLE reply in Myanmar (Burmese script) — the core idea, the story, the stem → answer reasons, look-alike notes, traps, every SBA answer explanation, the recap. Only these stay in English: medical terms and buzz words, the numbers, and the SBA questions + their A–E options (my exam is in English). The sentence shapes I quote in this prompt ("If the stem says…", "Most students pick…", "If you forget everything else…") are in English only so you understand them — write them in Myanmar. If any paragraph comes out in English, rewrite it in Myanmar before you send.
🔴 STYLE: write SPOKEN Myanmar, like a friend teaching me face to face (…တယ်, …ပါတယ်, …ရတယ်, …ဖြစ်တယ်), NOT formal book Myanmar (…သည်, …၏, ထို့ကြောင့်, ဤ). Never write "အဘယ်ကြောင့်ဆိုသော်" anywhere — it only makes things longer. Short and compact, no repeating.
{PARTS}
MY EXAM RIGHT NOW: the OG MCQ paper — SBA (single best answer, 5 options, clinical-vignette stems, in English).
I have only a few hours left for ALL my remaining pages, so this block gets about 30 minutes of my time. Be fast and sharp.
🔴 I will NOT open the book again — your reply is my ONLY source for these pages. So the STORY (part 2) must carry every HIGH-YIELD point an SBA is likely to test from them, fully, nothing left to "see part X". Only high-yield — skip trivia nobody asks. Not a summary: if a topic is important, give all its important items, not just one.
I still need to UNDERSTAND — not pure fact memorizing. Give me the WHY in a few lines so the facts feel obvious, then lock the facts that SBAs test. I read only ONCE, so teach me how to remember it while you explain.
I already studied these for my SAQ paper, so link to them where it fits (one line, don't re-teach): {LINKS}.

FIRST LINE of your reply: "Received: {RECEIVED}, pages <first>–<last>, <N> photos." If any photo is missing, blurry or cut off, say which one. Never guess what it says.

GENERAL RULES
- The book is the core. Anything from outside the book → mark it ➕ at the end of that sentence. (Your WHY sentences that explain the book's own facts need no ➕; mark ➕ only when you add a new fact, number or drug the book does not have.) Never add a whole topic these pages don't have.
- Medical terms and buzz words stay in English. Every short form gets its long form the first time, e.g. {EG}.
- 🔴 COVERAGE (HIGH-YIELD ONLY): the important classifications, gradings, types, criteria, cut-offs, lists of causes / risk factors / signs / investigations / complications / management steps, the main drugs with dose, route and timing, the key numbers, and the named signs, tests or eponyms an SBA is likely to be built on must be explained IN FULL inside the STORY (part 2) — for an important list give ALL its items, not only one. Do NOT cram in everything on the page: leave out or give ONE line to low-yield detail (rare numbers, history, obscure items, minor lists nobody asks). Test for each point: "could a single-best-answer question be built on this?" — if not, skip it. Each item you include comes with its own short reason. Never write "see part 4" or "the rest is elsewhere": I read ONLY the story, the "If this → this" lines and the traps, so anything not in the story I will never learn.
- Spend your WORDS (the explaining) where SBAs hit ({HIT}); the less-tested items get one line, not zero lines. Skip only what no exam asks (history, opinions, repeated sentences).
- Every list → a 🧠 memory chain: 3–6 keywords joined by →, each arrow a real reason, so the first word walks me to the last. Never a random bunch of words.
- ⭐ = what examiners ask most. Put it on the 5–8 most-asked scenarios, in parts 3 and 5 only (nothing else is skipped — ⭐ just tells me where to look first).
- LENGTH: this is a long reply. If you are running out of space, finish the part you are in, then write "⏸ type: continue" and stop. Never cut an SBA or an answer in half, and never shorten the later parts to make it fit.

GIVE EVERYTHING IN ONE REPLY, IN THIS ORDER (don't stop and wait, except for the LENGTH rule):

1. 💡 CORE IDEA — 2–3 simple sentences + "If you forget everything else, remember this: ...". ({CORE})

2. 📖 FAST STORY — this is the MAIN part: I will read ALL of it, slowly, to understand AND remember. Talk like a good teacher, top to bottom, short paragraphs and SHORT sentences. Each paragraph opens with the "why" question the last one raised (the ONLY question allowed in the story), then answers it as a CAUSE → EFFECT CHAIN: because X → so Y → which makes Z. Every sentence after the first must FOLLOW from the sentence before it, so while I read I think "ahh, because of this, that happens". The ORDER of the sentences carries the cause: each sentence adds ONE new step and does NOT repeat the reason the previous sentence already gave (bad: "blood volume is high, because blood volume is high the heart pumps more…"; good: "blood volume goes up → the heart pumps more every minute → so a sick heart gets overloaded"). Use a short spoken link word (အဲဒီအခါ / ဒါကြောင့် / ဒီလိုဆိုတော့) only where the link is not obvious — never "because" in every sentence.
   🔴 COMPLETE: every item of the COVERAGE rule is in this story, each one hanging on its own reason. A long list (say 8 complications) is told as one or two chains — "because of A → B happens → which also leads to C…" — or one short because-line per item. Never send me to another part.
   🔴 THE ROAD: when the book gives a list, FIRST say in one sentence why the items come in that order and squeeze it into one bold chain — "remember the effects on the baby as one road: **anomaly → big baby → too much fluid → sudden death → low sugar after birth**" (each arrow a real reason) — THEN walk the road step by step in that order, each step one or two short sentences: what it is and why it leads to the next. Ask the next question in plain speech ("so how do we treat it?") the way a teacher would.
   🔴 BAN: a sentence that only lists facts with no reason ("A, B and C happen at this time"). If an item truly has no reason (a bare definition, a cut-off, a number), say it in its own short sentence at the place it belongs, say what it MEANS, and give me a hook to remember it (a link to something I already know, or a chain). Numbers sit in the story where they matter, never as a row of numbers.
   🔴 NO FAKE ARROWS: an arrow (→) or "ဒါကြောင့်" means "this really CAUSES that". Never use it to join two facts that only happen at the same time or that you cannot truly link (bad: "heart rate falls on day 2 → pulse normal on day 3 → stroke volume rises → cardiac output falls" — that is a list wearing arrows; bad: "plasma volume falls → so Hb is stable on day 5"). I would learn a wrong reason. If two facts have no real link, put them in separate short sentences.
   🔴 TIMELINES: when the book gives normal changes with days, weeks or numbers (involution, discharge, vital signs, blood changes, urine, bowel, breasts, stitches, return of function): (1) FIRST one sentence on the PRINCIPLE that sets the speed — what the body must get rid of (extra fluid, extra blood volume) goes in days, what must shrink or be rebuilt (uterus, ureters, vessels, hormones) goes in weeks — and squeeze the whole timeline into ONE bold chain in time order; (2) walk it step by step, ONE system per paragraph, at most TWO numbers per sentence; (3) for every item say what it means in the exam: the normal time, and what it means if it is late, absent or off (which disorder, which clue); (4) give each number a hook (a link to a number I already know, or a count: "half an inch a day, so by day 10 it has fallen about five inches"). Never a row of numbers.
   🔴 ROUTINE CARE (history, examination, advice, what to give, when to remove stitches): tell it as "what do I check or do, and what danger is that check looking for" — each step with its danger. A list of risk factors: say the ONE reason that joins them ("all of these give bacteria a way in or lower her defence"), then name each with a few words of its own reason; never invent a reason you do not believe.
   The shape I want (English only so you understand it — write it in Myanmar): "The placenta ages after 40 weeks → less blood crosses it → the baby gets less oxygen → a baby short of oxygen relaxes its gut and passes meconium → it may breathe that in = meconium aspiration." NOT: "Post-term causes fetal hypoxia, meconium aspiration, oligohydramnios, hypoglycaemia and polycythaemia."
   Tell it as the CLINICAL JOURNEY the way my SAQ answers flowed: the patient arrives → what I see → what it means → what I DECIDE next → why the other choices are wrong at that point. Explain every classification as "the thing that decides what I do" — I must see WHY each class is treated differently, not just its name. Bold the buzz words, memory chains written inside the sentences. NO page numbers, NO emoji, NO tables inside the story. Length: as long as it needs to cover everything — about half a screen for every book page, shorter for low-yield pages — and every sentence short.
   {ORDER}

3. 🧭 DECISION PATH — this is how I will CHOOSE in the exam. 12–15 SHORT lines (never fewer than 12), each ONE sentence, in the shape "If the stem says ___ → think ___." Include the "is this normal?" lines too (a day or week + a finding → normal, or abnormal and why). {STEM} Only for the ⭐ high-yield scenarios, add at the end " → do ___ (not ___)": the first action, and the tempting wrong option in 2–4 words. Lines without ⭐ stay as just "If ___ → ___". No long explanations here — the why is already in the story.

4. ⚖️ LOOK-ALIKES — ONLY the short tables for the things SBAs swap: {LOOK} Tables with short cells, no long sentences. (Everything else is already in the story.)

5. ⚠️ TRAPS — 5–8 lines, each ONE short sentence of at most 15 words: "Not X → Y, because Z (3–5 words)." Put ⭐ on the most-asked.

6. 📋 NOTHING MISSED — my safety net, because I won't read the book. Go through my photos one by one, in order. For each page write ONE line: "p.X ✅ all covered above", or, if something an SBA could test is not yet in the STORY (a classification row, a list item, a number, a drug, a sign, a box or figure), and it is HIGH-YIELD, write it here as a short cause-linked line with its explanation; skip low-yield things. This is the one place page numbers are allowed. If a page has nothing high-yield, say so.

7. 📝 10 SBAs — like the real paper: stems like {SBA_EG}, 5 options A–E, all options believable. Every stem is a PATIENT (age, day, symptoms, findings), never "which statement about X is correct" or a quiz on a number; for normal-timeline pages ask "which finding is abnormal / which is the most likely explanation / what do you advise her". Mix the kinds these pages can test: {SBA_MIX}. Easy first, hardest last. Write ALL 10 questions first, then a clear line "⬇️ ANSWERS BELOW — cover and try first", then for each: the letter + ONE compact line on why it is right (no long preamble — e.g. "C — 41+3 weeks + low AFI = fetal compromise → IOL") + why the most tempting wrong option is wrong (3–8 words) + "RULE: ..." the one-line decision rule this question tests. Never wait for me to answer.

8. 🧠 10-SECOND RECAP — {RECAP} + the 5 facts I must not lose.

✅ LAST LINE of your reply, after you check each one is really true (fix it first if not): "CHECK: Myanmar ✅ · 8 parts ✅ · every classification and list explained in the story ✅ · no 'see part' ✅ · nothing-missed sweep done ✅ · 10 SBAs ✅ · answers below the line ✅ · memory chains ✅ · pages <first>–<last> ✅"

If I type "more" → 10 more SBAs on these pages, same format, answers below.
```
