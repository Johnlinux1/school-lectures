# PIPELINE.md — lecture deck → study page → vault note → Anki cards

Sky's loop, start to finish. **Check `_LOG.md` first** so you don't redo a deck.

```
 [1] Sky downloads the .pptx/.pdf to ~/Downloads and tells you
 [2] YOU render it        →  images/<DECK>/<DECK>_s-001.jpg …      (verify the count!)
 [3] Sky feeds the images to Gemini in batches
 [4] Sky pastes Gemini's reply back  →  YOU parse it to raw/<DECK>.json
 [5] YOU build the study page        →  output/<DECK>-STUDY.html
 [6] YOU write the lecture note      →  obsidia/Year 4/Surgery/<Specialty>/
 [7] YOU push the Anki cards         →  deck Year4::Surgery::<Specialty>
```

---

## STEP 2 — Render the deck

```bash
cd ~/Desktop/antigravity/claude/school\ lectures
./tools/render_deck.sh ~/Downloads/Respi.pdf RESPI
```

Deck names are SHORT and CAPS: `RESPI` `GI` `CT` `HEPATOBILIARY` `CVS` `MSK` `NEURO`.

🔴 **Never say "done" without checking the file count against the page count.** The script
does it and exits non-zero if they disagree. A render that dies leaves a **truncated final
image** that looks fine in a listing — this has bitten us twice.

**Send the PDF, not the images — unless the deck has a text layer AND pictures together.**
Test first: `gs -q -sDEVICE=txtwrite -o /tmp/t.txt deck.pdf` then `wc -c /tmp/t.txt`.
*0 chars* = phone photos of a projector (Respi/GI/Hepatobiliary) → PDF is fine, vision either way.
*Lots of chars, no figures* = a textbook chapter (UTI, 129 KB) → PDF, definitely.
*Text and figures together* (likely the `.pptx` decks — Neuro, Head & Neck) → send images.
See `TASTE.md` #15, #24, #26. Images are still rendered — they go on the study page.

