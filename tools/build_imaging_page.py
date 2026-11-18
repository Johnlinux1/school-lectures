#!/usr/bin/env python3
"""
build_imaging_page.py — build a side-by-side imaging study page.

TASTE #74: slide image LEFT, explanation RIGHT. Never stacked, phone included.
TASTE #75: Claude writes the Myanmar, no Gemini.
TASTE #76: ONE SLIDE PER SCREEN. Next/Prev buttons, arrow keys, swipe. No long scroll —
           scrolling a 100-slide page on a phone makes him dizzy. The page never scrolls;
           only the text column does, and only when its own text overflows.

Usage: python3 tools/build_imaging_page.py <deck_dir> <content.json> <out.html>

content.json = {"title":..., "subtitle":..., "top": [...], "slides": {"7": {...}}}
Every slide image goes on the page whether or not it has teaching.
"""
import base64, json, os, subprocess, sys, html, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from abbrev import make_expander  # TASTE #77 — short forms get their long form in ( ) on first use

deck_dir, content_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
C = json.load(open(content_path, encoding="utf-8"))
files = sorted(f for f in os.listdir(deck_dir) if f.endswith(".jpg"))
# a deck may add its own short forms — see "abbrev" in the content file
expand = make_expander(C.get("abbrev"))
N = len(files)

def b64(path):
    # downscale for embedding — keeps the file sendable over Telegram
    p = subprocess.run(["magick", path, "-resize", "1100x1100>", "-quality", "78", "jpg:-"],
                       capture_output=True)
    return base64.b64encode(p.stdout).decode()

