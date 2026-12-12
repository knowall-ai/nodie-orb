"""Illustrative right-angle USB extension for the adjustable hatch gallery only.

Run with CadQuery to build a snapshot. The engineering clearance model remains
separate. No manufacturer model or measured bend limit is available.
"""

import itertools
import json
import math
from pathlib import Path

SNAPSHOT = "preview-lead.json"
ROOT = Path("/tmp/ndfit/access")


if __package__:
    from .depth import REAR_SHIFT
else:
    from depth import REAR_SHIFT

def route():
    depth = 28.84 + math.sqrt(30**2 - 8.2**2)
    turn = (209.7 - math.pi * 36 - (73.5 - depth - 14) - 56 - REAR_SHIFT) / 2
    for i in range(301):
        yield (-10 + (turn + 10) * i / 300, 28.84, 36.2)
    for i in range(1, 251):
        a = math.pi * i / 250
        f = (1 - math.cos(a)) / 2
        yield (turn + 15 * math.sin(a), 28.84 + (depth - 28.84) * f, 36.2 - 8.2 * f)
    for i in range(1, 401):
        yield (turn - (turn + 30) * i / 400, depth, 28)
    for i in range(1, 251):
        a = math.pi * i / 250
        yield (-30 - 14 * math.sin(a), depth, 14 * (1 + math.cos(a)))
    for i in range(1, 181):
        yield (-30 + 16 * i / 180, depth, 0)
    for i in range(1, 121):
        a = math.pi * i / 240
        yield (-14 + 14 * math.sin(a), depth + 14 * (1 - math.cos(a)), 0)
    for i in range(1, 101):
        yield (0, depth + 14 + (73.5 + REAR_SHIFT - depth - 14) * i / 100, 0)


def build():
    import cadquery as cq

    body = (
        cq.Workplane("XZ", origin=(0, 32.34, 0))
        .polyline(
            [
                (-33.3, 26.2),
                (-21.3, 26.2),
                (-21.3, 32.2),
                (-15, 32.2),
                (-15, 40.2),
                (-33.3, 40.2),
            ]
        )
        .close()
        .extrude(7)
        .edges()
        .fillet(0.8)
    )
    relief = cq.Workplane("YZ", origin=(-16, 28.84, 36.2)).circle(3).extrude(6)
    plug = body.union(relief).val()
    assert plug.isValid()
    v, f = plug.tessellate(0.035, 0.12)
    result = {"plug": [[p.toTuple() for p in v], f], "wire": list(route())}
    (ROOT / SNAPSHOT).write_text(json.dumps(result))
    return result


def check():
    """Check the actual preview jacket samples against the render meshes."""
    import bpy  # noqa: F401 - registers mathutils
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree

    scene = json.loads((ROOT / "assembly.json").read_text())["objects"]
    assert "Screw entry 1 M3x6" in scene, "Expected the adjustable M3 hatch"
    meshes = {
        name: part[1:] for name, part in scene.items() if name != "USB power plug"
    }
    for filename in ("purchased.json", "cooler.json"):
        meshes.update(json.loads((ROOT / filename).read_text()))
    lead = json.loads((ROOT / SNAPSHOT).read_text())
    assert lead["wire"] == [list(pt) for pt in route()]
    points = [Vector(pt) for pt in lead["wire"]]
    steps = [math.dist(p, q) for p, q in itertools.pairwise(points)]
    assert max(steps) < 0.21 and abs(sum(steps) - 209.7) < 0.01
    plug = BVHTree.FromPolygons(*lead["plug"], all_triangles=True)
    gaps = {}
    for name, (verts, faces) in meshes.items():
        tree = BVHTree.FromPolygons(verts, faces, all_triangles=True)
        contacts = plug.overlap(tree)
        if name == "Ports":
            # Only the mating plane at the Pi USB-C receptacle should touch.
            assert contacts and all(
                min(lead["plug"][0][i][2] for i in lead["plug"][1][face]) <= 26.201
                for face, _ in contacts
            )
        else:
            assert not contacts, name
        if name == "USB socket housing":
            assert tree.find_nearest(points[-1])[3] < 0.001
            continue
        gaps[name] = min(tree.find_nearest(p)[3] for p in points) - 2.5
    closest = min(gaps, key=gaps.get)
    print(
        f"Jacket {sum(steps):.2f} mm, nearest mesh {closest}, sampled gap {gaps[closest]:.2f} mm"
    )
    assert gaps[closest] > max(steps) / 2


if __name__ == "__main__":
    import sys

    if "--check" in sys.argv:
        check()
    else:
        build()
