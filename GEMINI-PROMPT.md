# GEMINI-PROMPT.md — the prompt Sky pastes into Gemini

**This is Sky's own prompt.** It was written by him and it works — it asks for buzz words,
background core idea, linking flow, and MCQ focus, which is how he actually learns.
**Do not replace it with a tidier one.**

Exactly **one** thing was added: the line marked ⬅️ **ADDED**. Without a slide number on each
block nothing can be lined up with an image, and the whole study page falls apart. That is
what happened to the CT lecture — it cost two days.

Fill in the three `<...>` bits and paste. One batch of ~10 pages at a time.

---

```
i provided you the "<DECK NAME>". it has total of <N> pages. i have exam tomorrow.
let's go the <first 10 / next 10> pages.

tell me buzz words important points. high yield points. commonly asked in exam area
stuffs. (explain in Myanmar).

write Highlight: or Exam common idea: like that at the end of each slides if important..
like add them in important slides.. so that i know which one to focus and memorize cuz
i can't memorize all the slides.. so please help me with that problem.

explain well with background core idea if important , don't forget this.
(use linking flow method ect.. make me understand so well and perform the best in
mcq focused exam.) (explain in myanmar)

START EVERY BLOCK WITH A SHORT ENGLISH TITLE AND THE SLIDE NUMBER IN BRACKETS,       ⬅️ ADDED
exactly like this:  Contrast CT Scan (Slide 9)
If one explanation covers several slides, write:  Core Principles (Slides 3, 4, 5)
Never skip the bracket. Never invent a number I did not give you.
```

---

## How the pipeline reads the reply

| What Gemini writes | What it becomes |
|:---|:---|
| `Some Title (Slide 9)` | a block, pinned to slide 9 |
| the Myanmar paragraphs under it | the main explanation |
| `Image Reading Guide:` … | the blue **ပုံဖတ်နည်း** box |
| `Highlight:` or `Exam common idea:` … | the green box **— and marks the block HIGH** |
| nothing marked | stays NORMAL |

🔑 **Priority is automatic because of how Sky's prompt is written.** He told Gemini to add a
Highlight line *only on important slides*, so the presence of that line IS the signal.
Nobody has to re-judge it by hand — just sanity-check the percentage at the end.

## Note — PDF or images?
His prompt says *"i provided you the pdf"*, so he feeds **the PDF** to Gemini. That is fine and
simpler. **The rendered images are still needed** — not for Gemini, but to show each slide
underneath its explanation on the study page. So Step 2 still runs either way.

---

## Sky's finetuned version — **verbatim, 4 Sep 2026**

He wrote this himself after using the pipeline for two weeks, and handed it over saying to
reuse it with the topic and page numbers swapped. **This is the spec for Claude-written decks
too** (`TASTE.md` #67, #69) — not just for Gemini.

> i provided you the "uro infection pdf". it has total of 55 pages. i have exam tomorrow.
> let's go the first 10 pages. tell me buzz words important points. high yield points.
> commonly asked in exam area stuffs. (explain in Myanmar). write Highlight: or
> Exam common idea: like that at the end of each slides if important.. like add them in
> important slides.. so that i know which one to focus and memorize cuz i can't memorize all
> the slides.. so please help me with that problem. explain well with background core idea if
> important , don't forget this. (use linking flow method ect.. make me understand so well and
> perform the best in mcq focused exam.) (explain in myanmar)

**Read what he is actually asking for:**

| his words | what it means when writing |
|:--|:--|
| *"buzz words"* | the exact phrase an MCQ stem will use — keep it in English inside the Myanmar |
| *"if important"* — twice | **selective.** Highlight only on important slides; deep explanation only where it pays. #69 |
| *"i can't memorize all the slides"* | the deliverable is a **shortlist**, not a full translation |
| *"background core idea"* | the **mechanism under the fact** — why it is true, so it survives without rote |
| *"linking flow method"* | chain slide → slide → clinical picture. Islands do not stick |
| *"mcq focused exam"* | prefer discriminators and traps over completeness |
