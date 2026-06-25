#!/usr/bin/env python3
"""Regenerate radar/_radar.md from radar/_blips.json."""

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent.parent
BLIPS_FILE = ROOT / "radar" / "_blips.json"
RADAR_MD = ROOT / "radar" / "_radar.md"

QUADRANTS = ["Techniques", "Platforms", "Tools", "Languages & Frameworks"]
RINGS = ["Adopt", "Trial", "Assess", "Hold"]


def load_blips():
    with open(BLIPS_FILE) as f:
        return json.load(f)["blips"]


def article_link(path):
    stem = path.replace(".md", "")
    return f"[[{stem}]]"


def latest_rationale(blip):
    history = blip.get("history", [])
    if not history:
        return ""
    return history[-1].get("rationale", "")


def render_table(blips):
    lines = ["| Blip | Position | Position Rationale | Article |", "|---|---|---|---|"]
    for b in blips:
        pos = b.get("position", "")
        rationale = latest_rationale(b)
        article = article_link(b.get("wiki_article", ""))
        lines.append(f"| {b['name']} | {pos} | {rationale} | {article} |")
    return "\n".join(lines)


def main():
    blips = load_blips()
    today = date.today().isoformat()

    sections = []
    sections.append(f"""---
generated: {today}
source: radar/_blips.json
note: This file is auto-generated. Edit _blips.json, not this file.
---

# Personal Technology Radar""")

    for quadrant in QUADRANTS:
        q_blips = [b for b in blips if b["quadrant"] == quadrant and b.get("status") != "retired"]
        if not q_blips:
            continue
        sections.append(f"## {quadrant}")
        for ring in RINGS:
            r_blips = [b for b in q_blips if b["ring"] == ring]
            if not r_blips:
                continue
            sections.append(f"### {ring}\n")
            sections.append(render_table(r_blips))

    # Retired section
    retired = [b for b in blips if b.get("status") == "retired"]
    if retired:
        sections.append("## Retired\n")
        rows = ["| Blip | Quadrant | Reason | Retired | Rationale |", "|---|---|---|---|---|"]
        for b in retired:
            history = b.get("history", [])
            ret_entry = next((h for h in reversed(history) if h.get("ring") == "retired"), {})
            ret_date = ret_entry.get("date", "")
            reason = ret_entry.get("reason", "")
            rationale = ret_entry.get("rationale", "")
            rows.append(f"| [{b['name']}]({b.get('wiki_article','')}) | {b['quadrant']} | {reason} | {ret_date} | {rationale} |")
        sections.append("\n".join(rows))

    output = "\n\n".join(sections) + "\n"
    RADAR_MD.write_text(output)
    print(f"Written {RADAR_MD} ({len(blips)} blips)")


if __name__ == "__main__":
    main()
