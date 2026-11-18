#!/bin/bash
# status.sh — what is actually on disk right now. Run this FIRST in a new session.
# Never trust the docs over this output.
BASE="$HOME/Desktop/antigravity/claude/school lectures"
VAULT="$HOME/Library/Mobile Documents/iCloud~md~obsidian/Documents/obsidia"
cd "$BASE" 2>/dev/null || { echo "❌ school lectures folder not found"; exit 1; }

echo "🕐 $(date '+%a %d %b %Y, %I:%M %p')"
echo
echo "📁 DECKS  (images/<DECK>/ = rendered slides)"
printf "   %-16s %6s  %-10s %-7s %-12s %s\n" DECK SLIDES GEMINI PAGE "BLOCKS/HIGH" TELEGRAM
for d in images/*/; do
  n=$(basename "$d"); c=$(ls "$d" 2>/dev/null | wc -l | tr -d ' ')
  g="-"; [ -f "raw/${n}_gemini.txt" ] && g="pasted"; [ -f "raw/$n.json" ] && g="parsed"
  p="-"; [ -f "output/$n-STUDY.html" ] && p="built"
  # blocks/HIGH is printed EVERY session on purpose: a HIGH of 0 on a parsed deck is
  # how both silent parser bugs (TASTE #38, #55) looked from the outside.
  b="-"
  [ -f "raw/$n.json" ] && b=$(python3 - "raw/$n.json" <<'PY2'
import json,sys
d=json.load(open(sys.argv[1])); bl=d.get("blocks",d) if isinstance(d,dict) else d
hi=sum(1 for x in bl if str(x.get("p") or x.get("priority") or "").upper()=="HIGH")
print(f"{len(bl)}/{hi}" + (" !!" if bl and not hi else ""))
PY2
)
  t="-"; grep -q "^$n	" tools/lectures.tsv 2>/dev/null && t="listed"
  [ "$p" = "built" ] && [ "$t" = "-" ] && t="🔴 NOT LISTED"
  printf "   %-16s %6s  %-10s %-7s %-12s %s\n" "$n" "$c" "$g" "$p" "$b" "$t"
done
echo
echo "📄 STUDY PAGES BUILT"
for f in output/*.html; do [ -f "$f" ] && printf "   %-28s %s\n" "$(basename "$f")" "$(du -h "$f"|cut -f1)"; done
echo
echo "🃏 ANKI"
if curl -s -m 3 localhost:8765 -X POST -d '{"action":"version","version":6}' >/dev/null 2>&1; then
  echo "   AnkiConnect: UP — pushes will work"
else
  echo "   AnkiConnect: DOWN — Anki is closed. Card pushes will fail until Sky opens it."
fi
echo
echo "🛠  TOOLCHAIN"
command -v gs      >/dev/null && echo "   gs (ghostscript): ok"      || echo "   ❌ gs MISSING — cannot render"
command -v magick  >/dev/null && echo "   magick: ok"                || echo "   ❌ magick MISSING — cannot verify/trim"
[ -x "/Applications/LibreOffice.app/Contents/MacOS/soffice" ] \
  && echo "   LibreOffice: ok (.pptx can be rendered)" \
  || echo "   ⚠️  LibreOffice MISSING — .pptx decks cannot be rendered (Neuro, Head & Neck are .pptx)"
[ -d "/Applications/Telegram Desktop.app" ] \
  && echo "   Telegram Desktop: ok (export enabled)" \
  || echo "   ⚠️  Telegram Desktop MISSING — standard Mac Telegram cannot export chat history"
echo
echo "📝 LECTURE NOTES IN THE VAULT  (obsidia/Year 4/Surgery/Imaging/)"
ls "$VAULT/Year 4/Surgery/Imaging/" 2>/dev/null | grep -v '^_' | sed 's/^/   /'
echo
echo "📌 PENDING DECKS — the truth is _LOG.md, not a folder scan"
grep -E '^\| .* ⬜' _LOG.md 2>/dev/null | awk -F'|' '{gsub(/^ +| +$/,"",$2); gsub(/^ +| +$/,"",$3); print "   "$2" ("$3" slides)"}' | head -10
echo
echo "🤰 OG TIMELINE  (obsidia/Year 4/OG/00 - OG Timeline.md — built by tools/build_og_timeline.py)"
python3 tools/build_og_timeline.py --status
echo
echo "🩺 HEALTH — drift that would otherwise fail silently"
ISSUES=0
# a page that is built but not in lectures.tsv never gets posted, and nothing says so
for f in output/*.html; do
  [ -f "$f" ] || continue
  b=$(basename "$f" .html); b=${b%-STUDY}
  grep -q "^$b	" tools/lectures.tsv 2>/dev/null || { echo "   🔴 $b is built but missing from tools/lectures.tsv — it will never be posted"; ISSUES=$((ISSUES+1)); }
done
[ -e obsidia ] || { echo "   🔴 the obsidia symlink is gone (TASTE #42) — ln -s \"$VAULT\" obsidia"; ISSUES=$((ISSUES+1)); }
if [ -f .telegram_env ]; then
  [ "$(stat -f '%Lp' .telegram_env)" = "600" ] || { echo "   ⚠️  .telegram_env is not chmod 600 (TASTE #49)"; ISSUES=$((ISSUES+1)); }
else
  echo "   🔴 .telegram_env missing — no Telegram delivery"; ISSUES=$((ISSUES+1))
fi
# 🔴 An empty topic id used to post to the group's MAIN TAB with no error - the #55
# failure again, wrong place and silent. push_telegram.sh now refuses, but a missing
# id should show up here first, before he watches for a delivery that went nowhere.
if [ -f .telegram_env ]; then
  ( set -a; . ./.telegram_env; set +a
    for v in TELEGRAM_CHAT TELEGRAM_GROUP TOPIC_SCHOOL TOPIC_COACH TOPIC_TECH TOPIC_CONTENT              TELEGRAM_GROUP_DYYK DYYK_RANDOM DYYK_G12 DYYK_UNI DYYK_RESEARCH DYYK_BIN; do
      [ -z "${!v}" ] && echo "   🔴 $v is empty in .telegram_env — that route cannot be posted to"
    done ) | grep . && ISSUES=$((ISSUES+1))
  # every route still resolves to a real chat + thread
  BADROUTE=$(for t in school coach tech content uni g12 research bin random; do
      ./tools/push_telegram.sh -t "$t" -n >/dev/null 2>&1 || echo "$t"
    done)
  [ -n "$BADROUTE" ] && { echo "   🔴 broken Telegram routes: $(echo $BADROUTE | tr '\n' ' ')"; ISSUES=$((ISSUES+1)); }
fi
[ "$ISSUES" = "0" ] && echo "   nothing drifted."
echo
echo "▶️  NEXT: read LECTURES.md → PIPELINE.md → TASTE.md → _LOG.md"
