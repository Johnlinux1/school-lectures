#!/usr/bin/env python3
"""Build the OG timeline in Sky's vault from og-content/timeline.py.   (TASTE.md #86)

  python3 tools/build_og_timeline.py            build the timeline page + every lecture page's blocks
  python3 tools/build_og_timeline.py --status   one health line (status.sh calls this)

Writes into obsidia/Year 4/OG/:
  00 - OG Timeline.md   the whole file. His ☑️ ticks are read FIRST and kept.
  OG - <topic>.md       created if missing. If it exists, ONLY the text between
                          %% og:top … %% og:/top %%   and   %% og:bottom … %% og:/bottom %%
                        is rewritten. His notes outside those markers are never touched.
"""
import datetime
import re
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "og-content" / "timeline.py"
OG = ROOT / "obsidia" / "Year 4" / "OG"
HUB_NAME = "00 - OG Timeline"
HUB = OG / f"{HUB_NAME}.md"
PLAN_NAME = "00 - OG Mock Plan"          # the study plan — when he studies each lecture now (20 Oct)
TIER = {1: "🚨 must-do", 2: "⚡ high-yield", 3: "🌫 skim only"}
STAGES = ["1st", "2nd", "3rd", "4th"]
MADE_BY = "made by tools/build_og_timeline.py from og-content/timeline.py — edit there, not here"

d = runpy.run_path(str(DATA))
STATIONS, TOPICS = d["STATIONS"], d["TOPICS"]
BY_ID = {t["id"]: t for t in TOPICS}
KEYS = [s["key"] for s in STATIONS]
problems = []


def dim(s):
    return f'<span style="opacity:.4">{s}</span>'


def link(t, text=None):
    return f"[[{t['note']}|{text or t['title']}]]"


def expand(s):
    """{id} / {id:words} → a link to that lecture. An unknown id is a problem, never a silent dead link."""
    def sub(m):
        tid, text = m.group(1), m.group(2)
        if tid not in BY_ID:
            problems.append(f"unknown lecture id {{{tid}}} in: {s[:70]}")
            return m.group(0)
        return link(BY_ID[tid], text)
    return re.sub(r"\{(\w+)(?::([^}]*))?\}", sub, s)


def stage_keys(t):
    """[(key, [stage index…], text)] for the labour entries of t['lit'], e.g. 'L12' → [0, 1]."""
    return [(k, [int(c) - 1 for c in k[1:]], v) for k, v in t["lit"].items() if k.startswith("L")]


def check_data():
    ids = [t["id"] for t in TOPICS]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"lecture id used twice: {i}")
    notes = [t["note"] for t in TOPICS]
    for n in sorted({n for n in notes if notes.count(n) > 1}):
        problems.append(f"note name used twice: {n}")
    for t in TOPICS:
        if t["home"] not in KEYS:
            problems.append(f"{t['id']}: home '{t['home']}' is not a station")
        for k in t["lit"]:
            if k not in KEYS and not re.fullmatch(r"L[1-4]+", k):
                problems.append(f"{t['id']}: lit key '{k}' is not a station or L1–L4")
        home_lit = bool(stage_keys(t)) if t["home"] == "LABOUR" else t["home"] in t["lit"]
        if not home_lit:
            problems.append(f"{t['id']}: its home station {t['home']} is not lit on its own strip")


def plan_headings():
    """{"Tue 20 Oct": "Tue 20 Oct — Normal pregnancy + the bedside exam"} from the plan's day headings."""
    path = OG / f"{PLAN_NAME}.md"
    if not path.exists():
        return {}
    out = {}
    for m in re.finditer(r"^## ((?:Mon|Tue|Wed|Thu|Fri|Sat|Sun) \d{1,2} [A-Z][a-z]{2})\b(.*)$", path.read_text(), re.M):
        out[m.group(1)] = (m.group(1) + m.group(2)).strip()
    return out


HEADINGS = plan_headings()


def plan_link(t, full=False):
    """[[00 - OG Mock Plan#Tue 20 Oct — …|📚 Tue 20 Oct]] — a plan day that has no heading is a problem."""
    day = t.get("plan", "")
    if not day:
        return ""
    head = HEADINGS.get(day)
    if not head:
        problems.append(f"{t['id']}: plan day '{day}' has no '## {day} — …' heading in {PLAN_NAME}.md")
        return f"📚 {day}"
    shown = head if full else day
    return f"[[{PLAN_NAME}#{head}|📚 {shown}]]"


