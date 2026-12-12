"""Check assembly order and tool access on the exported Design B STEP parts."""

import json
from pathlib import Path

import cadquery as cq

from check import common, overlap
from enclosure import TILT, block, pitch, tube
from fasteners import cylinders
from vendor import bounds

# Obstructions present at the point each joint is tightened. Assemble the shoe
# off the hatch, and attach the front module to the Pi outside the sleeve.
front = ("Fascia", "Clamp")
rear = ("Audio hatch", "Speaker chamber")
shoe = ("Cable jaw", "Cable shoe")
stages = {
    "rim": front,
    "display": front,
    "board": front + ("Cooler space",),
    "bridge": rear,
    "relief": shoe,
    "entry": rear + shoe,
    "mic": rear + shoe + ("MEMS saddle",),
    "mems": ("MEMS saddle",),
    "amp": rear + shoe + ("MEMS saddle", "Amp terminal"),
    "hatch": ("Audio hatch", "Sleeve"),
    "side": ("Sleeve", "Port cover"),
    "cover": ("Sleeve", "Port cover"),
}


def check(edition):
    asm = cq.Assembly.load(f"Nodie-B-{edition}.step")
    parts = {name.split("/")[-1]: pitch(s.moved(loc), TILT) for s, name, loc, _ in asm}
    parts["Cooler space"] = block(-37.75, 30.6, -24.25, 63.5, 13.7, 42.5)
    parts["Amp terminal"] = block(24.9, 69.4, 4, 8, 10, 7)
    boxes = {
        key: bounds(parts[key]) for key in set().union(*stages.values()) if key in parts
    }

    def clashes(tool, keys):
        b = bounds(tool)
        return [
            k
            for k in keys
            if k in parts and overlap(b, boxes[k]) and common(tool, parts[k]) > 1e-4
        ]

    issues = []
    blocked = []
    tests = 0
    for k, s in parts.items():
        if not k.startswith("Screw "):
            continue
        family = k.split()[1]
        # The longest cylindrical face is the shank, the widest is the head.
        faces = list(cylinders(s))
        r, a, b = max(faces, key=lambda row: row[0])
        _, p, q = max(faces, key=lambda row: (row[2] - row[1]).Length)
        head, seat = sorted(
            [a, b], key=lambda v: (v - (p + q) * 0.5).Length, reverse=True
        )
        axis = (head - seat).normalized()
        # Allow for the head entering its counterbore and a slim straight driver.
        tool = tube((seat + axis * 0.01).toTuple(), max(r, 1.75), 80, axis.toTuple())
        hits = clashes(tool, stages[family])
        if hits:
            issues.append([k, hits])
        if family == "relief" and clashes(tool, ("Audio hatch",)):
            blocked.append(k)
        tests += 1
    # Plug travels through bare plate before fitting the shoe.
    plug = block(-30, 60, 0.5, 12, 60, 7)
    if clashes(plug, ("Audio hatch",)):
        issues.append(["USB-C", "plate"])
    # Approach the plate with the completed cable clamp from the inside.
    # Full clamp assembly fits this rectangular corridor above the speaker.
    path = block(-42.05, 42, -4.5, 36.1, 48.5, 15.1)
    hits = clashes(path, rear + ("MEMS saddle",))
    if hits:
        issues.append(["shoe approach", hits])
    print(edition, tests, issues, blocked, flush=True)
    return {
        "screw_approaches": tests,
        "conflicts_in_staged_order": issues,
        "blocked_if_shoe_already_mounted": blocked,
    }


if __name__ == "__main__":
    results = {s: check(s) for s in ("access",)}
    assert all(not v["conflicts_in_staged_order"] for v in results.values())
    Path("assembly-check.json").write_text(json.dumps(results, indent=2) + "\n")
