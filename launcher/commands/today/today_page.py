"""TODAY PAGE: one page for a skill's day, in one design for every skill that has a Today page.

Brian, 12-08, on Launcher Today: "a great format for all the today pages". His rulings, each held by a test:
  - buttons side by side, the copy button on the left and the open button on the right
    ("Just copy command button on the left and then open launch on the right");
  - every text in full ("we definitely don't wanna cut each comment off");
  - round buttons ("a 9999 pixel radius button"), the copy button black ("Yes, make the first button black");
  - a check box in each item's top right corner: "it just puts a green checkmark on it and it does nothing else",
    and "that record always has the Green check mark even tomorrow when it shows up at the bottom of the list".
Mobile first: built for a 390px phone, no sideways scroll, every tap target 44px. Light and dark. No outside
script, image or font: the page works opened from a file, published as a page, or saved.

This file is the same, byte for byte, in every skill with a Today page. A skill supplies only its words, through
render(doc); the design lives here.

    doc = {
      "title": "LinkedIn Today",
      "date": "Tue Dec 8, 2026 (Pacific)",
      "counts": [[2, "posted"], [8, "waiting"]],
      "banner": {"text": "...", "tone": "accent" | "stop"} or None,
      "sections": [{"heading": "To paste", "note": "...", "empty": "Nothing waiting.", "items": [ITEM, ...]}],
      "past": {"heading": "The last 8 days", "days": [{"day": "2026-12-07", "label": "...", "rows": [ROW, ...]}]},
    }
    ITEM, a card: {"day", "n", "title", "tag", "meta": [str], "mark": str, "quote": str, "text",
                   "copy": "Copy comment" | None, "open": {"label": "Open post", "href": "https://..."} | None,
                   "done": bool}
    ITEM, a row (something already done today): {"row": True, "day", "title", "href", "right", "done": bool}
    ROW, a past day's line: {"day", "title", "href", "status", "text", "done": bool}

"done" is what the record says (posted, pasted): such an item is always checked. Anything else gets a check box a
tap turns green, kept in that browser by day and link, so the same item keeps its check on the days below. A check
box is never inside a link: a row is its link and its box side by side, so a tap on the box only checks it.
"""
from __future__ import annotations

import html
import re

