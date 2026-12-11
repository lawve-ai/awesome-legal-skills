#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = []
# ///
"""
Lookup helper for the bundled court-cmecf-lookup-data.json.

Subcommands:
    court  <id_or_title>            Show the full record for a court (case-insensitive,
                                    matches court_id, title, or court_name; partial OK)
    search <query>                  List courts whose id/title/court_name contains <query>
    login  <id_or_title>            Print just the CM/ECF login URL
    web    <id_or_title>            Print just the public-facing web URL
    flag   <flag_code> [court_id]   Translate a bankruptcy/case flag code. Without a
                                    court_id, scans every court that defines that code
                                    and prints each translation (helpful when checking
                                    whether courts agree on a label).

The data file lives next to this script in the parent's references/ directory.

Examples:
    python3 lookup_court.py court TXNDC
    python3 lookup_court.py court "Texas Northern District"
    python3 lookup_court.py search texas
    python3 lookup_court.py login txndc
    python3 lookup_court.py flag CLOSED txnbk
    python3 lookup_court.py flag MEANSYES
"""

import json
import sys
from pathlib import Path
from html import unescape

DATA_PATH = Path(__file__).resolve().parent.parent / "references" / "court-cmecf-lookup-data.json"


def load_records():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        payload = json.load(f)
    # The file has shape {"meta": {...}, "data": [ ...records... ]}
    return payload.get("data", []), payload.get("meta", {})


def _matches_id(rec, query):
    q = query.lower()
    cid = (rec.get("court_id") or "").lower()
    title = (rec.get("title") or "").lower()
    cname = (rec.get("court_name") or "").lower()
    return q == cid or q in title or q in cname or q in cid


def find_one(records, query):
    """Find a single record. Prefer exact court_id match; fall back to first contains-match."""
    q = query.lower()
    # Exact court_id first.
    for r in records:
        if (r.get("court_id") or "").lower() == q:
            return r
    # Then exact title.
    for r in records:
        if (r.get("title") or "").lower() == q:
            return r
    # Then any partial match.
    for r in records:
        if _matches_id(r, query):
            return r
    return None


def find_many(records, query):
    return [r for r in records if _matches_id(r, query)]


def cmd_court(records, args):
    if not args:
        print("Usage: court <id_or_title>", file=sys.stderr)
        return 2
    rec = find_one(records, args[0])
    if not rec:
        print(f"No court found matching: {args[0]}", file=sys.stderr)
        return 1
    # Pretty-print with HTML entities decoded so flag translations are readable.
    text = json.dumps(rec, indent=2)
    print(unescape(text))
    return 0


def cmd_search(records, args):
    if not args:
        print("Usage: search <query>", file=sys.stderr)
        return 2
    q = " ".join(args)
    matches = find_many(records, q)
    if not matches:
        print(f"No courts match: {q}", file=sys.stderr)
        return 1
    for r in matches:
        print(f"{r.get('court_id',''):8s}  {r.get('type',''):11s}  {r.get('title','')}")
    return 0


def _print_field(records, args, field):
    if not args:
        print(f"Usage: <subcommand> <id_or_title>", file=sys.stderr)
        return 2
    rec = find_one(records, args[0])
    if not rec:
        print(f"No court found matching: {args[0]}", file=sys.stderr)
        return 1
    val = rec.get(field, "")
    if not val:
        print(f"(no {field} on record for {rec.get('court_id','?')})", file=sys.stderr)
        return 1
    print(val)
    return 0


def cmd_login(records, args):
    return _print_field(records, args, "login_url")


def cmd_web(records, args):
    return _print_field(records, args, "web_url")


def cmd_flag(records, args):
    if not args:
        print("Usage: flag <flag_code> [court_id]", file=sys.stderr)
        return 2
    code = args[0]
    target_court = args[1] if len(args) > 1 else None
    code_lc = code.lower()

    if target_court:
        rec = find_one(records, target_court)
        if not rec:
            print(f"No court found matching: {target_court}", file=sys.stderr)
            return 1
        for f in rec.get("flags") or []:
            if (f.get("code") or "").lower() == code_lc:
                print(f"{rec.get('court_id','')}: {code} = {unescape(f.get('translation',''))}")
                return 0
        print(f"Flag '{code}' not defined at {rec.get('court_id','?')}", file=sys.stderr)
        return 1

    # No court specified — search every court for this flag.
    found = []
    for r in records:
        for f in r.get("flags") or []:
            if (f.get("code") or "").lower() == code_lc:
                found.append((r.get("court_id", ""), unescape(f.get("translation", ""))))
                break
    if not found:
        print(f"Flag '{code}' not defined at any court in the bundled data.", file=sys.stderr)
        return 1
    # Group by translation to show whether courts agree.
    by_translation = {}
    for cid, tr in found:
        by_translation.setdefault(tr, []).append(cid)
    for tr, courts in sorted(by_translation.items(), key=lambda x: -len(x[1])):
        print(f"\"{tr}\"  ({len(courts)} court{'s' if len(courts)!=1 else ''})")
        # Print up to 8 courts as samples
        sample = courts[:8]
        more = len(courts) - len(sample)
        print("    " + ", ".join(sample) + (f", … +{more} more" if more > 0 else ""))
    return 0


COMMANDS = {
    "court": cmd_court,
    "search": cmd_search,
    "login": cmd_login,
    "web": cmd_web,
    "flag": cmd_flag,
}


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        return 0
    cmd = argv[1]
    if cmd not in COMMANDS:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        print("Run with --help for usage.", file=sys.stderr)
        return 2
    records, _meta = load_records()
    return COMMANDS[cmd](records, argv[2:])


if __name__ == "__main__":
    sys.exit(main(sys.argv))
