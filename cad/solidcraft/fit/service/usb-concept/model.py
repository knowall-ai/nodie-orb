"""Standalone fit study. Run in this folder. Leaves the production hatch unchanged."""

import json
import sys
from itertools import combinations
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import enclosure as e
from check import common, overlap
from enclosure import Y, block, parts, put, tube
from scene import mesh
from vendor import bounds

# Millimetres, original screen frame. The flange bears on the inner hatch face.
X0, Z0 = -24, -1.5
SEAT = 90.5


def rounded(x, y, z, w, depth, h, r):
    b = block(x - w / 2, y, z - h / 2, w, depth, h)
    return cq.Workplane(obj=b).edges("|Y").fillet(r).val()


def receptacle(cap):
    # Approximate CAB0909 with a flush mouth and unused threaded ears.
    opening = rounded(X0, 90, Z0, 16, 6, 10, 2.2)
    cap = cap.cut(opening)
    edge = cq.Workplane(obj=cap).edges(
        cq.selectors.BoxSelector(
            (X0 - 8.2, 94.45, Z0 - 5.2), (X0 + 8.2, 94.55, Z0 + 5.2)
        )
    )
    cap = edge.chamfer(0.55).val()
    flange = rounded(X0, 86.5, Z0, 26, 4, 9.5, 3)
    neck = rounded(X0, 73.5, Z0, 13, 13, 8, 2)
    housing = flange.fuse(neck).cut(rounded(X0, 81, Z0, 9.1, 10, 3.7, 1.78))
    for dx in (-8.6, 8.6):
        housing = housing.cut(tube((X0 + dx, 86, Z0), 1.6, 5))
    put("Socket", housing, "cable")
    put(
        "Liner",
        rounded(X0, 81.5, Z0, 9, 9, 3.6, 1.76).cut(
            rounded(X0, 81, Z0, 8.34, 10, 2.56, 1.27)
        ),
        "cable",
    )
    put("Tongue", rounded(X0, 81.6, Z0, 6.5, 8.2, 0.7, 0.32), "cable")
    return cap


def shim():
    for side in (-1, 1):
        put(
            f"Pad {side}",
            block(X0 + side * 10 - 2, 86.25, Z0 - 2.4, 4, 0.25, 4.8),
            "mount",
        )


def mount(cap):
    cap = receptacle(cap)
    shim()
    # Locate both edges of the flange. The arch clears the back of the socket.
    for side in (-1, 1):
        cap = cap.fuse(block(X0 - 13.25, 86.6, Z0 + side * 6 - 1, 26.5, 4, 2))
    clamp = rounded(X0, 82.75, Z0 + 1.25, 42, 3.5, 13.5, 3)
    clamp = clamp.cut(rounded(X0, 82, Z0 - 2, 14.4, 5, 13, 1.25))
    for side in (-1, 1):
        x = X0 + side * 17
        p = (x, 86.25, Z0)
        # Flat inner edges stop the flange moving sideways.
        cap = cap.fuse(rounded(x, 86.25, Z0, 7.5, 4.5, 10, 2))
        cap = e.socket(cap, f"clamp {side}", p, Y, 2.5, "mount", 5.2)
        e.bolt(f"clamp {side}", (x, 82.75, Z0), Y, 2.5, 8, "mount")
        clamp = clamp.cut(tube((x, 82, Z0), 1.45, 5))
    put("Clamp bridge", clamp, "mount")
    return cap


def insertion():
    # Loose hatch, driver from inside. Install socket, then bridge, then screws.
    for side in (-1, 1):
        driver = tube((X0 + side * 17, 42, Z0), 2.8, 39)
        for name, obj in parts.items():
            if name.startswith("Screw clamp"):
                continue
            if overlap(bounds(driver), bounds(obj)):
                assert common(driver, obj) < 1e-5, name
    for name in ("Socket", "Clamp bridge"):
        for dy in range(1, 31):
            obj = parts[name].translate((0, -dy, 0))
            for target in ("Audio hatch", "Speaker chamber", "Socket"):
                if target == "Socket" and name == "Socket":
                    continue
                if overlap(bounds(obj), bounds(parts[target])):
                    assert common(obj, parts[target]) < 1e-5, (name, target, dy)
    return {"driver_diameter_mm": 5.6, "insertion_mm": 30, "insertion_step_mm": 1}


def main():
    e.shell()
    original = e.power
    try:
        e.power = mount
        e.rear()
    finally:
        e.power = original
    local = [k for k in parts if e.groups[k] in ("mount", "cable")]
    summary = insertion()
    tests = 0
    for a, b in combinations(parts, 2):
        if a not in local and b not in local and "Audio hatch" not in (a, b):
            continue
        if not overlap(bounds(parts[a]), bounds(parts[b])):
            continue
        tests += 1
        v = common(parts[a], parts[b])
        assert v < 1e-4, (a, b, v)
    # Sweep a rounded plug shoulder along the mating axis up to the flange.
    plug = rounded(X0, SEAT, Z0, 14, 18, 8, 1.8)
    assert common(plug, parts["Audio hatch"]) < 1e-5
    assert parts["Audio hatch"].distance(plug) > 0.99
    summary.update(
        checked_pairs=tests,
        plug_to_hatch_mm=round(parts["Audio hatch"].distance(plug), 3),
        socket_to_chamber_mm=round(
            parts["Socket"].distance(parts["Speaker chamber"]), 3
        ),
    )
    assembly = cq.Assembly(name="Nodie_hatch_study")
    for name, obj in parts.items():
        if name in local or name == "Audio hatch":
            color = (0.22, 0.27, 0.32)
            if name.startswith(("Clamp bridge", "Sliding carrier")):
                color = (0.53, 0.95, 0.12)
            elif name.startswith(("Screw", "Liner")):
                color = (0.76, 0.8, 0.85)
            elif name.startswith("Insert"):
                color = (0.9, 0.61, 0.22)
            elif name == "Socket":
                color = (0.09, 0.1, 0.12)
            assembly.add(obj, name=name, color=cq.Color(*color))
    assembly.export("hatch.step")
    path = Path("hatch.step")
    path.write_text(
        "".join(line.rstrip() + "\n" for line in path.read_text().splitlines())
    )
    checked = cq.Assembly.load("hatch.step")
    assert all(obj.isValid() for obj, _, _, _ in checked)
    summary["step_solids"] = sum(len(obj.Solids()) for obj, _, _, _ in checked)
    Path("check.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(summary, flush=True)
    Path("local").mkdir(exist_ok=True)
    Path("local/scene.json").write_text(
        json.dumps(
            {
                name: mesh(obj)
                for name, obj in parts.items()
                if e.groups[name] in ("cable", "mount", "rear", "speaker", "mic", "amp")
            }
        )
    )


if __name__ == "__main__":
    main()
