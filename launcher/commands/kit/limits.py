"""Checks a launch page's fields against a platform's limits (producthunt.json beside this file), and builds a
tracking link per channel. Standard library only.

    python3 limits.py check PAGE.json                 every field: its count, its limit, and OK or OVER
    python3 limits.py check PAGE.json --platform FILE another platform's limits
    python3 limits.py link URL CHANNEL                the URL with utm_source=CHANNEL, utm_medium=launch

PAGE.json holds the fields by their names in the platform file: {"name": "...", "tagline": "...",
"description": "...", "topics": ["...", "..."]}. A text field may hold a list of options to choose from
("tagline": ["...", "...", "..."]): each option is counted on its own row. A field the platform marks optional
(the first comment, a promo) is checked only when it is there. Exit 0 when every field fits, 1 when one does not,
2 on bad input.
Characters are counted as a person sees them (an emoji is one), which is how a form counts them.
"""
from __future__ import annotations

import argparse
import json
import sys
import unicodedata
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

HERE = Path(__file__).resolve().parent


def visible_length(text: str) -> int:
    """Characters as a person sees them: a letter with its accents, or an emoji with its modifiers, counts once."""
    count = 0
    for ch in unicodedata.normalize("NFC", text):
        if unicodedata.combining(ch) or ch in ("‍", "️") or 0x1F3FB <= ord(ch) <= 0x1F3FF:
            continue
        count += 1
    return count


def check(page: dict, platform: dict) -> list[dict]:
    """One row per field the platform limits: its count, its limit, and whether it fits. A missing field is reported."""
    rows = []
    for key, rule in platform["fields"].items():
        value = page.get(key)
        if value is None or value == [] or value == "":
            if not rule.get("optional"):
                rows.append({"field": rule["label"], "count": None,
                             "limit": rule.get("max_chars", rule.get("max_items")), "ok": False, "why": "missing"})
            continue
        if "max_items" in rule:
            items = value if isinstance(value, list) else [value]
            rows.append({"field": rule["label"], "count": len(items), "limit": rule["max_items"],
                         "ok": len(items) <= rule["max_items"], "why": "items"})
            continue
        options = value if isinstance(value, list) else [value]
        for i, option in enumerate(options, 1):
            n = visible_length(str(option))
            label = rule["label"] if len(options) == 1 else f"{rule['label']} {i}"
            rows.append({"field": label, "count": n, "limit": rule["max_chars"], "ok": n <= rule["max_chars"],
                         "why": "characters"})
    return rows


def tracked(url: str, channel: str) -> str:
    """URL with utm_source=channel and utm_medium=launch added, keeping its own query; an existing utm is kept."""
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        raise ValueError(f"not a web address: {url}")
    query = dict(parse_qsl(parts.query, keep_blank_values=True))
    query.setdefault("utm_source", channel.strip().lower().replace(" ", "-"))
    query.setdefault("utm_medium", "launch")
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), parts.fragment))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("page", type=Path)
    c.add_argument("--platform", type=Path, default=HERE / "producthunt.json")
    lk = sub.add_parser("link")
    lk.add_argument("url")
    lk.add_argument("channel")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "link":
            print(tracked(args.url, args.channel))
            return 0
        page = json.loads(args.page.read_text(encoding="utf-8"))
        platform = json.loads(args.platform.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"limits.py: {e}", file=sys.stderr)
        return 2
    rows = check(page, platform)
    for r in rows:
        state = "OK" if r["ok"] else ("MISSING" if r["why"] == "missing" else "OVER")
        print(f"{r['field']:<15} {'-' if r['count'] is None else r['count']:>4} / {r['limit']:<4} {state}")
    return 0 if all(r["ok"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
