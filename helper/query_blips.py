#!/usr/bin/env python3
"""Query blips from radar/_blips.json by name, ring, quadrant, status, or keyword.

Usage:
  python3 helper/query_blips.py --name "LastPass" "Varlock"
  python3 helper/query_blips.py --ring Trial
  python3 helper/query_blips.py --ring Assess --quadrant Tools
  python3 helper/query_blips.py --status hold
  python3 helper/query_blips.py --keyword secret env vault

Output: one line per match — name | quadrant | ring | position | status
Use --verbose to also print the description.
"""

import argparse
import json

BLIPS_PATH = "radar/_blips.json"

parser = argparse.ArgumentParser(description="Query _blips.json")
parser.add_argument("--name", nargs="+", help="Match blips by exact name")
parser.add_argument("--ring", help="Filter by ring (Adopt/Trial/Assess/Hold/retired)")
parser.add_argument("--quadrant", help="Filter by quadrant (partial match)")
parser.add_argument("--status", help="Filter by status (active/retired)")
parser.add_argument("--keyword", nargs="+", help="Keyword search in name and description")
parser.add_argument("--verbose", action="store_true", help="Print description")
args = parser.parse_args()

with open(BLIPS_PATH) as f:
    data = json.load(f)

results = []
for b in data["blips"]:
    if args.name and b["name"] not in args.name:
        continue
    if args.ring and b.get("ring", "").lower() != args.ring.lower():
        continue
    if args.quadrant and args.quadrant.lower() not in b.get("quadrant", "").lower():
        continue
    if args.status and b.get("status", "").lower() != args.status.lower():
        continue
    if args.keyword:
        text = (b["name"] + " " + b.get("description", "")).lower()
        if not any(k.lower() in text for k in args.keyword):
            continue
    results.append(b)

if not results:
    print("No matches.")
else:
    for b in results:
        print(f"{b['name']} | {b.get('quadrant','')} | {b.get('ring','')} | {b.get('position','')} | {b.get('status','')}")
        if args.verbose:
            print(f"  {b.get('description','')[:120]}")