STYLE = """
:root{color-scheme:light dark;--bg:#f6f5f2;--card:#fff;--ink:#16140f;--soft:#5f5a52;--rule:#dcd7ce;--accent:#b5361c;
--ok:#1f6b3a;--check:#16803c;--stop:#b3261e}
@media (prefers-color-scheme:dark){:root{--bg:#141310;--card:#1f1d19;--ink:#f1ede6;--soft:#b4ada2;--rule:#3a362f;
--accent:#ff8a6b;--ok:#7fd49a;--stop:#ff8a80}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font:16px/1.4 -apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif;overflow-x:hidden}
main{padding:12px 16px 24px;max-width:720px;margin:0 auto}h1{font-size:22px;line-height:1.2;margin:4px 0 2px}
h2{font-size:16px;margin:16px 0 6px;color:var(--soft);text-transform:uppercase;letter-spacing:.04em}
.meta{color:var(--soft);font-size:14px;margin:0}.launch{border-left:3px solid var(--accent);padding:4px 10px;
margin:8px 0 0;font-size:15px}.launch.stop{border-left-color:var(--stop);color:var(--stop);font-weight:600}
.card{background:var(--card);border:1px solid var(--rule);border-radius:8px;
padding:10px 12px;margin:0 0 8px}.top{display:flex;gap:6px;align-items:baseline;min-width:0}
.n{font-weight:700;color:var(--accent)}.product{font-weight:700;white-space:nowrap}
.tag{color:var(--soft);font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.tick{flex:none;position:relative;width:44px;height:44px;margin:-10px -12px -12px auto;padding:0;border:0;
background:none;cursor:pointer;align-self:flex-start;-webkit-tap-highlight-color:transparent}
.tick::before{content:"";position:absolute;left:10px;top:10px;width:24px;height:24px;border:2px solid var(--soft);
border-radius:6px}.tick.on::before{background:var(--check);border-color:var(--check)}
.tick.on::after{content:"";position:absolute;left:19px;top:14px;width:6px;height:12px;border:solid #fff;
border-width:0 3px 3px 0;transform:rotate(45deg)}span.tick{cursor:default}.row .tick,.past .tick{margin:0 -12px 0 0}
.card{position:relative}.card .tick{position:absolute;top:-4px;right:0;margin:0}.card>.top{padding-right:30px}
.past{display:flex;gap:8px;align-items:flex-start}.past>div{flex:1;min-width:0}
.small{color:var(--soft);font-size:13px}.offer{color:var(--accent);font-weight:600}
.quote{margin:6px 0 0;padding:4px 10px;border-left:3px solid var(--rule);color:var(--soft);font-size:14px;
white-space:pre-wrap}
.text{white-space:pre-wrap;margin:6px 0 8px;font-size:15px;line-height:1.35}
.btns{display:flex;gap:8px}.btn{flex:1 1 0;min-height:44px;border-radius:9999px;border:1px solid var(--rule);
background:var(--bg);color:var(--ink);font-family:inherit;font-size:15px;font-weight:600;line-height:1;
text-align:center;text-decoration:none;padding:13px 8px;cursor:pointer}
.btn.copy{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.row{display:flex;justify-content:space-between;gap:8px;align-items:center;min-height:44px;padding:0 12px;
background:var(--card);border:1px solid var(--rule);border-radius:8px;margin:0 0 6px;color:var(--ink);
text-decoration:none}.row>a{flex:1;min-width:0;display:flex;justify-content:space-between;gap:8px;
align-items:center;min-height:44px;color:inherit;text-decoration:none}
.row .product{overflow:hidden;text-overflow:ellipsis}.posted{color:var(--ok);font-size:14px;font-weight:600;
white-space:nowrap}details{background:var(--card);border:1px solid var(--rule);border-radius:8px;margin:0 0 6px;
padding:0 12px}summary{font-weight:600;cursor:pointer;min-height:44px;display:flex;
align-items:center;font-size:15px}.past{border-top:1px solid var(--rule);padding:6px 0;font-size:14px}
.past .small{display:block}.none{color:var(--soft);font-size:14px;margin:0 0 6px}
"""
SCRIPT = """
var KEY = '%KEY%', ticks = {};
try { ticks = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { ticks = {}; }
function show(b, on) { b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); }
var oldest = null;
document.querySelectorAll('[data-day]').forEach(function (d) { var v = d.getAttribute('data-day');
  if (oldest === null || v < oldest) oldest = v; });
Object.keys(ticks).forEach(function (k) { if (oldest && k.slice(0, 10) < oldest) delete ticks[k]; });
document.querySelectorAll('button.tick').forEach(function (b) { show(b, !!ticks[b.getAttribute('data-key')]); });
document.addEventListener('click', function (e) {
  var c = e.target.closest('button.tick');
  if (c) { e.preventDefault(); var k = c.getAttribute('data-key'), on = !c.classList.contains('on'); show(c, on);
    if (on) { ticks[k] = 1; } else { delete ticks[k]; }
    try { localStorage.setItem(KEY, JSON.stringify(ticks)); } catch (e2) {} return; }
  var b = e.target.closest('button[data-copy]'); if (!b) return;
  var t = document.getElementById(b.getAttribute('data-copy')); if (!t) return;
  var text = t.textContent, label = b.getAttribute('data-label') || b.textContent;
  function done() { b.textContent = 'Copied'; setTimeout(function () { b.textContent = label; }, 1500); }
  function pick() { var r = document.createRange(); r.selectNodeContents(t); var s = window.getSelection();
    s.removeAllRanges(); s.addRange(r); b.textContent = 'Selected: copy it'; }
  if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).then(done, pick); }
  else { pick(); }
});
"""


def _e(x) -> str:
    return html.escape(str(x if x is not None else ""), quote=True)


