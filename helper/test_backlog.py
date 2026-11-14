#!/usr/bin/env python3
"""Self-check for helper/backlog.py: python3 helper/test_backlog.py"""

import json
import os
import subprocess
import sys
import tempfile

SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "backlog.py")
ITEM = {"text": "t", "name": "n", "quadrant": "Identify", "scope": "work", "ring": "Gather", "position": "Quick"}


def run(*args):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True).returncode


with tempfile.TemporaryDirectory() as d:
    os.chdir(d)
    assert run("add", json.dumps(ITEM)) == 0
    assert run("add", json.dumps({**ITEM, "ring": "Compare"})) != 0  # Compare is not an Identify stage
    assert run("add", json.dumps({**ITEM, "scope": "both"})) != 0
    assert run("related", "1", '["a"]') == 0 and run("related", "1", '["a","b"]') == 0
    assert run("related", "1", '"a"') != 0 and run("related", "99", '["a"]') != 0
    assert json.load(open("backlog/backlog.json"))["items"][0]["related"] == ["a", "b"]  # merged, no duplicate
    assert run("move", "1", "Close", "Quick", "x") != 0  # position must be null at Close
    assert run("move", "1", "Close", "-", "answer recorded") == 0
    WATCH = {**ITEM, "quadrant": "Watch", "ring": "When"}
    assert run("add", json.dumps(WATCH)) != 0  # When needs a trigger
    assert run("add", json.dumps({**WATCH, "revisit_when": "weekly or onenote table is updated"})) == 0
    item = next(i for i in json.load(open("backlog/backlog.json"))["items"] if i["id"] == 1)
    assert item["ring"] == "Close" and item["position"] is None and item["history"][-1]["note"] == "answer recorded"
print("ok")
