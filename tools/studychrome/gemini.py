#!/usr/bin/env python3
"""gemini.py — drive Gemini in the Study Chrome (see open-study-chrome).

  gemini status                       signed in? which model? busy?
  gemini model "Neon" "High"          pick model + effort in the picker (best effort)
  gemini send PROMPT.md IMG...        fresh chat, upload, type, CHECK, send -> prints chat URL
  gemini wait [URL]                   block until the reply has finished
  gemini read [URL] OUT.txt           save the newest reply as plain text
  gemini ask "text" [URL]             follow-up in the same chat (e.g. ANKI), then wait
  gemini chat URL OUT.json            save the WHOLE chat (every turn, replies as Markdown) for obsidia

Talks to Chrome over 127.0.0.1:9333 (Chrome's own debug port) with Playwright.
Lessons carried over from BROWSER-PLAYBOOK.md:
  - an upload can fail SILENTLY -> count images in the sent bubble; mismatch = exit 3
  - Return often does not send -> always click the Send button
  - one fresh chat per batch
"""
__version__ = "1.1"

import re, sys, time, json, pathlib
from playwright.sync_api import sync_playwright

CDP = "http://127.0.0.1:9333"
HOME = "https://gemini.google.com/app"


def die(msg, code=1):
    print("ERROR:", msg, file=sys.stderr)
    sys.exit(code)


def page_of(b, url=None):
    pages = [x for c in b.contexts for x in c.pages if "gemini.google.com" in x.url]
    if url:
        for x in pages:
            if x.url.split("?")[0] == url.split("?")[0]:
                return x
    if pages:
        pg = pages[-1]
    else:
        pg = b.contexts[0].new_page()
    if url and pg.url.split("?")[0] != url.split("?")[0]:
        pg.goto(url, wait_until="domcontentloaded")
    # no bring_to_front: it pops the window over his other apps. Clicks work in the background.
    pg.emulate_media(color_scheme="no-override")  # Playwright forces light mode otherwise
    if re.search(r"/app/[0-9a-f]{8,}", pg.url):  # old chats load their messages late
        try:
            pg.locator("model-response").first.wait_for(timeout=30000)
        except Exception:
            pass
    return pg


def textbox(pg):
    return pg.locator("rich-textarea [contenteditable=true], div[role=textbox][contenteditable=true]").first


def signed_in(pg):
    return pg.locator("a:has-text('Sign in'), button:has-text('Sign in')").count() == 0


def busy(pg):
    return pg.locator("button[aria-label*='Stop' i]").count() > 0


def n_sent_images(pg):
    return pg.evaluate("""() => { const q=[...document.querySelectorAll('user-query')];
        const last=q[q.length-1]; return last ? last.querySelectorAll('img').length : -1 }""")


def last_reply(pg):
    return pg.evaluate("""() => { const m=[...document.querySelectorAll('model-response message-content, message-content')];
        return m.length ? m[m.length-1].innerText : '' }""")


def model_label(pg):
    return pg.evaluate("""() => { const b=document.querySelector('bard-mode-switcher button, [data-test-id*=mode] button, button[aria-label*="mode" i]');
        return b ? b.innerText.replace(/\\s+/g,' ').trim() : '?' }""")


def wait_done(pg, timeout=900):
    t0 = time.time()
    time.sleep(3)
    while busy(pg):
        if time.time() - t0 > timeout:
            die("reply still running after %ds" % timeout, 4)
        time.sleep(2)
    # settle: text stops growing
    prev = -1
    while True:
        cur = len(last_reply(pg))
        if cur == prev and cur > 0:
            return cur
        prev = cur
        time.sleep(2)


def click_send(pg):
    send = pg.locator("button[aria-label*='Send' i]").first
    send.wait_for(state="visible", timeout=15000)
    for _ in range(30):
        if send.is_enabled() and send.get_attribute("aria-disabled") != "true":
            break
        time.sleep(0.5)
    send.click()


