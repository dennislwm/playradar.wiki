#!/usr/bin/env python3
"""Generate an ASCII 2x2 radar diagram from radar/_blips.json."""

import json
from collections import defaultdict

BLIPS_PATH = "radar/_blips.json"
RING_ORDER = ["Adopt", "Trial", "Assess", "Hold"]
POSITION_ORDER = ["inner", "center", "outer"]
POSITION_SYMBOL = {"inner": "○", "center": "·", "outer": "◦"}
FILLED_SYMBOL = "●"  # Adopt and Trial

QUADRANTS = [
    ("Techniques", "Platforms"),
    ("Languages & Frameworks", "Tools"),
]

COL_WIDTH = 50


def symbol(ring, position):
    if ring in ("Adopt", "Trial"):
        return FILLED_SYMBOL
    return POSITION_SYMBOL.get(position, "·")


def render_quadrant(name, grid):
    lines = [f"  {name}"]
    for ring in RING_ORDER:
        if ring not in grid:
            continue
        lines.append(f"")
        lines.append(f"  {ring}")
        blips = sorted(grid[ring], key=lambda x: POSITION_ORDER.index(x[1]) if x[1] in POSITION_ORDER else 1)
        for bname, pos in blips:
            sym = symbol(ring, pos)
            label = f"{sym} {bname} ({pos})"
            lines.append(f"    {label}")
    return lines


def pad(line, width):
    return line.ljust(width)


def main():
    with open(BLIPS_PATH) as f:
        data = json.load(f)

    active = [b for b in data["blips"] if b.get("status") != "retired"]

    grid = defaultdict(lambda: defaultdict(list))
    for b in active:
        grid[b["quadrant"]][b["ring"]].append((b["name"], b.get("position", "center")))

    used_rings = set()
    for q in grid:
        used_rings.update(grid[q].keys())

    rows = []
    for left_name, right_name in QUADRANTS:
        left_lines = render_quadrant(left_name, grid.get(left_name, {}))
        right_lines = render_quadrant(right_name, grid.get(right_name, {}))
        height = max(len(left_lines), len(right_lines))
        left_lines += [""] * (height - len(left_lines))
        right_lines += [""] * (height - len(right_lines))
        rows.append(list(zip(left_lines, right_lines)))

    border_top = "╔" + "═" * COL_WIDTH + "╦" + "═" * COL_WIDTH + "╗"
    border_mid = "╠" + "═" * COL_WIDTH + "╬" + "═" * COL_WIDTH + "╣"
    border_bot = "╚" + "═" * COL_WIDTH + "╩" + "═" * COL_WIDTH + "╝"

    print(border_top)
    for i, row in enumerate(rows):
        if i > 0:
            print(border_mid)
        for left, right in row:
            print("║" + pad(left, COL_WIDTH) + "║" + pad(right, COL_WIDTH) + "║")
    print(border_bot)

    legend_parts = []
    if "Adopt" in used_rings or "Trial" in used_rings:
        legend_parts.append(f"{FILLED_SYMBOL}  Adopt / Trial")
    if "Assess" in used_rings:
        legend_parts.append(f"○  Assess inner")
        legend_parts.append(f"·  Assess center")
        legend_parts.append(f"◦  Assess outer")
    print()
    print("Legend")
    print("  " + "    ".join(legend_parts))

    total = len(active)
    adopt = sum(1 for b in active if b["ring"] == "Adopt")
    trial = sum(1 for b in active if b["ring"] == "Trial")
    assess = sum(1 for b in active if b["ring"] == "Assess")
    print()
    print(f"{total} active blips — {adopt} Adopt, {trial} Trial, {assess} Assess")


if __name__ == "__main__":
    main()
