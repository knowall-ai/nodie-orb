"""Generate local visualisation meshes, including unmodified supplier geometry."""

import json
import cadquery as cq
from vendor import CACHE, placed, FILES
from enclosure import tube, ring, Y


def mesh(s):
    v, t = s.tessellate(0.035, 0.16)
    return [[tuple(round(c, 5) for c in p.toTuple()) for p in v], t]


def library():
    out = {}
    for name in FILES:
        shape = placed(name)
        if name == "pi":
            bins = {k: [] for k in ("Board", "Ports", "Chip", "Gold", "Pads")}
            boxes = json.load(open(CACHE / "pi.json"))
            for i, (s, b) in enumerate(zip(shape.Solids(), boxes)):
                w = max(b[j + 3] - b[j] for j in range(3))
                if w < 1:
                    continue
                k = (
                    "Board"
                    if w > 65
                    else "Gold"
                    if 1342 <= i <= 1381
                    else "Ports"
                    if w > 7 and (i in (1940, 1601, 1339, 1340, 2681) or b[2] > 16)
                    else "Chip"
                    if w > 4
                    else "Pads"
                )
                bins[k].append(s)
            for k, solids in bins.items():
                if solids:
                    out[k] = mesh(cq.Compound.makeCompound(solids))
        else:
            out[name] = mesh(shape)
        print(name, len(out), flush=True)
    out["Active pixels"] = mesh(tube((0, 0.91, 0), 50.76, 0.07))
    out["Voice ring"] = mesh(ring((0, 0.79, 0), Y, 49, 48.375, 0.1))
    out["Progress arc"] = mesh(
        ring((0, 0.68, 0), Y, 47.75, 46.25, 0.1).intersect(
            cq.Workplane("XZ")
            .polyline([(0, 0), (-18, -49), (18, -49)])
            .close()
            .extrude(-2)
            .val()
        )
    )
    (CACHE / "purchased.json").write_text(json.dumps(out, separators=(",", ":")))


if __name__ == "__main__":
    library()
