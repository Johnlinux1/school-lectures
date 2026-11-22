#!/bin/sh
# CHECKPOINT before handing Sky any SBA prompt. Must end with ✅. Then walk REVIEW.md.
cd "$(dirname "$0")" || exit 1
python3 build-sba.py || { echo "❌ build failed"; exit 1; }
python3 - <<'PY'
import glob, re, sys, importlib.util
spec = importlib.util.spec_from_file_location("b", "build-sba.py"); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
need = ["🔴 LANGUAGE", "Myanmar (Burmese script)", "sentence shapes", "⬇️ ANSWERS BELOW",
        "CHECK: Myanmar", "memory chain", "Received:", "Never guess", "⏸ type: continue",
        "ONLY question allowed", "⭐", "why the most tempting wrong option",
        "will NOT open the book", "COVERAGE", "NOTHING MISSED", "IN FULL", "8. 🧠", "10 SBAs", "DECISION PATH", "CLINICAL JOURNEY", "RULE:", "CAUSE → EFFECT CHAIN", "BAN:", "COMPLETE:", "STYLE:", "THE ROAD:", "Never write \"see part"]
fail = 0
def bad(m):
    global fail; fail = 1; print("❌", m)
seen = {}
for nn, blk in sorted(b.BLOCKS.items()):
    for p in blk["parts"]:
        a, z = p[0], p[1]
        pages = set(range(a, z + 1))
        if z - a + 1 > 10: bad(f"{nn}: part {a}–{z} is {z-a+1} photos (>10)")
        if pages & b.XPAGES: bad(f"{nn}: part {a}–{z} includes not-taught pages {sorted(pages & b.XPAGES)}")
        if pages & b.SAQ_DONE: bad(f"{nn}: part {a}–{z} includes SAQ-done pages {sorted(pages & b.SAQ_DONE)}")
        for pg in pages:
            if pg in seen: bad(f"{nn}: page {pg} is also in block {seen[pg]}")
            seen[pg] = nn
        if len(p) > 3: print(f"⚠️  {nn}: part '{p[3]}' has an end page I can't see — tell Sky to stop at that heading")
    if len(blk["parts"]) > 1 and len(blk["parts"]) * 0 == 0:
        pass
    files = glob.glob(f"OG-SBA-{nn}-*.md")
    if not files: bad(f"{nn}: not built"); continue
    s = open(files[0]).read(); body = s[s.index("```\n")+4:s.rindex("```")]
    for n in need:
        if n not in body: bad(f"{nn}: missing {n!r}")
    if re.search(r"\{[A-Z_]+\}", body): bad(f"{nn}: unfilled field")
    if len(blk["parts"]) > 1 and "PHOTOS COME IN" not in body: bad(f"{nn}: several parts but no PHOTOS COME IN line")
print("\n📋 PAGE CHART — READ IT: does each part's label match the titles inside it? (source: build-sba.py CONTENTS)")
print(b.chart(b.BLOCKS))
used = {pg for blk in b.BLOCKS.values() for p in blk["parts"] for pg in range(p[0], p[1] + 1)}
left = sorted(b.MCQ_PAGES - used)
if left: print("⚠️  MCQ pages in NO block:", left)
inx = sorted(b.SAQ_DONE & used)
if inx: bad(f"SAQ-done pages inside a block: {inx}")
print("✅ all SBA blocks pass" if not fail else "")
sys.exit(fail)
PY
