# -*- coding: utf-8 -*-
"""parse_gemini.py — STEP 4. Gemini's pasted reply -> deck JSON.

  python3 tools/parse_gemini.py raw/CT_gemini.txt CT

Finds headings that carry slide numbers, e.g.
    "Contrast CT Scan (Slides 9, 10)"   "CT Safety & Radiation (Slide 13)"
and splits each block into main text / image-reading guide / exam idea.

PRIORITY IS SET AUTOMATICALLY, and that is deliberate. Sky's Gemini prompt says
to add a "Highlight:" / "Exam common idea:" line *only on important slides* — so
the presence of that line IS the signal. A block that has one becomes HIGH.
Title/end/decorative slides with almost no text become SKIP.

Claude should still eyeball the result. If HIGH goes past ~35%, Gemini was being
generous and the label stops meaning anything — Sky has said so directly.
"""
import re, json, sys, os

# Gemini writes headings two ways. Support BOTH.
#   trailing form:  "Contrast CT Scan (Slide 9)"
#   leading form:   "Slide 9: Contrast CT Scan"   /   "Slides 11 & 12: Upper GI Series"
# "Slide" or "Page" — some sources are textbook chapters, not decks
# (e.g. urinary tract infection.pdf is an Oxford Handbook chapter, all text, no figures).
HEAD_TRAIL = re.compile(r'^(?P<title>[^\n]{3,90}?)\s*\((?P<sl>(?:Slides?|Pages?)\s+[\d,\s&and–-]+)\)\s*$', re.M)
HEAD_LEAD  = re.compile(r'^(?P<sl>(?:Slides?|Pages?)\s+[\d,\s&and–-]+?)\s*[:：]\s*(?P<title>[^\n]{2,90})$', re.M)

def slide_nums(s):
    s = s.replace("–", "-").replace("&", ",").replace("and", ",")
    out = []
    for w in ("Slides", "Slide", "Pages", "Page"):
        s = s.replace(w, "")
    for part in re.split(r'[,\s]+', s):
        part = part.strip()
        if not part: continue
        if "-" in part:
            a, b = part.split("-")[:2]
            if a.strip().isdigit() and b.strip().isdigit():
                out += list(range(int(a), int(b) + 1))
        elif part.isdigit():
            out.append(int(part))
    return sorted(set(out))

# Tolerant: Gemini decorates these labels ("How to Read Imaging & Buzzwords:",
# "Highlight / Exam Common Idea:"). Match the stem, then anything up to the colon.
LABELS = {
    "hi": r'(?:Highlight|Exam common idea)[^:\n]{0,40}',
    "rd": r'(?:How to Read Imaging|Image Reading)[^:\n]{0,40}',
}

def split_block(body):
    """Pull the labelled sub-sections out; whatever is left is the main text."""
    found = {}
    marks = []
    for key, pat in LABELS.items():
        # Tolerate blockquote and bold decoration: Gemini's own Copy button emits
        # "> **Highlight:**", which the old pattern silently missed - and a missed
        # Highlight means the block never gets HIGH priority. (Aug 22)
        for m in re.finditer(r'^[\s>]*[\*\-•]{0,2}\s*' + pat + r'\**\s*[:：]\**', body, re.M | re.I):
            marks.append((m.start(), m.end(), key))
    marks.sort()
    if not marks:
        return body.strip(), "", ""
    main = body[:marks[0][0]].strip()
    for i, (s, e, key) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(body)
        txt = body[e:end].strip()
        found[key] = (found.get(key, "") + "\n\n" + txt).strip() if key in found else txt
    return main, found.get("rd", ""), found.get("hi", "")

