#!/bin/bash
# montage_deck.sh — build 4-up contact sheets from a rendered deck so Claude can
# read 4 slides per image instead of 1. Added 13 Sep 2026 (TASTE #75: Claude reads
# the slides itself now, no Gemini).
#
# Usage: ./tools/montage_deck.sh "radiology pic for gemini/01 Respiratory" [outdir]
# Output: <outdir>/sheet_001-004.jpg ...  (2x2, ~1000px per slide — small table text stays readable)
set -e
DIR="$1"
OUT="${2:-/private/tmp/claude-501/-Users-sky-Desktop-antigravity-claude-school-lectures/f1931584-87a9-4b8f-beae-ef994ae3c3d8/scratchpad/sheets/$(basename "$DIR")}"
[ -d "$DIR" ] || { echo "no such deck: $DIR"; exit 1; }
mkdir -p "$OUT"; rm -f "$OUT"/sheet_*.jpg

# NOTE: `magick montage` needs a font and errors without one on this Mac —
# build the grid with +append / -append instead. Do not "simplify" back to montage.
# macOS ships bash 3.2 — no `mapfile`. Fill the array portably; do not "modernise" this back.
FILES=()
while IFS= read -r f; do FILES+=("$f"); done < <(ls "$DIR"/*.jpg | sort)
N=${#FILES[@]}
i=0
while [ $i -lt $N ]; do
  a="${FILES[$i]}"; b="${FILES[$((i+1))]}"; c="${FILES[$((i+2))]}"; d="${FILES[$((i+3))]}"
  first=$((i+1)); last=$((i+4)); [ $last -gt $N ] && last=$N
  TAG=$(printf "%03d-%03d" "$first" "$last")
  ROW1="$OUT/.r1.jpg"; ROW2="$OUT/.r2.jpg"
  set -- "$a"; [ -n "$b" ] && set -- "$@" "$b"
  magick "$@" -resize 1000x1000 -background '#333' -bordercolor '#333' -border 6 +append "$ROW1"
  if [ -n "$c" ]; then
    set -- "$c"; [ -n "$d" ] && set -- "$@" "$d"
    magick "$@" -resize 1000x1000 -background '#333' -bordercolor '#333' -border 6 +append "$ROW2"
    magick "$ROW1" "$ROW2" -background '#333' -append "$OUT/sheet_$TAG.jpg"
  else
    cp "$ROW1" "$OUT/sheet_$TAG.jpg"
  fi
  i=$((i+4))
done
rm -f "$OUT/.r1.jpg" "$OUT/.r2.jpg"
echo "$N slides -> $(ls "$OUT"/sheet_*.jpg | wc -l | tr -d ' ') sheets in:"
echo "$OUT"
