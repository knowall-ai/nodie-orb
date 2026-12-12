"""Measure proposed jacket against final meshes. Run with the bpy environment."""

import itertools
import json
from pathlib import Path

import bpy  # noqa: F401 - registers mathutils in the standalone Python package
from mathutils import Vector
from mathutils.bvhtree import BVHTree

folder = Path("/tmp/ndfit/access")
a = json.loads((folder / "assembly.json").read_text())
purchased = json.loads((folder / "purchased.json").read_text())
objects = {k: v[1:] for k, v in a["objects"].items()}
objects.update(purchased)
pts = [Vector(p) for p in a["wire"]]
result = {}
for name, (v, t) in objects.items():
    if name in ("USB power plug", "USB socket housing"):
        continue
    bvh = BVHTree.FromPolygons(v, t, all_triangles=True)
    distance = min(bvh.find_nearest(pt)[3] for pt in pts) - 2.5
    result[name] = round(distance, 3)
print(sorted(result.items(), key=lambda s: s[1])[:10])
Path("access-lead-check.json").write_text(
    json.dumps(
        {
            "sampled_gaps_mm": dict(sorted(result.items(), key=lambda s: s[1])[:14]),
            "samples": len(pts),
            "diameter_mm": 5,
            "length_mm": round(
                sum((q - p).length for p, q in itertools.pairwise(pts)), 2
            ),
            "maximum_spacing": round(
                max((q - p).length for p, q in itertools.pairwise(pts)), 3
            ),
            "scope": "Illustrative CAB0909 jacket with centred socket. Test actual bends, service slack and mouldings.",
        },
        indent=2,
    )
    + "\n"
)
assert min(result.values()) > 0.15
