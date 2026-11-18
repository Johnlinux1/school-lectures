# -*- coding: utf-8 -*-
"""build_page.py — STEP 5. deck JSON + slide images -> one self-contained study page.

  python3 tools/build_page.py CT

LAYOUT IS FIXED BY SKY: explanation text FIRST, the slide image BELOW it.
Images are embedded as base64 so the file works offline with no folder next to it.
"""
import os, re, sys, json, base64, glob, html as H, subprocess, tempfile

BASE = os.path.expanduser("~/Desktop/antigravity/claude/school lectures")

def web_images(deck):
    """Trim white borders, shrink, cache as JPEG. Sky's decks are photos of a screen.

    Sizing scales with deck length. Everything is embedded as base64, so a 109-slide
    deck at full size produced a 14 MB page — too heavy to open on a phone, which is
    where he actually reads it.
    """
    src = os.path.join(BASE, "images", deck)
    files = sorted(glob.glob(os.path.join(src, "*.jpg")) + glob.glob(os.path.join(src, "*.png")))
    px, q = (1300, 82) if len(files) <= 60 else (1000, 74)
    cache = os.path.join(BASE, "raw", f"_web_{deck}_{px}")
    os.makedirs(cache, exist_ok=True)
    out = {}
    for f in files:
        n = int("".join(ch for ch in os.path.basename(f).rsplit("_", 1)[-1] if ch.isdigit()))
        dst = os.path.join(cache, "%03d.jpg" % n)
        if not os.path.exists(dst):
            subprocess.run(["magick", f, "-fuzz", "12%", "-trim", "+repage",
                            "-resize", f"{px}x{px}>", "-quality", str(q), dst], check=True)
        out[n] = dst
    return out

def b64(p):
    return "data:image/jpeg;base64," + base64.b64encode(open(p, "rb").read()).decode()

def md(s):
    """Escape, then render the tiny bit of markdown that actually reaches the page.

    parse_gemini.clean() strips **bold** out of the BLOCKS, but the "summary" rows are
    written straight into the JSON and never pass through it — so on the EMINTRO page
    every ** came out as literal asterisks in the 5-minute review. Sky saw it before we
    did (4 Sep). Rendering the bold here fixes both paths at once and cannot regress:
    escaping happens FIRST, so no markup in the source text can reach the browser.

    A line starting with the "+" marker is content Claude ADDED beyond the lecturer's
    slide. It is tinted green so he can always see which half is his lecturer's and
    which half is ours. TASTE #68.
    """
    t = H.escape(s)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)   # no DOTALL: a pair may not span lines
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    lines = [f'<span class="xtra">{ln}</span>' if ln.lstrip().startswith("\u2795") else ln
             for ln in t.split("\n")]
    return "<br>".join(lines)