def esc(s):
    """Escape first, then turn **bold** into <b>. Order matters: escaping after
    would eat the tags, escaping before keeps content unable to inject markup."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(s, quote=False))

def render_body(d, seen):
    """`seen` is one set per slide, so a short form is expanded on its first
    appearance on that slide and left alone for the rest of it."""
    E = lambda x: expand(esc(x), seen)
    out = []
    if d.get("core"):
        out.append(f'<div class="core"><b>Core idea —</b> {E(d["core"])}</div>')
    for p in d.get("points", []):
        out.append(f'<div class="pt">{E(p)}</div>')
    for h in d.get("high", []):
        out.append(f'<div class="hi"><span class="tag">🌟 Exam</span>{E(h)}</div>')
    for t in d.get("trap", []):
        out.append(f'<div class="tr"><span class="tag">⚠️ ထောင်ချောက်</span>{E(t)}</div>')
    return "\n".join(out)

# images live in a JS array; only the current slide (± 1) gets a src, so a
# 100-slide deck does not ask the browser to decode 100 photos at once.
imgs, rows = [], []
for i, f in enumerate(files, 1):
    imgs.append('"data:image/jpeg;base64,' + b64(os.path.join(deck_dir, f)) + '"')
    d = C["slides"].get(str(i))
    seen = set()                       # the title is read first, so it expands first
    ttl = expand(esc(d["t"]), seen) if d and d.get("t") else "—"
    body = render_body(d, seen) if d else '<div class="none">ဒီ slide အတွက် သီးသန့် ရှင်းပြချက် မထည့်ထားပါ — ပုံကို ကြည့်ပြီး မှတ်ပါ။</div>'
    cls = " key" if d and d.get("key") else ""
    rows.append(f'''<section class="row pane{cls}" id="s{i}" hidden>
  <div class="imgwrap"><img alt="slide {i}" data-i="{i}"><div class="num">Slide {i} / {N} · 🔍 ပုံကို နှိပ်ပြီး ချဲ့ကြည့်ပါ</div></div>
  <div class="txt"><h3>{ttl}</h3>{body}</div>
</section>''')

tseen = set()
top = "".join(f"<li>{expand(esc(x), tseen)}</li>" for x in C.get("top", []))
keys = [k for k, v in sorted(C["slides"].items(), key=lambda kv: int(kv[0])) if v.get("key")]
nkey = len(keys)
keylist = "".join(
    f'<a href="#" data-go="{k}">{k} · {esc(C["slides"][k].get("t","") or "")}</a>' for k in keys)
slug = re.sub(r"[^a-z0-9]+", "-", C["title"].lower())

open(out_path, "w", encoding="utf-8").write(f'''<!doctype html><html lang="my"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(C["title"])}</title><style>
*{{box-sizing:border-box;-webkit-tap-highlight-color:transparent}}
html,body{{height:100%;overflow:hidden}}
body{{margin:0;background:#0e1116;color:#e8edf4;
 font:16px/1.68 -apple-system,"Padauk","Myanmar Text",system-ui,sans-serif;
 height:100dvh;display:flex;flex-direction:column}}

header{{flex:none;padding:8px 12px;background:#151b24;border-bottom:1px solid #2a3546;
 display:flex;align-items:center;gap:10px}}
h1{{margin:0;font-size:15px;font-weight:600;flex:1;min-width:0;
 white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.hbtn{{flex:none;background:#20304a;color:#9fd0ff;border:0;border-radius:6px;
 padding:6px 10px;font-size:12px;font-family:inherit;cursor:pointer}}
#bar{{flex:none;height:3px;background:#1e2632}}
#bar i{{display:block;height:100%;background:#35c46a;width:0;transition:width .15s}}

#stage{{flex:1;min-height:0;position:relative;overflow:hidden}}
.pane{{position:absolute;inset:0;padding:16px 20px}}
.pane[hidden]{{display:none}}

.row{{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:22px;align-items:stretch}}
.row.key{{background:#121b15;border-left:4px solid #35c46a}}
.imgwrap{{display:flex;flex-direction:column;justify-content:center;
 min-height:0;min-width:0;overflow:hidden}}
.imgwrap img{{width:100%;height:auto;max-height:calc(100% - 26px);object-fit:contain;
 border-radius:6px;background:#000;display:block;cursor:zoom-in}}
.num{{flex:none;font-size:12px;color:#6f819b;margin-top:7px;text-align:center}}
.txt{{overflow-y:auto;min-height:0;-webkit-overflow-scrolling:touch;padding-right:6px;max-width:560px}}
.txt h3{{margin:0 0 10px;font-size:18px;color:#9fd0ff;line-height:1.35}}
.core{{background:#1a2432;padding:10px 12px;border-radius:5px;margin-bottom:10px;font-size:15.5px}}
.pt{{margin:7px 0;padding-left:15px;position:relative;font-size:15.5px}}
.pt:before{{content:"•";position:absolute;left:2px;color:#5b7a9e}}
.hi{{background:#1d2a1b;border-left:3px solid #35c46a;padding:9px 12px;margin:9px 0;border-radius:4px;font-size:15.5px}}
.tr{{background:#2b1d1d;border-left:3px solid #e05a5a;padding:9px 12px;margin:9px 0;border-radius:4px;font-size:15.5px}}
.tag{{display:block;font-size:11px;letter-spacing:.4px;margin-bottom:3px;opacity:.85}}
.none{{color:#6f819b;font-size:13px;font-style:italic}}

.intro{{overflow-y:auto}}
.intro h2{{margin:0 0 4px;font-size:20px}}
.intro .sub{{color:#8fa3bd;font-size:13px;margin-bottom:14px}}
.box{{padding:12px 14px;background:#16202c;border-left:4px solid #f5a623;border-radius:6px}}
.box h3{{margin:0 0 8px;font-size:14px;color:#f5a623}}
.box ol{{margin:0;padding-left:20px}} .box li{{margin:8px 0;font-size:15.5px}}
.hint{{margin-top:16px;color:#8fa3bd;font-size:14.5px;line-height:1.9}}
.hint b{{color:#e8edf4}}

nav{{flex:none;display:flex;align-items:center;gap:10px;padding:8px 12px;
 padding-bottom:calc(8px + env(safe-area-inset-bottom));background:#151b24;border-top:1px solid #2a3546}}
nav button{{flex:1;background:#223350;color:#dbe8f7;border:0;border-radius:10px;
 padding:14px 8px;font-size:16px;font-weight:600;font-family:inherit;cursor:pointer}}
nav button:active{{background:#2d4468}}
nav button:disabled{{opacity:.3}}
#count{{flex:none;min-width:74px;text-align:center;font-size:13px;color:#8fa3bd;
 font-variant-numeric:tabular-nums}}

#menu{{position:absolute;inset:0;background:#0e1116f2;padding:14px;overflow-y:auto;z-index:30}}
#menu[hidden]{{display:none}}
#menu h3{{margin:0 0 10px;font-size:14px;color:#f5a623}}
#menu a{{display:block;padding:9px 10px;margin-bottom:6px;background:#1a2432;color:#9fd0ff;
 border-radius:6px;text-decoration:none;font-size:13px}}
#menu .all{{display:flex;flex-wrap:wrap;gap:5px;margin-top:12px}}
#menu .all a{{margin:0;padding:7px 0;width:38px;text-align:center;background:#20304a;font-size:12px}}

#zoom{{position:fixed;inset:0;background:#000;z-index:60;display:flex;
 align-items:center;justify-content:center;cursor:zoom-out}}
#zoom[hidden]{{display:none}}
#zoom img{{max-width:100%;max-height:100%;object-fit:contain}}

@media(max-width:700px){{
  .row{{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:9px}}
  .pane{{padding:9px 10px}}
  body{{font-size:13.5px}} .txt h3{{font-size:13.5px}}
  .core,.pt,.hi,.tr{{font-size:12.5px}}
  h1{{font-size:12.5px}} nav button{{padding:13px 6px;font-size:15px}}
}}
</style></head><body>

<header>
  <h1>{esc(C["title"])}</h1>
  <button class="hbtn" id="mbtn">☰ 🌟{nkey}</button>
</header>
<div id="bar"><i></i></div>

<div id="stage">
  <section class="intro pane" id="s0" hidden>
    <h2>{esc(C["title"])}</h2>
    <div class="sub">{esc(C.get("subtitle",""))}</div>
    <div class="box"><h3>⚡ အချိန်မရှိရင် ဒါတွေပဲ ကျက်</h3><ol>{top}</ol></div>
    <div class="hint">
      <b>သုံးပုံ — scroll လုံးဝ မလိုဘူး။ တစ်ချက်နှိပ် = slide တစ်ခု။</b><br>
      <b>→</b> သို့ <b>↓</b> သို့ <b>space</b> = ရှေ့သွား · <b>←</b> သို့ <b>↑</b> = နောက်ပြန် · <b>Home / End</b> = အစ / အဆုံး<br>
      မောက်စ်နဲ့ဆို အောက်က <b>နောက် ▶</b> နဲ့ <b>◀ နောက်ပြန်</b> ခလုတ်တွေ။<br>
      ဖုန်းမှာဆို <b>ဘေးကို ပွတ်ဆွဲ (swipe)</b> လို့လည်း ရတယ်။<br>
      <b>ပုံကို နှိပ်ရင် ဖန်သားပြင် အပြည့် ချဲ့</b> ကြည့်လို့ရတယ် — ပြန်ပိတ်ဖို့ ထပ်နှိပ် (သို့) <b>Esc</b>။<br>
      ☰ ခလုတ်မှာ 🌟 အရေးကြီးဆုံး slide {nkey} ခု စာရင်း ရှိတယ်။<br>
      ဖတ်နေတဲ့ နေရာကို မှတ်ထားတယ် — ပိတ်သွားရင် အဲဒီကနေ ပြန်စတယ်။
    </div>
  </section>
{"".join(rows)}
  <div id="menu" hidden>
    <h3>🌟 အရေးကြီးဆုံး slide များ ({nkey})</h3>
    {keylist}
    <h3 style="margin-top:16px">slide အားလုံး ({N})</h3>
    <div class="all">{"".join(f'<a href="#" data-go="{i}">{i}</a>' for i in range(1, N+1))}</div>
  </div>
</div>

<nav>
  <button id="prev">◀ နောက်ပြန်</button>
  <span id="count">– / {N}</span>
  <button id="next">နောက် ▶</button>
</nav>

<div id="zoom" hidden><img alt="zoom"></div>

<script>
var IMGS=[{",".join(imgs)}];
var N={N}, KEY="pos:{slug}";
var stage=document.getElementById('stage'), bar=document.querySelector('#bar i'),
    cnt=document.getElementById('count'), menu=document.getElementById('menu'),
    zoom=document.getElementById('zoom'), zimg=zoom.querySelector('img'), cur=-1;

function pane(i){{ return document.getElementById('s'+i); }}
function load(i){{
  if(i<1||i>N) return;
  var im=pane(i).querySelector('img');
  if(!im.src) im.src=IMGS[i-1];
}}
function show(i){{
  i=Math.max(0,Math.min(N,i));
  if(i===cur) return;
  if(cur<0){{ for(var q=0;q<=N;q++){{ var e=pane(q); if(e) e.hidden=true; }} }}
  else pane(cur).hidden=true;
  load(i); load(i+1); load(i-1);
  pane(i).hidden=false;
  cur=i;
  cnt.textContent=(i===0?'—':i)+' / '+N;
  bar.style.width=(i/N*100)+'%';
  document.getElementById('prev').disabled=(i===0);
  document.getElementById('next').disabled=(i===N);
  var t=pane(i).querySelector('.txt'); if(t) t.scrollTop=0;
  if(i===0) pane(0).scrollTop=0;
  menu.hidden=true;
  try{{ localStorage.setItem(KEY,i); }}catch(e){{}}
}}
function go(d){{ show(cur+d); }}

document.getElementById('next').onclick=function(){{go(1)}};
document.getElementById('prev').onclick=function(){{go(-1)}};
document.getElementById('mbtn').onclick=function(){{menu.hidden=!menu.hidden}};
menu.addEventListener('click',function(e){{
  var a=e.target.closest('[data-go]'); if(!a) return;
  e.preventDefault(); show(+a.dataset.go);
}});

document.addEventListener('keydown',function(e){{
  if(e.key==='ArrowRight'||e.key==='ArrowDown'||e.key===' '||e.key==='PageDown'){{e.preventDefault();go(1);}}
  else if(e.key==='ArrowLeft'||e.key==='ArrowUp'||e.key==='PageUp'){{e.preventDefault();go(-1);}}
  else if(e.key==='Home'){{show(0);}} else if(e.key==='End'){{show(N);}}
  else if(e.key==='Escape'){{zoom.hidden=true;menu.hidden=true;}}
}});

// tap the slide image to blow it up full screen
stage.addEventListener('click',function(e){{
  if(e.target.tagName==='IMG'&&e.target.src){{ zimg.src=e.target.src; zoom.hidden=false; }}
}});
zoom.onclick=function(){{ zoom.hidden=true; }};

// swipe left / right
var x0=null,y0=null;
stage.addEventListener('touchstart',function(e){{
  x0=e.changedTouches[0].clientX; y0=e.changedTouches[0].clientY;
}},{{passive:true}});
stage.addEventListener('touchend',function(e){{
  if(x0===null) return;
  var dx=e.changedTouches[0].clientX-x0, dy=e.changedTouches[0].clientY-y0;
  if(Math.abs(dx)>55&&Math.abs(dx)>Math.abs(dy)*1.6) go(dx<0?1:-1);
  x0=null;
}},{{passive:true}});

var start=0; try{{ start=parseInt(localStorage.getItem(KEY)||'0',10)||0; }}catch(e){{}}
show(start);
</script>
</body></html>''')
print("wrote", out_path, os.path.getsize(out_path)//1024, "KB ·", N, "slides")