def walking_order():
    return [t for key in KEYS for t in TOPICS if t["home"] == key]


def read_ticks():
    if not HUB.exists():
        return set()
    return set(re.findall(r"^- \[[xX]\] \[\[([^|\]]+)", HUB.read_text(), re.M))


# ── the timeline page ───────────────────────────────────────────────────────────────────────────
def lane(items):
    out = []
    for it in items:
        head, subs = it if isinstance(it, tuple) else (it, [])
        out.append(f"- {expand(head)}")
        out += [f"    - {expand(s)}" for s in subs]
    return out


def hub(closed, today):
    L = ["---", "type: timeline", "subject: OG", f'updated: "{today}"', "---",
         f"%% {MADE_BY}. Your ☑️ ticks are kept when it is rebuilt; anything else typed here is not — "
         "write notes in the lecture pages. %%",
         "", "# 🤰 OG Timeline — one pregnancy, start to finish", ""]
    L += d["INTRO"]
    for st in STATIONS:
        head = f"## {st['emoji']} {st['name']} · {st['weeks']}" + (f" · {st['label']}" if st["label"] else "")
        L += ["", "---", "", head, f"*{st['tagline']}*"]
        banner = st.get("banner")
        if banner and today <= banner[1]:
            L += ["", banner[0]]
        L += ["", "🟢 **Normal**", "", *lane(st["normal"]),
              "", "🔴 **Goes wrong — and why HERE**", "", *lane(st["wrong"]),
              "", "🔵 **We check**", "", *lane(st["check"]),
              "", "☑️ **Lectures here**", ""]
        for t in (t for t in TOPICS if t["home"] == st["key"]):
            box = "x" if t["note"] in closed else " "
            skill = " 🩺" if t["skill"] else ""
            tier = " " + TIER[t["tier"]].split()[0] if t.get("tier") else ""
            when = plan_link(t) or "🌫 skim only — no plan day"
            L.append(f"- [{box}] {link(t)}{skill}{tier} · {when}")
        if st.get("later"):
            L += ["", f"*{expand(st['later'])}*"]
    L += ["", "---", "", *[expand(x) for x in d["OUTRO"]]]
    return "\n".join(L) + "\n"


# ── one lecture page ────────────────────────────────────────────────────────────────────────────
def strip_title(t):
    home = next(s for s in STATIONS if s["key"] == t["home"])
    title = f"🗺️ {home['emoji']} {home['name']}"
    if t["home"] == "LABOUR":
        lit = sorted({i for _, idx, _ in stage_keys(t) for i in idx})
        title += " › " + " · ".join(STAGES[i] for i in lit)
    others = [s["emoji"] for s in STATIONS if s["key"] != t["home"] and
              (s["key"] in t["lit"] or (s["key"] == "LABOUR" and stage_keys(t)))]
    if others:
        title += " · also " + " ".join(others)
    return title


def pages_line(t):
    """Where and when he studies it now: the plan day first, then the sources. School's date last, as history."""
    first = [plan_link(t, full=True) or "📚 not in the plan — skim only"]  # 📖 book first, always
    if t.get("tier"):
        first.append(TIER[t["tier"]])
    src = []                                   # the order he studies in: book → skill → video (20 Oct)
    if t["theory"]:
        src.append(f"📖 Theory {t['theory']}")
    if t["skill"]:
        src.append(f"🩺 Skill {t['skill']}")
    if t.get("tuition"):
        src.append(f"🎥 After the book: {t['tuition']}")
    lines = [" · ".join(first)]
    if src:
        lines.append(" · ".join(src))
    if t["date"]:
        lines.append(f"🏫 school taught it: {t['date']}")
    return "  \n".join(lines)


def top_block(t):
    L = [f"%% og:top — {MADE_BY} %%", f"# {t['title']}", "", f"> [!abstract]- {strip_title(t)}"]
    for st in STATIONS:
        if st["key"] == "LABOUR":
            entries = stage_keys(t)
            if not entries:
                L.append(f"> - {dim(st['emoji'] + ' LABOUR — ' + st['short'])}")
                continue
            lit = {i for _, idx, _ in entries for i in idx}
            strip = " → ".join(f"**{s}**" if i in lit else dim(s) for i, s in enumerate(STAGES))
            L.append(f"> - {st['emoji']} **LABOUR** — {strip}")
            for _, idx, text in entries:
                label = "all 4" if len(idx) == 4 else " + ".join(STAGES[i] for i in idx)
                L.append(f">     - =={label}: {text}==")
        elif st["key"] in t["lit"]:
            L.append(f"> - {st['emoji']} **{st['name']} · {st['weeks']}** — =={t['lit'][st['key']]}==")
        else:
            L.append(f"> - {dim(st['emoji'] + ' ' + st['name'] + ' · ' + st['weeks'] + ' — ' + st['short'])}")
    L += [">", f"> [[{HUB_NAME}|↩ the whole timeline]]", "", pages_line(t), "%% og:/top %%"]
    return "\n".join(L)


