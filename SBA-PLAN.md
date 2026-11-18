# SBA-PLAN.md — OG MCQ (SBA) cram, 11 Nov 2026. 🔴 READ THIS FIRST in a new session.

**Where we are:** SAQ topics all done. MCQ paper next, ~6 h from 14:36 (11 Nov, Yangon).
He does ONE block per new Gemini chat, then types **"studyprompt: N/13 done. next"**. You hand
block N+1. That's the whole loop. Don't ask him questions — just hand the block.

## Status (update this line every block)
- ✅ 1–12 done · ▶️ 13 Lactation + MMR/PNMR (master v10, handed, LAST) · after it: offer a mixed SBA paper. Old chats: fix-explain.md v3 + fix-timeline.md (optional)

## Each turn, in order
1. Log his message in `LOG.md` (one dated entry, newest on top) — 🔴 his rule: log after EVERY message.
2. Block 3 only: IF he gave the heading block 2 cut off at, put it in `BLOCKS["03"]["START"]`. If not, leave it empty — the block works without it.
3. `prompts/check.sh` → must end ✅ (it builds every block from the master and checks pages).
4. Walk `prompts/REVIEW.md` (8 questions) on the block you're about to hand.
5. Hand the WHOLE block from `prompts/OG-SBA-NN-*.md` (between the ``` lines) + which pages to photograph
   and how many parts. Gemini takes max 10 photos per message.
6. Update the Status line above. If he complains about Gemini's answer → fix the MASTER
   (`prompts/OG-SBA-block.md`, bump version) or the BLOCKS table, never a block file by hand. Rebuild.

## The 13 blocks — 🔴 page truth = `PAGE-MAP.md` (generated from the contents photos); check.sh prints a chart, READ it (✗ pages and SAQ-done pages excluded — check.sh enforces it)
| # | Topic | Photograph | Parts |
|:--|:--|:--|:--|
| 1 | APH | 35–45 | 35–39 · 40–45 |
| 2 | Labour part 1 | 122–131 | one |
| 3 | Labour part 2 | 132–146 | 132–139 · 140–146 |
| 4 | Fetal monitoring + partograph | 151–164 | 151–159 · 160–164 |
| 5 | Face, brow, transverse/oblique, unstable lie | 192–200 | one |
| 6 | OP + cord prolapse | 201–211 | 201–206 · 207–211 |
| 7 | Abnormal progress (prolonged, obstructed, precipitated) + pelvic assessment/CPD | 165–171, 174–177 | 2 (skip 172–173 = high head at term ✗; VBAC starts 178) |
| 8 | Post term + heart disease | 62–65, 95–101 | 2 |
| 9 | Rubella, herpes, GBS, HIV | 111–121 | 111–113 · 114–121 |
| 10 | Puerperium + puerperal pyrexia | 233–243 | 233–238 · 239–243 |
| 11 | Changes, diagnosis, high risk, minor ailments, USG | 6–9, 15–17, 27–34 | 3 |
| 12 | IOL + CS | 253–257, 278–283 | 2 |
| 13 | Lactation + MMR/PNMR | 286–290, 291 → end of PNMR | 2 |

Behind schedule? (Block 4 should be done ~1 h 45 in, block 8 ~3 h 30 in.) Tell him once, plainly, and
offer to merge 11–13 into fewer photos — never with pressure.
Not known: what his slash ticks (not ✗) on the contents mean — asked, no answer yet.
After 13: offer a mixed SBA paper over all blocks + SAQ topics (would need a new prompt).
