#!/usr/bin/env python3
"""Add or move an item in backlog/backlog.json. Called only by /wiki backlog.

  python3 helper/backlog.py add '<json>'
      keys: text name quadrant scope ring position (null at Close)
      optional: url related revisit_when result article
  python3 helper/backlog.py move <id> <ring> <position|-> '<note>'
  python3 helper/backlog.py related <id> '<json list of blip names>'   (merges, no duplicates)
"""

import json
import os
import sys
from datetime import datetime, timezone

PATH = "backlog/backlog.json"
RINGS = {
    "Identify": ["Capture", "Gather", "Confirm", "Close"],
    "Evaluate": ["Capture", "Gather", "Compare", "Decide", "Close"],
    "Build": ["Capture", "Scope", "Build", "Verify", "Close"],
    "Watch": ["Capture", "When", "Reassess", "Close"],
}
SCOPES = {"personal", "work"}
POSITIONS = {"Quick", "Medium", "Deep"}
REQUIRED = {"text", "name", "quadrant", "scope", "ring", "position"}


def check(i):
    if i["quadrant"] not in RINGS:
        sys.exit(f"Error: quadrant {i['quadrant']!r}, expected one of {sorted(RINGS)}")
    if i["ring"] not in RINGS[i["quadrant"]]:
        sys.exit(f"Error: ring {i['ring']!r} is not a {i['quadrant']} stage, expected one of {RINGS[i['quadrant']]}")
    if i["ring"] == "When" and not i.get("revisit_when"):
        sys.exit("Error: revisit_when (the trigger, a period or an event) is required at the When ring")
    if i["scope"] not in SCOPES:
        sys.exit(f"Error: scope {i['scope']!r}, expected one of {sorted(SCOPES)}")
    if (i["position"] is None) != (i["ring"] == "Close") or (i["position"] and i["position"] not in POSITIONS):
        sys.exit(f"Error: position {i['position']!r}: null at Close, one of {sorted(POSITIONS)} elsewhere")


def main(argv):
    os.makedirs("backlog", exist_ok=True)
    data = json.load(open(PATH)) if os.path.isfile(PATH) else {"items": []}
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if argv[:1] == ["add"] and len(argv) == 2:
        item = json.loads(argv[1])
        missing = REQUIRED - set(item)
        if missing:
            sys.exit(f"Error: missing required keys: {sorted(missing)}")
        check(item)
        # ponytail: max+1 reuses an id if the newest item is deleted; use a counter if items are ever deleted
        item["id"] = max((i["id"] for i in data["items"]), default=0) + 1
        item["created"] = item["updated"] = now
        item["history"] = [{"date": now[:10], "ring": item["ring"], "position": item["position"], "note": "captured"}]
        data["items"].insert(0, item)
        msg = f"Added item {item['id']} '{item['name']}'. Total items: {len(data['items'])}"
    elif argv[:1] == ["move"] and len(argv) == 5:
        item = next((i for i in data["items"] if i["id"] == int(argv[1])), None)
        if item is None:
            sys.exit(f"Error: no item with id {argv[1]}")
        item["ring"], item["position"] = argv[2], (None if argv[3] == "-" else argv[3])
        check(item)
        item["updated"] = now
        item["history"].append({"date": now[:10], "ring": item["ring"], "position": item["position"], "note": argv[4]})
        msg = f"Moved item {item['id']} to {item['ring']}/{item['position']}"
    elif argv[:1] == ["related"] and len(argv) == 3:
        item = next((i for i in data["items"] if i["id"] == int(argv[1])), None)
        if item is None:
            sys.exit(f"Error: no item with id {argv[1]}")
        new = json.loads(argv[2])
        if not isinstance(new, list) or not all(isinstance(n, str) for n in new):
            sys.exit("Error: related must be a JSON list of strings")
        item["related"] = list(dict.fromkeys((item.get("related") or []) + new))
        item["updated"] = now
        item["history"].append({"date": now[:10], "ring": item["ring"], "position": item["position"], "note": f"related: {', '.join(new)}"})
        msg = f"Item {item['id']} related: {item['related']}"
    else:
        sys.exit(__doc__)
    with open(PATH, "w") as f:
        json.dump(data, f, indent=2)
    print(msg)


main(sys.argv[1:])
