# UTI — the remaining batches (pages 31 to 50)

Pages 1–30 and 51–55 are done and in `raw/UTI_gemini.txt`.
**Two pastes left.** Roughly three minutes of your time.

---

## 🟢 Do it like this — no attachment, no upload

The prompts **already contain the real text of the pages**, pulled straight out of the PDF.
That means Gemini cannot invent a page, and there is no upload that can silently fail.

1. Open the file.
2. **Cmd+A → Cmd+C.**
3. Paste into Gemini. Send.
4. Paste the reply back to Claude.

| Paste this file | Covers |
|:--|:--|
| `raw/UTI_prompt_31-40.txt` | Epididymitis · orchitis · **prostatitis (NIH classes I–IV)** · prostatic abscess · CPPS · bladder pain syndrome |
| `raw/UTI_prompt_41-50.txt` | BPS treatment ladder · ketamine uropathy · **genitourinary TB** · schistosomiasis · hydatid · filariasis |
| ~~`raw/UTI_prompt_51-55.txt`~~ | ✅ **done Aug 22** — HIV in urology · phimosis / paraphimosis · balanitis · lichen sclerosus |

⚠️ **This chapter is NOT all UTI.** The file is called `urinary tract infection.pdf`, but it is
Oxford Handbook of Urology **Chapter 6: "Infections and inflammatory conditions"** — UTI is only
pages ~1–20. The prompts now say so, otherwise Gemini forces UTI framing onto prostatitis, HIV
and phimosis pages. *(`TASTE.md` #47.)*

Any chat works — a fresh one is fine, since the text travels with the prompt.

**Then Claude runs** `./tools/process_lecture.sh UTI`, updates the note, pushes the new cards
and logs it.

---

## 🔴 Why Claude is not doing this for you

On **Aug 22** Gemini blocked automated use at both ends: the upload menu stopped opening, and
then the send button stopped firing entirely — a 30-character test message would not send by
button, by synthetic click, or by Return. Typing into the composer still works; **sending does
not.** Reloading fixes a stuck composer but not the send block. See `TASTE.md` #40.

---

## Watch for a bad reply — refresh and wait ~5 min if you see any of these (`TASTE.md` #29)

- page numbers that do not match the content
- blocks repeating material from an earlier batch
- generic text that could describe any urology chapter
- fewer blocks than pages you asked for

---

## Optional — redo pages 11 to 20 in Myanmar

Those came back in English. The content is correct, it is just slow for you to read.
Only worth it if you have spare time.

```bash
python3 tools/make_prompt.py ~/Downloads/"urinary tract infection.pdf" "urinary tract infection" 11 20 raw/UTI_prompt_11-20.txt
```

Then paste that file the same way.

---

## Then, in the same chat — the note

```
generate note for me (to view before exam) about the "urinary tract infection" lecture pdf i gave you — the whole 55 pages. note that it is Chapter 6 "Infections and inflammatory conditions" from the Oxford Handbook of Urology, so cover ALL of it, not only UTI: pyelonephritis, urosepsis, Fournier's, prostatitis, bladder pain syndrome, genitourinary TB, parasites, HIV, phimosis, balanitis. i will save the note myself, just output the note text here.
```

## Then — the Anki cards

Paste your elite-medical-Anki-expert prompt with:

```
Target Deck: Imaging :: Infections and Inflammatory Conditions
Target Tags: Infections_and_Inflammatory_Conditions
```

⚠️ **26 cards for pages 1–30 are already in Anki** — Claude wrote those on Aug 22 because
Gemini was blocked. Duplicates are skipped automatically, so re-running is safe. If you prefer
Gemini's phrasing, delete the Claude ones first.