def upload(pg, files):
    """Open the upload menu and feed the file chooser. Returns once Chrome accepted the files."""
    btn = pg.locator("button[aria-label='Upload & tools']").first
    btn.wait_for(state="visible", timeout=15000)
    # the menuitem button reports hidden; its visible label is what you click
    items = pg.get_by_text("Upload files", exact=True).filter(visible=True)
    for attempt in range(4):
        if items.count() == 0:      # click only when shut: a second click closes it
            btn.click()
            for _ in range(8):
                if items.count(): break
                time.sleep(0.4)
        if items.count() == 0:
            continue                # first click after load often does nothing
        with pg.expect_file_chooser(timeout=10000) as fc:
            items.first.click()
        fc.value.set_files(files)
        return
    die("upload menu never opened")


def cmd_status(b):
    pg = page_of(b)
    print("url:      ", pg.url)
    print("signed in:", signed_in(pg))
    print("model:    ", model_label(pg))
    print("busy:     ", busy(pg))


def picker_open(pg):
    if pg.locator("gem-menu-item[role=menuitemradio]").filter(visible=True).count() == 0:
        pg.locator("button[aria-label^='Open mode picker']").first.click()
        pg.locator("gem-menu-item[role=menuitemradio]").filter(visible=True).first.wait_for(timeout=5000)


def ensure_model(pg, name="Neon", effort="High"):
    """Pick the model and thinking level; verify both are ticked. Returns 'Neon High'."""
    picker_open(pg)
    m = pg.locator("gem-menu-item[role=menuitemradio]").filter(has_text=name).first
    if m.get_attribute("aria-checked") != "true":
        m.click(); time.sleep(1)
        picker_open(pg)
    pg.locator("gem-menu-item[role=menuitem]").filter(has_text="Thinking level").first.click()
    e = pg.locator("gem-menu-item[role=menuitemradio]").filter(has_text=effort).first
    e.wait_for(timeout=5000)
    if e.get_attribute("aria-checked") != "true":
        e.click(); time.sleep(1)
        picker_open(pg)
        pg.locator("gem-menu-item[role=menuitem]").filter(has_text="Thinking level").first.click()
        e = pg.locator("gem-menu-item[role=menuitemradio]").filter(has_text=effort).first
        e.wait_for(timeout=5000)
    ok = (pg.locator("gem-menu-item[role=menuitemradio][aria-checked=true]").filter(has_text=name).count() > 0
          and e.get_attribute("aria-checked") == "true")
    pg.keyboard.press("Escape")  # composer is empty here, nothing to lose
    time.sleep(0.5)
    if not ok:
        die("could not set model to %s %s" % (name, effort), 6)
    return "%s %s" % (name, effort)


def cmd_model(b, name="Neon", effort="High"):
    print("model:", ensure_model(page_of(b), name, effort))


def cmd_send(b, prompt_file, images):
    files = [str(pathlib.Path(f).expanduser().resolve()) for f in images]
    for f in files:
        if not pathlib.Path(f).is_file():
            die("no such file: " + f)
    prompt = pathlib.Path(prompt_file).expanduser().read_text()
    pg = page_of(b)
    pg.goto(HOME, wait_until="domcontentloaded")
    if not signed_in(pg):
        die("not signed in to Google in the Study Chrome", 2)
    print("model:", ensure_model(pg))  # before typing: Escape must not eat the prompt
    tb = textbox(pg)
    tb.wait_for(state="visible", timeout=20000)
    if files:
        upload(pg, files)
        time.sleep(2)
    tb.click()
    pg.keyboard.insert_text(prompt)
    # let uploads finish (send stays disabled while they process)
    time.sleep(3)
    click_send(pg)
    # the gate: the sent bubble must hold every image
    for _ in range(30):
        n = n_sent_images(pg)
        if n >= len(files) and n >= 0:
            break
        time.sleep(1)
    n = n_sent_images(pg)
    for _ in range(60):  # chat id appears in the URL once Gemini accepts it
        if re.search(r"/app/[0-9a-f]{8,}", pg.url):
            break
        time.sleep(1)
    print("chat:", pg.url)
    print("images sent: %d of %d" % (n, len(files)))
    if n != len(files):
        die("IMAGE COUNT MISMATCH — Gemini may be answering pages it never saw. Discard this chat.", 3)


