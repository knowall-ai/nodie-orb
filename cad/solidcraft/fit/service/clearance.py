"""Measure proposed jacket against final meshes. Run with the bpy environment."""

import json
import math
import bpy  # noqa: F401 - registers mathutils in the standalone Python package
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path


def side_exit(z):
    """Illustrative side exit pointing inboard (+X), independent of either vendor."""
    # The first half-turn moves 28 mm towards the hatch and drops in Z.
    # Keep its radius at 15 mm. Both subsequent quarter-turns use 14 mm.
    drop = math.sqrt(15**2 - 14**2)
    for i in range(251):
        t = i * math.pi / 250
        f = 1 - math.cos(t)
        yield (-10 + 15 * math.sin(t), 28.84 + 14 * f, z - drop * f)
    h = z - 2 * drop
    for i in range(1, 121):
        t = i * math.pi / 240
        yield (-10 - 14 * math.sin(t), 56.84, h - 14 * (1 - math.cos(t)))
    for i in range(1, 61):
        yield (-24, 56.84, h - 14 + (24 - h) * i / 60)
    for i in range(1, 121):
        t = i * math.pi / 240
        yield (-24, 56.84 + 14 * (1 - math.cos(t)), 10 - 14 * math.sin(t))
    for i in range(1, 15):
        yield (-24, 70.84 + 2.66 * i / 14, -4)


folder = Path("/tmp/ndfit/access")
a = json.loads((folder / "assembly.json").read_text())
purchased = json.loads((folder / "purchased.json").read_text())
objects = {k: v[1:] for k, v in a["objects"].items()}
objects.update(purchased)
pts = [Vector(p) for p in a["wire"]]
trials = {z: [Vector(p) for p in side_exit(z)] for z in (36.2, 39.2, 42.2)}
assert all((path[-1] - pts[-1]).length < 1e-4 for path in trials.values())
trial_gaps = {z: {} for z in trials}
result = {}
for name, (v, t) in objects.items():
    if name in ("USB power plug", "USB socket housing"):
        continue
    bvh = BVHTree.FromPolygons(v, t, all_triangles=True)
    distance = min(bvh.find_nearest(pt)[3] for pt in pts) - 2.5
    result[name] = round(distance, 3)
    for z, path in trials.items():
        trial_gaps[z][name] = round(min(bvh.find_nearest(p)[3] for p in path) - 2.5, 3)
print(sorted(result.items(), key=lambda s: s[1])[:10])
Path("access-lead-check.json").write_text(
    json.dumps(
        dict(
            sampled_gaps_mm=dict(sorted(result.items(), key=lambda s: s[1])[:14]),
            samples=len(pts),
            diameter_mm=5,
            length_mm=round(sum((q - p).length for p, q in zip(pts, pts[1:])), 2),
            maximum_spacing=round(max((q - p).length for p, q in zip(pts, pts[1:])), 3),
            generic_right_angle={
                "scope": "5 mm jacket only, starting 17.3 mm inboard of Pi socket centre. No supplier connectors, service slack or bend limit verified.",
                "trials": [
                    {
                        "exit_z_mm": z,
                        "flexible_length_mm": round(
                            sum((q - p).length for p, q in zip(path, path[1:])), 2
                        ),
                        "nearest": min(trial_gaps[z], key=trial_gaps[z].get),
                        "sampled_gap_mm": min(trial_gaps[z].values()),
                    }
                    for z, path in trials.items()
                ],
            },
        ),
        indent=2,
    )
    + "\n"
)
assert min(result.values()) > 0.15
