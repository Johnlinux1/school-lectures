# Study Chrome — Claude drives Gemini for you

A separate Chrome (own profile, his Google login) that Claude controls directly with
Playwright over Chrome's local debug port `127.0.0.1:9333`. No extension. Built 20 Nov 2026.
Replaces the Claude-in-Chrome flow in `../../BROWSER-PLAYBOOK.md` (its lessons are baked in).

- Profile + Python env: `~/Library/Application Support/StudyChrome/` — outside the repo, never synced (holds his login).
- Open it: `tools/studychrome/open-study-chrome` (no-op if already open). If Google ever signs out, he signs in by hand there.

## Commands (`tools/studychrome/gemini`)
| | |
|:--|:--|
| `gemini status` | signed in, model, busy |
| `gemini model [Neon] [High]` | picks model + Thinking level, verifies both ticked |
| `gemini send PROMPT.md IMG…` | fresh chat → Neon High → upload → type → Send button → **counts images in the sent bubble**. Exit 3 = mismatch, discard. Prints chat URL |
| `gemini wait [URL]` | blocks until the reply finishes |
| `gemini read [URL] OUT.txt` | saves the newest reply as text (reloads once if empty) |
| `gemini ask "text" [URL]` | follow-up in the same chat (e.g. `ANKI`), waits |
| `gemini chat URL OUT.json` | saves the WHOLE chat: every turn, replies as Markdown (tables, bold, headings). Scrolls each reply into view — Gemini only renders what's near the screen |

## The study loop
1. He says the subject + AirDrops photos (→ `~/Downloads`, newest by date added).
2. Claude picks the template in `study prompts/prompts/` (rules in `study prompts/CLAUDE.md`), writes the full prompt to a file, `gemini send`.
3. He studies on screen in that window. Says "study done".
4. Claude runs **`tools/studychrome/finish <chat URL> <name>`** — everything after "study done", nothing for him:
   NOTES first (`gemini chat` → `anki/raw/<name>.chat.json` → `to-obsidia.py` → obsidia `Year 4/Child/Gemini/<name>.md`
   + hub `Year 4/Child/00 - Child Gemini Notes.md`), then
   ANKI (master `study prompts/prompts/ANKI-cards.md`, follows "continue") → `study prompts/anki.py save/push`
   (files in `study prompts/anki/`, deck `Child::<Name>`, straight into Anki via AnkiConnect if Anki is open)
   → INDEX (`prompts/INDEX-pages.md`) → `study prompts/book-index.py add child`. Raw replies kept in `anki/raw/`,
   so a re-run never asks Gemini twice. "Where is X in the book?" → `book-index.py find child X`.

## Known
- Gemini replies may end with a source chip line like `file.jpg + 1` — it's in the reply DOM, harmless.
- The "Upload files" menu button reports hidden to Playwright; click its visible text label (done in code).
- Study Chrome runs with `--disable-extensions`: Chrome Sync pulled his extensions in and they hung Playwright's connect.
- Works hidden: no bring_to_front, `open -g`, and no-throttle flags so a covered window still streams. Playwright also forces light mode unless `emulate_media(color_scheme="no-override")` (done in page_of).
- Gemini's sidebar search is flaky for scripts; find old chats by clicking their title in the sidebar.
- Selectors break when Google changes the page → the script errors with what it couldn't find. Fix the selector, don't retry blind.
- Study Chrome open but every window closed → Playwright's connect hangs with no error (21 Nov). `open-study-chrome` now spots it and opens a Gemini tab.

## Where things land — three projects, linked by files, never merged
Each project keeps its own small CLAUDE.md, so a study session never pays for the coach's 38 KB and the coach never pays for this.
The link is **data flowing one way**, plus one pointer line in each CLAUDE.md:

| From | Writes | Read by |
|:--|:--|:--|
| `study prompts/` (prompts, LOG, ME) | the prompt Gemini gets | — |
| `tools/studychrome/finish` | `study prompts/anki/` (cards), `study prompts/index/` (book index), **obsidia `Year 4/<Subject>/Gemini/`** (notes + hub) | Anki, `book-index.py find`, him in Obsidian (offline, iCloud), the coach |
| obsidia coach | reads the hub to know what he studied | — |

- `to-obsidia.py NAME CHAT.json [BOOK]` — rebuilds one note from the saved chat, no Gemini call. Keeps his own notes under `%% gemini:end %%`.
- Dropped from notes on purpose: the long study prompt, the ANKI / INDEX / continue turns (already in Anki + the index).
- `./test-to-obsidia.py` — checks the notes themselves (markers, no ANKI leak, tables even, his notes survive a rerun). Run after any change.
- New subject (not Child)? Add it to `SUBJECT` in `to-obsidia.py`; `finish`'s 3rd argument is the book.
