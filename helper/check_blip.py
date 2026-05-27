#!/usr/bin/env python3
"""Check whether a blip name already exists in _blips.json.

Usage: python3 helper/check_blip.py <name>

Prints matching blips (case-insensitive substring match) and exits 0 if any
found, exits 1 if none found.
"""

import json
import sys

if len(sys.argv) < 2:
    print("Usage: python3 helper/check_blip.py <name>", file=sys.stderr)
    sys.exit(2)

query = sys.argv[1].lower()

with open("radar/_blips.json") as f:
    data = json.load(f)

matches = [b for b in data["blips"] if query in b["name"].lower()]

for b in matches:
    print(b)

sys.exit(0 if matches else 1)
