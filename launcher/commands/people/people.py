"""The launchers list: who is on it, where each one is in the outreach, and who is due today. Standard library only.

    python3 people.py csv launcher/people.json [--out launcher/people.csv]
        the list as a spreadsheet: each person, their product, their VERIFIED channels only, their stage and next step
    python3 people.py today launcher/people.json [--date YYYY-MM-DD] [--n 10]
        who is due today, best fit first, each with the one next step

Each person moves through these stages, one event at a time, each recorded only when it happened (people.example.json):

    found       on the list, not contacted          next: connect by hand on Product Hunt (a real comment on their launch)
    connected   they commented or followed by hand   next: offer the gift, two days later at the earliest
    offered     the gift offer went out              next: a follow-up after 4 days with no reply; at most 3, and none
                                                     more than 30 days after the offer; then it stops
    replied     they answered (accepted counts too)  next: give the gift
    gift_given  they have it                         next: tell them the launch date, in the week before launch
    told_date   they know the date                   next: a "we're live" note on launch day
    live_note   they had it                          next: thank them, the day after launch
    thanked     done
    declined    they said no: never again            opted out (in opt_outs): never again, for every launch

No stage ever asks for a vote: a gift is a gift, whether or not they ever look at the launch.
Exit 0 on success, 2 on bad input.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

ORDER = ["found", "connected", "offered", "replied", "gift_given", "told_date", "live_note", "thanked"]
STOPS = {"declined", "opted_out"}
STAGE_OF = {"connected": "connected", "commented": "connected", "offered": "offered", "replied": "replied",
            "accepted": "replied", "gift_given": "gift_given", "told_date": "told_date", "live_note": "live_note",
            "thanked": "thanked", "declined": "declined"}
FOLLOW_UP_AFTER, FOLLOW_UPS_MAX, FOLLOW_UP_WINDOW = 4, 3, 30


def _day(at: str) -> date:
    return datetime.fromisoformat(at[:10]).date()


def verified(person: dict, kind: str) -> str:
    """The first verified channel of this kind, or '' (an unverified one is never shown as theirs). The person's own
    comes before the company's; a company's account is marked "(company)"."""
    found = [i for i in person.get("ids", []) if i.get("kind") == kind and i.get("verified")]
    found.sort(key=lambda i: i.get("whose") == "company")
    if not found:
        return ""
    return found[0]["value"] + (" (company)" if found[0].get("whose") == "company" else "")


def opted_out(person: dict, data: dict) -> bool:
    gone = {o["value"].strip().lower() for o in data.get("opt_outs", [])}
    return any(i.get("value", "").strip().lower() in gone for i in person.get("ids", []))


def stage(person: dict, data: dict) -> tuple[str, date | None]:
    """The person's stage and the day they reached it, from their events. A stop (declined, opted out) wins."""
    if opted_out(person, data):
        return "opted_out", None
    current, since = "found", None
    for e in sorted(person.get("events", []), key=lambda e: e["at"]):
        s = STAGE_OF.get(e.get("kind"))
        if s == "declined":
            return "declined", _day(e["at"])
        if s and ORDER.index(s) >= ORDER.index(current):
            current, since = s, _day(e["at"])
    return current, since


def next_step(person: dict, data: dict, today: date) -> tuple[str, date | None]:
    """The one next step and the day it is due (None: nothing more to do)."""
    s, since = stage(person, data)
    launch = data.get("me", {}).get("launch_date")
    launch = date.fromisoformat(launch) if launch else None
    if s in STOPS or s == "thanked":
        return ("never again" if s in STOPS else "done"), None
    if s == "found":
        return "Connect by hand: follow them on Product Hunt and leave a real comment on their launch", today
    if s == "connected":
        return "Offer the gift (no strings, no vote asked)", since + timedelta(days=2)
    if s == "offered":
        follow_ups = [e for e in person.get("events", []) if e.get("kind") == "followed_up"]
        last = max([since] + [_day(e["at"]) for e in follow_ups])
        due = last + timedelta(days=FOLLOW_UP_AFTER)
        if len(follow_ups) >= FOLLOW_UPS_MAX or due > since + timedelta(days=FOLLOW_UP_WINDOW):
            return "No reply: stop here", None
        return f"Follow up ({len(follow_ups) + 1} of {FOLLOW_UPS_MAX}) with something new", due
    if s == "replied":
        return "Give the gift", since
    if s == "gift_given":
        return "Tell them the launch date and that you would love their honest feedback on the day", \
            (launch - timedelta(days=7)) if launch else None
    if s == "told_date":
        return "Launch day: a short \"we're live\" note, no vote asked", launch
    if s == "live_note":
        return "Thank them", (launch + timedelta(days=1)) if launch else since + timedelta(days=1)
    return "done", None


def _fit(value) -> int:
    """Fit is 1 to 3; anything else (missing, a word) counts as 0, so it sorts last instead of stopping the list."""
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def _cell(value):
    """A text cell a spreadsheet app would run as a formula (it starts with =, +, -, @, a tab or a return) is kept as
    text with a leading apostrophe. Names and products are written by other people."""
    if isinstance(value, str) and value[:1] in ("=", "+", "-", "@", "\t", "\r"):
        return "'" + value
    return value


def rows(data: dict, today: date) -> list[dict]:
    out = []
    for p in data.get("people", []):
        facts = {f["kind"]: f["value"] for f in p.get("facts", [])}
        s, _ = stage(p, data)
        step, due = next_step(p, data, today)
        contacts = [e["at"][:10] for e in p.get("events", []) if e.get("kind") not in ("opened", "drafted")]
        out.append({"Name": p["name"], "Product": facts.get("product", facts.get("company", "")),
                    "Launched": facts.get("launched", ""), "Product Hunt": verified(p, "producthunt"),
                    "X": verified(p, "x"), "LinkedIn": verified(p, "linkedin"), "Email": verified(p, "email"),
                    "Website": verified(p, "website"), "Fit": _fit(p.get("fit")), "Stage": s.replace("_", " "),
                    "Last contact": max(contacts) if contacts else "", "Next step": step,
                    "Due": due.isoformat() if due else ""})
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("csv")
    c.add_argument("file", type=Path)
    c.add_argument("--out", type=Path)
    t = sub.add_parser("today")
    t.add_argument("file", type=Path)
    t.add_argument("--date")
    t.add_argument("--n", type=int, default=10)
    args = ap.parse_args(argv)
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        today = date.fromisoformat(args.date) if getattr(args, "date", None) else date.today()
        table = rows(data, today)
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"people.py: {e}", file=sys.stderr)
        return 2
    if args.cmd == "csv":
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=list(table[0]) if table else ["Name"])
        w.writeheader()
        w.writerows({k: _cell(v) for k, v in r.items()} for r in table)
        if args.out:
            args.out.write_text(buf.getvalue(), encoding="utf-8")
            print(f"{len(table)} people written to {args.out}")
        else:
            print(buf.getvalue(), end="")
        return 0
    due = [r for r in table if r["Due"] and r["Due"] <= today.isoformat()]
    due.sort(key=lambda r: (-r["Fit"], r["Due"]))
    print(f"Due on {today}: {len(due)} people" + (f", showing the best {args.n}" if len(due) > args.n else ""))
    for r in due[:args.n]:
        print(f"- {r['Name']} ({r['Product']}), {r['Stage']}: {r['Next step']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
