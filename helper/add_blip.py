#!/usr/bin/env python3
"""Add a new blip to radar/_blips.json. Args: '<json-string>' or <json-file>."""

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

new_blip = json.loads(open(arg).read()) if os.path.isfile(arg) else json.loads(arg)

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
