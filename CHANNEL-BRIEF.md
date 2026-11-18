# 📥 CHANNEL BRIEF — download + index the "Medical Year-4" Telegram channel

*Written by Sky's coach (Opus) on Tue 29 Sep 2026 for a fresh session. Updated same night: downloads go to his external SSD.*
**This file is your whole job. Ignore the radiology task in `RESUME-HERE.md` — that is a different job.**
Read `CLAUDE.md` in this folder for who Sky is (simple English, run `date` before any clock time), then come back here.

---

## What and why
Sky — Year 4 **(5/2026)**, University of Medicine 1 Yangon, **RN 9** — follows the Telegram channel **"Medical Year-4"** (~2,181 subscribers, info line "UM1/UM2/UMMG/UMTG/UMM"). It holds timetables, lecture files, textbooks, past papers and "exam sharing" posts.
He has **logged in to his own Telegram account in the terminal**. Find which tool/session he used (tdl, Telethon or Pyrogram session file). If you can't find it in 2 minutes, **ask him which tool** — don't guess, and don't create a second login.

**Goal:** everything useful on disk, indexed, and the exam material read — so his coach can plan his OG, Paeds and Forensic exams.

## 🔴 Rules — no exceptions
1. **READ-ONLY.** Never send, forward, react, reply, join, leave or mark anything from his account. It is his personal account.
2. **The login/session file is a password.** Never print it, copy it, commit it, or put it in the Obsidian vault.
3. **Publish nothing, anywhere** (no GitHub, no uploads). His standing rule.
4. **Save to his external SSD, never the Mac's internal disk** (only ~30 GB free there). The SSD is `/Volumes/Extreme SSD` (~365 GB free on Sep 29). **If `/Volumes/Extreme SSD` is not mounted, STOP and tell him — never fall back to the internal disk.** Check `df -h "/Volumes/Extreme SSD"` every ~5 GB; stop at 50 GB free.
5. **Telegram rate limits:** one download at a time. Obey FLOOD_WAIT (sleep exactly what it says). No parallel downloaders.
6. **Save to** `/Volumes/Extreme SSD/sky's data/Medical Year-4 channel/` (quote the path — it has an apostrophe and spaces). **Never into the Obsidian vault** (it syncs to iCloud).
7. Make the downloader **resumable** (skip files already on disk), so a stop costs nothing.

## Order
**Pass 1 — this academic year: Mon 4 May 2026 → today.**
- Download: PDF, PPT/PPTX, DOC/DOCX, XLS/XLSX, photos/images, ZIP/RAR under 200 MB.
- **Documents first, then videos.** Videos/audio go last in Pass 1 (the SSD has room) — skill-demonstration videos are useful for his OSCE. Skip any single file over 2 GB and list it instead.

**Pass 2 — older posts (his Year 3 material): only after Pass 1, only if disk allows, and ask him first.**

## The index — the real product
`INDEX.csv` (+ a readable `INDEX.md`) in the SSD channel folder, one row per message:
date · message id · link · type · file name · size · local path · caption (first 200 chars) · **uni** (UM1 / UM2 / UMMG / UMTG / UMM / all / ?) · **subject** (OG / Paeds / Forensic / Medicine / Surgery / CFH / Other) · **kind** (timetable / lecture file / textbook-notes / past paper-SET / exam sharing / marking scheme / announcement / other).
**Classify from caption + file name only** — don't open files for this step. **UM1 is his university — it matters most.**

Then put a **short** summary in the vault: `/Users/sky/Library/Mobile Documents/iCloud~md~obsidian/Documents/obsidia/Year 4/00 - Channel Index.md` — counts per subject × kind, **the 30 most useful items** (with local paths), and **any forensic textbook PDFs** (his coach needs these most: forensic is a written exam, definitions word by word).

## Pass 3 — Exam intel (what the coach needs most)
For rows where kind = **past paper / SET / exam sharing / marking scheme** and subject = **OG, Forensic or Paeds** (UM1 first, then the others): open them (images or PDF, Burmese or English) and write
**`/Users/sky/Library/Mobile Documents/iCloud~md~obsidian/Documents/obsidia/Year 4/00 - Exam Intel.md`**:
- Per subject → per paper (uni, batch/year, exam): **the questions, quoted exactly.**
- **Topics that repeat** across papers, with a count (e.g. "APH — 4 papers").
- Anything about **how marking works** (SEQ/SAQ, word-by-word definitions, what examiners want).
- **OG:** which OSCE stations came up. **Forensic:** which definitions and lists came up.
- Simple English, short, tables welcome. **Never invent a question** — if a word is unreadable, write `[?]`.

His exam formats, for context (from the orientation slides):
- **OG SET (Thu 12 – Fri 13 Nov 2026):** theory 100 = SBA 50 + SAQ 5 · OSCE 100 = history-or-exam station 50 + skill station 50.
- **Paeds SET (late Jan 2027):** theory 100 = SBA 50 + SAQ 5 · OSCE 100 = 5 stations.
- **Forensic SET (~end Jan / early Feb 2027) and YEE (Wed 24 Mar 2027):** theory 100, 3 h = 5 sections × (1 SEQ 10 + 2 SAQ 5) · OSPE on bones/X-rays/photos/specimens.

## Done =
- [ ] Pass 1 downloaded (or stopped at the disk limit — say so)
- [ ] `INDEX.csv` + `INDEX.md` in the channel folder
- [ ] `Year 4/00 - Channel Index.md` in the vault (short)
- [ ] `Year 4/00 - Exam Intel.md` in the vault
- [ ] One line in this folder's `_LOG.md`
- [ ] Tell Sky in 5 lines: what came down, GB used, GB free, what's waiting (videos, Pass 2), where the exam intel is.
