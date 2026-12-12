"""Check assembly order and tool access on the exported Design B STEP parts."""

import json
from pathlib import Path

import cadquery as cq

from check import common, overlap
from enclosure import TILT, block, pitch, tube
from fasteners import cylinders
from vendor import bounds

# Obstructions present at the point each joint is tightened. Fit the socket
# off the hatch, and attach the front module to the Pi outside the sleeve.
front = ("Fascia", "Clamp")
rear = ("Audio hatch", "Speaker chamber")
socket = ("USB socket housing", "USB socket rim")
stages = {
    "foot": ("Sleeve", "Foot FL", "Foot FR", "Foot RL", "Foot RR"),
    "rim": front,
    "display": front,
    "board": front + ("Cooler space",),
    "bridge": rear,
    "entry": rear + socket,
    "mic": rear + socket + ("MEMS saddle",),
    "mems": ("MEMS saddle",),
    "amp": rear + socket + ("MEMS saddle", "Amp terminal"),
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
    tests = 0
    entry = []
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
        if family == "entry":
            # Measure both recesses and the surrounding web on re-imported STEP.
            hatch = parts["Audio hatch"]
            outer = hatch.BoundingBox().ymax
            radii = {
                round(radius, 2): sorted((a.y, b.y))
                for radius, a, b in cylinders(hatch)
                if abs(a.x - seat.x) < 1e-3
                and abs(a.z - seat.z) < 1e-3
                and abs(a.y - b.y) > 0.1
            }
            lower, ledge = radii[1.65]
            start, end = radii[3.3]
            assert abs(ledge - seat.y) < 0.001 and abs(ledge - start) < 0.001
            assert abs(end - outer) < 0.001 and ledge - lower >= 1.399
            assert 0.18 < outer - head.y < 0.21 and 3.3 - r >= 0.30
            assert common(s, hatch) < 1e-5
            entry.append(
                {
                    "x_mm": round(seat.x, 2),
                    "recess_mm": round(outer - start, 3),
                    "head_below_surface_mm": round(outer - head.y, 4),
                    "web_mm": round(ledge - lower, 3),
                    "radial_clearance_mm": round(3.3 - r, 4),
                }
            )
        # Allow for the head entering its counterbore and a slim straight driver.
        tool = tube((seat + axis * 0.01).toTuple(), max(r, 1.75), 80, axis.toTuple())
        hits = clashes(tool, stages[family])
        if hits:
            issues.append([k, hits])
        tests += 1
    # Centre the external plug shroud on the socket and approach from the back.
    plug = block(-31, 94.51, -8, 14, 30, 8)
    for k, part in parts.items():
        if k.startswith("Screw entry") and common(plug, part) > 1e-4:
            issues.append(["plug", k])
    path = block(-42.5, 42, -10, 37, 50.3, 12)
    hits = clashes(path, rear + ("MEMS saddle",))
    if hits:
        issues.append(["socket approach", hits])
    assert len(entry) == 2
    print(edition, tests, issues, entry, flush=True)
    return {
        "screw_approaches": tests,
        "conflicts_in_staged_order": issues,
        "socket_envelope_only": True,
        "socket_head_checks": entry,
    }


if __name__ == "__main__":
    results = {s: check(s) for s in ("access",)}
    assert all(not v["conflicts_in_staged_order"] for v in results.values())
    Path("assembly-check.json").write_text(json.dumps(results, indent=2) + "\n")
