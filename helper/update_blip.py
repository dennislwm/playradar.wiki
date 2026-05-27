#!/usr/bin/env python3
"""Update an existing blip in radar/_blips.json.

Finds the blip by name, updates top-level ring/position/status/description,
and appends a new history entry.

When retiring a blip, set ring="retired" and status="retired" in the update,
and include reason in the history entry. The top-level position is auto-derived
from reason: table-stakes→inner, superseded→center, disqualified→outer.

Usage:
  python3 helper/update_blip.py '<json-string>'
  python3 helper/update_blip.py <json-file>

The JSON must include: name, and at least one of: ring, position, status,
description. It must also include a history entry to append (array with one
object containing date, ring, rationale, and optionally position/reason/returning).

Exits 0 on success, 1 on error.

Examples:
  python3 helper/update_blip.py '{"name":"lpassrc","ring":"Trial","position":"inner","history":[{"date":"2026-05-27","ring":"Trial","position":"inner","rationale":"Why."}]}'
  python3 helper/update_blip.py '{"name":"lpass-env","ring":"retired","status":"retired","history":[{"date":"2026-05-27","ring":"retired","reason":"superseded","rationale":"Replaced by lpassrc."}]}'
"""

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
if os.path.isfile(arg):
    with open(arg) as f:
        update = json.load(f)
else:
    update = json.loads(arg)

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
    target.setdefault("history", []).append(entry)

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
