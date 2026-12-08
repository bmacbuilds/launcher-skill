"""Dates a Product Hunt launch: the four weeks of outreach before it, and launch day hour by hour.
Standard library only. Product Hunt's day runs from 12:01 AM to 11:59 PM Pacific, and a launch can be scheduled
up to 30 days ahead (producthunt.json, in the kit's folder).

    python3 timeline.py plan LAUNCH_DATE [--today DATE]    the campaign's phases, each with its dates
    python3 timeline.py day LAUNCH_DATE --tz ZONE [--tz ZONE ...]
                                                         launch day hour by hour, in Pacific time and each zone,
                                                         with whether it is waking hours there (7 AM to 11 PM)

Dates are YYYY-MM-DD; zones are names such as Europe/London or America/New_York. Exit 0 on success, 2 on bad input.
The tables are Markdown, ready for the Campaign and Run sheet sections of launcher/launch.md.
"""
from __future__ import annotations

import argparse
import sys
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

PACIFIC = ZoneInfo("America/Los_Angeles")
SCHEDULE_AHEAD_DAYS = 30
BEFORE = [
    "Build the launchers list (/launcher-people); comment on today's live launches, connect with older ones on X or LinkedIn",
    "Gift offers go out to the launchers you connected with; the kit: the page within its limits, gallery, demo",
    "Give the gifts, follow up once with something new; teasers that show something real; a page to hear on the day",
    "Tell everyone who replied the date and ask for their honest feedback on the day; the ready check and run sheet",
]
AFTER = [
    (1, "Thank the people who helped; answer every comment left"),
    (7, "Keep the launchers you met: the relationships last longer than the launch"),
]


def phases(launch: date, today: date) -> list[dict]:
    """The campaign from today to a week after launch. The four phases before launch share the days there are,
    starting at most four weeks out; with no days before launch, there are none."""
    rows = []
    start = max(today, launch - timedelta(days=28))
    days = (launch - start).days
    for i, what in enumerate(BEFORE):
        if days <= 0:
            break
        first = start + timedelta(days=(i * days) // 4)
        last = start + timedelta(days=((i + 1) * days) // 4 - 1)
        rows.append({"from": first, "to": max(first, last), "what": what})
    rows.append({"from": launch, "to": launch, "what": "Launch day: a \"we're live\" note to everyone who asked, and answer every comment"})
    for after, what in AFTER:
        d = launch + timedelta(days=after)
        rows.append({"from": d, "to": d, "what": what})
    return rows


def hours(launch: date, zones: list[ZoneInfo]) -> list[dict]:
    """One row per real hour of Product Hunt's day (23 or 25 when the clocks change), from 12:01 AM Pacific."""
    start = datetime(launch.year, launch.month, launch.day, 0, 1, tzinfo=PACIFIC).astimezone(timezone.utc)
    end = datetime.combine(launch + timedelta(days=1), datetime.min.time(), PACIFIC).astimezone(timezone.utc)
    rows, t = [], start
    while t < end:
        rows.append({"pacific": t.astimezone(PACIFIC), "local": [t.astimezone(z) for z in zones]})
        t += timedelta(hours=1)
    return rows


def spans(launch: date, zones: list[ZoneInfo]) -> list[str]:
    """The lines a plan quotes, so nothing about the day's edges is worked out by hand: when Product Hunt's day starts
    and ends in each zone, and the hours every listed zone is awake at once (7 AM to 11 PM there), with their count."""
    first = datetime(launch.year, launch.month, launch.day, 0, 1, tzinfo=PACIFIC)
    last = datetime(launch.year, launch.month, launch.day, 23, 59, tzinfo=PACIFIC)
    out = [f"In {z.key}: {_day(first.astimezone(z).date())} {_time(first.astimezone(z))} to "
           f"{_day(last.astimezone(z).date())} {_time(last.astimezone(z))}." for z in zones]
    rows = hours(launch, zones)
    awake = [r["pacific"] for r in rows if all(7 <= t.hour < 23 for t in r["local"])]
    if not zones:
        return out
    if awake:
        stretches, begin, prev = [], awake[0], awake[0]
        for t in awake[1:] + [None]:  # hours in a row make one stretch; a gap starts the next
            if t is None or t - prev != timedelta(hours=1):
                stretches.append(f"{_time(begin)} to {_time(prev + timedelta(hours=1))}")
                begin = t
            prev = t if t is not None else prev
        out.append(f"Every listed zone awake at once: {' and '.join(stretches)} Pacific, {len(awake)} hour{'' if len(awake) == 1 else 's'}.")
    else:
        out.append("Every listed zone awake at once: no hour of the day.")
    return out


def _day(d: date) -> str:
    return f"{d:%a} {d:%b} {d.day}"


def _time(t: datetime) -> str:
    return f"{t.hour % 12 or 12}:{t:%M} {'AM' if t.hour < 12 else 'PM'}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("plan")
    p.add_argument("launch")
    p.add_argument("--today")
    d = sub.add_parser("day")
    d.add_argument("launch")
    d.add_argument("--tz", action="append", required=True)
    args = ap.parse_args(argv)
    try:
        launch = date.fromisoformat(args.launch)
        if args.cmd == "day":
            zones = [ZoneInfo(z) for z in args.tz]
        else:
            today = date.fromisoformat(args.today) if args.today else datetime.now(PACIFIC).date()
    except (ValueError, ZoneInfoNotFoundError) as e:
        print(f"timeline.py: {e}", file=sys.stderr)
        return 2

    if args.cmd == "plan":
        if launch < today:
            print(f"timeline.py: {launch} has passed (today is {today}); for what comes after, use the after phases",
                  file=sys.stderr)
            return 2
        print(f"Launch: {_day(launch)}, {launch.year}, 12:01 AM Pacific. {(launch - today).days} days from {_day(today)}.")
        if (launch - today).days > SCHEDULE_AHEAD_DAYS:
            first = launch - timedelta(days=SCHEDULE_AHEAD_DAYS)
            print(f"Product Hunt schedules launches up to {SCHEDULE_AHEAD_DAYS} days ahead: it can be scheduled from "
                  f"{_day(first)}, {first.year}.")
        print("\n| From | To | What |\n|---|---|---|")
        for r in phases(launch, today):
            print(f"| {_day(r['from'])} | {_day(r['to'])} | {r['what']} |")
        return 0

    names = [z.key for z in zones]
    print(f"Launch day: {_day(launch)}, {launch.year}, 12:01 AM to 11:59 PM Pacific.")
    for line in spans(launch, zones):
        print(line)
    print()
    print("| Pacific | " + " | ".join(names) + " |")
    print("|---|" + "---|" * len(names))
    for r in hours(launch, zones):
        cells = [f"{_day(t.date())} {_time(t)}{'' if 7 <= t.hour < 23 else ' (night)'}" for t in r["local"]]
        print(f"| {_time(r['pacific'])} | " + " | ".join(cells) + " |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
