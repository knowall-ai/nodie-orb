"""SC1148 visual and fit reference in Nodie screen coordinates, millimetres.

RP-008187-DS-1 gives the nominal outline and 30 mm blower. Pin centres
are from the Pi 5 STEP. Remaining dimensions, installed height and details
are estimates. No latch tips, thermal interface, flying lead or plug.
"""

import json
import math
from pathlib import Path

import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface

from enclosure import TILT, block, pitch, tube
from vendor import CACHE, bounds, placed

PINS = [(-35, 15.5), (23, -21.5)]
BASE = 30.6
FAN = (-10.75, -23.25)
CENTRE = (3.6, -9.0)
REFERENCE = Path("SC1148-reference.step")


def plate(points, y, h):
    return (
        cq.Workplane("XZ", origin=(0, y, 0)).polyline(points).close().extrude(-h).val()
    )


def rounded(x, y, z, w, h, d, r):
    return (
        cq.Workplane().newObject([block(x, y, z, w, h, d)]).edges("|Y").fillet(r).val()
    )


def components():
    outline = [
        (-37.75, 15.5),
        (-37.0, 13.6),
        (-31.45, 7.9),
        (-31.45, -24.25),
        (-10.8, -24.25),
        (-9.8, -23.5),
        (-2.9, -23.5),
        (-2.1, -24.25),
        (23, -24.25),
        (25.75, -21.5),
        (25.75, 4.8),
        (23.85, 6.75),
        (7.1, 6.75),
        (-1.9, 15.7),
        (-31.6, 15.7),
        (-34.2, 18.25),
        (-36, 18.25),
    ]
    base = plate(outline, BASE, 1.55)
    for x, z in PINS:
        base = base.cut(tube((x, BASE - 0.1, z), 1.55, 2))
    # Six columns of interrupted fins, derived from the plan view.
    fins = [
        block(-30.85 + 3.39 * i, BASE + 1.55, -24.17 + 4.65 * j, 1.46, 7.35, 2.6)
        for i in range(6)
        for j in range(9)
    ]
    yield "Heatsink", base.fuse(*fins).clean()
    # Model the scroll housing, cover, impeller and fan fasteners separately.
    x, z = FAN
    cx, cz = CENTRE
    fan = rounded(x, 32.15, z, 30, 6.6, 30, 1.15)
    fan = fan.cut(
        tube((cx, 32.55, cz), 13.3, 7), block(x - 1, 32.55, cz - 10, 11, 5.8, 15)
    )
    yield "Blower", fan
    cover = rounded(x, 38.75, z, 30, 0.55, 30, 0.96).cut(tube((cx, 38, cz), 10.7, 2))
    yield "Fan cover", cover
    hub = tube((cx, 32.65, cz), 7.2, 5.6)
    rotor = hub.fuse(tube((cx, 32.65, cz), 12.65, 0.45))
    vane = plate(
        [
            (cx + 7.9, cz - 0.22),
            (cx + 12.35, cz + 1.8),
            (cx + 12.35, cz + 2.24),
            (cx + 7.9, cz + 0.2),
        ],
        33.1,
        4.9,
    )
    blades = [vane.rotate((cx, 0, cz), (cx, 1, cz), i * 360 / 33) for i in range(33)]
    yield "Impeller", rotor.fuse(*blades).clean()
    heads = []
    for x, z in [(-6.8, -21.3), (16.15, -20.6), (16.2, 4.1)]:
        heads.append(
            tube((x, 39.3, z), 1.63, 0.65).cut(
                block(x - 0.23, 39.59, z - 1, 0.46, 0.52, 2),
                block(x - 1, 39.59, z - 0.23, 2, 0.52, 0.46),
            )
        )
    yield "Fan screws", cq.Compound.makeCompound(heads)
    for i, (x, z) in enumerate(PINS):
        # Plain guide shafts stop just below the PCB. The barbs are unverified.
        cap = plate(
            [
                (
                    x + 2.64 * math.cos(t * math.pi / 3),
                    z + 2.64 * math.sin(t * math.pi / 3),
                )
                for t in range(6)
            ],
            38.7,
            1.32,
        )
        yield f"Pin {i}", cap.fuse(tube((x, 26.32, z), 1.42, 12.38))
        helix = cq.Wire.makeHelix(1.26, 6.06, 2.1)
        coil = (
            cq.Workplane("XZ")
            .center(2.1, 0)
            .circle(0.21)
            .sweep(helix, isFrenet=True)
            .val()
        )
        yield (
            f"Spring {i}",
            coil.rotate((0, 0, 0), (1, 0, 0), -90).translate((x, 32.4, z)),
        )


