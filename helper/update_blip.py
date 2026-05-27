#!/usr/bin/env python3
"""Update an existing blip in radar/_blips.json.

Finds the blip by name, updates top-level ring/position/status/description,
and appends a new history entry.

Usage:
  python3 helper/update_blip.py '<json-string>'
  python3 helper/update_blip.py <json-file>

The JSON must include: name, and at least one of: ring, position, status,
description. It must also include a history entry to append (array with one
object containing date, ring, rationale, and optionally position/returning).

Exits 0 on success, 1 on error.

Example:
  python3 helper/update_blip.py '{"name":"lpassrc","ring":"Trial","position":"inner","history":[{"date":"2026-05-27","ring":"Trial","position":"inner","rationale":"Why."}]}'
"""

import json
import os
import sys

BLIPS_PATH = "radar/_blips.json"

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

with open(BLIPS_PATH, "w") as f:
    json.dump(data, f, indent=2)

print(f"Updated blip '{update['name']}'. Ring: {target.get('ring')}, Position: {target.get('position')}")
