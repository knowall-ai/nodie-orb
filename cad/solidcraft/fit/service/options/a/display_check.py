"""Check the display overlay surfaces in the uncut Option A render cache."""

import json
from pathlib import Path

import bpy  # noqa: F401 -- initialise Blender mathutils
from mathutils.bvhtree import BVHTree


def load(name):
    return json.loads((Path("/tmp/ndfit/option-a") / (name + ".json")).read_text())


def surface(mesh):
    return BVHTree.FromPolygons(*mesh, all_triangles=True)


def check(key):
    bodies = {
        k: v[1:]
        for k, v in load("assembly")["objects"].items()
        if k != "Cooler space" and not (key == "hat" and k.startswith("Screw board"))
    }
    bodies.update(load("purchased"))
    bodies.update(load("cooler"))
    if key == "hat":
        bodies.update(load("hat-visual")["hat"])
    usb = load("preview-lead")
    bodies["USB power plug"] = usb["plug"]
    wires = load("display-" + key)
    bodies["GPIO socket"] = wires.pop("GPIO socket")
    tails = wires.pop("tails and insulation")
    # The wire ends touch the tail block. Test the ribbon against it.
    bodies["tails"] = tails
    failures = []
    for name, mesh in wires.items():
        tree = surface(mesh)
        for target, part in bodies.items():
            if target == "tails" and name != "22-pin DSI":
                continue
            hits = tree.overlap(surface(part))
            if hits:
                failures.append(
                    (name, target, len(hits), mesh[0][mesh[1][hits[0][0]][0]])
                )
        distance = min(tree.find_nearest(p)[3] for p in usb["wire"])
        print(key, name, "USB sampled centreline distance", round(distance, 2))
        assert distance > 2.6
        bodies[name] = mesh
    print(key, failures, flush=True)
    return failures


if __name__ == "__main__":
    failures = check("pi") + check("hat")
    assert not failures
