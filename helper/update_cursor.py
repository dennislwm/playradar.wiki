#!/usr/bin/env python3
"""Advance the bookmarks cursor after a batch is presented.

Usage: python3 helper/update_cursor.py <last_presented_time> <last_presented_hash>

Writes radar/_bookmark_cursor.json with the time+hash of the final item in the
last presented batch. Call after presenting, never after fetching -- fetch must
stay re-runnable (see CLAUDE.md "Bookmarks workflow").
"""
import json
import os
import sys

CURSOR = os.path.join(os.path.dirname(__file__), "..", "radar", "_bookmark_cursor.json")


def main(argv):
    if len(argv) != 2:
        sys.exit("usage: update_cursor.py <last_presented_time> <last_presented_hash>")
    time, hash_ = argv
    json.dump(
        {"last_presented_time": time, "last_presented_hash": hash_},
        open(CURSOR, "w"),
        indent=2,
    )
    print(f"cursor set to {time} ({hash_})")


if __name__ == "__main__":
    main(sys.argv[1:])
