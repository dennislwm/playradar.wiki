#!/usr/bin/env python3
"""Update an existing blip in radar/_blips.json. Args: '<json-string>' or <json-file>."""

import json
import os
import sys

BLIPS_PATH = "radar/_blips.json"

REASON_TO_POSITION = {
    "table-stakes": "inner",
    "superseded": "center",
    "disqualified": "outer",
}

if len(sys.argv) < 2:
    print("Usage: python3 helper/update_blip.py '<json-string>'", file=sys.stderr)
    sys.exit(2)

arg = sys.argv[1]
update = json.loads(open(arg).read()) if os.path.isfile(arg) else json.loads(arg)

if "name" not in update:
    print("Error: 'name' is required to identify the blip.", file=sys.stderr)
    sys.exit(1)

if "history" not in update or not update["history"]:
    print("Error: 'history' array with at least one entry is required.", file=sys.stderr)
    sys.exit(1)

with open(BLIPS_PATH) as f:
    data = json.load(f)

target = next((b for b in data["blips"] if b["name"] == update["name"]), None)
if target is None:
    print(f"Error: blip '{update['name']}' not found.", file=sys.stderr)
    sys.exit(1)

for field in ("ring", "position", "status", "description"):
    if field in update:
        target[field] = update[field]

for entry in update["history"]:
    target["history"].append(entry)

# Auto-derive position from reason when retiring
retire_entry = next((e for e in update["history"] if e.get("ring") == "retired" and "reason" in e), None)
if retire_entry:
    reason = retire_entry["reason"]
    if reason not in REASON_TO_POSITION:
        print(f"Error: unknown reason '{reason}'. Valid: {list(REASON_TO_POSITION)}", file=sys.stderr)
        sys.exit(1)
    target["position"] = REASON_TO_POSITION[reason]

with open(BLIPS_PATH, "w") as f:
    json.dump(data, f, indent=2)

print(f"Updated blip '{update['name']}'. Ring: {target.get('ring')}, Position: {target.get('position')}")