CSS = """*{box-sizing:border-box;margin:0;padding:0}
body{background:#0f1115;color:#e8eaed;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;padding:0 8px 80px}
.mm{font-family:"Padauk","Myanmar MN","Myanmar Sangam MN","Myanmar Text","Noto Sans Myanmar",sans-serif;
 line-height:2.15;overflow-wrap:anywhere;word-break:normal;font-size:16.5px}
header{position:sticky;top:0;z-index:20;background:#0f1115ee;backdrop-filter:blur(8px);padding:10px 4px 8px;border-bottom:1px solid #262b33;margin-bottom:10px}
h1{font-size:16px;font-weight:650}.sub{font-size:12.5px;color:#8b93a1;margin-top:2px}
.bar{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap;align-items:center}
button{background:#1b1f27;color:#c9d1dc;border:1px solid #2c333d;border-radius:6px;padding:5px 11px;font-size:12.5px;cursor:pointer;font-weight:500}
button.on{background:#2f6fb5;border-color:#2f6fb5;color:#fff}
.count{font-size:12px;color:#8b93a1;margin-left:auto}
.card{border:1px solid #232830;border-left:3px solid #39414d;border-radius:8px;padding:12px;margin-bottom:13px;background:#141821}
.card.HIGH{border-left-color:#e0a33e;background:#1a1710}\n.xtra{color:#86d9ae}\ncode{background:#1d222b;border-radius:4px;padding:1px 5px;font-size:14px}
.card.NORMAL{border-left-color:#3d6ea8}
.card.SKIP{border-left-color:#333a44;opacity:.45}
.card.SKIP .body{display:none}.card.SKIP.open{opacity:1}.card.SKIP.open .body{display:block}
.meta{display:flex;gap:7px;align-items:center;margin-bottom:9px;flex-wrap:wrap}
.tag{font-size:10.5px;font-weight:700;letter-spacing:.6px;padding:2px 7px;border-radius:4px}
.tag.HIGH{background:#e0a33e;color:#181203}.tag.NORMAL{background:#2b415c;color:#bcd4ef}.tag.SKIP{background:#282e37;color:#79818f}
.sn{font-size:12px;color:#79818f;font-weight:600}.ttl{font-size:13.5px;font-weight:650;color:#dbe3ee}
.tick{margin-left:auto;display:flex;align-items:center;gap:5px;font-size:11.5px;color:#79818f;cursor:pointer;user-select:none}
.tick input{width:15px;height:15px;cursor:pointer;accent-color:#3f8f5c}
.box{margin-top:10px;padding:9px 11px;border-radius:6px;font-size:14.5px;line-height:2.0}
.hl{background:#1f2a1c;border-left:2px solid #5f9c4a}.rd{background:#171f2b;border-left:2px solid #4a7fa8}
.lbl{font-size:10px;font-weight:700;letter-spacing:.7px;opacity:.75;display:block;margin-bottom:4px}
.shots{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:9px;margin-top:12px;padding-top:11px;border-top:1px solid #232830}
figure{margin:0}img{width:100%;border-radius:5px;display:block;background:#fff;cursor:zoom-in}
figcaption{font-size:10.5px;color:#79818f;margin-top:3px;font-weight:600}
.done{opacity:.4}
#zoom{display:none;position:fixed;inset:0;background:#000000f2;z-index:99;align-items:center;justify-content:center;cursor:zoom-out;padding:10px}
#zoom img{max-width:100%;max-height:100%;width:auto;cursor:zoom-out}
.sumwrap{border:1px solid #3a3320;background:#191509;border-radius:8px;padding:12px;margin-bottom:14px}
.sumh{font-size:13px;font-weight:700;color:#e0a33e;margin-bottom:8px}
.sumrow{display:flex;gap:9px;padding:7px 0;border-top:1px solid #2b2616}
.sumrow:first-of-type{border-top:none}.sumk{flex:0 0 78px;font-size:12px;font-weight:700;color:#e0a33e}
@media(max-width:760px){body{padding:0 6px 60px}.shots{grid-template-columns:1fr}.sumrow{flex-direction:column;gap:2px}.sumk{flex:none}}"""

JS = """var F='all';
function setf(f,el){F=f;document.querySelectorAll('.bar button[data-f]').forEach(function(b){b.classList.remove('on')});el.classList.add('on');
 document.querySelectorAll('.card').forEach(function(c){var p=c.dataset.pri,show=true;
 if(F=='high')show=(p=='HIGH');else if(F=='study')show=(p!='SKIP');c.style.display=show?'block':'none';});}
function tog(c){if(c.dataset.pri=='SKIP')c.classList.toggle('open');}
function tick(cb,id,ev){ev.stopPropagation();var c=cb.closest('.card');c.classList.toggle('done',cb.checked);
 try{var s=JSON.parse(localStorage.getItem(KEY)||'{}');if(cb.checked)s[id]=1;else delete s[id];localStorage.setItem(KEY,JSON.stringify(s));}catch(e){}upd();}
function upd(){var n=document.querySelectorAll('.tick input:checked').length,t=document.querySelectorAll('.tick input').length;
 document.getElementById('cnt').textContent=n+' / '+t+' done';}
function zoom(src){var z=document.getElementById('zoom');z.querySelector('img').src=src;z.style.display='flex';}
window.onload=function(){try{var s=JSON.parse(localStorage.getItem(KEY)||'{}');
 document.querySelectorAll('.tick input').forEach(function(cb){if(s[cb.dataset.id]){cb.checked=true;cb.closest('.card').classList.add('done');}});}catch(e){}upd();};"""

