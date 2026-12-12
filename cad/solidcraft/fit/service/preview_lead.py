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


def route():
    """Side exit, two reversing bends and a tangential approach to the socket."""
    r, drop = 15, 12
    depth = 28.84 + math.sqrt((2 * r) ** 2 - drop**2)
    h = 36.2 - drop
    radius = (h + 4) / 2
    # Assume the 250 mm includes 17.3 and 23 mm of moulded ends.
    straight = 250 - 17.3 - 23 - math.pi * (r + radius + 7) - (73.5 - depth - 14)
    turn = (straight - 48) / 2
    for i in range(161):
        yield (-10 + (turn + 10) * i / 160, 28.84, 36.2)
    for i in range(1, 251):
        a = math.pi * i / 250
        f = (1 - math.cos(a)) / 2
        yield (turn + r * math.sin(a), 28.84 + (depth - 28.84) * f, 36.2 - drop * f)
    for i in range(1, 301):
        yield (turn - (turn + 38) * i / 300, depth, h)
    for i in range(1, 251):
        a = math.pi * i / 250
        yield (-38 - radius * math.sin(a), depth, h - radius * (1 - math.cos(a)))
    for i in range(1, 121):
        a = math.pi * i / 240
        yield (-38 + 14 * math.sin(a), depth + 14 * (1 - math.cos(a)), -4)
    for i in range(1, 21):
        yield (-24, depth + 14 + (73.5 - depth - 14) * i / 20, -4)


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
