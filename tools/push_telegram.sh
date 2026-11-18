#!/bin/bash
# push_telegram.sh — send a finished study page (or any file, or a message) to Sky.
#
# 🔴 WORK GOES TO A GROUP TOPIC, NOT THE PRIVATE CHAT. Private is the fallback for
# scratch only. See "Where things go" in CLAUDE.md.
#
#   ./tools/push_telegram.sh -t school UTI            → #School lectures
#   ./tools/push_telegram.sh -t tech ~/some/app.ipa   → #Tech
#   ./tools/push_telegram.sh -t uni --msg "..."       → DYYK & KM, #Uni
#   ./tools/push_telegram.sh UTI                      → private chat (scratch)
#   ./tools/push_telegram.sh -t uni -n                → say where it WOULD go, send nothing
#
# Two forum groups. Topic names are unique across both, so -t <topic> picks the
# group on its own. Prefix with claude: or dyyk: to be explicit.
#
#   Claude      school · coach · tech · content · general
#   DYYK & KM   random · g12 · uni · research · bin · general
#
# Token, chat ids, group ids and topic ids live in .telegram_env (chmod 600).
# Never copy that file's contents into a doc or the Obsidian vault - it syncs to iCloud.
set -e
# launchd jobs get PATH=/usr/bin:/bin, and /usr/bin/python3 is a broken Xcode shim: the message
# went out, then the json check died -> exit 1 -> the ClaudeVPN watcher resent it for 15 h (16 Nov 2026).
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
BASE="$HOME/Desktop/antigravity/claude/school lectures"
CALLER_PWD="$PWD"   # 🔴 keep this - we cd away, and relative paths must still work
cd "$BASE"

[ -f .telegram_env ] || { echo "❌ .telegram_env missing — no bot token."; exit 1; }
source .telegram_env
[ -z "$TELEGRAM_TOKEN" ] && { echo "❌ TELEGRAM_TOKEN not set in .telegram_env"; exit 1; }
[ -z "$TELEGRAM_CHAT" ] && { echo "❌ TELEGRAM_CHAT not set in .telegram_env"; exit 1; }
API="https://api.telegram.org/bot${TELEGRAM_TOKEN}"

# --- where to send ------------------------------------------------------
TARGET="$TELEGRAM_CHAT"
THREAD=""
WHERE="your private chat"

TOPICS_HELP="  Claude      school | coach | tech | content | general
  DYYK & KM   random | g12 | uni | research | bin | dyyk:general"

if [ "$1" = "-t" ] || [ "$1" = "--topic" ]; then
  [ -z "$2" ] && { echo "❌ -t needs a topic:"; echo "$TOPICS_HELP"; exit 1; }

  RAW=$(echo "$2" | tr '[:upper:]' '[:lower:]')
  WANT=""; TOPIC="$RAW"
  case "$RAW" in
    claude:*)    WANT="claude"; TOPIC="${RAW#claude:}" ;;
    dyyk:*|km:*) WANT="dyyk";   TOPIC="${RAW#*:}" ;;
  esac

  VAR=""
  case "$TOPIC" in
    school|lectures|study) G=claude; VAR=TOPIC_SCHOOL;  NAME="#School lectures" ;;
    coach|personal)        G=claude; VAR=TOPIC_COACH;   NAME="#Coach" ;;
    tech|dev|build)        G=claude; VAR=TOPIC_TECH;    NAME="#Tech" ;;
    content|creation)      G=claude; VAR=TOPIC_CONTENT; NAME="#Content creation" ;;
    random)                G=dyyk;   VAR=DYYK_RANDOM;   NAME="#Random" ;;
    g12|grade12)           G=dyyk;   VAR=DYYK_G12;      NAME="#G12" ;;
    uni|university)        G=dyyk;   VAR=DYYK_UNI;      NAME="#Uni" ;;
    research)              G=dyyk;   VAR=DYYK_RESEARCH; NAME="#Research" ;;
    bin|trash)             G=dyyk;   VAR=DYYK_BIN;      NAME="#Bin" ;;
    general|main)          G="${WANT:-claude}"; VAR="";  NAME="#General" ;;
    *) echo "❌ unknown topic '$2' — use:"; echo "$TOPICS_HELP"; exit 1 ;;
  esac

  # An explicit claude:/dyyk: prefix has to agree with the topic it names.
  if [ -n "$WANT" ] && [ "$WANT" != "$G" ]; then
    echo "❌ '$TOPIC' is not a topic of the $WANT group."; echo "$TOPICS_HELP"; exit 1
  fi

  if [ "$G" = "dyyk" ]; then
    [ -z "$TELEGRAM_GROUP_DYYK" ] && { echo "❌ TELEGRAM_GROUP_DYYK not set in .telegram_env"; exit 1; }
    TARGET="$TELEGRAM_GROUP_DYYK"; WHERE="DYYK & KM $NAME"
  else
    [ -z "$TELEGRAM_GROUP" ] && { echo "❌ TELEGRAM_GROUP not set in .telegram_env"; exit 1; }
    TARGET="$TELEGRAM_GROUP"; WHERE="Claude $NAME"
  fi

  if [ -n "$VAR" ]; then
    THREAD="${!VAR}"
    # 🔴 An empty topic id used to fall straight through and post to the group's
    # main tab - wrong place, no error, exactly the #55 failure again. Stop instead.
    [ -z "$THREAD" ] && {
      echo "❌ $VAR is empty in .telegram_env — refusing to post to the wrong topic."; exit 1; }
  fi
  shift 2