def build(deck):
    data = json.load(open(os.path.join(BASE, "raw", f"{deck}.json"), encoding="utf-8"))
    blocks, imgs = data["blocks"], web_images(deck)
    title = data.get("title", deck)
    nH = sum(1 for b in blocks if b["p"] == "HIGH")
    nslides = sum(len(b["s"]) for b in blocks)

    p = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width,initial-scale=1">',
         f'<title>{H.escape(title)}</title><style>{CSS}</style></head><body>',
         f'<header><h1>{H.escape(title)}</h1>',
         f'<div class="sub">{nslides} slides &middot; {len(blocks)} blocks &middot; <b>{nH} HIGH</b></div>',
         '<div class="bar"><button data-f class="on" onclick="setf(\'all\',this)">All</button>',
         '<button data-f onclick="setf(\'study\',this)">Hide SKIP</button>',
         '<button data-f onclick="setf(\'high\',this)">HIGH only</button>',
         '<span class="count" id="cnt"></span></div></header>']

    if data.get("summary"):
        p.append('<div class="sumwrap"><div class="sumh">⚡ 5-MINUTE HIGH-YIELD REVIEW</div>')
        for k, v in data["summary"]:
            p.append(f'<div class="sumrow"><div class="sumk">{H.escape(k)}</div>'
                     f'<div class="mm" style="font-size:14px;line-height:1.95">{md(v)}</div></div>')
        p.append('</div>')

    for i, b in enumerate(blocks):
        sid = f"{deck}-{i+1:02d}"
        s = b["s"]
        rng = (f"Slide {s[0]}" if len(s) == 1 else
               f"Slides {s[0]}–{s[-1]}" if s == list(range(s[0], s[-1] + 1)) else
               "Slides " + ", ".join(map(str, s)))
        p.append(f'<div class="card {b["p"]}" data-pri="{b["p"]}" onclick="tog(this)">')
        p.append(f'<div class="meta"><span class="tag {b["p"]}">{b["p"]}</span>'
                 f'<span class="ttl">{H.escape(b["t"])}</span><span class="sn">{rng}</span>'
                 f'<label class="tick" onclick="event.stopPropagation()">'
                 f'<input type="checkbox" data-id="{sid}" onclick="tick(this,\'{sid}\',event)">done</label></div>')
        p.append('<div class="body">')
        # ---- EXPLANATION FIRST (Sky's rule) ----
        if b.get("mm"): p.append(f'<div class="mm">{md(b["mm"])}</div>')
        if b.get("rd"): p.append(f'<div class="box rd mm"><span class="lbl">ပုံဖတ်နည်း / IMAGE READING</span>{md(b["rd"])}</div>')
        if b.get("hi"): p.append(f'<div class="box hl mm"><span class="lbl">HIGHLIGHT / EXAM COMMON IDEA</span>{md(b["hi"])}</div>')
        # ---- THEN THE SLIDES ----
        shots = [(n, imgs[n]) for n in s if n in imgs]
        if shots:
            p.append('<div class="shots">')
            for n, f in shots:
                p.append(f'<figure><img src="{b64(f)}" onclick="event.stopPropagation();zoom(this.src)">'
                         f'<figcaption>SLIDE {n}</figcaption></figure>')
            p.append('</div>')
        p.append('</div></div>')

    p.append('<div id="zoom" onclick="this.style.display=\'none\'"><img></div>')
    p.append(f'<script>var KEY="study_{deck}";{JS}</script></body></html>')

    dest = os.path.join(BASE, "output", f"{deck}-STUDY.html")
    open(dest, "w", encoding="utf-8").write("\n".join(p))
    missing = [n for b in blocks for n in b["s"] if n not in imgs]
    print(f"✅ {dest}\n   blocks {len(blocks)} | slides {nslides} | HIGH {nH} ({nH*100//max(len(blocks),1)}%) | {os.path.getsize(dest):,} bytes")
    if missing: print(f"   ⚠️  no image for slides: {missing}")
    if nH * 100 // max(len(blocks), 1) > 35:
        print("   ⚠️  more than a third marked HIGH — Sky has said that makes the label worthless. Re-check.")

if __name__ == "__main__":
    build(sys.argv[1])