def cmd_wait(b, url=None):
    pg = page_of(b, url)
    n = wait_done(pg)
    print("done:", pg.url, "chars:", n)


def cmd_read(b, url, out):
    pg = page_of(b, url)
    if busy(pg):
        wait_done(pg)
    t = last_reply(pg)
    if not t.strip():  # playbook: empty read -> reload once
        pg.reload(wait_until="domcontentloaded")
        try:
            pg.locator("model-response").first.wait_for(timeout=30000)
        except Exception:
            pass
        time.sleep(2)
        t = last_reply(pg)
    if not t.strip():
        die("reply is empty even after a reload", 5)
    pathlib.Path(out).expanduser().write_text(t)
    print("saved %d chars -> %s" % (len(t), out))


def cmd_ask(b, text, url=None):
    pg = page_of(b, url)
    tb = textbox(pg)
    tb.click()
    pg.keyboard.insert_text(text)
    time.sleep(1)
    click_send(pg)
    n = wait_done(pg)
    print("done:", pg.url, "chars:", n)


# DOM -> Markdown for one Gemini reply. Drops citation chips, buttons, icons.
MD_JS = r"""el => {
  const SKIP = new Set(['BUTTON','GEM-ICON','MAT-ICON','GEM-ICON-BUTTON','SOURCE-FOOTNOTE','SOURCES-CAROUSEL-INLINE',
                        'SOURCE-INLINE-CHIP','SUP','SCRIPT','STYLE','SVG','MAT-TOOLTIP']);
  const cell = n => inl(n).replace(/\|/g,'\\|').replace(/\n+/g,'<br>').trim();
  function inl(n){
    if (n.nodeType===3) return n.textContent.replace(/\s+/g,' ');
    if (n.nodeType!==1 || SKIP.has(n.tagName)) return '';
    const t=n.tagName, k=[...n.childNodes].map(inl).join('');
    if (t==='BR') return '\n';
    // a space after the closing mark only when it ends in punctuation (else Obsidian won't close it)
    const end = s => /[\p{P}\p{S}]$/u.test(s) ? ' ' : '';
    if ((t==='B'||t==='STRONG') && k.trim()) return '**'+k.trim()+'**'+end(k.trim());
    if ((t==='I'||t==='EM') && k.trim()) return '*'+k.trim()+'*'+end(k.trim());
    if (t==='CODE') return '`'+k+'`';
    if (t==='A') return k;
    return k;
  }
  function blk(n, depth){
    if (n.nodeType===3) return n.textContent.trim() ? n.textContent.replace(/\s+/g,' ') : '';
    if (n.nodeType!==1 || SKIP.has(n.tagName)) return '';
    const t=n.tagName;
    const kids = () => [...n.childNodes].map(c=>blk(c,depth)).join('');
    if (/^H[1-6]$/.test(t)) return '\n\n'+'#'.repeat(Math.min(6,+t[1]+1))+' '+inl(n).trim()+'\n\n';
    if (t==='P') return '\n\n'+inl(n).trim()+'\n\n';
    if (t==='HR') return '\n\n---\n\n';
    if (t==='BLOCKQUOTE') return '\n\n'+kids().trim().split('\n').map(l=>'> '+l).join('\n')+'\n\n';
    if (t==='PRE' || t==='CODE-BLOCK') {
      const c = n.querySelector('code') || n.querySelector('pre') || n;
      const lang = (n.querySelector('.code-block-decoration span, .code-block-decoration')||{}).innerText||'';
      return '\n\n```'+(lang.trim().split(/\s/)[0]||'').toLowerCase()+'\n'+c.innerText.replace(/\n$/,'')+'\n```\n\n';
    }
    if (t==='UL' || t==='OL') {
      let i=0; const pad='    '.repeat(depth);
      return '\n\n'+[...n.children].filter(c=>c.tagName==='LI').map(li=>{
        i++; const mark = t==='OL' ? (i+'. ') : '- ';
        const own=[], sub=[];
        [...li.childNodes].forEach(c => (c.nodeType===1 && (c.tagName==='UL'||c.tagName==='OL')) ? sub.push(blk(c,depth+1)) : own.push(c));
        const txt = own.map(c => c.nodeType===1 && c.tagName==='P' ? inl(c).trim()+' ' : inl(c)).join('').replace(/\s+/g,' ').trim();
        return pad+mark+txt+sub.join('').replace(/^\n+/,'\n').replace(/\n+$/,'');
      }).join('\n')+'\n\n';
    }
    if (t==='TABLE') {
      const rows=[...n.querySelectorAll('tr')].map(r=>[...r.children].map(cell));
      if (!rows.length) return '';
      const w=Math.max(...rows.map(r=>r.length));
      rows.forEach(r=>{while(r.length<w) r.push('')});
      return '\n\n'+['| '+rows[0].join(' | ')+' |', '|'+' --- |'.repeat(w)]
        .concat(rows.slice(1).map(r=>'| '+r.join(' | ')+' |')).join('\n')+'\n\n';
    }
    if (t==='B'||t==='STRONG'||t==='I'||t==='EM'||t==='SPAN'||t==='A'||t==='CODE') return inl(n);
    return kids();
  }
  return blk(el,0).replace(/[ \t]+\n/g,'\n').replace(/\n{3,}/g,'\n\n').trim();
}"""