🟢 **Once the PDF is in the chat, follow-up batches need NO new attachment** — just say
"next 10 pages, pages 21 to 30". This removes the silent-upload-drop trap (`TASTE.md` #30)
entirely for text-layer PDFs. Only image-fed decks have to re-attach every batch.

## STEP 3 — What Sky does with Gemini

He uploads batches of ~10 slides. **Give him `GEMINI-PROMPT.md` to paste with the first
batch** — that prompt is what makes the reply parseable. Without it Gemini writes prose with
no slide numbers, and then nothing can be matched to a slide. *(That is exactly what happened
to the CT lecture: the note came back topic-by-topic with no slide numbers, and the study page
could not be built for two days.)*

## STEPS 4 + 5 — Parse and build. **One command.**

Paste his reply into `raw/<DECK>_gemini.txt`, then:

```bash
./tools/process_lecture.sh RESPI
```

That parses, sets priorities, builds `output/RESPI-STUDY.html`, and prints what is left to do.
(The two underlying scripts still run standalone if you need them: `parse_gemini.py`, `build_page.py`.)

It reports **which slides got no explanation** — tell him, so he can re-run those batches.

### Priority is automatic — do not set it by hand

Sky's Gemini prompt says to add a `Highlight:` / `Exam common idea:` line **only on important
slides**. So the presence of that line *is* the signal, and the parser uses it:

| | rule |
|:--|:--|
| `HIGH` | Gemini attached a Highlight / Exam common idea line |
| `NORMAL` | no flag |
| `SKIP` | title / end / contents slides, or almost no text |

**Your job is to review, not to author.** Skim the HIGH list; demote anything that is not really
MCQ material. The scripts warn you if HIGH goes past a third — *"if everything is HIGH the label
is worthless"* are his words.

Add a `"summary"` block to the JSON if Gemini gave a 5-minute review — it renders at the top
and he uses it.

**Layout is fixed: explanation text FIRST, slide image BELOW it.** He asked for this
directly on Aug 20. Do not put the image first, and do not go back to the side-by-side
layout the old radiology page used.

The page is self-contained (images embedded) — it works with no internet and no folder
beside it. Check it opens and that Myanmar text is not clipped.

## STEP 5b — It lands on his phone automatically

`process_lecture.sh` ends by pushing the built page to Telegram (**@sky_study_bot**), so the
study page reaches his phone, laptop and the cafe machine without going through iCloud.

```bash
./tools/push_telegram.sh UTI                       # output/UTI-STUDY.html, private chat
./tools/push_telegram.sh -t school UTI             # into the group's #School lectures
./tools/push_telegram.sh raw/UTI_prompt_31-40.txt  # any file, sent as-is
./tools/push_telegram.sh --msg "CVS rendered, 116 slides"
./tools/push_telegram.sh                           # no arg = list what is pushable
```

🔴 **Push ONCE, when the deck is finished.** Rebuild locally as often as you like, but verify
on disk first — block count, HIGH %, and `grep -c '\*\*'` = 0 — then send. On 4 Sep four decks
were re-pushed after every fix and Sky was left with 10 stale copies to sort through. Every send
is now logged to `tools/telegram_sent.tsv`, and superseded copies can be removed:

```bash
python3 tools/telegram_cleanup.py -t school            # dry run — shows what it would delete
python3 tools/telegram_cleanup.py -t school --delete   # remove them
```

It only ever deletes documents named `*-STUDY.html` that it has identified by reading them back,
keeps the newest copy of each deck, and leaves everything else alone. `TASTE.md` #72.

**His group "Claude" has topics.** `-t <topic>` posts into one instead of the private chat:
`school` · `coach` · `tech` · `content` · `general`. `process_lecture.sh` sends finished
study pages to **#School lectures**. Ids are in `.telegram_env`; if he adds a topic, get its
`message_thread_id` from `getUpdates` and add a `TOPIC_*` line there plus a case in the script.

The caption carries the real numbers (`24 blocks · 8 HIGH`) read out of `raw/<DECK>.json`,
so he can tell versions apart in the chat. 🔴 **Priority is stored under the key `p`, not
`priority`** — a reader using the old name silently prints `0 HIGH` for every deck. `TASTE.md` #55.

### Posting the whole set, arranged — `tools/push_lectures.py`

`push_telegram.sh` sends **one** file. When the topic should show the *course*, use:

```bash
python3 tools/push_lectures.py --dry-run     # print exactly what would be posted
python3 tools/push_lectures.py               # pinned index, then [1/6]…[6/6] in order
python3 tools/push_lectures.py --only UTI    # re-post one deck, no index, no pin
python3 tools/push_lectures.py --topic general
```

**The order and the display titles live in `tools/lectures.tsv`, not in the script.**
One tab-separated line per finished deck: `DECK <tab> images-dir <tab> slides <tab> Title`.
**Append a line the moment a deck finishes** — `status.sh` and the pusher both print a red
line for any built page that is missing from it, so it cannot be forgotten quietly.

🔴 **Text and captions go out with `curl --form-string`, never `-F`.** `-F` corrupts a value
containing `&amp;`, and Telegram reports it as `can't find end tag corresponding to start tag "b"`
— an error that points at the bold tags, which are fine. `TASTE.md` #56.

🔴 **He chose one topic for all lectures.** The bot is a group admin and *can* create topics
(`createForumTopic`) — do not restructure his group without asking first. `TASTE.md` #57.

**Files can come back the other way too.** `tools/pull_telegram.py <dest-folder> [prefix]`
downloads every photo or image file Sky has sent the bot. This is the only way to get a
file off his phone while he is away from the Mac.
🔴 **Telegram only keeps updates about 24 hours** — pull the same day he sends.

🔴 **The token is in `.telegram_env`, chmod 600. Never put it in a doc and never in `obsidia/`**
(that folder syncs to iCloud). `TASTE.md` #49.
🟢 **A failed push does not fail the build** — the page is on disk either way; re-run the
push when there is internet.
⚠️ Telegram's bot file limit is 50 MB. Pages run 3–9 MB; the script checks and refuses cleanly.
⚠️ On the phone it arrives as a **file**, not a web page — one tap to open it in the browser.

---

## STEP 6 — The vault note

Read `obsidia/CLAUDE.md` and `obsidia/AGENTS.md` first. Fixed layout:

```
# Title → SUMMARY → Pearls → MCQs → Anki block → Source
```

**The summary goes FIRST and is plain markdown — never a `> [!summary]-` dropdown.** *"that's the gold part."*
Note goes in `obsidia/Year 4/Surgery/<Specialty>/`. Frontmatter: `created, subject, specialty, tags, status, anki`.

Then update the Imaging/subject dashboard and the **`Lectures closed: N/M`** line in
`obsidia/00 - Open Loops.md`. 🔴 **Change the number, never the wording** — an e-ink script
scrapes that exact phrase and silently shows a dash if you reword it.

## STEP 7 — Anki

Cards live in the note between `ANKI_CARDS_START` / `ANKI_CARDS_END`, as `Q:` / `A:` / `E:`
separated by `---`. Gemini's Front/Back/Extra table maps straight onto those three.

```bash
cd ~/Library/Mobile\ Documents/iCloud~md~obsidian/Documents/obsidia
python3 Scripts/anki_push.py "2. Computed Tomography" --specialty imaging
```

🔴 **The title is positional — it is NOT `--title`.** (That wrong form cost a session already.)
🔴 **Anki must be open.** Duplicates are skipped automatically, so re-running is safe.

Specialty keys live in `Scripts/specialty_config.json` — `imaging`/`radiology`/`rad`/`img`
all resolve to `Year 4/Surgery/Imaging`. **Add a new key there** if a new specialty appears.

## STEP 8 — Close the loop
Append one row to **`_LOG.md`**. That is how the next session knows what is already done.


---

## RESUMING A HALF-DONE DECK (added Aug 21)

`output/_PROGRESS.log` is the source of truth for which batches are already in
`raw/<DECK>_gemini.txt`. To continue a deck:

1. `tail output/_PROGRESS.log` — find the last `<DECK>_sNNN-NNN DONE` line.
2. Open a **fresh Gemini chat per batch** (`navigate` to `https://gemini.google.com/app`).
   Fresh chats keep `get_page_text` small — a long chat makes every read cost thousands of
   tokens for no benefit, since Gemini does not need the earlier batches.
3. Click **"Upload & tools"** first — the `<input type=file>` does not exist in the DOM until
   that menu opens. Then `find` the hidden file input and use `file_upload` with its ref.
   **Never click "Upload files"** — that opens a native macOS picker nothing can drive.
4. Type the prompt from `GEMINI-PROMPT.md` with the right slide range, press Return, wait
   ~60 s, `get_page_text`, append to `raw/<DECK>_gemini.txt`, append a line to `_PROGRESS.log`.
4b. **If the reply looks blank** — `get_page_text` shows "Gemini said" with nothing under it —
   **do not assume it failed. Reload the chat URL first** (`navigate` to the same
   `/app/<chat-id>`); the text is usually there and simply had not rendered. Only if it is
   still empty after a reload treat it as a real failure: refresh and wait ~5 minutes
   (Sky's rule, `TASTE.md` #29).
4c. **`Return` does not always submit.** If the prompt is still sitting in the textbox,
   `find` the **"Send message"** button and click it.

5. **Verify every time**: `python3 tools/parse_gemini.py raw/<DECK>_gemini.txt _CHK` and check
   it reports **no gaps**. Then `rm raw/_CHK.json`.
6. When the deck is complete: `python3 tools/build_page.py <DECK>`, write the vault note, push Anki.

**Batches are ~10 slides. One batch takes about 4 tool calls plus a save.**
