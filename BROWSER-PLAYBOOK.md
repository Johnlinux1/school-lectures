# BROWSER-PLAYBOOK.md — driving Gemini through Claude in Chrome

> 🟢 **20 Nov 2026: superseded by `tools/studychrome/` (Playwright, no extension). Read its README first.**

Written Aug 21 after running 13 batches by hand. **Read this before automating Gemini.**
Everything here was learned by it going wrong, not by reading docs.

---

## 🔴 THE ONE THAT MATTERS: verify attachments before every send

The upload **fails silently**. No error, no warning. The prompt then sends as text only and
Gemini writes a complete, confident, well-formatted set of explanations for slides **it never
saw**. It is indistinguishable from real output.

This happened twice on Aug 21. Once it was caught before saving. **Assume it will happen again.**

```
find → "attached image thumbnail preview in the composer"
```
**Must return exactly the number of files you uploaded. If it returns 0 or fewer, DO NOT SEND — re-upload.**

Cheap second check after sending: the user's message bubble shows image thumbnails above the
text. No thumbnails in the bubble = the model got no images = discard the whole reply.

---

## The sequence that actually works

```
1. navigate  → https://gemini.google.com/app          (fresh chat per batch)
2. wait 6s
3. find      → "Upload and tools button and the prompt textbox"   (gets ref_100 + ref_97)
4. click ref_100 → wait 2s → SCREENSHOT                (screenshot in the SAME batch)
      • menu open?  → go on
      • menu shut?  → click again, screenshot again. The first click after a page
        load usually does nothing. Two clicks in a row = open then close, so click
        ONE at a time and look between each.
5. find      → "hidden file input element for uploading files"
      • The <input type=file> does NOT exist in the DOM until that menu is open.
6. file_upload with the first ref
7. click ref_97, TYPE the prompt          ← type AFTER uploading is unreliable, see below
8. wait 4s
9. find      → attachment thumbnails.  COUNT THEM.  ⬅️ the gate
10. find     → "send message submit button"  → click it
      • `key: Return` frequently does NOT submit. Always use the button.
11. wait ~60–90s
12. The tab title changes to a Myanmar title + the URL gains a chat id when it is done.
13. navigate to that chat URL to RELOAD, then get_page_text.
```

## Ordering trap: type vs upload

Attachments sometimes vanish between uploading and sending. Observed both ways, so:

- **Never press `Escape`** to dismiss the upload menu — it can clear pending attachments.
  Click the textbox instead.
- If the thumbnail count comes back 0 after typing, **just upload again** — the typed text
  survives. Re-uploading after typing worked every time.
- Thumbnails take a few seconds to register. A `find` run too early reports 0 on attachments
  that are actually fine. **Wait 4–5 s before counting**, and confirm with a screenshot before
  concluding they are missing.

## Reading the reply

- `get_page_text` often returns "Gemini said" with **nothing under it** while the answer is
  plainly on screen. **Reload the chat URL** and read again — the text is almost always there.
- Only if it is still empty after a reload is it a real failure. Then refresh and wait ~5 min.

## Never click by coordinate

The layout shifts between the screenshot and the click. Two coordinate clicks landed on
suggestion chips and started junk chats ("Spanish vocabulary", "project proposal").
**Element refs only.** Refs go stale after `navigate` — re-`find` them each time.

## When the extension drops

`browser_batch` can fail with "extension disconnected mid-operation". **The action often already
went through.** Check the page state before retrying — a blind retry re-sent a whole prompt and
Gemini answered the same batch twice.

## Cost control

Use a **fresh chat per batch**. A long conversation makes every `get_page_text` cost thousands of
tokens re-reading batches you already saved, and Gemini needs no memory of them.

## When to give up and hand back

If the upload menu will not open after: a reload, a fresh tab, and a 5-minute wait — **stop and
hand the remaining batches to Sky** with the ready-to-paste prompts (see `NEXT-3-BATCHES.md` for
the format). He can do them in the app in a couple of minutes. Do not burn twenty tool calls
proving it is broken. *(Note: on Aug 21 it did come back on its own a few minutes later — so
one more try before handing off is fair.)*

---

## 🟢 Aug 24 — a MUCH better gate, and the trap that wasted 20 calls

### The exact attachment count (use this instead of `find`)

`find → "attached image thumbnail preview in the composer"` **does not work any more** — the
composer thumbnails are not in the accessibility tree, so it returns 0 even when 10 images are
sitting there. Twice on Aug 24 that made a perfectly good batch look broken.

Count them in the light DOM instead. After sending, this is exact:

```js
document.querySelectorAll('user-query img').length     // must equal the number uploaded
```

That is the real gate. 0 = Gemini got no images, discard the reply. 10 = it saw all ten.

### 🔴 The trap: `input[type=file]` is in a SHADOW DOM

Do **not** test whether the upload menu is open with:

```js
document.querySelectorAll('input[type=file]').length    // ALWAYS 0. Lies.
```

It returns 0 whether the menu is open or shut, because the input is inside a shadow root.
On Aug 24 that false 0 caused six extra clicks on the "Upload & tools" button, each one
toggling a menu that was already open, until the flow looked broken and a good chat was
abandoned. **Check the menu with a screenshot, and get the input's ref with `find`** — `find`
pierces the shadow DOM and returns it correctly.

### Reading the reply cheaply

`get_page_text` pulls the whole sidebar, including the full text of old chats — one read cost
~10k tokens. Strip the page first, then read; the page is disposable:

```js
const mc=[...document.querySelectorAll('message-content')];
const t=mc.map(n=>n.innerText).sort((a,b)=>b.length-a.length)[0]||'';
const m=document.querySelector('main')||document.body;
while(m.firstChild) m.removeChild(m.firstChild);
const pre=document.createElement('pre'); pre.textContent=t; m.appendChild(pre);
document.querySelectorAll('bard-sidenav, nav, header').forEach(e=>e.remove());
'stripped '+t.length;
```

Then `get_page_text` returns the answer and nothing else.
Notes: `innerHTML` is blocked by TrustedHTML — remove children one by one as above. And do
**not** try to return the answer as a JS return value: long strings come back truncated, and a
raw one trips a "BLOCKED: Cookie/query string data" filter.

### Model
The picker defaults to **Flash**. Switch it to **3.1 Pro** ("Advanced reasoning") — Sky pays for
Pro and the medical explanations are visibly better. **The choice sticks across new chats**, so
set it once per session.

### Scroll position lies about attachments
A screenshot showing no thumbnails may just mean the composer scrolled. Before concluding an
upload failed, open the upload menu again (which scrolls the composer back) or check
`user-query img` after sending.