def cmd_chat(b, url, out):
    """Every turn of the chat -> JSON [{who, text|md, images}]. Gemini only renders replies near the
    screen, so each turn is scrolled into view and read once its text has appeared."""
    pg = page_of(b, url)
    if busy(pg):
        wait_done(pg)
    sc = pg.locator("infinite-scroller").first
    prev = -1
    for _ in range(40):  # long chats load older turns as you scroll up
        n = pg.locator("user-query, model-response").count()
        if n == prev:
            break
        prev = n
        if sc.count():
            sc.evaluate("e => e.scrollTop = 0")
        time.sleep(1.5)
    turns = pg.locator("user-query, model-response")
    res = []
    for i in range(turns.count()):
        t = turns.nth(i)
        t.scroll_into_view_if_needed()
        who = t.evaluate("e => e.tagName").lower()
        if who == "user-query":
            q = t.evaluate("""e => ({ text: [...e.querySelectorAll('.query-text-line')].map(l=>l.textContent.trim()).join('\\n').trim(),
                                    images: e.querySelectorAll('img').length })""")
            res.append({"who": "me", "text": q["text"], "images": q["images"]})
            continue
        mc = t.locator("message-content").first
        md = ""
        for _ in range(20):
            if mc.count() and mc.evaluate("e => e.innerText.trim().length") > 0:
                time.sleep(0.5)
                md = mc.evaluate(MD_JS)
                break
            time.sleep(0.5)
        if not md:
            die("reply %d stayed empty after scrolling to it" % i, 5)
        res.append({"who": "gemini", "md": md})
    if not any(r["who"] == "gemini" for r in res):
        die("no replies found in " + url, 5)
    pathlib.Path(out).expanduser().write_text(json.dumps({"url": pg.url.split("?")[0], "turns": res}, ensure_ascii=False, indent=1))
    print("saved %d turns (%d replies) -> %s" % (len(res), sum(r["who"] == "gemini" for r in res), out))


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return
    if a[0] in ("-v", "--version"):
        print(__version__); return
    with sync_playwright() as p:
        try:
            b = p.chromium.connect_over_cdp(CDP, timeout=5000)
        except Exception:
            die("Study Chrome is not open (or open with no window) — run open-study-chrome", 2)
        c, r = a[0], a[1:]
        if c == "status": cmd_status(b)
        elif c == "model": cmd_model(b, *r)
        elif c == "send": cmd_send(b, r[0], r[1:])
        elif c == "wait": cmd_wait(b, *r)
        elif c == "read": cmd_read(b, *(r if len(r) == 2 else [None, r[0]]))
        elif c == "ask": cmd_ask(b, *r)
        elif c == "chat": cmd_chat(b, *r)
        else: die("unknown command " + c)


if __name__ == "__main__":
    main()
