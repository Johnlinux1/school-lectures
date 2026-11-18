# TASTE.md — what Sky has already corrected. Do not re-litigate these.

> **Append here the moment he corrects you — before you reply.** Number it, date it,
> and write the REASON, not just the rule. A rule without its reason gets misapplied to
> a case it was never meant for.

| # | Date | Rule | Why |
|:--|:--|:--|:--|
| 1 | ~~Aug 18~~ **superseded Aug 21 — see #15 and #24** | ~~Images, not PDFs, for anything going to Gemini~~ | Was written before we had evidence. Kept only so nobody re-adds it |
| 2 | Aug 18 | **Myanmar text needs room**: `line-height` ≥ 2.0, `overflow-wrap: anywhere`, **never a fixed height** | Myanmar script spills and clips at normal line spacing |
| 3 | Aug 18 | Myanmar font stack `"Padauk","Myanmar MN","Myanmar Sangam MN","Myanmar Text","Noto Sans Myanmar"` | Anything else falls back to boxes on one of his devices |
| 4 | Aug 18 | **Near-zero page margins. No header, no footer.** | *"texstudio tends to leave super big space."* Study material, not a document — width goes to the content |
| 5 | Aug 18 | **PRIORITY visible at a glance**, and honest — about a quarter HIGH | *"if everything is HIGH the label is worthless"* |
| 6 | Aug 18 | Tick boxes that persist | *"i like ticking boxes.. that gives me a sense of accomplishment"* |
| 7 | Aug 20 | **Explanation text FIRST, slide image BELOW it** | His words: *"make it explaination text first and then the slide come like that"*. Replaces the old side-by-side layout |
| 8 | Aug 20 | **Verify file count against page count before saying "done"** | A truncated render already slipped through once and he lost study time |
| 9 | Aug 20 | Deck images live in **`images/<DECK>/`** | He moved the folders there himself rather than leaving them loose |
| 10 | Aug 20 | **Check the disk, don't answer from memory** | He has been given wrong answers by an agent that trusted its own recall. He checks your work and he is usually right |
| 11 | Aug 20 | **Don't build during a crunch** | Four pipelines got built in one week and only one produced study material. Name it out loud when it is happening |
| 12 | Aug 20 | Ask before assuming which `output` folder / path he means | A file got moved into a folder invented in the wrong place because "obsidia" was read too literally |
| 13 | Aug 20 | **Use HIS Gemini prompt, don't replace it** — see `GEMINI-PROMPT.md` | His asks for buzz words, background core idea, linking flow, MCQ focus. It teaches better than a tidier one. Only ever *add* to it |
| 14 | Aug 20 | **Priority is read from Gemini's Highlight line, never re-decided by hand** | His prompt already tells Gemini to flag only important slides. Re-judging it by hand was duplicated work |
| 15 | Aug 20 | **He feeds the PDF to Gemini**, not the images | His own prompt says *"i provided you the pdf"*. Images are still rendered — they are for the study page, not for Gemini |
| 24 | Aug 21 | **PDF beats images for Gemini — and images carry NO extra detail** | Measured: re-rendering a slide at 300 dpi vs 140 dpi is 4× bigger with *zero* extra sharpness (11.64 vs 11.91). His decks are phone photos of a projector screen — the detail ceiling is the photograph, not the file format. PDF also carries page numbers, which loose images do not: CT (sent as images) came back with no slide numbers and stalled 2 days; GI (sent as PDF) numbered perfectly first time. **If he does send images, the prompt must state the range: "these are slides 11–20, in order."** |
| 26 | Aug 21 | **PDF vs images depends on the TEXT LAYER — test it, don't assume** | Sky's point is correct: when a page has both a text layer and pictures, the model can read the text and skim the pictures; images force vision. **But test first:** `gs -sDEVICE=txtwrite -o out.txt file.pdf`. Respi/GI/Hepatobiliary = **0 chars** (phone photos, no shortcut possible). `urinary tract infection.pdf` = **24,740 chars but zero figures** — an Oxford Handbook chapter, not slides. **Send images when a deck has text AND pictures together — likely the `.pptx` ones (Neuro, Head & Neck).** |
| 27 | Aug 21 | **Not every source is a slide deck** — some are textbook chapters | UTI is a book chapter: use "Page N" not "Slide N" in the prompt, expect no image-reading blocks. Parser accepts both words now |
| 25 | Aug 21 | **Batch size ~10 is the real quality lever, not the file format** | With 10 per batch each slide gets a real explanation; ask for 100 at once and the model compresses to one line each. Keep the 10-at-a-time habit whatever the format |
| 16 | Aug 20 | **Automate on the second repeat, not the first** | His question: should everything be code? Answer: code the repeats, keep judgement human. Written up in `CLAUDE.md` |
| 17 | Aug 21 | **A cold session must work from one pasted line** — `CLAUDE.md` + `tools/status.sh` | He starts new chats often (old ones die or get slow). Re-explaining his system every time is wasted effort he has already spent |
| 18 | Aug 21 | **Check disk state before reporting, never trust the docs** | `status.sh` exists for this. Docs go stale; two agents have already reported confidently wrong things about what existed |
| 19 | Aug 21 | **`output/` holds finished study pages only** | Source drafts and working files belong in `raw/`. A stale draft sitting in `output/` looks like a deliverable |
| 20 | Aug 21 | **Gemini writes headings BOTH ways** — `Title (Slide 9)` and `Slide 9: Title` | His real replies use the second form. Parser handles both now. Never hand-map because a heading style is new — fix the regex |
| 21 | Aug 21 | **A Highlight line alone is NOT enough to mark HIGH** | GI came back with a Highlight on nearly every slide → 75% HIGH. Now HIGH also needs real emphasis wording (MCQ / High-yield / အလွန်မေးများ / မပါမဖြစ်). Gave 21% on GI |
| 22 | Aug 21 | **Judge SKIP on total content, not the main paragraph** | Blocks that open straight into `How to Read Imaging:` have an empty main paragraph but are the most valuable recognition blocks. 20 of them were wrongly binned |
| 23 | Aug 21 | **Big decks get smaller embedded images** (>60 slides → 1000px/q74) | GI at full size was a 14 MB page — too heavy to open on the phone, which is where he reads it. Now 7 MB |

| 28 | Aug 21 | **After a Chrome-extension "disconnected mid-operation" error, CHECK before retrying** | The action often already went through. A blind retry re-sent a whole prompt and Gemini answered the same batch twice — harmless here, but it wastes quota and could duplicate an irreversible action |

| 29 | Aug 21 | **If Gemini starts hallucinating, REFRESH the page and wait ~5 minutes before retrying** | Sky's own experience. Pushing on immediately gives more bad output. Signs to watch for: slide numbers that don't match the content, blocks repeating earlier material, generic text that could describe any deck, or a block count that doesn't match the images sent |

| 30 | Aug 21 | 🔴 **VERIFY THE IMAGES ARE ATTACHED BEFORE CLICKING SEND** — `find` for attachment thumbnails and count them | Aug 21: an upload silently dropped, the prompt sent as text only, and Gemini produced a full, confident, completely fabricated set of explanations for slides 71–80. It looks exactly like real output. **This is the single most dangerous failure mode in the whole pipeline** — wrong medical facts entering his study material without any error message |
| 31 | Aug 21 | **Do NOT press Escape after uploading** — click the textbox instead to dismiss the menu | Escape sometimes clears the pending attachments. It survived on some batches and wiped them on others, which is worse than always failing |

| 32 | Aug 21 | **Gemini's upload menu stops opening after roughly 9–10 automated batches** — a 5-min wait, a reload and a fresh tab did NOT revive it | Not rate-limiting on generation (chats still work), specifically the attach path. **When this happens, hand the remaining batches back to Sky** rather than burning attempts — he can do them in the app in minutes. See `NEXT-3-BATCHES.md` for the handoff format |
| 33 | Aug 21 | **Never click by coordinate on the Gemini page — use element refs only** | The layout shifts between screenshot and click; two coordinate clicks landed on suggestion chips and started junk chats ("Spanish vocabulary", "project proposal") |

| 34 | Aug 21 | 🔴 **ONE Gemini chat per LECTURE, not per batch** | Claude used a fresh chat per batch to keep page reads cheap. That broke Sky's workflow: his note prompt and Anki prompt both say *"the lecture which you just explained me"*, and no single chat held all 100 slides. **The token saving is not worth breaking his prompts.** Do every batch of a deck in the same chat, then run the note and Anki prompts there |
| 35 | Aug 21 | If a lecture is already split across chats, **upload a digest .txt** of the parsed blocks and run his prompts against that | Recovered RESPI this way — `raw/<DECK>_digest_for_gemini.txt`, built from `<DECK>.json` (titles + KEY lines). Worked, but it is a repair, not the plan |

| 36 | Aug 21 | **Never write "same rules as before" in a follow-up batch prompt — repeat the full instruction, especially "(explain in Myanmar)"** | UTI pages 11–20 came back entirely in English because the shorthand dropped the Myanmar requirement. The content was correct but useless at the speed he actually reads. Repeat the key instructions every single batch |

