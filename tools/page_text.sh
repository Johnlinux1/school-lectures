#!/usr/bin/env bash
# page_text.sh <pdf> <first> <last>
# Print the real text of a PDF page range, one clearly-labelled block per page.
# Use when a deck HAS a text layer (test: gs -sDEVICE=txtwrite) and Gemini cannot
# see the file — paste this straight into the prompt so it explains the REAL page,
# not something it invented. Page numbers here match images/<DECK>/<DECK>_s-NNN.jpg.
set -euo pipefail
PDF="$1"; FIRST="$2"; LAST="$3"
[ -f "$PDF" ] || { echo "no such pdf: $PDF" >&2; exit 1; }
for ((p=FIRST; p<=LAST; p++)); do
  echo "----- PAGE $p -----"
  gs -q -dNOPAUSE -dBATCH -dFirstPage="$p" -dLastPage="$p" \
     -sDEVICE=txtwrite -o - "$PDF" 2>/dev/null \
   | sed 's/[[:space:]]\{2,\}/ /g' | sed '/^ *$/d'
  echo
done
