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

## The study loop
1. He says the subject + AirDrops photos (→ `~/Downloads`, newest by date added).
2. Claude picks the template in `study prompts/prompts/` (rules in `study prompts/CLAUDE.md`), writes the full prompt to a file, `gemini send`.
3. He studies on screen in that window. Says "study done".
4. Claude: `gemini ask ANKI <url>` → `gemini read` → save notes/cards under `school lectures/`, push to Telegram `school`.
5. **Book index (Child book):** send the block from `study prompts/prompts/INDEX-pages.md` with `gemini ask`, `gemini read` it,
   then `study prompts/book-index.py add child REPLY.txt --chat URL`. Builds `study prompts/index/CHILD-INDEX.md`
   (every heading/table/figure + page). He asks "where is X" → `book-index.py find child X`.

## Known
- Gemini replies may end with a source chip line like `file.jpg + 1` — it's in the reply DOM, harmless.
- The "Upload files" menu button reports hidden to Playwright; click its visible text label (done in code).
- Selectors break when Google changes the page → the script errors with what it couldn't find. Fix the selector, don't retry blind.