def make():
    assembly = cq.Assembly(name="SC1148-drawing-reference")
    for name, s in components():
        print(name, bounds(s), flush=True)
        assert s.isValid() and all(v.Volume() > 0 for v in s.Solids()), name
        color = (
            (0.73, 0.76, 0.78)
            if name in ("Heatsink", "Fan cover")
            else (0.08, 0.08, 0.08)
            if name in ("Blower", "Impeller")
            else (0.38, 0.38, 0.38)
        )
        assembly.add(s, name=name, color=cq.Color(*color))
    assembly.export(str(REFERENCE), exportType="STEP")


def load():
    return {
        name.split("/")[-1]: s.moved(loc)
        for s, name, loc, _ in cq.Assembly.load(str(REFERENCE))
    }


def check():
    from check import common, overlap

    components = load()
    assert len(components) == 9 and all(s.isValid() for s in components.values())
    all_parts = cq.Compound.makeCompound(list(components.values()))
    b = bounds(all_parts)
    size = [round(b[i + 3] - b[i], 3) for i in range(3)]
    assert size == [63.5, 13.7, 42.5], size
    # Use the actual Ø3.1 cylindrical surfaces in the supplier PCB.
    pi = placed("pi").Solids()
    holes = set()
    for f in pi[2688].Faces():
        if f.geomType() == "CYLINDER":
            c = BRepAdaptor_Surface(f.wrapped).Cylinder()
            if abs(c.Radius() - 1.55) < 0.001:
                x, _, z = c.Location().Coord()
                holes.add((round(x, 3), round(z, 3)))
    assert holes == set(PINS)
    for i, (x, z) in enumerate(PINS):
        shank = max(
            (f for f in components[f"Pin {i}"].Faces() if f.geomType() == "CYLINDER"),
            key=lambda f: f.Area(),
        )
        c = BRepAdaptor_Surface(shank.wrapped).Cylinder()
        assert (
            math.dist((x, z), (c.Location().X(), c.Location().Z())) < 1e-4
            and abs(c.Radius() - 1.42) < 1e-4
        )
    print("Board holes", holes, flush=True)
    boxes = json.loads((CACHE / "pi.json").read_text())
    assert len(pi) == len(boxes)
    candidates = [(f"Pi {i}", s) for i, s in enumerate(pi) if overlap(b, boxes[i])]
    for s, k, loc, _ in cq.Assembly.load("Nodie-B-access.step"):
        candidates.append((k.split("/")[-1], pitch(s.moved(loc), TILT)))
    from check import parts, reserves

    reserves()
    candidates.extend((k, s) for k, s in parts.items() if k != "Cooler space")
    candidates.extend((k, placed(k)) for k in ["amp", "screen", "speaker"])
    from mems import microphone

    candidates.append(("6049", microphone()))
    sub = [(k, s, bounds(s)) for k, s in components.items()]
    conflicts = []
    tests = 0
    for name, target in candidates:
        box = bounds(target)
        for key, s, bb in sub:
            if overlap(bb, box):
                tests += 1
                vol = common(s, target)
                if vol > 1e-4:
                    conflicts.append([key, name, round(vol, 5)])
    report = {
        "source": "Drawing-based approximation, not manufacturer CAD",
        "size_xyz_mm": size,
        "mounting_xz_mm": PINS,
        "pi_hole_diameter_mm": 3.1,
        "assumed_shaft_diameter_mm": 2.84,
        "pi_solids": len(pi),
        "candidate_intersection_tests": tests,
        "conflicts": conflicts,
        "excluded": [
            "clip barbs",
            "thermal pads and preload",
            "fan harness",
            "assembly motion",
        ],
    }
    print(report, flush=True)
    assert not conflicts
    Path("cooler-check.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    make()
    from scene import mesh

    meshes = {name: mesh(s) for name, s in load().items()}
    (CACHE / "access").mkdir(exist_ok=True)
    (CACHE / "access" / "cooler.json").write_text(json.dumps(meshes))
    check()
