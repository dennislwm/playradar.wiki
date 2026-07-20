#!/usr/bin/env python3
"""Cascade review state for radar/_blips.json, stored on the blip's latest history entry.

Usage:
  python3 helper/mark_cascaded.py <name> [<name> ...]   Mark each blip's latest history entry cascaded.
  python3 helper/mark_cascaded.py --pending             List Trial/Adopt blips awaiting cascade review.
  python3 helper/mark_cascaded.py --selftest            Run the in-memory logic check.

`cascaded: true` on the latest history entry means "this blip's current state has been
reviewed as a cascade source". Any later ring/position change appends a new (unflagged)
history entry, so the blip auto-resurfaces as pending.
"""

import json
import os
import sys

BLIPS_PATH = "radar/_blips.json"
CANDIDATE_RINGS = {"Trial", "Adopt"}


def mark(data, names):
    """Set cascaded=true on the latest history entry of each named active blip.
    Returns the list of names not found."""
    not_found = []
    for name in names:
        b = next((x for x in data["blips"] if x["name"] == name), None)
        if b is None or not b.get("history"):
            not_found.append(name)
            continue
        b["history"][-1]["cascaded"] = True
    return not_found


def pending(data):
    """Trial/Adopt active blips whose latest history entry is not yet cascaded."""
    out = []
    for b in data["blips"]:
        if b.get("status") != "active" or b.get("ring") not in CANDIDATE_RINGS:
            continue
        hist = b.get("history") or []
        if not hist or not hist[-1].get("cascaded"):
            out.append(b["name"])
    return out


def _selftest():
    data = {"blips": [
        {"name": "A", "ring": "Trial", "status": "active",
         "history": [{"date": "2026-01-01", "ring": "Trial"}]},
        {"name": "B", "ring": "Adopt", "status": "active",
         "history": [{"date": "2026-01-01", "ring": "Adopt", "cascaded": True}]},
        {"name": "C", "ring": "Assess", "status": "active",
         "history": [{"date": "2026-01-01", "ring": "Assess"}]},
    ]}
    # B already cascaded, C is Assess (not a candidate): only A is pending.
    assert pending(data) == ["A"], pending(data)
    assert mark(data, ["A", "Z"]) == ["Z"]        # A marked, Z not found
    assert pending(data) == [], pending(data)     # nothing pending now
    # A later promoted: new unflagged entry -> pending again.
    data["blips"][0]["history"].append({"date": "2026-02-01", "ring": "Trial", "position": "inner"})
    assert pending(data) == ["A"], pending(data)
    print("selftest ok")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__, file=sys.stderr)
        sys.exit(2)

    if args[0] == "--selftest":
        _selftest()
        sys.exit(0)

    with open(BLIPS_PATH) as f:
        data = json.load(f)

    if args[0] == "--pending":
        names = pending(data)
        print("\n".join(names) if names else "(none pending)")
        sys.exit(0)

    not_found = mark(data, args)
    with open(BLIPS_PATH, "w") as f:
        json.dump(data, f, indent=2)
    marked = [n for n in args if n not in not_found]
    if marked:
        print(f"Marked cascaded: {', '.join(marked)}")
    if not_found:
        print(f"Not found (skipped): {', '.join(not_found)}", file=sys.stderr)
        sys.exit(1)