fi

# --- dry run: prove where something WOULD go, without sending it --------
if [ "$1" = "-n" ] || [ "$1" = "--dry-run" ]; then
  echo "would send to: $WHERE"
  echo "  chat_id=$TARGET  message_thread_id=${THREAD:-<none, main tab>}"
  exit 0
fi

# Telegram wants the field omitted entirely for the General tab.
thread_args_form() { [ -n "$THREAD" ] && printf -- "-F\nmessage_thread_id=%s\n" "$THREAD"; }

# --- plain message mode -------------------------------------------------
if [ "$1" = "--msg" ]; then
  shift
  set -- "$@"
  if [ -n "$THREAD" ]; then
    RESP=$(curl -s -X POST "$API/sendMessage" -d chat_id="$TARGET" \
      -d message_thread_id="$THREAD" -d parse_mode=HTML --data-urlencode text="$*")
  else
    RESP=$(curl -s -X POST "$API/sendMessage" -d chat_id="$TARGET" \
      -d parse_mode=HTML --data-urlencode text="$*")
  fi
  echo "$RESP" | python3 -c "import sys,json;d=json.load(sys.stdin);print('✅ sent to $WHERE' if d['ok'] else '❌ '+d.get('description','?'))"
  exit 0
fi

ARG="$1"
[ -z "$ARG" ] && {
  echo "usage: push_telegram.sh [-t <topic>] <DECK|path|--msg \"text\">"
  echo "$TOPICS_HELP"
  echo "decks ready to push:"
  for f in output/*.html; do b=$(basename "$f" .html); echo "  ${b%-STUDY}"; done
  exit 1
}

# --- resolve the file ---------------------------------------------------
if [ -f "$ARG" ]; then
  FILE="$ARG"
elif [ -f "$CALLER_PWD/$ARG" ]; then
  # 🔴 We cd to BASE at the top, so a relative path from any other folder used to
  # come back "nothing found" even though the file was right there. TASTE #57.
  FILE="$CALLER_PWD/$ARG"
elif [ -f "output/${ARG}-STUDY.html" ]; then
  FILE="output/${ARG}-STUDY.html"
elif [ -f "output/${ARG}.html" ]; then
  FILE="output/${ARG}.html"
else
  echo "❌ nothing found for '$ARG'"
  echo "   looked in: $CALLER_PWD  and  $BASE/output/${ARG}-STUDY.html"; exit 1
fi

SIZE=$(stat -f%z "$FILE")
MB=$(echo "scale=1; $SIZE/1048576" | bc)
if [ "$SIZE" -gt 52428800 ]; then
  echo "❌ $FILE is ${MB} MB — over Telegram's 50 MB limit for bots."; exit 1
fi

# --- caption: real numbers from the parsed json, if we have it ----------
DECK=$(basename "$FILE" .html); DECK=${DECK%-STUDY}
# 🔴 Only an actual built study page is a study page. This used to caption an .ipa
# as "📚 SpendingTracker.ipa — study page". TASTE #64.
case "$FILE" in
  *-STUDY.html) CAPTION="📚 <b>${DECK}</b> — study page (${MB} MB)" ;;
  *.ipa)
    # 🔴 An app build ALWAYS ships with its version. He asked for this on 26 Aug 2026
    # and asked that it hold for every future project - so it is read out of the .ipa
    # itself rather than typed in, which means it cannot be forgotten or go stale.
    PLIST=$(unzip -p "$FILE" 'Payload/*.app/Info.plist' 2>/dev/null || true)
    VER=$(printf '%s' "$PLIST" | plutil -extract CFBundleShortVersionString raw - 2>/dev/null || true)
    BLD=$(printf '%s' "$PLIST" | plutil -extract CFBundleVersion raw - 2>/dev/null || true)
    APP=$(basename "$FILE" .ipa)
    if [ -n "$VER" ]; then
      CAPTION="📱 <b>${APP}</b>
<b>v${VER}</b> (build ${BLD}) · ${MB} MB
Import into eSign, sign, install. Your data is kept."
    else
      CAPTION="📱 <b>${APP}</b> (${MB} MB)
⚠️ no version in the bundle — check CFBundleShortVersionString"
    fi ;;
  *)            CAPTION="<b>$(basename "$FILE")</b> (${MB} MB)" ;;
esac
if [ -f "raw/${DECK}.json" ]; then
  STATS=$(python3 - "raw/${DECK}.json" <<'PY'
import json,sys
b=json.load(open(sys.argv[1]))
blocks=b.get("blocks",b) if isinstance(b,dict) else b
n=len(blocks)
# the parser writes priority as "p"; "priority" is the older key. #43
hi=sum(1 for x in blocks if str(x.get("p") or x.get("priority") or "").upper()=="HIGH")
print(f"{n} blocks · {hi} HIGH")
PY
) || STATS=""
  [ -n "$STATS" ] && CAPTION="$CAPTION
$STATS"
fi
CAPTION="$CAPTION
🕒 $(date '+%a %d %b, %I:%M %p')"

echo "→ sending $FILE (${MB} MB) to ${WHERE} ..."
if [ -n "$THREAD" ]; then
  RESP=$(curl -s -X POST "$API/sendDocument" -F chat_id="$TARGET" \
    -F message_thread_id="$THREAD" -F parse_mode=HTML \
    --form-string caption="$CAPTION" -F document=@"$FILE")
else
  RESP=$(curl -s -X POST "$API/sendDocument" -F chat_id="$TARGET" \
    -F parse_mode=HTML --form-string caption="$CAPTION" -F document=@"$FILE")
fi
# 🔴 RECORD THE message_id. Telegram returns it and this script used to throw it away,
# which is why a superseded push could never be deleted - CLAUDE.md said to work around
# that with "a clear filename". On 4 Sep four decks were re-pushed after each fix and Sky
# was left holding three stale copies of every deck with no way to clean them up.
# One appended line here makes every push reversible. TASTE #72.
python3 - "$RESP" "$FILE" "$TARGET" "${THREAD:-}" "$WHERE" <<'PYLOG'
import sys, json, os, datetime
# 🔴 The response comes in as argv[1], NOT on stdin: "python3 -" already uses stdin to
# read this program from the heredoc, so a piped JSON would be swallowed. (4 Sep)
raw, fpath, target, thread, where = sys.argv[1:6]
try:
    resp = json.loads(raw)
except Exception:
    print("❌ could not read Telegram's reply:", raw[:200]); raise SystemExit(1)
if resp.get("ok"):
    mid = resp["result"]["message_id"]
    line = "\t".join([datetime.datetime.now().isoformat(timespec="seconds"),
                       str(mid), target, thread or "-", os.path.basename(fpath), where])
    with open(os.path.expanduser("~/Desktop/antigravity/claude/school lectures/tools/telegram_sent.tsv"),
              "a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"✅ delivered to {where}  (message_id {mid}, logged)")
else:
    print("❌ " + resp.get("description", "?"))
PYLOG
