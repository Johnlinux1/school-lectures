#!/bin/bash
# render_deck.sh — STEP 2 of the pipeline. Source deck -> slide JPEGs.
# Usage:  ./render_deck.sh "~/Downloads/Respi.pdf" RESPI
# Output: images/<DECK>/<DECK>_s-001.jpg ...
set -e
SRC="$1"; DECK="$2"
[ -z "$DECK" ] && { echo "usage: render_deck.sh <file.pdf|file.pptx> <DECKNAME>"; exit 1; }
BASE="$HOME/Desktop/antigravity/claude/school lectures"
OUT="$BASE/images/$DECK"
mkdir -p "$OUT"

# --- .pptx must become a PDF first (needs LibreOffice) ---
case "$SRC" in
  *.pptx|*.ppt)
    SOF="/Applications/LibreOffice.app/Contents/MacOS/soffice"
    [ -x "$SOF" ] || { echo "❌ .pptx needs LibreOffice. Install: brew install --cask libreoffice"; exit 1; }
    "$SOF" --headless --convert-to pdf --outdir "$BASE/raw" "$SRC" >/dev/null
    SRC="$BASE/raw/$(basename "${SRC%.*}").pdf"
    echo "→ converted to PDF: $SRC" ;;
esac

# --- page count (this Mac has ghostscript, NOT poppler/pdftoppm) ---
PAGES=$(gs -q -dNODISPLAY -dNOSAFER -c "($SRC) (r) file runpdfbegin pdfpagecount = quit" 2>/dev/null)
echo "→ $DECK: $PAGES pages"

gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=jpeg -dJPEGQ=85 -r140 \
   -dTextAlphaBits=4 -dGraphicsAlphaBits=4 \
   -sOutputFile="$OUT/${DECK}_s-%03d.jpg" "$SRC"

# --- VERIFY. Never report done without this. A timed-out render leaves a truncated last image. ---
GOT=$(ls "$OUT"/*.jpg 2>/dev/null | wc -l | tr -d ' ')
BAD=0
for f in "$OUT"/*.jpg; do magick identify -regard-warnings "$f" >/dev/null 2>&1 || { echo "CORRUPT: $f"; BAD=$((BAD+1)); }; done
echo "→ rendered $GOT / $PAGES   corrupt: $BAD"
[ "$GOT" = "$PAGES" ] && [ "$BAD" = 0 ] && echo "✅ $DECK OK" || { echo "❌ $DECK MISMATCH — do not tell Sky it is done"; exit 1; }