def _key(title: str) -> str:
    """Where a page keeps its checks in the browser: one name per page, so two Today pages never share them."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") + "-checks"


def _tick(item: dict, title: str) -> str:
    """Always on when the record says done; otherwise a tap puts the check on, kept by day and link."""
    name = _e(title)
    if item.get("done"):
        return f"<span class='tick on' role=img aria-label='{name}: done'></span>"
    key = f"{item.get('day', '')}|{item.get('href') or (item.get('open') or {}).get('href') or item.get('title', '')}"
    return f"<button class=tick type=button data-key='{_e(key)}' aria-pressed=false aria-label='Check off {name}'></button>"


def _card(item: dict, tid: str) -> str:
    title = item.get("title", "")
    meta = [_e(m) for m in item.get("meta", []) if m]
    if item.get("mark"):
        meta.append(f"<span class=offer>{_e(item['mark'])}</span>")
    out = [f"<div class=card data-day={_e(item.get('day', ''))}><div class=top>"
           + (f"<span class=n>{_e(item['n'])}</span>" if item.get("n") is not None else "")
           + f"<span class=product>{_e(title)}</span>"
           + (f"<span class=tag>{_e(item['tag'])}</span>" if item.get("tag") else "")
           + f"{_tick(item, title)}</div>"]
    if meta:
        out.append(f"<div class=small>{' · '.join(meta)}</div>")
    if item.get("quote"):
        out.append(f"<div class=quote>{_e(item['quote'])}</div>")
    out.append(f"<div class=text id={tid}>{_e(item.get('text'))}</div>")
    btns = []
    if item.get("copy"):
        btns.append(f"<button class='btn copy' type=button data-copy={tid} data-label='{_e(item['copy'])}'>"
                    f"{_e(item['copy'])}</button>")
    if item.get("open"):
        btns.append(f"<a class=btn href='{_e(item['open'].get('href'))}' target=_blank rel=noopener>"
                    f"{_e(item['open'].get('label'))}</a>")
    if btns:
        out.append(f"<div class=btns>{''.join(btns)}</div>")
    out.append("</div>")
    return "".join(out)


def _row(item: dict) -> str:
    """The link and the check box side by side, never one inside the other: a tap on the box only checks it."""
    return (f"<div class=row><a href='{_e(item.get('href'))}' target=_blank rel=noopener>"
            f"<span class=product>{_e(item.get('title'))}</span>"
            f"<span class=posted>{_e(item.get('right'))}</span></a>{_tick(item, item.get('title', ''))}</div>")


def render(doc: dict) -> str:
    """The page, the same every time for the same doc."""
    title = doc.get("title", "Today")
    counts = " · ".join(f"<b>{_e(n)}</b> {_e(label)}" for n, label in doc.get("counts", []))
    out = ["<!doctype html><html lang=en><head><meta charset=utf-8>",
           "<meta name=viewport content='width=device-width,initial-scale=1'>",
           f"<title>{_e(title)}</title><style>{STYLE}</style></head><body><main>",
           f"<h1>{_e(title)}</h1><p class=meta>{_e(doc.get('date', ''))}" + (f" · {counts}" if counts else "") + "</p>"]
    banner = doc.get("banner")
    if banner and banner.get("text"):
        tone = " stop" if banner.get("tone") == "stop" else ""
        out.append(f"<p class='launch{tone}'>{_e(banner['text'])}</p>")
    n = 0
    for section in doc.get("sections", []):
        out.append(f"<h2>{_e(section.get('heading'))}</h2>")
        if section.get("note") and section.get("items"):
            out.append(f"<p class=none>{_e(section['note'])}</p>")
        if not section.get("items"):
            out.append(f"<p class=none>{_e(section.get('empty', ''))}</p>")
        for item in section.get("items", []):
            if item.get("row"):
                out.append(_row(item))
            else:
                n += 1
                out.append(_card(item, f"t{n}"))
    past = doc.get("past") or {}
    if past.get("days"):
        out.append(f"<h2>{_e(past.get('heading'))}</h2>")
    for d in past.get("days", []):
        out.append(f"<details data-day={_e(d.get('day'))}><summary>{_e(d.get('label'))}</summary>")
        for r in d.get("rows", []):
            r = {"day": d.get("day"), **r}
            out.append(f"<div class=past><div><a href='{_e(r.get('href'))}' target=_blank rel=noopener>"
                       f"{_e(r.get('title'))}</a> · <span class=small>{_e(r.get('status'))}</span>"
                       f"<div class=small>{_e(r.get('text'))}</div></div>{_tick(r, r.get('title', ''))}</div>")
        out.append("</details>")
    out.append(f"</main><script>{SCRIPT.replace('%KEY%', _key(title))}</script></body></html>")
    return "\n".join(out) + "\n"
