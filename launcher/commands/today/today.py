"""Today's Product Hunt round and the Launcher Today page. Standard library only.

The AI reads Product Hunt (its connector, or Product Hunt's own pages) and hands the launches to this helper as JSON,
because a script cannot call a connector. This helper does everything that must come out the same way every time:
which launches to comment on, the day's list, what "done" means, and the page, built from the saved history and
never from memory.

    python3 today.py pick CANDIDATES.json launcher/people.json [--date YYYY-MM-DD] [--n 10] [--topics "a,b"]
        the launches to comment on today, best first, each with why; the skipped ones with why
    python3 today.py add ITEMS.json launcher/today/history.json [--date ...] [--launch-name N --launch-date ...]
        today's written comments into the history, numbered, waiting to be pasted (the last 8 days are kept)
    python3 today.py done "1-10" launcher/today/history.json launcher/people.json [--date ...]
        those items posted ("1-10", "1,3,5", "all", "all but 4", "all but 4 and 7"); each maker gets one
        "commented" event in the people file, so the four weeks of outreach take them from there
    python3 today.py page launcher/today/history.json [--out "launcher/Launcher Today.html"] [--date ...]
        the Launcher Today page: today on top, the last 8 days below

A candidate: {product, tagline, link, launched (YYYY-MM-DD, Pacific), makers: [{name, handle}], votes, comments,
description, maker_commented_first (true/false), comments_open (true/false), topics: [...]}.
An item: {product, tagline, link, makers, votes, comments, text, offer (true/false)}.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

PACIFIC = ZoneInfo("America/Los_Angeles")  # Product Hunt's day runs 12:01 AM to 11:59 PM Pacific
DAYS_KEPT = 8
RECENT_DAYS = 14                           # a maker commented on in the last 14 days waits
TITLE = "Launcher Today"


def today_pacific() -> date:
    return datetime.now(PACIFIC).date()


def load(path: Path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def save(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def handle_of(maker: dict) -> str:
    h = str(maker.get("handle") or "").strip().lstrip("@").lower()
    return h


def profile(handle: str) -> str:
    return f"https://www.producthunt.com/@{handle}"


# ── pick: which launches to comment on today ─────────────────────────────────────────────────────────────────────
def _recently_commented(people: dict, today: date) -> set[str]:
    """Handles of makers this person commented on in the last RECENT_DAYS days."""
    out = set()
    for p in people.get("people", []):
        recent = any(e.get("kind") == "commented" and e.get("channel") == "producthunt"
                     and today - date.fromisoformat(str(e.get("at", ""))[:10]) <= timedelta(days=RECENT_DAYS)
                     for e in p.get("events", []) if str(e.get("at", ""))[:10])
        if recent:
            for i in p.get("ids", []):
                m = re.search(r"producthunt\.com/@([^/?#]+)", str(i.get("value", "")))
                if i.get("kind") == "producthunt" and m:
                    out.add(m.group(1).lower())
    return out


def _opted_out(people: dict) -> set[str]:
    out = set()
    for o in people.get("opt_outs", []):
        v = str(o.get("value", "")).strip().lower()
        m = re.search(r"producthunt\.com/@([^/?#]+)", v)
        out.add(m.group(1) if m else v.lstrip("@"))
    return out


def pick(candidates: list[dict], people: dict, today: date, n: int = 10, topics: list[str] | None = None) -> dict:
    """The launches to comment on: live today first (yesterday's only to fill), in the person's space first, then
    makers who are there (they wrote the first comment), then the fewest comments so far."""
    mine = {str(people.get("me", {}).get("launch") or "").strip().lower()} - {""}
    recent, stopped = _recently_commented(people, today), _opted_out(people)
    space = [t.strip().lower() for t in (topics or []) if t.strip()]
    chosen, skipped, seen = [], [], set()
    for c in candidates:
        name, link = str(c.get("product", "")).strip(), str(c.get("link", "")).strip()
        handles = [handle_of(m) for m in c.get("makers", []) if handle_of(m)]
        launched = str(c.get("launched", ""))[:10]
        why = None
        if not name or not link:
            why = "no product name or link"
        elif link in seen:
            why = "listed twice"
        elif name.lower() in mine:
            why = "their own launch"
        elif launched not in (today.isoformat(), (today - timedelta(days=1)).isoformat()):
            why = f"launched {launched or 'on an unknown day'}, not today or yesterday: its comments may be closed"
        elif c.get("comments_open") is False:
            why = "comments are closed"
        elif not str(c.get("description", "")).strip():
            why = "no description to read"
        elif any(h in stopped for h in handles):
            why = "a maker opted out"
        elif handles and all(h in recent for h in handles):
            why = f"commented on its makers in the last {RECENT_DAYS} days"
        if why:
            skipped.append({"product": name, "link": link, "why": why})
            continue
        seen.add(link)
        hay = " ".join([name, str(c.get("tagline", "")), str(c.get("description", ""))]
                       + [str(t) for t in c.get("topics", [])]).lower()
        in_space = [t for t in space if t in hay]
        chosen.append({**c, "_today": launched == today.isoformat(), "_space": in_space,
                       "_present": bool(c.get("maker_commented_first"))})
    chosen.sort(key=lambda c: (not c["_today"], not c["_space"], not c["_present"], int(c.get("comments") or 0)))
    out = []
    for c in chosen[:n]:
        why = ["live today" if c["_today"] else "live yesterday, to fill the round"]
        if c["_space"]:
            why.append("in their space: " + ", ".join(c["_space"]))
        if c["_present"]:
            why.append("the maker wrote the first comment")
        why.append(f"{int(c.get('comments') or 0)} comments so far")
        out.append({k: v for k, v in c.items() if not k.startswith("_")} | {"why": "; ".join(why)})
    skipped += [{"product": c.get("product"), "link": c.get("link"), "why": f"beyond the {n} for today"}
                for c in chosen[n:]]
    return {"date": today.isoformat(), "chosen": out, "skipped": skipped}


# ── the history: one entry per day, the last DAYS_KEPT days ───────────────────────────────────────────────────────
def _day(history: dict, d: str) -> dict:
    for day in history.setdefault("days", []):
        if day.get("date") == d:
            return day
    day = {"date": d, "launch": None, "items": []}
    history["days"].append(day)
    return day


def trim(history: dict) -> dict:
    history["days"] = sorted(history.get("days", []), key=lambda d: d["date"], reverse=True)[:DAYS_KEPT]
    return history


def add(history: dict, items: list[dict], today: date, launch: dict | None = None) -> dict:
    """Today's written comments, numbered after any already there, each waiting to be pasted."""
    day = _day(history, today.isoformat())
    if launch:
        day["launch"] = launch
    have = {i.get("link") for i in day["items"]}
    for item in items:
        if item.get("link") in have:
            continue
        day["items"].append({"n": len(day["items"]) + 1, "product": item.get("product", ""),
                             "tagline": item.get("tagline", ""), "link": item.get("link", ""),
                             "makers": item.get("makers", []), "votes": item.get("votes"),
                             "comments": item.get("comments"), "text": item.get("text", ""),
                             "offer": bool(item.get("offer")), "status": "to_paste", "at": None})
    return trim(history)


def numbers(said: str, count: int) -> list[int]:
    """The items a "done" names: "1-10", "1,3,5", "all", "all but 4", "all but 4 and 7"."""
    s = said.strip().lower()
    every = list(range(1, count + 1))
    if s in ("all", "done", "all of them"):
        return every
    m = re.fullmatch(r"(?:all )?(?:but|except) (.+)", s.replace("all but", "but").strip())
    if m:
        out = {int(x) for x in re.findall(r"\d+", m.group(1))}
        return [i for i in every if i not in out]
    got = set()
    for a, b in re.findall(r"(\d+)\s*(?:-|to)\s*(\d+)", s):
        got |= set(range(int(a), int(b) + 1))
    s = re.sub(r"\d+\s*(?:-|to)\s*\d+", " ", s)
    got |= {int(x) for x in re.findall(r"\d+", s)}
    return sorted(i for i in got if 1 <= i <= count)


def done(history: dict, people: dict, said: str, today: date, at: str) -> tuple[list[int], int]:
    """Mark the named items posted; give each of their makers one "commented" event. Returns (numbers, events)."""
    day = _day(history, today.isoformat())
    marked, events = [], 0
    for n in numbers(said, len(day["items"])):
        item = day["items"][n - 1]
        if item["status"] == "posted":
            continue
        item["status"], item["at"] = "posted", at
        marked.append(n)
        for maker in item.get("makers", []):
            events += _commented(people, maker, item, at)
    return marked, events


def _commented(people: dict, maker: dict, item: dict, at: str) -> int:
    h = handle_of(maker)
    if not h:
        return 0
    url = profile(h)
    person = next((p for p in people.setdefault("people", [])
                   if any(i.get("kind") == "producthunt" and str(i.get("value", "")).lower().rstrip("/") == url
                          for i in p.get("ids", []))), None)
    if person is None:
        person = {"id": f"{h}-{re.sub(r'[^a-z0-9]+', '-', str(item.get('product', '')).lower()).strip('-')}",
                  "name": maker.get("name") or h, "kind": "maker",
                  "ids": [{"kind": "producthunt", "value": url, "source": item.get("link", ""), "checked": at[:10],
                           "verified": True, "why": f"maker on the {item.get('product', '')} launch"}],
                  "facts": {"product": item.get("product", ""), "launched": at[:10]}, "events": []}
        people["people"].append(person)
    event = {"at": at, "kind": "commented", "channel": "producthunt", "ref": item.get("link", ""),
             "confirmed_by": "the person said posted"}
    if any(e.get("kind") == "commented" and e.get("ref") == event["ref"] for e in person.setdefault("events", [])):
        return 0
    person["events"].append(event)
    return 1


# ── the page ─────────────────────────────────────────────────────────────────────────────────────────────────────
STYLE = """
:root{color-scheme:light dark;--bg:#f6f5f2;--card:#fff;--ink:#16140f;--soft:#5f5a52;--rule:#dcd7ce;--accent:#b5361c;
--ok:#1f6b3a;--check:#16803c}
@media (prefers-color-scheme:dark){:root{--bg:#141310;--card:#1f1d19;--ink:#f1ede6;--soft:#b4ada2;--rule:#3a362f;
--accent:#ff8a6b;--ok:#7fd49a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);
font:16px/1.4 -apple-system,BlinkMacSystemFont,"Segoe UI",system-ui,sans-serif;overflow-x:hidden}
main{padding:12px 16px 24px;max-width:720px;margin:0 auto}h1{font-size:22px;line-height:1.2;margin:4px 0 2px}
h2{font-size:16px;margin:16px 0 6px;color:var(--soft);text-transform:uppercase;letter-spacing:.04em}
.meta{color:var(--soft);font-size:14px;margin:0}.launch{border-left:3px solid var(--accent);padding:4px 10px;
margin:8px 0 0;font-size:15px}.card{background:var(--card);border:1px solid var(--rule);border-radius:8px;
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
.text{white-space:pre-wrap;margin:6px 0 8px;font-size:15px;line-height:1.35}
.btns{display:flex;gap:8px}.btn{flex:1 1 0;min-height:44px;border-radius:9999px;border:1px solid var(--rule);
background:var(--bg);color:var(--ink);font-family:inherit;font-size:15px;font-weight:600;line-height:1;
text-align:center;text-decoration:none;padding:13px 8px;cursor:pointer}
.btn.copy{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.row{display:flex;justify-content:space-between;gap:8px;align-items:center;min-height:44px;padding:0 12px;
background:var(--card);border:1px solid var(--rule);border-radius:8px;margin:0 0 6px;color:var(--ink);
text-decoration:none}.row .product{overflow:hidden;text-overflow:ellipsis}.posted{color:var(--ok);font-size:14px;
font-weight:600;white-space:nowrap}details{background:var(--card);border:1px solid var(--rule);border-radius:8px;
margin:0 0 6px;padding:0 12px}summary{font-weight:600;cursor:pointer;min-height:44px;display:flex;
align-items:center;font-size:15px}.past{border-top:1px solid var(--rule);padding:6px 0;font-size:14px}
.past .small{display:block}.none{color:var(--soft);font-size:14px;margin:0 0 6px}
"""
SCRIPT = """
var KEY = 'launcher-today-checks', ticks = {};
try { ticks = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { ticks = {}; }
function show(b, on) { b.classList.toggle('on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false'); }
var oldest = null;
document.querySelectorAll('[data-day]').forEach(function (d) { var v = d.getAttribute('data-day');
  if (oldest === null || v < oldest) oldest = v; });
Object.keys(ticks).forEach(function (k) { if (oldest && k.slice(0, 10) < oldest) delete ticks[k]; });
document.querySelectorAll('button.tick').forEach(function (b) { show(b, !!ticks[b.getAttribute('data-key')]); });
document.addEventListener('click', function (e) {
  var c = e.target.closest('button.tick');
  if (c) { var k = c.getAttribute('data-key'), on = !c.classList.contains('on'); show(c, on);
    if (on) { ticks[k] = 1; } else { delete ticks[k]; }
    try { localStorage.setItem(KEY, JSON.stringify(ticks)); } catch (e2) {} return; }
  var b = e.target.closest('button[data-copy]'); if (!b) return;
  var t = document.getElementById(b.getAttribute('data-copy')); if (!t) return;
  var text = t.textContent;
  function done() { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy comment'; }, 1500); }
  function pick() { var r = document.createRange(); r.selectNodeContents(t); var s = window.getSelection();
    s.removeAllRanges(); s.addRange(r); b.textContent = 'Selected: copy it'; }
  if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(text).then(done, pick); }
  else { pick(); }
});
"""


def _e(x) -> str:
    return html.escape(str(x if x is not None else ""), quote=True)


def _makers(item: dict) -> str:
    return ", ".join(f"{_e(m.get('name') or m.get('handle'))} (@{_e(handle_of(m))})" if handle_of(m)
                     else _e(m.get("name", "")) for m in item.get("makers", []))


def _tick(day: str, item: dict) -> str:
    """The check box: always on when the record says posted; otherwise a tap puts it on, kept in this browser."""
    name = _e(item.get("product"))
    if item.get("status") == "posted":
        return f"<span class='tick on' role=img aria-label='{name}: posted'></span>"
    return (f"<button class=tick type=button data-key='{_e(day)}|{_e(item.get('link'))}' aria-pressed=false "
            f"aria-label='Check off {name}'></button>")


def _when(at) -> str:
    if not at:
        return ""
    try:
        t = datetime.fromisoformat(str(at))
        return f"{t.hour % 12 or 12}:{t:%M} {'AM' if t.hour < 12 else 'PM'}"
    except ValueError:
        return _e(at)


def _long(d: str) -> str:
    x = date.fromisoformat(d)
    return f"{x:%a} {x:%b} {x.day}, {x.year}"


def page(history: dict, today: date) -> str:
    """The Launcher Today page, the same every time for the same history."""
    days = sorted(history.get("days", []), key=lambda d: d["date"], reverse=True)[:DAYS_KEPT]
    now = next((d for d in days if d["date"] == today.isoformat()), {"date": today.isoformat(), "items": []})
    to_paste = [i for i in now.get("items", []) if i.get("status") == "to_paste"]
    posted = sorted([i for i in now.get("items", []) if i.get("status") == "posted"],
                    key=lambda i: str(i.get("at") or ""), reverse=True)
    out = [f"<!doctype html><html lang=en><head><meta charset=utf-8>",
           "<meta name=viewport content='width=device-width,initial-scale=1'>",
           f"<title>{TITLE}</title><style>{STYLE}</style></head><body><main>",
           f"<h1>{TITLE}</h1><p class=meta>{_e(_long(now['date']))} (Pacific) · <b>{len(to_paste)}</b> to paste · "
           f"<b>{len(posted)}</b> posted</p>"]
    launch = now.get("launch") or next((d.get("launch") for d in days if d.get("launch")), None)
    if launch and launch.get("name") and launch.get("date"):
        left = (date.fromisoformat(launch["date"]) - today).days
        when = ("goes live today" if left == 0 else f"goes live {_long(launch['date'])}: "
                f"{left} day{'' if left == 1 else 's'}") if left >= 0 else f"launched {_long(launch['date'])}"
        out.append(f"<p class=launch><b>{_e(launch['name'])}</b> {_e(when)}</p>")
    out.append("<h2>To paste</h2>")
    if not to_paste:
        out.append("<p class=none>Nothing waiting. Ask Launcher for today's Product Hunt comments.</p>")
    for i in to_paste:
        tid = f"t{i['n']}"
        stats = "".join(f" · {_e(i[k])} {k}" for k in ("votes", "comments") if i.get(k) is not None)
        out.append(
            f"<div class=card data-day={_e(now['date'])}><div class=top><span class=n>{i['n']}</span><span class=product>{_e(i.get('product'))}"
            f"</span><span class=tag>{_e(i.get('tagline'))}</span>{_tick(now['date'], i)}</div>"
            f"<div class=small>{_makers(i)}{stats}"
            + (" · <span class=offer>your offer</span>" if i.get("offer") else "") + "</div>"
            f"<div class=text id={tid}>{_e(i.get('text'))}</div><div class=btns>"
            f"<button class='btn copy' type=button data-copy={tid}>Copy comment</button>"
            f"<a class=btn href='{_e(i.get('link'))}' target=_blank rel=noopener>Open launch</a></div></div>")
    out.append("<h2>Posted</h2>")
    if not posted:
        out.append("<p class=none>None yet today. Say \"done 1-10\", or \"done all but 4\", in the chat.</p>")
    for i in posted:
        out.append(f"<a class=row href='{_e(i.get('link'))}' target=_blank rel=noopener>"
                   f"<span class=product>{_e(i.get('product'))}</span>"
                   f"<span class=posted>Posted {_e(_when(i.get('at')))}</span>{_tick(now['date'], i)}</a>")
    past = [d for d in days if d["date"] != now["date"]]
    if past:
        out.append(f"<h2>The last {DAYS_KEPT} days</h2>")
    for d in past:
        items = d.get("items", [])
        n_posted = sum(1 for i in items if i.get("status") == "posted")
        out.append(f"<details data-day={_e(d['date'])}><summary>{_e(_long(d['date']))}: {len(items)} written, {n_posted} posted</summary>")
        for i in items:
            status = f"posted {_when(i.get('at'))}" if i.get("status") == "posted" else "not posted"
            out.append(f"<div class=past><div><a href='{_e(i.get('link'))}' target=_blank rel=noopener>"
                       f"{_e(i.get('product'))}</a> · <span class=small>{_e(status)}</span>"
                       f"<div class=small>{_e(i.get('text'))}</div></div>{_tick(d['date'], i)}</div>")
        out.append("</details>")
    out.append(f"</main><script>{SCRIPT}</script></body></html>")
    return "\n".join(out) + "\n"


# ── the command line ─────────────────────────────────────────────────────────────────────────────────────────────
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pick")
    p.add_argument("candidates", type=Path)
    p.add_argument("people", type=Path)
    p.add_argument("--n", type=int, default=10)
    p.add_argument("--topics", default="")
    a_ = sub.add_parser("add")
    a_.add_argument("items", type=Path)
    a_.add_argument("history", type=Path)
    a_.add_argument("--launch-name", default="")
    a_.add_argument("--launch-date", default="")
    d_ = sub.add_parser("done")
    d_.add_argument("said")
    d_.add_argument("history", type=Path)
    d_.add_argument("people", type=Path)
    g = sub.add_parser("page")
    g.add_argument("history", type=Path)
    g.add_argument("--out", type=Path, default=Path("launcher/Launcher Today.html"))
    for s in (p, a_, d_, g):
        s.add_argument("--date", default="", help="YYYY-MM-DD, Pacific; today by default")
    a = ap.parse_args(argv)
    try:
        today = date.fromisoformat(a.date) if a.date else today_pacific()
    except ValueError:
        print(f"today.py: --date {a.date!r} is not YYYY-MM-DD", file=sys.stderr)
        return 2
    if a.cmd == "pick":
        r = pick(load(a.candidates, []), load(a.people, {}), today, a.n, a.topics.split(","))
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return 0
    history = load(a.history, {"days": []})
    if a.cmd == "add":
        launch = ({"name": a.launch_name, "date": a.launch_date} if a.launch_name and a.launch_date else None)
        save(a.history, add(history, load(a.items, []), today, launch))
        day = _day(history, today.isoformat())
        print(f"{today.isoformat()}: {len(day['items'])} to paste or posted, in {a.history}")
        return 0
    if a.cmd == "done":
        people = load(a.people, {"version": 1, "people": [], "opt_outs": []})
        at = datetime.now(PACIFIC).strftime("%Y-%m-%dT%H:%M")
        before = len(people.get("people", []))
        marked, events = done(history, people, a.said, today, at)
        save(a.history, trim(history))
        save(a.people, people)
        new = len(people["people"]) - before          # a new maker gets exactly one event, so the rest were already there
        print(f"posted: {', '.join(map(str, marked)) or 'none new'}; {new} maker(s) new on your launchers list as "
              f"Connected, {events - new} already on it, in {a.people}")
        return 0
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(page(history, today), encoding="utf-8")
    print(f"{TITLE}: {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