SUP = str.maketrans("0123456789+-n", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ⁿ")

def delatex(t):
    """Gemini sometimes answers in LaTeX ($<200 \\times 10^6$). The study page has no
    maths renderer, so it would show the raw source. Turn it into plain readable text.
    (Aug 22 - the pages 51-55 batch came back full of it.)"""
    t = re.sub(r'\\text\{([^}]*)\}', r'\1', t)
    t = re.sub(r'\\mathrm\{([^}]*)\}', r'\1', t)
    t = t.replace(r'\times', '×').replace(r'\pm', '±')
    t = t.replace(r'\rightarrow', '→').replace(r'\to', '→')
    t = t.replace(r'\leq', '≤').replace(r'\geq', '≥')
    t = t.replace(r'\%', '%').replace(r'\,', ' ').replace(r'\ ', ' ')
    t = re.sub(r'\^\{([0-9+\-n]+)\}', lambda m: m.group(1).translate(SUP), t)
    t = re.sub(r'\^([0-9+\-n])', lambda m: m.group(1).translate(SUP), t)
    t = t.replace('$', '')
    return re.sub(r'[ \t]{2,}', ' ', t)

def clean(t):
    # Strip a leading bullet star - but NOT the first star of a line that opens with
    # **bold**, which this used to eat, leaving '*Rate ... min**' unbalanced and the
    # orphan asterisks visible on the page. (4 Sep)
    t = re.sub(r'^[ \t]*(?:•|\*(?!\*))[ \t]?', '', t, flags=re.M)   # bullet stars
    # Bold is KEPT now and rendered by build_page.md(). Stripping it here did two bad
    # things: block bodies lost every emphasis the summary rows kept, and this DOTALL
    # match paired an opening ** with a closing ** on a LATER line, leaving orphan
    # asterisks in the page. (4 Sep) Bold must not span lines - see md().
    t = re.sub(r'^#{1,6}\s*', '', t, flags=re.M)         # markdown headings
    t = delatex(t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()

# Two lists, because one list produced a silent wrong answer. (Aug 24)
# SKIP_PHRASE - unambiguous. If these appear anywhere in the title, it IS a filler slide.
SKIP_PHRASE = ("title slide", "end slide", "thank you", "any questions",
               "acknowledg", "table of contents", "topic intro",
               "မျက်နှာဖုံး", "နိဂုံး")
# SKIP_BARE - ordinary English words that ALSO name real teaching slides.
# "Mediastinum & Thoracic Contents" and "Aortic Outline" are lectures, not filler.
# These only mean "filler" when they are essentially the WHOLE title, so they are
# matched against a stripped title rather than by substring.
# (Aug 24: "contents" inside a real title sent a 4-slide block with the anterior
# mediastinal-mass list straight to SKIP. Nothing crashed - it just vanished from
# the study page. CLAUDE.md failure pattern: plausible and wrong.)
SKIP_BARE = ("contents", "outline", "references", "summary", "index", "objectives")

# Gemini often attaches a Highlight line to EVERY slide, which makes the flag alone
# useless (GI came back 75% HIGH). So HIGH additionally needs the highlight to carry
# real emphasis. These are the phrases Gemini reaches for when it means "examiners
# actually ask this", in English and Myanmar.
EMPHASIS = ("mcq", "high-yield", "high yield", "pathognomonic", "top 1", "classic sign",
            "အလွန်မေးများ", "အမြဲမေး", "အမြဲတမ်း", "မပါမဖြစ်", "မဖြစ်မနေ",
            "အမေးအများဆုံး", "အမေးဆုံး", "အစစ်", "အလွန် high",
            # Added Aug 22. Gemini often signals importance as a CLINICAL IMPERATIVE
            # ("လုံးဝရှောင်ကြဉ်" = never do this / "အဓိက အရေးကြီးဆုံး" = the single most
            # important step) rather than as "examiners ask this". That phrasing is exactly
            # single-best-answer material, so it belongs here.
            # Measured across all five decks before adding - CT 32%, GI 22%,
            # HEPATOBILIARY 20→25%, RESPI 24→25%, UTI 11→28%. Everything lands in the
            # 22–32% band Sky wants (#5); nothing blew past it. Re-run that check before
            # ever widening this list again.
            "လုံးဝ", "အရေးကြီးဆုံး")

def priority(title, mm, rd, hi):
    """SKIP = nothing to learn. HIGH = Gemini flagged it AND meant it."""
    tl = title.lower()
    if any(w in tl for w in SKIP_PHRASE):
        return "SKIP"
    # bare word => only filler when it is basically the entire title
    bare = re.sub(r'[^a-z\u1000-\u109f]+', ' ', tl).strip()
    if any(bare == w or bare in (w + " slide", "the " + w) for w in SKIP_BARE):
        return "SKIP"
    # A block may open straight into "How to Read Imaging:", leaving mm empty.
    # That is still a real teaching block — judge on TOTAL content, not mm alone.
    if len(mm) + len(rd) + len(hi) < 80:
        return "SKIP"
    h = hi.lower()
    return "HIGH" if hi.strip() and any(w in h for w in EMPHASIS) else "NORMAL"

# A BULLET is not a heading.  (4 Sep) A block body that lists its own slides —
#   **Step 2 - Attach the AED Pads** (Slide 31)
# - matched HEAD_TRAIL and split one teaching block into six near-empty ones. They
# fell under the 80-char floor, became SKIP, and their explanation was orphaned onto
# a heading with no slides. Nothing crashed; the parser still printed "no gaps".
# Real headings never open with a bullet or bold marker, so refuse those outright.
BULLET_START = ("*", "-", "•", ">", "|", "+")

def parse(text):
    hits = sorted(list(HEAD_TRAIL.finditer(text)) + list(HEAD_LEAD.finditer(text)),
                  key=lambda m: m.start())
    hits = [m for m in hits if not m.group("title").lstrip().startswith(BULLET_START)]
    # drop a heading swallowed inside another match
    ded, last = [], -1
    for m in hits:
        if m.start() >= last: ded.append(m); last = m.end()
    hits = ded
    blocks = []
    if not hits:
        raise SystemExit("❌ No '(Slide N)' headings found. Gemini did not follow GEMINI-PROMPT.md — "
                         "re-ask it with that prompt, or map the slides by hand.")
    for i, m in enumerate(hits):
        body = text[m.end(): hits[i + 1].start() if i + 1 < len(hits) else len(text)]
        main, rd, hi = split_block(body)
        mm, rd, hi = clean(main), clean(rd), clean(hi)
        blocks.append({"t": m.group("title").strip().replace("**", ""), "s": slide_nums(m.group("sl")),
                       "p": priority(m.group("title"), mm, rd, hi),
                       "mm": mm, "rd": rd, "hi": hi})
    return blocks

if __name__ == "__main__":
    src, deck = sys.argv[1], sys.argv[2]
    blocks = parse(open(src, encoding="utf-8").read())
    base = os.path.expanduser("~/Desktop/antigravity/claude/school lectures")

    # ---- the 5-minute review ----
    # It used to be pasted into the JSON by hand AFTER the parse, which meant every
    # re-parse silently threw it away and it had to be retyped. (4 Sep: it survived
    # exactly one rebuild.) It now lives in a file beside the deck text, so a rebuild
    # is safe and the summary is version-visible like everything else.
    #     raw/<DECK>_summary.txt  --  "## Heading" then the body, repeated.
    #     A leading "# Display Title" line sets the page heading.
    summary, title = [], deck
    sfile = os.path.join(base, "raw", f"{deck}_summary.txt")
    if os.path.exists(sfile):
        cur = None
        for line in open(sfile, encoding="utf-8").read().splitlines():
            if line.startswith("# ") and cur is None and not summary:
                title = line[2:].strip()
            elif line.startswith("## "):
                cur = [line[3:].strip(), ""]
                summary.append(cur)
            elif cur is not None:
                cur[1] += line + "\n"
        summary = [[k, v.strip()] for k, v in summary if v.strip()]
        print(f"   summary: {len(summary)} rows from {os.path.basename(sfile)}")
    else:
        print(f"   ⚠️  no raw/{deck}_summary.txt — page will have no 5-minute review")

    dest = os.path.join(base, "raw", f"{deck}.json")
    json.dump({"deck": deck, "title": title, "blocks": blocks, "summary": summary},
              open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    covered = sorted(n for b in blocks for n in b["s"])
    print(f"✅ {len(blocks)} blocks -> {dest}")
    print(f"   slides covered: {len(covered)}  range {covered[0]}–{covered[-1]}")
    gaps = [i for i in range(covered[0], covered[-1] + 1) if i not in covered]
    print(f"   ⚠️  slides with NO explanation: {gaps}" if gaps else "   no gaps")
    from collections import Counter
    c = Counter(b["p"] for b in blocks)
    pct = c["HIGH"] * 100 // max(len(blocks), 1)
    print(f"   PRIORITY (auto): HIGH {c['HIGH']} ({pct}%) · NORMAL {c['NORMAL']} · SKIP {c['SKIP']}")
    if pct > 35:
        print("   ⚠️  over a third HIGH — flagged too much. Demote the weak ones by hand.")
    # A healthy deck skips a handful of title/end slides. A big SKIP share means blocks
    # were SHREDDED — usually a bullet inside a body that carried "(Slide N)". See
    # BULLET_START above and TASTE #70.
    spct = c["SKIP"] * 100 // max(len(blocks), 1)
    if spct > 25:
        print(f"   🔴 {c['SKIP']} blocks ({spct}%) are SKIP — that is high. Check for blocks "
              f"split apart by a '(Slide N)' reference inside a body.")
