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

sys.dont_write_bytecode = True        # never leave a __pycache__ in the skill's own folder
sys.path.insert(0, str(Path(__file__).resolve().parent))
import today_page  # noqa: E402  (the one Today page design, beside this file)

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
def _makers(item: dict) -> str:
    """Plain words: the shared page escapes everything it shows."""
    return ", ".join(f"{m.get('name') or m.get('handle')} (@{handle_of(m)})" if handle_of(m) else str(m.get("name", ""))
                     for m in item.get("makers", []))


def _when(at) -> str:
    if not at:
        return ""
    try:
        t = datetime.fromisoformat(str(at))
        return f"{t.hour % 12 or 12}:{t:%M} {'AM' if t.hour < 12 else 'PM'}"
    except ValueError:
        return str(at)


def _long(d: str) -> str:
    x = date.fromisoformat(d)
    return f"{x:%a} {x:%b} {x.day}, {x.year}"


def page_doc(history: dict, today: date) -> dict:
    """Launcher's words for the shared Today page (today_page.py, the one design every skill's Today page uses)."""
    days = sorted(history.get("days", []), key=lambda d: d["date"], reverse=True)[:DAYS_KEPT]
    d = today.isoformat()
    now = next((x for x in days if x["date"] == d), {"date": d, "items": []})
    to_paste = [i for i in now.get("items", []) if i.get("status") == "to_paste"]
    posted = sorted([i for i in now.get("items", []) if i.get("status") == "posted"],
                    key=lambda i: str(i.get("at") or ""), reverse=True)
    launch = now.get("launch") or next((x.get("launch") for x in days if x.get("launch")), None)
    banner = None
    if launch and launch.get("name") and launch.get("date"):
        left = (date.fromisoformat(launch["date"]) - today).days
        when = ("goes live today" if left == 0 else f"goes live {_long(launch['date'])}: "
                f"{left} day{'' if left == 1 else 's'}") if left >= 0 else f"launched {_long(launch['date'])}"
        banner = {"text": f"{launch['name']} {when}", "tone": "accent"}

    def card(i: dict) -> dict:
        meta = [_makers(i)] + [f"{i[k]} {k}" for k in ("votes", "comments") if i.get(k) is not None]
        return {"day": d, "n": i["n"], "title": i.get("product", ""), "tag": i.get("tagline", ""), "meta": meta,
                "mark": "your offer" if i.get("offer") else "", "text": i.get("text", ""), "copy": "Copy comment",
                "open": {"label": "Open launch", "href": i.get("link", "")}, "done": False}

    return {
        "title": TITLE,
        "date": f"{_long(d)} (Pacific)",
        "counts": [[len(to_paste), "to paste"], [len(posted), "posted"]],
        "banner": banner,
        "sections": [
            {"heading": "To paste", "items": [card(i) for i in to_paste],
             "empty": "Nothing waiting. Ask Launcher for today's Product Hunt comments."},
            {"heading": "Posted", "items": [{"row": True, "day": d, "title": i.get("product", ""), "href": i.get("link", ""),
                                             "right": f"Posted {_when(i.get('at'))}".strip(), "done": True}
                                            for i in posted],
             "empty": 'None yet today. Say "done 1-10", or "done all but 4", in the chat.'},
        ],
        "past": {"heading": f"The last {DAYS_KEPT} days", "days": [
            {"day": x["date"],
             "label": f"{_long(x['date'])}: {len(x.get('items', []))} written, "
                      f"{sum(1 for i in x.get('items', []) if i.get('status') == 'posted')} posted",
             "rows": [{"title": i.get("product", ""), "href": i.get("link", ""), "text": i.get("text", ""),
                       "status": f"posted {_when(i.get('at'))}".strip() if i.get("status") == "posted" else "not posted",
                       "done": i.get("status") == "posted"} for i in x.get("items", [])]}
            for x in days if x["date"] != d]},
    }


def page(history: dict, today: date) -> str:
    """The Launcher Today page, the same every time for the same history."""
    return today_page.render(page_doc(history, today))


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
