#!/usr/bin/env python3
"""Add a new blip to radar/_blips.json.

Usage:
  python3 helper/add_blip.py '<json-string>'   # inline JSON string
  python3 helper/add_blip.py <json-file>        # path to a JSON file

The JSON must be a single blip object with required fields: name, quadrant,
ring, status, description, wiki_article, and a history array with at least
one entry.

Exits 0 on success, 1 on error. Always reads the existing file before writing
to avoid overwriting other blips.

Example (inline):
  python3 helper/add_blip.py '{"name":"My Tool","quadrant":"Tools","ring":"Assess","position":"inner","status":"active","description":"Short description.","wiki_article":"radar/tools/MyTool.md","history":[{"date":"2026-05-26","ring":"Assess","position":"inner","rationale":"Why."}]}'
"""

import json
import os
import sys

REQUIRED_FIELDS = {"name", "quadrant", "ring", "status", "description", "wiki_article", "history"}
BLIPS_PATH = "radar/_blips.json"

if len(sys.argv) < 2:
    print("Usage: python3 helper/add_blip.py '<json-string>'", file=sys.stderr)
    print("       python3 helper/add_blip.py <json-file>", file=sys.stderr)
    sys.exit(2)

arg = sys.argv[1]

if os.path.isfile(arg):
    with open(arg) as f:
        new_blip = json.load(f)
else:
    new_blip = json.loads(arg)

missing = REQUIRED_FIELDS - set(new_blip.keys())
if missing:
    print(f"Error: missing required fields: {missing}", file=sys.stderr)
    sys.exit(1)

with open(BLIPS_PATH) as f:
    data = json.load(f)

data["blips"].append(new_blip)

with open(BLIPS_PATH, "w") as f:
    json.dump(data, f, indent=2)

print(f"Added blip '{new_blip['name']}'. Total blips: {len(data['blips'])}")