| 37 | Aug 21 | **A long chat makes the composer unreliable to automate** — it scrolls off-screen, refs shift, and typed text can be lost (one empty message was sent with 10 images attached) | This is the cost of rule #34 (one chat per lecture). Rule #34 is still right for HIM; but when Claude drives the browser, expect roughly 2 clean batches per chat before it starts fighting. **Beyond that, hand the rest back with ready-to-paste prompts** |

## Open questions — ask him when it next comes up
- ~~**Phone sync.**~~ **ANSWERED Aug 23 — see #48.** Telegram bot pushes the pages to every
  device. `output/` stays on the Desktop. Do not copy study pages into `obsidia/Attachments/`.
- **The e-ink device exports Anaesthetics cards only** — hard-coded in `export_cards.py` and
  **must not be changed by inference.** Imaging cards are in Anki but will not reach the device
  until he says to switch it.

| 38 | Aug 22 | 🔴 **Gemini's own Copy button emits markdown — the parser must tolerate `> **Highlight:**`** | Pasting by hand gives plain text; the Copy button gives blockquote + bold. The old label regex allowed neither `>` nor `**`, so **every Highlight line in a copied reply was silently dropped** — and because priority is read from that line (#14), nothing could ever be marked HIGH. No error, just a page with no flags. `clean()` now also strips `**bold**` and `#` headings |
| 39 | Aug 22 | 🟢 **If the PDF has a text layer, paste the REAL page text into the prompt — do not upload anything** | `tools/make_prompt.py <pdf> <deck> <first> <last>` writes a ready-to-paste prompt that carries the actual text of those pages, page by page. This **kills the #30 silent-upload-drop trap outright**: there is no attachment to drop, and Gemini cannot invent a page whose text is sitting in front of it. Only image-fed decks (text + figures together, #26) still need uploads |
| 40 | Aug 22 | 🔴 **Claude driving Gemini is now blocked at BOTH ends — hand off, don't fight it** | Aug 22: the upload menu stopped opening (#32 again, and in a fresh chat too), and then the **send button stopped firing at all** — a 30-character message would not send by button click, by synthetic click, or by Return. A reload clears a *stuck composer* (the "Stop response" button that never resets) but does **not** clear the send block. AppleScript Cmd+V needs Accessibility permission Sky has not granted, and Gemini's CSP blocks fetching from localhost. **Text can still be injected into the composer** via `execCommand('insertText')` — the wall is sending, not typing. When you hit this, generate the prompt files (#39) and stop |
| 41 | Aug 22 | ✅ **Prove Gemini's page numbers against the book's own running heads before trusting a batch** | `gs -sDEVICE=txtwrite` on the chapter, then grep the running heads (`UROSEPSIS 217`). Book page 215 → PDF page 21 gave an exact 5/5 match with Gemini's brackets for pages 21–30. **This is the cheap, decisive answer to "did it read the real page or invent it?"** — better than eyeballing the prose, which always looks plausible |
| 42 | Aug 22 | **The `obsidia` symlink can go missing without anything complaining** | It was gone on Aug 22. `status.sh` uses the absolute iCloud path, so it kept happily listing vault notes while `obsidia/` in the project folder did not resolve — a cold session reading `CLAUDE.md` would think the vault was empty. Recreate with `ln -s "$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/obsidia" obsidia` |
| 43 | Aug 22 | 🔴 **Put a PROPER REPORT at the END of the reply. He does not read the running commentary above it** | His words: *"the reply is too long and hard to get to the point so i have to skim."* He skims down to the bottom. **Everything he needs — what changed, what is left, what he must do — goes in one report block at the end.** Working notes above it are for you, not him. Do not scatter conclusions through the middle |
| 44b | Aug 24 | 🟢 **THE REAL SHAPE OF THE TERM — he explained it himself.** Two-month Surgery block, taught as 2-week streams. **Imaging stream ends Tue 25 Aug** with a *tiny* test — a summary of the stream, **not** the real exam. **Emergency stream runs the next 2 weeks.** At the end of Emergency comes **the real exam, covering the whole 2 months of Surgery** — every subtopic under his Surgery desk in the vault. That lands **around 8–9 Sept 2026** (exact date unconfirmed — ask him, do not print a guess). **This is why the pipeline exists and it is a good reason:** two months of surgery content, in Myanmar, self-taught from PowerPoints. 🔴 **But the tooling is now BUILT. From here the only number that matters is decks converted per week.** New Emergency decks start arriving 26 Aug and will stack up on top of CVS and UTI 31–50 |
| 44 | Aug 22 → **corrected Aug 24** | ~~**Imaging exam = Sat 25 Aug 2026**~~ — **WRONG, and it was wrong in two ways.** 25 Aug 2026 is a **Tuesday**, not a Saturday, and he clarified on Aug 24 that the 25th is **only a summary of the stream, not the real exam**. 🔴 **The real exam date is UNKNOWN — ask him, do not infer one.** Stop treating any near date as a crunch until he names it | The dashboard had guessed *"around Aug 22"* since Aug 18 and nothing corrected it. **A guessed exam date in a doc is worse than none** — it silently ages into a wrong fact that plans get built on |
| 45 | Aug 22 | **Gemini sometimes answers in LaTeX (`$<200 \times 10^6$`, `$\pm$`, `$\rightarrow$`) — strip it at parse time** | The study page has no maths renderer, so it would print the raw source and he would read `\rightarrow` in the middle of a sentence. `delatex()` in `parse_gemini.py` converts it to `<200 × 10⁶`, `±`, `→`. **Whether it uses LaTeX depends on the chat/model, not the prompt** — so clean it always rather than asking him to re-ask |
| 46 | Aug 22 | 🔴 **His prompt templates contain PLACEHOLDERS — `"xxxx"`, `"  -topic"`, `[Insert Notebook Name]`. Always substitute the ACTUAL lecture/file name** | His words: *"it's just example title... you have to replace with the pptx name like that."* His own example happened to say *"urinary something"*, and the deck being converted was also urinary — **a coincidence that made a copied placeholder indistinguishable from a correct substitution.** Never leave the example wording in; name the real file every time |
| 47 | Aug 22 | **The filename is not always the real title — check the source's own running head** | `urinary tract infection.pdf` is really **Oxford Handbook of Urology, Chapter 6: "Infections and inflammatory conditions."** UTI is only the first section (pages ~1–20); pages 31–55 are prostatitis, bladder pain syndrome, GU TB, parasites, HIV, phimosis and balanitis — **none of them urinary tract infections.** Calling the whole thing "the UTI chapter" pushes Gemini to force UTI framing onto pages that are not UTI. `gs -sDEVICE=txtwrite` then read the running head. **Name it both ways in the prompt** — the filename he knows it by, plus the real chapter title |
| 48 | Aug 23 | 🟢 **Phone sync is solved — Telegram bot, not the vault.** The old open question above is now CLOSED | He asked for it directly: *"i wanna connect with telegram bot and push the finished output to telegram so that i can access from every device."* `output/` stays on the Desktop, outside the vault (his deliberate choice, #open-questions). The bot **@sky_study_bot** sends the finished HTML straight to his Telegram, so it reaches phone, laptop and cafe machine without touching iCloud or blowing up the vault with 8 MB pages. `./tools/push_telegram.sh <DECK>` — and `process_lecture.sh` now calls it automatically at the end of every build. **Do not copy study pages into `obsidia/Attachments/` — that question is answered** |
| 49 | Aug 23 | 🔴 **The bot token lives in `.telegram_env` (chmod 600). Never paste it into a doc, a note, or the vault** | Anyone holding that token controls the bot. It is deliberately kept out of `CLAUDE.md`, `PIPELINE.md` and `_LOG.md` — those are readable files he shares around. If the token ever leaks, `/revoke` in @BotFather kills it and `/token` issues a new one; then edit `.telegram_env` only. **`obsidia/` is synced to iCloud — the token must never go in there** |
| 50 | Aug 23 | **Telegram's bot limit for a file is 50 MB — study pages are 3–9 MB, so there is room, but images are what fill it** | Pages embed every slide as base64, so size scales with slide count: RESPI (100 slides) is 8.6 MB, CVS (116 slides) will be ~10 MB. Still fine. `push_telegram.sh` checks the size and refuses cleanly instead of letting curl fail with a wall of HTML. **If a deck ever crosses 50 MB, split the page — do not compress the images below readable.** |
| 51 | Aug 23 | 🟢 **The bot works BOTH ways — `pull_telegram.py` gets files OFF his phone when he is away from the Mac** | He was out, on his phone, and wanted 20 personal photos built into an app. Claude can *see* images pasted into the chat but cannot write them to disk, and he could not AirDrop from where he was. He sent them to the bot instead and `tools/pull_telegram.py <dest> [prefix]` pulled all 20 in one call. **When you need a file from him and he is not at the Mac, this is the answer — do not ask him to come home.** 🔴 Telegram only keeps updates ~24h, so pull the same day |
| 52 | Aug 23 | **He builds apps for people, not just for himself — ship it to the phone, don't leave it on the Mac** | Two iOS apps in one session: a spending tracker for himself and a cramp-comfort app for his girlfriend. Both delivered as **unsigned `.ipa` over Telegram**, which he signs with eSign on the phone. He confirmed the first one installed fine. **The measure is whether it is on a phone, not whether it compiles** |
| 53 | Aug 23 | 🔴 **Do not guess Burmese. One line you are sure of beats ten that are nearly right** | The comfort app needed sweet messages. Written in English, with a single Burmese line (`ချစ်တယ်`) that is unambiguous, and the rest left for him to write. **He is the native speaker — generated Burmese that is slightly off would be read by his girlfriend, not by him.** Same rule as #46: ask rather than fill in the blank convincingly |
| 54 | Aug 24 | 🟢 **His Telegram group "Claude" has topics — route output to the right one, don't dump everything in one place** | He set it up himself and said *"forward from messy chat to respective topics."* `push_telegram.sh -t <topic>` targets **school · coach · tech · content · general**; ids live in `.telegram_env` and the group is `-1003770891698`. `process_lecture.sh` now sends study pages to **#School lectures** automatically. **Private chat is still the default** — `-t` is opt-in, so nothing that worked before changed. Bot privacy mode is OFF, so it reads everything in the group |
| 55 | Aug 24 | 🔴 **The parser writes priority as `p`. Anything reading a `raw/<DECK>.json` must use `p` — `priority` is the old key and returns nothing** | `push_telegram.sh` had been reading `x.get("priority")` since the day it shipped, so **every study page he received was captioned "0 HIGH"** — CT is really 8, GI 19, RESPI 22. `dict.get` returns `None` for a key that does not exist, so there was no error and no empty output; just a wrong number that looked like a real one. **Two names for one field is the bug. When you add a reader, open the json and check the key — do not copy the key name out of another script.** `status.sh` now prints BLOCKS/HIGH for every parsed deck each session, so a 0 shows up before it reaches him |
| 56 | Aug 24 | 🔴 **Send Telegram text with `curl --form-string`, never `-F` — `-F` corrupts `&amp;` and the error blames the wrong thing** | `-F "text=… Infections &amp; Inflammatory …"` came back as `can't parse entities: Can't find end tag corresponding to start tag "b"`. The `<b>` tags were perfectly balanced; the `&amp;` was what broke, and Telegram's message points at bold. **Half an hour can go into bisecting the tags before you look at the ampersand.** `--form-string` sends the value literally and both tools now use it for text and captions |
| 57 | Aug 24 | 🟢 **Lectures go to the group as an ordered SET behind a pinned index — not one file at a time whenever a deck finishes** | His words: *"push lectures properly … to properly arranged groups."* Six loose files in a topic have no order and no way to see what is missing. `python3 tools/push_lectures.py` posts a pinned index (title · slides · blocks · HIGH), then the pages numbered `[n/6]` in course order. **The order and the titles live in `tools/lectures.tsv`, not in the script** — add a line when a deck finishes, and `status.sh` and the pusher both shout if a built page is missing from it. He chose one topic (#School lectures) over a topic per subject; the bot is admin and *could* create topics, so ask before restructuring his group |
| 58 | Aug 24 | 🔴 **The private bot chat is his INBOX, not a queue to forward. Look at what is in it before moving anything** | Asked to push lectures "from me and bot chat", the 20 files sitting in that chat turned out to be **personal photos of him and his girlfriend** (#51 — they were for the comfort app), not lecture material. Forwarding the chat wholesale into a group would have published them. **`pull_telegram.py` to a scratch folder and actually open a few first.** The lectures were on disk the whole time |


## 59. Gemini writes the Myanmar — Claude does not. (Aug 24)

Claude had written three decks' explanations itself (CARDANAT, VALVE, VASCANAT) because Sky was
out and could not run Gemini. He corrected it mid-session:

> "make the explaination with gemini by providing 10 images each time ok? like we used to do ."

**The rule: the Myanmar explanation comes from Gemini, fed 10 slide IMAGES at a time.** Claude
renders, drives the browser, parses, builds and pushes — Claude does not author the teaching text.

**Why it matters:** it is Sky's own prompt and his own study voice, and he trusts that output
because he has checked it for weeks. Claude-written Myanmar is a different voice he has not
vetted, and he cannot tell at a glance which blocks came from where. Consistency across the
whole deck set is the point.

**How to apply:** when Sky is away and Gemini is needed, drive it through Chrome with
`BROWSER-PLAYBOOK.md` rather than substituting Claude's own writing. If the browser route is
genuinely blocked, say so and leave the deck unbuilt — do not quietly fill the gap.
(The one prior exception, UTI pages 11-20, was Claude TRANSLATING Gemini's own English answer
into Myanmar, not authoring new content. That is still fine.)

## 60. `SKIPWORDS` matched "contents" inside a real lecture title. (Aug 24)

`parse_gemini.py` sent the block "Mediastinum & Thoracic Contents (Slides 3,4,5,6)" — four slides
including the anterior-mediastinal-mass list — straight to **SKIP**, because `SKIPWORDS`
contained the bare word `"contents"` and matched it as a substring. Nothing crashed. The block
simply vanished from the study page.

**Fix:** the list is now split in two. `SKIP_PHRASE` (unambiguous: "title slide", "thank you",
"any questions", "table of contents") still matches anywhere in the title. `SKIP_BARE`
("contents", "outline", "references", "summary", "index", "objectives") only matches when the
stripped title is *essentially that word alone*.

**Why it matters:** same family as #55 — a plausible, silent wrong answer. A generic English word
is a bad substring test, because real lectures are called "Thoracic Contents" and "Aortic Outline".


## 61. Push with `push_telegram.sh` — a topic thread belongs to the GROUP, not the private chat. (Aug 24)

Hand-rolling a `curl` to send the batch pack failed 13 times with
`Bad Request: message thread not found`, because it paired `message_thread_id=$TOPIC_SCHOOL`
with `chat_id=$TELEGRAM_CHAT`. **`TELEGRAM_CHAT` is the private chat; the topic ids only exist
inside `TELEGRAM_GROUP`.** `tools/push_telegram.sh` already gets this right — it swaps
`TARGET` to `$TELEGRAM_GROUP` the moment `-t` is passed.

**How to apply:** use `./tools/push_telegram.sh -t school <DECK>` for study pages. If you must
send some other file, copy its targeting logic — group id *and* thread id together, or neither.
Also keep `--form-string` for captions (#56).


## 62. 🔴 Telegram is for FINISHED PRODUCTS only. The report goes in the chat. (Aug 24)

Two corrections in one day, and the first fix was wrong.

**First he said:** *"u forgot to give me the report. i am not reading that long ass reply and i
am not finding where to read."* Claude read that as "wrong place" and built `tools/report.sh`
to push reports to Telegram.

**Then he said:** *"nah... you can just report here.. that telegram is for only pushing the
final products.. no report and stuff.. report here."*

**The rule:**
- **Telegram = deliverables only.** Study pages, PDFs, files he opens on his phone. Nothing else.
  Do not put status, reports, progress or commentary in there — it buries the products.
- **The report goes in the CHAT, at the END of the reply** — this is #43, and #43 was right.
- The actual complaint was **length**, not location. "too long and hard to get to the point."

`tools/report.sh` was deleted, because a tool that encodes a wrong rule is worse than no tool —
the next session would have used it and repeated the mistake.

**How to apply:** finish the work, push only the products to Telegram, then end the chat reply
with a short report: what landed, what is left, what he must decide. Keep it scannable.

---

## 63
**Tue 25 Aug 2026** — *"i told you to push in claude group right? don't you remember? i think
you have to pass that one thing like must read thing right?? make it more stable."*

The SpendingTracker `.ipa` and its screenshots went to his **private chat**. He wanted them in
the **Claude group, #Tech**. He had told a previous session this. **Nothing was written down**,
so the next session did it wrong again — the exact failure this file exists to stop.

**The rule:**
- **Finished work goes to a group topic. The private chat is a scratch pad.** He does not go
  hunting there for something he asked for.
- **Claude group** — `school` lectures · `tech` **apps, builds, .ipa, scripts** · `coach` · `content`
- **DYYK & KM group** — `random` `g12` `uni` `research` `bin`. **His mum's group.** He invited the
  bot and made it admin so this could be automated.
- **`tg-push -t <topic> -n` prints the destination and sends nothing.** Use it when unsure.
  Posting his mum's things into a work topic cannot be undone.

**Why it kept happening:** `.telegram_env` had the DYYK group and all five of its topic ids
configured — but `push_telegram.sh` could only ever target the Claude group, so those variables
were **dead config that looked live**. Reading the env file suggested the route existed. It did not.

**How to apply:** default to `-t`. Only fall back to the private chat for genuine scratch.

## 64
**Same day, the three silent failures found while fixing #63.** None of them crashed; all three
printed something plausible and wrong — the pattern from CLAUDE.md's list.

1. **An empty topic id posted to the group's MAIN TAB with no error.** `message_thread_id=""`
   is simply ignored by Telegram, so the file lands in the wrong place and the script still says
   `✅ delivered`. This is #55 again in a new costume. `push_telegram.sh` now **refuses** to send
   when a named topic's id is empty, and `status.sh` lists every empty route.
2. **A relative path from any other folder came back "nothing found".** The script does
   `cd "$BASE"` at the top, so `tg-push SpendingTracker.ipa` from the app folder looked for it
   under *school lectures*. It now remembers `CALLER_PWD` and checks there too.
3. **A wrong `claude:`/`dyyk:` prefix was accepted silently.** Now it errors.

**The check that catches all of it:** `status.sh` HEALTH resolves **every** route with the new
`-n` dry run each session, and prints any that break. Add to that list when a route is added.

## 65
**Wed 26 Aug 2026** — *"now when pushing the app, write the app's version. also in app's
setting's button, write app's version. in every future projects add app version. don't forget
that."*

He was handed `SpendingTracker.ipa` twice with no version anywhere — not in the filename, not
in the caption, not on any screen. He sideloads through eSign and keeps old builds, so he had
no way to tell which one he was holding, or whether the thing on his phone was the thing just
built.

**The rule — every project, not just this one:**
- **Bump the version in the project file** before building. Build number too.
- **Show it in the app** (Settings / About), **read from the bundle** — never type the string
  a second time. Two copies drift and then the screen lies.
- **Name the file with it**: `SpendingTracker-1.1.ipa`, never bare `SpendingTracker.ipa`.
- **The caption carries it.**

**Why it is code and not a habit:** "don't forget that" is not something to rely on a human
or a model remembering. `push_telegram.sh` now unzips an `.ipa`'s `Info.plist` and reads
`CFBundleShortVersionString` + `CFBundleVersion` itself, so the version rides along whether
anyone remembers or not. A bundle with no version gets captioned **"⚠️ no version in the
bundle"** — loud, not silent. This is the CLAUDE.md rule applied to a preference: *a judgement
someone else already made → code.*

**Also:** he asks *"will it keep my old data?"* on every build. Answer it unprompted. Same
bundle id installing over the top keeps the container, so `expenses.json` survives.

## 66
**Wed 26 Aug 2026** — *"only publish to github for the stuff i told you ok? don't upload what
i don't tell you."*

He said *"push everything to my github"*. Claude read "everything" as a survey of every folder
under `~/Desktop/antigravity/claude/`, then offered to scrub and publish **FeelBetter**,
**personal eink device** and **storage management** as well. He did not ask for those.

**The rule: publish only what he names. Nothing else, ever.**
- *"push everything"* means **the thing being worked on**, not a sweep of his disk.
- **Never volunteer a repo.** Do not offer, prepare, stage, or scrub a project for publishing
  that he has not named. Offering is how it starts.
- A folder being clean of secrets is **not** a reason to publish it. Not-secret and
  not-his-to-share-yet are different things.
- If he names something ambiguously, **ask which repo** — do not widen it.

**Why this one matters more than most:** publishing is **public and permanent**. A repo can be
deleted but forks, clones and caches are already gone. Every other mistake in this file can be
undone; this one cannot. Treat it like `rm -rf` on something that belongs to someone else.

**What saved it:** the permission classifier blocked `gh repo create --public`, so nothing was
published. **Do not treat that block as the safety net** — it fired on the one repo he actually
wanted. The judgement has to happen before the command.

**How to apply:** local `git init` + `commit` is fine, it publishes nothing. Stop at the push.
Hand him the `gh repo create` line and let him run it.

## 67
**Fri 4 Sep 2026** — *"for myanmar, you translate... gemini process is so long.. take your
time and do properly for each one.. i don't want you to be fast. i want best result."*

This **replaces #59 for now.** #59 said *Gemini writes the Myanmar, Claude does not* — that
rule came from a session where Claude quietly substituted its own Myanmar without being asked
and without saying so. The problem was the **silent substitution**, not the Myanmar itself.

He has now asked for the opposite, explicitly: **Claude writes the Myanmar.** Reason he gave:
the Gemini loop is too slow — he has to open the app, attach the PDF, paste the prompt, wait,
copy the reply back, ten pages at a time, per deck. For four decks and 150 slides that is a
whole evening of his time for something he wants tonight.

**How to apply:**
- **Claude writes the Myanmar directly into `raw/<DECK>_gemini.txt`**, in the exact format
  `parse_gemini.py` expects. The filename keeps `_gemini` — it is the parser's input name,
  not a claim about who wrote it.
- 🔴 **Say so, every time.** The `_LOG.md` row and the study page must show the Myanmar is
  Claude-written. #59's real lesson stands: he must never have to guess where text came from.
- **Read the slides before writing.** These four decks have **no text layer** — every slide is
  an image. The explanation comes from looking at each slide, not from general knowledge about
  the topic. A confident paragraph about triage that is not what *his* lecturer put on the
  slide is exactly the "plausible and wrong" failure CLAUDE.md is built to stop.
- If he later says go back to Gemini, #59 applies again. Neither rule is permanent; the
  permanent part is **never hide who wrote the text.**

## 68
**Fri 4 Sep 2026** — on the EMINTRO page he read the footer line
*"slide ပေါ်မှာ မရေးထားတဲ့ အချက်တွေ ထည့်မရေးထားပါ"* (nothing added beyond the slides) and
said: *"You can teach me even if not in slides… If related and if it'll make me smarter and
make me remember more then ofc do it."*

**I had the rule backwards.** #67 says *read the slides before writing* — that is about not
**replacing** his lecturer's content with my own invention. It is **not** a ceiling on how much
I teach. I turned a floor into a ceiling and then advertised the ceiling as a feature.

**How to apply — the slides are the SPINE, not the LIMIT:**
- **Every slide's own content must be there and must be right.** That part is unchanged. His
  examiner marks from his lecturer's deck.
- **Then add what makes it stick**: the mechanism under a fact, the number he will be asked,
  the classic exam trap, the one-line memory hook, how this slide connects to the deck before
  it. A slide that says only *"Triage"* becomes a real teaching block, not three words.
- 🔴 **Mark the additions.** Keep them visually separate from slide content — a `➕` line, or
  the Highlight block — so he can always tell *"my lecturer said this"* from *"Claude added
  this."* That is #67's real rule and it still holds: **never hide where text came from.**
  What changes is that added material is now welcome, not that it stops being labelled.
- **Related only.** Extra depth on the slide's own topic, not a tour of the whole subject.

## 69
**Fri 4 Sep 2026** — *"you can focus only on important stuffs.. explain more for important
stuff and you can skip for unimportant stuffs... like who invented it and stuffs won't be
asked in exam."* Then he handed over the prompt he had already finetuned for Gemini and said
to use it as the standard, swapping the topic and page numbers.

**#68 said "teach beyond the slides." #69 says where.** Not evenly across the deck — **only
where the exam goes.** A history slide gets one line and stays out of the summary; a
management or resuscitation slide gets the mechanism, the flow, and the trap. Depth is not a
courtesy paid to every slide equally. He cannot memorise all of them — that is the whole
problem he is asking us to solve.

**His prompt, kept verbatim in `GEMINI-PROMPT.md` under "Sky's finetuned version" — it is now
the spec for Claude-written decks too.** What it asks for, in order:
- buzz words · important points · high yield · commonly-asked-in-exam areas
- **Myanmar**
- `Highlight:` / `Exam common idea:` at the end of **important slides only** — that is exactly
  what makes a block HIGH in `parse_gemini.py`, so the flag has to stay rare to stay useful
- *"explain well with background core idea if important"* — **the mechanism under the fact**
- *"use linking flow method"* — chain the slides to each other, do not leave them as islands
- the target is **MCQ performance**, not completeness

**How to apply:** grade every slide before writing it. Exam-relevant → mechanism, linking
flow, Highlight line. Background/history/administrative → one or two lines, no Highlight,
often `SKIP`. 🔴 **A deck where everything got the deep treatment has ignored this rule** —
and it is the same failure as flagging everything HIGH (#5).

## 70
**Fri 4 Sep 2026** — a bug caught only because the BLS numbers looked wrong, not because
anything failed. **Seventh entry in the CLAUDE.md "plausible and wrong" family.**

Writing BLS, a block listed its own slides as bullets inside the body:

```
**Step 2 — Attach the AED Pads** (Slide 31)
**Step 3 — Analyze the rhythm** (Slide 32)
```

`HEAD_TRAIL` matched every one of those as a **new heading**. One AED teaching block became
**six near-empty blocks**; each fell under the 80-character floor and was auto-marked `SKIP`,
and the explanation that belonged to them was orphaned. Same to the rescue-breath devices.

**Nothing failed.** The parser printed `45 blocks`, `no gaps`, and a plausible `33% HIGH`. The
study page built, pushed, and rendered. The AED steps were simply **gone** from it.

**The tell was the SKIP count — 14 of 45.** A healthy deck skips a couple of title slides.

**Fixed in two places:**
- `parse_gemini.py` now refuses any heading whose title opens with a bullet or bold marker
  (`BULLET_START`). A real heading never starts with `*`, `-`, `•`, `>`, `|`, `+`.
- It **prints a red line when SKIP passes 25%**, so a shredded deck announces itself.

**Re-parsing the other three decks under the fix found TRIAGE had the same damage** (29 → 27
blocks) — it had shipped that way an hour earlier. 🔴 **When a parser bug is found, re-run
every deck built with the broken version, not just the one where it was spotted.**

**Rule for writing decks:** inside a block body, never write a slide reference in heading form.
Use `— slide 31` (lowercase), which the regex cannot match, or leave it out.

## 71
**Fri 4 Sep 2026** — the same session, a third silent-corruption bug in the same file.
Sky spotted the first symptom himself on the EMINTRO page: **`**bold**` printed as literal
asterisks** in the 5-minute review.

Three separate faults were tangled together:

1. **`build_page.md()` never rendered bold at all.** Block bodies survived because
   `parse_gemini.clean()` *deleted* the markers; the summary rows never pass through `clean()`,
   so theirs reached the browser raw. **The bodies were not fine — they had silently lost every
   emphasis the author wrote.**
2. **`clean()`'s stripper used `re.S`.** With an odd `**` anywhere it paired an opener with a
   closer on a *later line*, leaving orphans mid-sentence.
3. 🔴 **The bullet-stripper `^\s*[\*•]\s?` ate the FIRST star of any line opening with
   `**bold**`** — `**Rate — 100–120/min**` became `*Rate — 100–120/min**`. This one produced
   *more* damage the moment bold started rendering, and was invisible before.

**Fixed:** `clean()` keeps bold; `md()` renders it with a **line-bounded** regex (never DOTALL);
the bullet-stripper skips a star followed by another star; titles get `**` stripped since a
title never renders markdown.

**The lesson is about how it was found.** Bold count is now a **countable** property of a built
page, so the check is one line and can't be forgotten:

```bash
grep -c '<b>' output/DECK-STUDY.html ; grep -c '\*\*' output/DECK-STUDY.html
```

🔴 **After changing anything in `clean()` / `md()`, rebuild every deck and confirm
`**` count is 0 and `<b>` count is non-zero.** Two of these three faults were only visible
*after* fixing the first, so fix-and-recheck has to be a loop, not one pass.

## 72
**Fri 4 Sep 2026** — *"you gave 2 versions for every files... is that intended or your error...
leave the best version and you can delete the inferior one."*

**My error.** I re-pushed each deck after every fix instead of cleaning up behind me, and left
him holding **10 stale copies** across four decks — four of EMINTRO alone. He had to work out
which one to open.

**The root cause was tooling, not just carelessness.** `push_telegram.sh` threw away the
`message_id` Telegram hands back on every send. CLAUDE.md had recorded this as a fact of life —
*"a superseded push can't be deleted, use a clear filename instead"* — but it was never a law of
Telegram, just an unread field in our own script.

**Fixed:**
- **`push_telegram.sh` now appends every send to `tools/telegram_sent.tsv`** (time · message_id ·
  chat · thread · file · destination). Any push is now reversible.
- **`tools/telegram_cleanup.py`** finds and removes superseded pushes, including the ones sent
  before the logging existed. It anchors on a throwaway probe message to learn the current id,
  walks backwards, and **identifies each message by forwarding it to the private chat and reading
  it back** — it only ever deletes a document whose filename ends `-STUDY.html`, keeps the newest
  copy of each deck, and never touches anything else. `--delete` is required; the default is a
  dry run that shows exactly what it would remove.

**How to use it after any re-push:**
```bash
python3 tools/telegram_cleanup.py -t school            # dry run
python3 tools/telegram_cleanup.py -t school --delete
```

🔴 **The wider rule: when a doc says a limitation is permanent, check whether it is ours.**
Three of this session's four bugs were in our own code and were described in the docs as
things to work around. **A workaround written into a doc stops anyone from looking for the fix.**

🔴 **And the habit that caused it: rebuild locally as many times as needed, but push ONCE, when
it is finished.** Verify on disk first — block count, HIGH %, `**` count — then send.

---

## 73 — Never average two sources that disagree. Show both and say which is the slide.
**12 Sep 2026.** Sky asked a plain audit question about the new Oxygen Therapy note:
*"you analyzed the whole lecture and wrote summary or you take the summary of gemini from the end?"*

Answering it honestly exposed a real defect. A Gemini session has **two** descriptions of the same
slide: the **slide-by-slide walkthrough** and the **"quick review note" Gemini writes at the end.**
They do not always match. In the oxygen deck they disagreed three times:

| Item | Walkthrough (slide) | End summary |
|:---|:---|:---|
| CaO₂ constant | 1.3 | 1.34 (theoretical 1.39) |
| NRB FiO₂ | 60–80% | 80–95% |
| Simple mask flow | 6–10 L/min | 5–15 L/min |

I flagged the first one and **silently split the difference on the second — writing "60–95%", a
number that appears in neither source and on no slide.** Nothing crashed. It read as confident and
precise. It is the exact failure pattern in `CLAUDE.md`: *plausible and wrong.*

**Why it matters more here than anywhere else:** MCQ answers are marked against **the slide**, not
against the best medical value. A blended number is wrong even when it brackets the truth.

**The rule:**
- 🔴 **When the walkthrough and the end summary disagree, NEVER pick one silently and NEVER average.**
  Put the slide's value in the table, mark it ⚠️, and add a small callout showing both with the
  slide number. Tell him to confirm on the image.
- ✅ Where both sources agree, state it plainly — say so, so he knows that part is safe.
- 📌 **Say in the note what it was built from.** Second-hand from Gemini's text is not the same as
  read off the slides. The Source line must make that difference visible without being asked.

**The general form — this is the reusable part:** the end summary is a *compression* of the
walkthrough, and compression loses and rounds things. **Use it to cross-check, never as the source.**
Any place the two differ is a place where Gemini was unsure — which is exactly where the exam
question lives. **A disagreement between sources is a signal, not noise. Surface it, don't resolve it.**

---

## 74 — Study pages: explanation goes BESIDE the image, never above or below. Functional beats pretty.
**13 Sep 2026.** His words, setting up the radiology work:

> *"you don't need to be beautiful .. it need to be functional and best version.. write the
> explaination and teaching beside the pic.. not above, not below.. beside the pic."*
> *"i am doing this cuz i that's xray and i need pic to study not just with explaination."*

**The reason — and it is specific to imaging.** A radiology slide **is** the content. An X-ray with
the teaching stacked underneath means he reads the text, scrolls, loses the image, scrolls back.
**Side-by-side lets his eye move between the finding and the words without losing either.**
For a text lecture that does not matter much. **For imaging it is the whole point.**

**The rule:**
- 🔴 **Two columns: slide image left, explanation right.** Never stacked.
- On a phone the columns must still work — **sticky image, scrolling text** beside it, or a wide
  page he can pan. **Never silently collapse to stacked on mobile** — that throws away the feature.
- ✅ **"Functional and best version", not beautiful.** Dense, high information, easy to scan.
  **No decorative styling that costs reading space.**

### His standing Gemini prompt (he pastes this, do not make him retype it)
Recorded because he said *"i don't wanna type the prompt anymore so i just paste it"* —
it is now a fixed input to the pipeline, not a one-off:

> i provided you the "___". it has total of ___ pages. i have mcq exam tomorrow. let's go the first
> 10pages. tell me buzz words important points. high yield points. commonly asked in exam area
> stuffs. write Highlight: or Exam common idea: like that at the end of each slides if important..
> like add them in important slides.. so that i know which one to focus and memorize cuz i can't
> memorize all the slides.. so please help me with that problem. explain well with background core
> idea if important, don't forget this. (use linking flow method ect.. make me understand so well and
> perform the best in mcq focused exam.) (explain in myanmar) you don't have to explain all the
> slides.. you can skip unimportant ones as i am very urgent.. explain more about important slides
> and give more time and clearer explaination for those important high yield for mcq slides

🔴 **Two consequences of that last clause — "you can skip unimportant ones":**
1. **Gemini will legitimately skip slides.** A gap in the numbering is **not** a failed batch. Do not
   chase it. **But still say which slide numbers have no explanation**, so he knows what he is
   looking at unaided when a picture has no text beside it.
2. **The page must still show EVERY slide image**, explained or not. He is studying the pictures.
   **An unexplained X-ray is still worth looking at; a missing one is lost.**

📌 **He states his own situation plainly — believe it and act on it:** *"i don't know anyting yet
yet exam is tmr."* That is not a cue to build tooling. **It is a cue to get material in front of
him tonight.** See `CLAUDE.md` — "never build during a crunch".

---

## 75 — 🔴 RADIOLOGY: Claude writes the Myanmar. No Gemini. This REVERSES #59.
**13 Sep 2026.** His words:

> *"he has to do the core mcq ideas and teach me core idea.. mcq focused.. for these each.. like..
> do 01respiratory first and then 02 and then 03.. like that.. do a self check after each one..
> do it gradually until 11. like that.. u get it? **u do the myanmar explaination yourself.. i am
> not pasting any gemini link or reply**"*

🔴 **`TASTE.md` #59 says the opposite** — he corrected a session for writing the Myanmar itself
instead of using Gemini. **That rule is now overridden for radiology.** He changed his mind and
said so directly. **Do not "fix" this back to the Gemini flow.** He decides.

**Why the change makes sense here — the condition, not the verdict:**
- `CLAUDE.md`'s whole design (*"Gemini writes the Myanmar, Claude does everything else"*) exists
  because **Gemini could see the slides and Claude could not.** That is no longer true — the decks
  are rendered to JPEGs and Claude reads images directly.
- Radiology is **908 slides across 11 decks**. At ~20 slides per Gemini batch that is ~46 rounds of
  him pasting prompts and links. **The pasting was the bottleneck, and it is now removable.**
- 🔀 **The condition that would flip it back:** a deck Claude cannot read (corrupt render, or a
  scanned page too low-res to read), or him saying he wants Gemini again. **For a text lecture
  where he is happy pasting, the old flow is still fine.**

**The procedure he asked for:**
1. **One deck at a time, in order — 01 → 11.** Never jump ahead, never batch several decks.
2. **MCQ-focused.** Core idea + buzzwords + "commonly asked" — not a full transcript of the deck.
3. 🔴 **Self-check after EACH deck before moving to the next.** Slide count matches, every image on
   the page, no invented findings. **Say what the check found, including when it found nothing.**
4. Layout is `TASTE.md` **#74** — **image LEFT, explanation RIGHT.** It is an imaging subject; the
   picture is the content.

⚠️ **The new risk this creates, and it is serious.** With Gemini in the loop, a hallucinated fact was
Gemini's and he could see the source. **Now Claude is the only reader of the slide.** So:
- **Only write what is actually visible on the slide.** No filling gaps from general radiology memory.
- **If a slide is unreadable or ambiguous, say so on the page** next to that image — do not guess.
- **Never invent a finding on an X-ray.** A confident wrong finding is worse than "this slide is an
  image I could not read clearly" — he is memorising this for an exam.

---

## 76 — 🔴 Study pages are a SLIDE VIEWER, not a scroll. One slide per screen, arrow keys to move.

**13 Sep 2026.** His words:

> *"instead of scrolling, i want to like tap the down arrow or next arrow and it leads me to next
> slide.. like that.. cuz scrolling at this size make me dizzy.."*

**The reason — and it is a physical one, not a taste one.** With the image on the left and the text
on the right (#74), a scrolling page moves **two columns of different heights past each other**. His
eye tracks the picture while the paragraph slides at a different speed. Over 100 slides that makes
him **dizzy**, and a page that makes him dizzy does not get read.

**So: the page never scrolls.** `html,body{overflow:hidden}` and each slide is a `position:absolute`
pane filling the viewport. Only the **text column** scrolls, only when its own text overflows.

Built into `tools/build_imaging_page.py` — every deck from now on gets it for free:

| Control | Does |
|:---|:---|
| `→` `↓` `space` `PageDown` | next slide |
| `←` `↑` `PageUp` | previous slide |
| `Home` / `End` | first / last |
| big **◀ နောက်ပြန် / နောက် ▶** buttons at the bottom | next / previous |
| swipe left / right | next / previous (phone) |
| click the slide image | full-screen zoom · click again or `Esc` to close |
| ☰ button | jump list — the 🌟 key slides, then every slide number |
| — | position is remembered in `localStorage`; reopening resumes where he left |

**Slide 0 is the overview card** — the ⚡ "if you have no time" list plus the how-to-use hint. It is
`<section class="intro pane">`, deliberately NOT `class="row"`, so the self-check
`grep -c '<section class="row'` still equals the slide count exactly.

**Images are loaded on demand.** All the base64 lives in a JS array; only the current slide and its
two neighbours get a `src`. A 100-slide deck no longer asks the browser to decode 100 photos at once
— and this also kills the old "screenshot comes back blank" lazy-loading trap.

### 🔴 And the same day he added the other half of it

> *"i'll be doing on mac.. so you don't have to optimize for phone.."*

**Mac is the target, phone is the fallback.** So the base CSS is the desktop one — image column
**1.55fr** against a text column capped at 560px, 16px body text, 15.5px in every box. The
`@media(max-width:700px)` block still exists and is still two columns (#74 does not bend), but it is
no longer what the design is tuned around. **Do not shrink the desktop layout to make a phone
screenshot look better.**

---

## 77 — 🔴 Every short form gets its long form in ( ) the first time it appears.

**13 Sep 2026**, looking at the "Raised Right Dome of Diaphragm — **D/D**" slide:

> *"in the future, if used short form, tell me the long form in ( ) ok? i don't have time to search
> anymore.. exam is literally tmr and i have hundrreds of slides to read"*

**The reason.** English is his second language and he is reading at speed the night before the exam.
An unexpanded `D/D` or `CTR` costs him a search — and a search he will not make is a slide he does
not learn. **The page must be readable without leaving the page.** This costs three words and buys
the whole slide.

**Built into `tools/abbrev.py`, applied automatically by `build_imaging_page.py`** — every deck from
now on, no per-deck work:

- **Once per slide**, on the first appearance (title counts first, so it lands in the heading).
- **Skipped when the slide already spells it out** — `CRF (chronic renal failure)` is left alone.
- **One single pass**, never a second one. Two passes produced
  `HRCT (High-Resolution CT (Computed Tomography))`.
- **HTML tags are stepped over**, so `<b>PA</b>` still expands and no tag is ever matched inside.

### 🔴 The part that nearly shipped wrong — read this before adding to the glossary

Two confident, wrong expansions came out of the first run, and **neither one crashed anything**:

| It wrote | On which slide | Why it was wrong |
|:---|:---|:---|
| `PA (Postero-Anterior) aneurysm` | hilar enlargement D/D | there `PA` is the **pulmonary artery** |
| `EF (Ejection Fraction)` | cardio-thoracic ratio | there `E–F` is the **name of a line** across the chest |

So: **`CONTEXT` rules** handle a short form whose meaning depends on the next word
(`PA aneurysm/artery/pressure` → Pulmonary Artery), and **genuinely ambiguous ones stay out of the
glossary altogether** — `EF`, `RA` (right atrium vs rheumatoid arthritis), `LA` `LV` `RV`. **Spell
those out by hand in the content file. A wrong expansion is worse than none** — he is memorising
this, and he cannot tell which words came from the slide and which came from the script.

**Check after every build:** `grep -o '[A-Z][A-Za-z/-]\{1,6\} ([A-Z][a-z][^)]\{3,45\})' <page>.html
| sort -u` and read the list. Any entry that looks odd is a false positive — chase it to its slide.

---

## 78 — 🔴 Don't put a 🌟 Exam box on a slide that has nothing on it.

**13 Sep 2026**, halfway through the MSK deck. His words:

> *"you don't have to high yield every page.. i don't have time... some pages doesn't have words
> and you are writing like exam bla bala.. bruh.. i don't have time...."*

**What went wrong.** Deck 06 has a lot of slides that are just a photo — an X-ray machine, a
fluoroscopy room, an uncaptioned radiograph, a title card that says "Joint Disease". I gave every
one of them a `core` line **plus** two or three 🌟 Exam boxes of added knowledge. On a 105-slide
deck that is a few hundred lines of text he has to scroll past to reach the slides that matter.

**The reason it is wrong, and it is not a style complaint.** The 🌟 box is supposed to mean
*"this is worth stopping for."* If every slide has one, **the box stops meaning anything** and he
has to read all of them to find out which ones were real. The padding does not just waste time —
it destroys the signal the box was built to carry.

### The rule

| Slide is… | What it gets |
|:---|:---|
| a photo of a machine, a title card, a duplicate, an uncaptioned X-ray | **one short `core` line.** That's it. No 🌟, no ⚠️ |
| an image slide where the finding matters but the caption is missing | short `core` + `points` + **one** ⚠️ saying the caption is unreadable |
| a real teaching slide (a list, a classification, a captioned finding) | `core` + `points` + **at most one or two** short 🌟 lines |

**A 🌟 box must earn its place.** If the point is "this is what the slide already said", it is not
an exam point — it is a repeat. Delete it.

**And keep the ones that survive short.** One or two lines. The mnemonic essay, the "why does this
happen" paragraph, the four-way comparison table — those belong on the two or three slides in a
deck that are genuinely the exam, not on twenty of them.

🔴 **The measure is not how much teaching is on the page. It is how fast he gets through the deck.**

---

## 79 — ⚠️ SUPERSEDED BY #80 — read #80 before applying any of this.

### (as originally written) Only what is on the slide. No added knowledge at all.

**13 Sep 2026**, immediately after #78. His words:

> *"also don't write things that are not included in the slide ... i don't even have enough time to
> read stuffs from slide.."*

**This goes further than #78 and it overrides the old split.** The earlier rule said *"slide content
in `points`, added exam knowledge in the 🌟 box so he can tell them apart."* He does not want the
added knowledge **at all** — not in a box, not labelled, not anywhere.

**The reason.** He is behind and reading against the clock. Every line I add that was not on the
slide is a line he has to read **before** he can get to the lecture's own content — and the lecture
is what the exam is set from. Extra context is only a gift when the reader has time to spend. He
doesn't.

### The rule

- **`points` = what is on the slide, condensed.** Nothing else.
- **`core` = the slide's own idea in one plain Myanmar sentence.** A restatement, not an addition.
- **No 🌟 box** unless the slide itself flags something as important.
- **⚠️ only for honesty** — "this slide's caption is unreadable", "this is a duplicate of slide N".
  That is not added knowledge, it is telling him what he is looking at.

**If it is not on the slide, it does not go on the page.** This is now the default for every deck
until he says otherwise. It also makes the pages much shorter, which was the point.

**Clarified the same day — the exam is MCQ.** So within the slide's own content, lead with the
things an MCQ is set from: **names, numbers, percentages, classifications, lists, and the one-line
definitions.** Bold them. That is not adding knowledge — it is ordering the slide's own content so
the testable parts are the parts his eye lands on first.

---

## 80 — 🔴 EXPLAIN the slide. Do not retype it. (This corrects #79.)

**13 Sep 2026**, looking at the Salter-Harris slide in deck 06. The page said
*"Type I — Physis fracture · Type II — Metaphysis နဲ့ physis fracture …"* — which is **word for word
what is already printed under the picture**. His words:

> *"look.. you are not explaining me.. or teaching me.. you are just rewriting from the picture...
> wtf? fix the 07"*

**What I got wrong.** He said "don't write things that are not on the slide" (#79) and I read it as
*"write only the slide's own words."* That is not what he meant, and taken literally it makes the
page **worthless** — he can already read the slide. He is looking at the slide. A line that repeats
the caption costs him time and teaches him nothing.

### The actual rule — three things, and the middle one is the whole job

| | |
|:---|:---|
| ❌ **Transcribing** | Repeating the caption or the bullet that is already printed on the image. **Never.** If the slide says it, he has read it. |
| ✅ **Explaining the slide** | What does this actually mean · how do you tell these apart · why is it numbered/grouped this way · what is the one idea that makes the list make sense. **This is the deliverable.** |
| ❌ **Unrelated extra** | Facts that are not about this slide — the four-way comparison tables, the "also worth knowing", the mnemonic essay on a slide that did not raise the topic. **That** was what #79 was banning. |

**The test before writing any line: does this tell him something the picture does not already tell
him?** If no, delete it.

**Salter-Harris, done wrong and done right:**
- ❌ *"Type II — Metaphysis and physis fracture"* — that is the caption, retyped.
- ✅ *"နံပါတ်က ကျိုးကြောင်း ဘယ်ကို ထွက်သွားလဲ ဆိုတာ လိုက်တာ — I က plate ကိုပဲ ဖြတ် · II က plate + **အပေါ်** metaphysis
  အစ · III က plate + **အောက်** epiphysis · IV က အပေါ်အောက် နှစ်ခုလုံး ဖြတ် · V က plate ကို **ဖိချေ**။
  မှတ်နည်း **SALTR**."*

**#78 still stands** — a slide that is only a photograph still gets one line and no box. #80 is about
the slides that **do** have content: teach them, don't retype them.

---

## 78 — He wants the EXTRACT from Claude and the EXPLANATION from Gemini. Give him plain text.

**13 Sep 2026**, after opening the MSK page:

> *"provide me the text file or make a pdf about 06 of it's high yield titles and stuffs..
> i'll let gemini explain .. i understand more of his explaination."*

**This does not reverse #75.** He still wants Claude to read the slides and build the study pages —
he asked for six of them tonight. What he is saying is narrower and worth getting right:

> **Claude is the better extractor. Gemini is the explainer he actually learns from.**

He has said a version of this before (#59, the whole original pipeline). The honest read is that
**Gemini's Myanmar teaching voice suits him better than Claude's**, and no amount of Claude writing
more Myanmar changes that. So the job is to hand Gemini the best possible raw material.

**`tools/deck_to_text.py` does it** — takes any deck's content JSON and flattens it to plain text:

- The ⚡ "if you have no time" list, then a **high-yield slide index**, then every slide in order.
- `**bold**` markers stripped — they are page formatting and become noise in a chat box.
- `[KEY]`, `EXAM POINT:` and `TRAP:` markers kept, because they carry the priority.
- Plain `.txt`, not PDF — **it has to survive a copy-paste into the Gemini box.** A PDF does not.

```bash
python3 tools/deck_to_text.py imaging-content/06-msk.json output/text/06-MSK.txt
```

**Build one for every deck as it finishes, and push both** — the HTML to study from, the .txt to feed
Gemini. They cost nothing next to the deck itself.

### 🔴 The thing to watch

A text file is **easier to trust than it deserves.** Once the slide images are gone, nothing on the
page shows which claims came off the slide and which Claude added. If the deck was never verified
against its slides (05 and 06 were built by another session and I have not read them), **say so when
handing over the text** — Gemini will explain a wrong fact as fluently as a right one, and he will
learn it.

---

## 81 — 🔴 Fix ONLY the deck he names. Rebuilding costs him money.

**13 Sep 2026**, minutes after #80. He said **"fix the 07"**. I fixed 07 — and then rebuilt 06 too,
because 06 had the same flaw and I judged it worth doing. His reply:

> *"wtf... i only told you to fix 07 why did you do 06 too???? who would return my credits???? wtf???"*

**Why this is not a small thing.** A 105-slide rebuild means reading 27 contact sheets and writing
the whole content file again. **That is one of the most expensive single actions in this pipeline**,
and he pays for it in credits. "It had the same problem" is my reasoning, not his instruction — and
the cost lands on him, not me.

**The rule, and it has no exceptions:**

- **He names a deck → touch that deck.** 07 means 07.
- **Another deck has the same flaw? SAY SO. Do not fix it.** One line: *"06 has the same problem —
  want me to rebuild it? It's a full re-read of 105 slides."* Then wait.
- **This applies to any re-do of finished work** — rebuilding, re-pushing, re-rendering. The first
  build of a deck he asked for is the job. A **second** build of anything is a **new** decision, and
  it is his.
- Cheap side-work stays fine — a `TASTE.md` entry, a `_LOG.md` row, a `status.sh` check. The line is
  **cost**: if it means re-reading a deck or regenerating a page, ask first.

🔴 **"I noticed it was broken" is a reason to TELL him, not a licence to spend.**

---

## 79 — 🔴 The intro pane stayed visible under a resumed slide. Two panes at once.

**13 Sep 2026.** He reopened the MSK page, which resumed at slide 39, and got **slide 39 painted on
top of the still-visible intro card** — the ⚡ list and the how-to-use text showing through the X-ray.
His words: *"wtf.. fix it"*. Fair.

**My bug, in `build_imaging_page.py`, and it was in every deck.** Two mistakes that only combined
when resuming:

1. The intro `<section class="intro pane" id="s0">` was the **only pane without `hidden`** — it had
   to start visible for a fresh open, where `show(0)` is a no-op on an already-visible pane.
2. `show()` hid the previous pane with `if(cur>=0) pane(cur).hidden=true;`. On the **first** call
   `cur` is `-1`, so it hid nothing — fine when resuming to 0, wrong for every other slide.

So: fresh open → correct. Reopen at a saved slide → **intro never hidden, both panes drawn.**

**The fix — both halves, because either alone still breaks:**

- Intro now ships `hidden` like every other pane.
- `show()` no longer trusts `cur` on the first call: `if(cur<0)` it **hides every pane** by loop,
  then unhides the target.

### 🔴 Why the self-check missed it

Every structural grep passed — right image count, right pane count, right CSS. **The bug only exists
in a browser, only after a reload, and only with a non-zero `localStorage` position.** Every check I
ran opened the page fresh, which is exactly the one path that worked.

**So the render check is now: set `localStorage` to a middle slide, reload, and assert that exactly
one pane is unhidden.** One line, and it would have caught this:

```js
var vis=[]; document.querySelectorAll('.pane').forEach(function(p){ if(!p.hidden) vis.push(p.id); }); vis
```

**It must return exactly one id.** Added to the self-check block in `RESUME-HERE.md`.

**The wider lesson, which is the sixth time this has bitten this project:** a page that passes every
grep can still be broken on screen. **Grep proves the file; only a browser proves the page — and only
if you reproduce the state he is actually in**, which after the first session is never a fresh open.

---

## 82 — 🔴 A deck's slide numbers come from the FILES, not from my reading of the sheets.

**13 Sep 2026**, deck 08 (139 slides). I read 35 contact sheets and listed what was on each. Two of
the slides were **repeat photographs** — a third copy of "Simple cysts / Fibroadenoma", and a second
copy of the ultrasound machine — and I did not write them down as their own entries. From that point
the content was **one, then two, numbers early**: the BI-RADS teaching landed on the breast-cancer
ultrasound picture, and the last two slides had no text at all.

**Nothing crashed.** The self-check passed cleanly — 139 jpgs, 139 images, 139 panes, no broken
bold. The counts matched because the count was never wrong; the **alignment** was. It only showed up
when I looked at a slide in the browser and the text described a different picture.

### The rule

- **The image files are the numbering.** `<DECK>_s-018.jpg` IS slide 18. My reading of a contact
  sheet is a description of it, not a source of truth for its number.
- **Duplicated photos still get their own entry.** A slide the lecturer photographed twice is two
  files, so it is two entries — each one saying it's a repeat.
- 🔴 **Before pushing, open the page and check the FIRST content slide, one in the MIDDLE, and the
  LAST one.** Does the text describe the picture next to it? The counts cannot tell you this.
  A `grep` proves the page is well-formed; only your eyes prove it is aligned.

**Fix when it happens:** do not renumber a hundred blocks by hand. Add a remap at the end of the
content file (old → new), apply it to the slide keys **and to every "slide N" cross-reference in the
text**, then insert the entries that were missed. That is what `imaging-content/08-gu-women-breast.py`
does now — keep it as the worked example.

---

## 83 — 🔴 The MCQ box comes BACK. (Adjusts #78/#79, keeps #80.)

**13 Sep 2026**, during deck 09. His words: **"readd the mcq point section."**

**The history matters, so the next session does not swing again:**

| | What he said | What I did |
|:---|:---|:---|
| #78 | don't 🌟 every page | stopped boxing photo-only slides — **still right** |
| #79 | don't write things not on the slide | removed the box **entirely** — **too far** |
| #80 | you're just rewriting the picture | started explaining — **still right** |
| **#83** | **put the MCQ point back** | box returns, on the slides that earn it |

**What he was actually objecting to in #78/#79 was padding** — three boxes of loosely-related trivia
on a slide showing an X-ray machine. He was never objecting to **"this is the bit the exam asks."**

### How to use the box now

- **`high[]` = the MCQ point.** One or two lines. What would the question actually ask about this
  slide — the number, the discriminator, the classic sign, the pair that gets confused.
- **Only on slides that carry a testable fact.** A photo of a scanner does not (#78 stands).
- **It may go beyond the slide** — that is what the box is for, and what separates it from `points`.
  But it must be **about this slide**, not a general lecture hung off it (#80 stands).
- **Roughly a third of a deck**, not all of it. If nearly every slide has one, the box means nothing
  again and we are back to #78.

**The ⚠️ box stays what it was** — honesty (unreadable caption, duplicate slide) and genuine traps.

## 84 — 🔴 OG book pages use `OG-PROMPT.md` — his prompt + OG exam weights + his study methods.
**Tue 29 Sep 2026.** He moved to OG + Forensic and asked his coach for a "golden prompt": Feynman, linking,
top-down / head-to-toe, *"core idea, highlights, core concepts"* because *"the book has many words and
symptoms.. i can't remember them all"*, and *"see it clearly and never forget.. easily retrievable."*

**The rule:** `OG-PROMPT.md` is **his `GEMINI-PROMPT.md` prompt, kept word for word, plus an added block** —
never a replacement (#13). Two things change for OG, and both came from him:
- **Not MCQ-first.** OG SET = **OSCE 50%** (history-or-exam + skill station) + **SAQ 25%** + MCQ 25%. His words:
  *"og is practical and writing most important than mcq."* So important pages get an **SAQ skeleton**, and
  skill-book pages get **OSCE steps** (say / do / what the examiner ticks / what fails).
- **Retrieval built in:** 5 "Test yourself" questions at the end of every batch.
Sources are **book pages, not slides** → "Page N" (#27). Additions beyond the book are marked ➕ (#68).
He may run it in Antigravity *or* Claude — he thinks Gemini's Myanmar is better; #67/#75 say Claude.
**His coach's advice: run the same 10 pages through both once and keep whichever he reads faster.** Record the result here.

## 85 — OG is studied along the PREGNANCY's timeline, not the calendar's. *(Layout replaced by #86 an hour later. "Ticks in ONE place" still holds.)*
**Wed 30 Sep 2026.** He said *"i think timeline way is the best way to study OG"*. Two meanings were offered:
calendar weeks (already in `00 - OG Timetable.md`) or the pregnancy's own order (early → antenatal → late
problems → labour → after birth). He picked the pregnancy map: *"very good.. built it."*
**Why:** OG questions are written as a point in a pregnancy (*"a 34-week woman with bleeding…"*). Knowing
where a topic sits tells you what can go wrong there.
**The rule:** `obsidia/Year 4/OG/00 - OG Timeline.md` is the hub. Each topic line = checkbox · link to
`OG - <Topic>` note · lecture date · Theory page · Skill station. Dim link = no note yet.
**Ticks live ONLY in the timeline** — the timetable's checkboxes were removed so two lists can't disagree.
When a topic note is written, name it exactly as its link. New timetable weeks → add the topic in its
pregnancy section and fill the date. **Forensic does NOT get a timeline** — it is definitions word for
word → Anki daily.

## 86 — 🔴 The OG timeline is the pregnancy's PHYSIOLOGY. Lectures hang on it. (Replaces #85's layout.)
**Wed 30 Sep 2026, ~2 AM.** An hour after #85 he saw the first version (his lectures sorted into rough phases):
*"that is my school lecture based... what i want is actual human timeline"* — *"i want the actual physiology timeline
backbone in my head so something happens, my memory goes right that phase.. if i memorize with lecture, then i'll only
remember that area and hard to connect with other lecture."*
**Why he is right:** almost every OG question opens with a week number, and the week decides the answer (bleeding at
10 wk = miscarriage, at 30 wk = APH, after birth = PPH). Normal physiology at each week explains WHY a disease shows up
THEN (hCG peak → hyperemesis; insulin resistance → GDM after 20 wk; heart load peak → decompensation ~30–34 wk).
That "why then" is the glue between lectures.
**How it is built:**
- **ONE source:** `og-content/timeline.py` → `python3 tools/build_og_timeline.py` writes the hub
  (`obsidia/Year 4/OG/00 - OG Timeline.md`) AND the top/bottom of all 29 lecture pages (`OG - <topic>.md`).
  **Never hand-edit the generated parts** — change the data file and rebuild. `status.sh` prints closed N/29.
- **6 stations:** BUILD 0–12 · GROW 13–27 · GET READY 28–36 · TERM 37–42 · LABOUR 1→4 · RECOVER 0–6 wk after.
  Each: 🟢 Normal → 🔴 Goes wrong, and why HERE → 🔵 We check → ☑️ Lectures.
- **Two books → NO page numbers on the timeline.** He worried it would get messy, and it would also make the spine
  impossible to redraw from memory. They sit in one line on each lecture page: 📖 Theory · 🩺 Skill. On the timeline,
  🩺 only marks where an OSCE skill lives.
- **His idea, kept:** each lecture page opens with a 🗺️ dropdown. That lecture's places are lit (==highlight==), the rest
  greyed (`opacity .4`). A topic can light several stations (diabetes lights 5). That is the "connect lectures" part.
  The dropdown's title line shows home station + "also 🌱🧳…", so the where-am-I is visible without tapping.
- ⬅️ ➡️ at the bottom of each page walk the pregnancy in TIME order, not lecture order.
- Ticks live in the hub; the builder reads them before rewriting. On lecture pages ONLY the text between
  `%% og:top %%`…`%% og:/top %%` and `%% og:bottom %%`…`%% og:/bottom %%` is rewritten. His notes are never touched.
- ➕ All physiology is standard obstetrics, NOT yet checked against his book. Where books differ, both are written:
  APH / viability 24 vs 28 wk · fundus at umbilicus 20 vs 24 wk · active labour 4 vs 5 cm · secondary PPH to 6 vs 12 wk.
  **His book wins** — when he reads a page and it disagrees, fix `timeline.py`, rebuild.
- **Seeing the map ≠ owning it.** The hub asks him to redraw the spine from memory (3 min, daily this week, then weekly).
  That, not the page, is what puts it in his head. **Forensic gets no timeline** (definitions word for word → Anki).

## 87 — Telegram channel exports must use Telegram Desktop, not Telegram for macOS. Raw JSON is cleaned to stripped batches before Claude reads it.
**Sat 17 Oct 2026.** Sky asked to set up the workflow from Gemini: exporting a Telegram channel with old exam questions so Claude coach can read them and add high-yield topics to his study plan.
**Why:**
1. The standard Mac App Store Telegram (`ru.keepcoder.Telegram`) has **no** "Export chat history" button. Only the cross-platform **Telegram Desktop** (`com.tdesktop.Telegram`) can export channels.
2. Raw `result.json` from Telegram exports contains massive metadata bloat (timestamps, user IDs, edit histories, entity offsets). Dropping raw JSON into Claude wastes 80%+ of context window.
**The rule:**
- Telegram Desktop is installed at `/Applications/Telegram Desktop.app`.
- Use Telegram Desktop: Open Channel → 3 dots (⋮) → **Export chat history** → select **Machine-readable JSON** (and photos/files if needed).
- Run `python3 tools/clean_telegram_export.py <ChatExport_folder>`:
  - It strips bloat (~85% size reduction).
  - Extracts Polls/MCQs with choices, vote counts, and answers.
  - Generates small batches (~50 questions each) in `clean_study_batches/batch_NN.md` so Claude coach reads them without context overload.
  - Outputs `ALL_MESSAGES_CLEAN.md` and an `INDEX.md`.

## 88 — The Telegram channel is an EXAM RADAR / TRIAGE FILTER, not the reading text. (Sat 17 Oct 2026)
Sky clarified: *"that channel is only for the topic like.. which topic should i do first and skip what in my og book like that.. i will not be like read stuff from that group."*
**Why:** Sky studies directly from his actual textbooks (*Essential OG Notes* and *Obstetrics Skill Station* for OG; 3 textbooks for Forensic). The channel's role is **not** to be his reading material. Its role is an **exam filter / radar**:
1. Telling him **which topics to read first** in his book (the high-yield topics that actually appear in SAQ/OSCE).
2. Telling him **what to skip** in his book (the low-yield textbook filler that examiners never ask).
3. Mapping book page numbers to past exam questions.
**How to apply:** Never tell Sky to read the channel messages or dump lecture notes from Telegram. Use the channel data strictly to give him a **Priority Study Order** and a **Skip List** with exact page numbers in *Essential OG Notes* (Hexagon).


