#!/bin/bash
# process_lecture.sh — Gemini's pasted text -> finished study page. One command.
#
#   ./tools/process_lecture.sh RESPI
#
# Expects raw/<DECK>_gemini.txt to exist (paste Gemini's reply there) and
# images/<DECK>/ to be full (run render_deck.sh first).
set -e
DECK="$1"
[ -z "$DECK" ] && { echo "usage: process_lecture.sh <DECKNAME>"; exit 1; }
BASE="$HOME/Desktop/antigravity/claude/school lectures"
cd "$BASE"

RAW="raw/${DECK}_gemini.txt"
[ -f "$RAW" ] || { echo "❌ $RAW not found. Paste Gemini's reply into that file first."; exit 1; }
[ -d "images/$DECK" ] || { echo "❌ images/$DECK not found. Run: ./tools/render_deck.sh <file.pdf> $DECK"; exit 1; }

echo "── parsing ──"
python3 tools/parse_gemini.py "$RAW" "$DECK"
echo "── building ──"
python3 tools/build_page.py "$DECK"
# a finished deck that never reaches lectures.tsv is left out of the arranged post,
# and nothing anywhere says so.  TASTE #57
grep -q "^${DECK}	" tools/lectures.tsv 2>/dev/null || {
  echo "🔴 $DECK is not in tools/lectures.tsv — the arranged group post will skip it."
  echo "   add a line:   ${DECK}<TAB>${DECK}<TAB>-<TAB><display title>"
}

echo "── pushing to Telegram ──"
./tools/push_telegram.sh -t school "$DECK" || echo "⚠️  Telegram push failed (offline?). Page is still built — run ./tools/push_telegram.sh -t school $DECK later."
echo
echo "── next, by hand ──"
echo "  1. open output/${DECK}-STUDY.html and check the Myanmar is not clipped"
echo "  2. skim the HIGH blocks — demote any that are not really MCQ material"
echo "  3. write the vault note      (PIPELINE.md step 6)"
echo "  4. push the Anki cards       (PIPELINE.md step 7)"
echo "  5. append a row to _LOG.md and a line to tools/lectures.tsv"
echo "  6. re-post the arranged set:  python3 tools/push_lectures.py"
