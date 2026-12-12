"""Standalone fit study. Run in this folder. Leaves the production hatch unchanged."""

import json
import sys
from itertools import combinations
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import enclosure as e
from check import common, overlap
from enclosure import block, parts, put, tube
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


def profile(x, length, points):
    return (
        cq.Workplane("YZ", origin=(x, 0, Z0))
        .polyline(points)
        .close()
        .extrude(length)
        .val()
    )


def mount(cap):
    cap = receptacle(cap)
    shim()
    # Undercuts slope at 45 degrees. The centre gap clears the cable neck.
    for side in (-1, 1):
        rail = profile(
            -49.8,
            43.5,
            [
                (91, side * 8.9),
                (91, side * 6.8),
                (84.6, side * 6.8),
                (82.9, side * 5.1),
                (81.8, side * 5.1),
                (81.8, side * 8.9),
            ],
        )
        cap = cap.fuse(rail)
    cap = cap.fuse(block(-8.35, 82, Z0 - 7, 2.2, 9, 14))
    key = profile(
        -39.5,
        30.95,
        [
            (86.25, -6.5),
            (84.75, -6.5),
            (82.75, -4.5),
            (82.75, 4.5),
            (84.75, 6.5),
            (86.25, 6.5),
        ],
    )
    key = key.cut(rounded(X0, 82, Z0 - 2, 14.4, 5, 13, 1.25))
    # Cradle remains open below the flex. Load the flange from the flat side.
    for x in (-39.5, -10.75):
        key = key.fuse(block(x, 86, Z0 - 6.5, 2.2, 4.25, 13))
    for side in (-1, 1):
        for x in (-37.4, -16):
            key = key.fuse(block(x, 86, Z0 + side * 5.75 - 0.75, 5.4, 4.25, 1.5))
    # The lip of the sleeve stops this tongue once the hatch is seated.
    key = key.fuse(rounded(-45, 84.9, Z0, 12, 5.35, 7.5, 1.4))
    put("Sliding carrier", key, "mount")
    return cap


def insertion():
    # Slide along X on the detached hatch. Include speaker, pads and socket.
    items = [s for n, s in parts.items() if e.groups[n] in ("mount", "cable")]
    mover = cq.Compound.makeCompound(items)
    for dx in range(-44, 1):
        obj = mover.translate((dx, 0, 0))
        for name in ("Audio hatch", "Speaker chamber"):
            assert common(obj, parts[name]) < 1e-5, (name, dx)
    sleeve = parts["Sleeve"]
    key = parts["Sliding carrier"]
    assert common(key.translate((-1.5, 0, 0)), sleeve) > 0
    return {
        "slide_mm": 44,
        "slide_step_mm": 1,
        "installed_blocked_by_mm": 1.5,
        "carrier_to_sleeve_mm": round(sleeve.distance(key), 3),
    }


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
