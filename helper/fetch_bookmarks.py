#!/usr/bin/env python3
"""Fetch the next N bookmarks after the cursor from the playboard API."""

import json
import sys
import urllib.request

BOOKMARKS_URL = "https://raw.githubusercontent.com/dennislwm/playboard/main/api/bookmarks.json"
CURSOR_PATH = "radar/_bookmark_cursor.json"


def main():
    batch_size = int(sys.argv[1]) if len(sys.argv) > 1 else 5

    with open(CURSOR_PATH) as f:
        cursor = json.load(f)
    cutoff = cursor["last_presented_time"]

    req = urllib.request.Request(BOOKMARKS_URL, headers={"Cache-Control": "no-cache", "Pragma": "no-cache"})
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read())

    after = [b for b in data if b["time"] > cutoff]
    after.sort(key=lambda x: x["time"])
    batch = after[:batch_size]

    for i, b in enumerate(batch, 1):
        print(f"--- ITEM {i} ---")
        print(f"time: {b['time']}")
        print(f"hash: {b['hash']}")
        print(f"title: {b['description']}")
        print(f"url: {b['href']}")
        print(f"tags: {b['tags']}")
        print(f"extended: {b.get('extended', '')}")
        print()


if __name__ == "__main__":
    main()