def bottom_block(prev, nxt):
    nav = []
    if prev:
        nav.append(f"⬅️ {link(prev)}")
    nav.append(f"[[{HUB_NAME}|🗺️ Timeline]]")
    if nxt:
        nav.append(f"➡️ {link(nxt)}")
    return "\n".join(["%% og:bottom %%", "---", " · ".join(nav), "%% og:/bottom %%"])


def put_block(text, name, block):
    pat = re.compile(rf"%% og:{name}\b.*?%% og:/{name} %%", re.S)
    if pat.search(text):
        return pat.sub(lambda _: block, text, count=1)
    if name == "bottom":
        return text.rstrip("\n") + "\n\n" + block + "\n"
    m = re.match(r"---\n.*?\n---\n", text, re.S)          # top goes right under the frontmatter
    cut = m.end() if m else 0
    return text[:cut] + block + "\n\n" + text[cut:]


def upsert(t, prev, nxt, today):
    path = OG / f"{t['note']}.md"
    top, bottom = top_block(t), bottom_block(prev, nxt)
    if not path.exists():
        study = f" with 📖 {t['theory']}" if t["theory"] else ""
        path.write_text("\n".join([
            "---", "subject: OG", f"station: {t['home']}", "tags: [year4, og]", f'created: "{today}"', "---",
            top, "", "## 📝 Notes", "",
            f"*Empty — study it{study}, then write the note here: Summary → Pearls → MCQs → Anki → Source "
            "(the vault's AGENTS.md layout). The 🗺️ map above and the ⬅️ ➡️ below are rebuilt by a script; "
            "everything else on this page is yours and is never touched.*",
            "", bottom, ""]))
        return "created"
    old = path.read_text()
    new = put_block(put_block(old, "top", top), "bottom", bottom)
    if new == old:
        return "same"
    path.write_text(new)
    return "updated"


def status(closed):
    n = len(TOPICS)
    pages = sum((OG / f"{t['note']}.md").exists() for t in TOPICS)
    done = len(closed & {t["note"] for t in TOPICS})
    later = sum(1 for t in TOPICS if not t.get("plan"))
    print(f"   closed {done}/{n} · lecture pages {pages}/{n} · {later} with no plan day (skim only)")
    if not HUB.exists():
        print("   ⚠️ no timeline page → python3 tools/build_og_timeline.py")
    missing = [t["note"] for t in TOPICS if not (OG / f"{t['note']}.md").exists()]
    if missing:
        print(f"   ⚠️ {len(missing)} lecture pages missing → python3 tools/build_og_timeline.py")
    for p in problems:
        print(f"   ⚠️ {p}")


def main():
    check_data()
    closed = read_ticks()
    # expand every lane once so bad {ids} surface before anything is written
    today = datetime.date.today().isoformat()
    hub_text = hub(closed, today)
    if "--status" in sys.argv:
        status(closed)
        return
    if problems:
        print("❌ Nothing written — fix og-content/timeline.py first:")
        for p in problems:
            print(f"   {p}")
        sys.exit(1)

    old = HUB.read_text() if HUB.exists() else ""
    strip_date = lambda s: re.sub(r'^updated: ".*"$', "", s, flags=re.M)
    if strip_date(old) != strip_date(hub_text):
        HUB.write_text(hub_text)
        print(f"✅ {HUB.relative_to(ROOT)}  (ticks kept: {len(closed)})")
    else:
        print(f"·  {HUB.relative_to(ROOT)}  unchanged")

    order = walking_order()
    counts = {"created": 0, "updated": 0, "same": 0}
    for i, t in enumerate(order):
        prev = order[i - 1] if i else None
        nxt = order[i + 1] if i + 1 < len(order) else None
        counts[upsert(t, prev, nxt, today)] += 1
    print(f"✅ lecture pages: {counts['created']} created · {counts['updated']} updated · {counts['same']} unchanged "
          f"(of {len(order)})")


if __name__ == "__main__":
    main()
