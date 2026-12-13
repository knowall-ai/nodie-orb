"""Pair each screw with one metal thread in the exported Design B assemblies."""

import json
from collections import Counter
from pathlib import Path

import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface

from enclosure import ENTRY_HEAD_H, pitch
from vendor import placed


def cylinders(shape):
    for face in shape.Faces():
        if face.geomType() != "CYLINDER":
            continue
        surface = BRepAdaptor_Surface(face.wrapped).Cylinder()
        axis = surface.Axis()
        d = cq.Vector(axis.Direction().Coord())
        origin = cq.Vector(axis.Location().Coord())
        ends = [(v.Center() - origin).dot(d) for v in face.Vertices()]
        yield round(surface.Radius(), 4), origin + d * min(ends), origin + d * max(ends)


def audit(edition, display, *, step=None):
    model = cq.Assembly.load(str(step) if step else f"Nodie-B-{edition}.step")
    threads, screws = {}, {}
    # The supplier's STEP splits the inside of each standoff into two faces.
    for radius, a, b in cylinders(display):
        size = {1.05: 2.5, 1.75: 4}.get(radius)
        if size and (b - a).Length > 2:
            key = "Post " + str(tuple(round(v, 3) for v in ((a + b) * 0.5).toTuple()))
            threads[key] = size, a, b
    assert len(threads) == 8
    for shape, path, loc, _ in model:
        name = path.split("/")[-1]
        if name.startswith(("Insert ", "Thread ")):
            # The simplified CAD bores use 0.03 mm radial clearance.
            r, a, b = min(cylinders(shape.moved(loc)), key=lambda c: c[0])
            threads[name] = round((r - 0.03) * 2, 3), a, b
        if name.startswith("Screw "):
            size, length = map(float, name.split(" M")[-1].split("x"))
            # Countersunk fasteners are measured overall, including the head.
            if name.startswith("Screw entry "):
                length -= ENTRY_HEAD_H
            # Only the shank has this length and radius.
            [(a, b)] = [
                (a, b)
                for r, a, b in cylinders(shape.moved(loc))
                if abs(r - size / 2 + 0.04) < 0.001
                and abs((b - a).Length - length) < 0.001
            ]
            screws[name] = size, a, b

    counts, engagement = Counter(), {}
    for name, (size, start, end) in screws.items():
        axis = (end - start).normalized()
        matches = {}
        for key, (thread, a, b) in threads.items():
            if (
                size != thread
                or max((p - start).cross(axis).Length for p in (a, b)) > 0.01
            ):
                continue
            lo, hi = sorted((p - start).dot(axis) for p in (a, b))
            overlap = min(hi, (end - start).Length) - max(lo, 0)
            if overlap > 0:
                matches[key] = round(overlap, 3)
        assert len(matches) == 1, (name, matches)
        key, depth = next(iter(matches.items()))
        del threads[key]
        counts[
            "Socket M3 envelope"
            if key.startswith("Thread ")
            else f"{key.split()[0]} M{size:g}"
        ] += 1
        family = name.split()[1]
        engagement[family] = min(depth, engagement.get(family, depth))
    assert not threads, threads
    assert len(screws) == 36
    return {
        "screws": len(screws),
        "receivers": dict(sorted(counts.items())),
        "minimum_axial_overlap_mm": engagement,
    }


if __name__ == "__main__":
    screen = pitch(placed("screen"))
    result = {edition: audit(edition, screen) for edition in ("access",)}
    Path("fasteners.json").write_text(json.dumps(result, indent=2) + "\n")
