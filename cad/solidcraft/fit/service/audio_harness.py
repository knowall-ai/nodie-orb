"""Nodie audio harness clearance envelopes. All coordinates in mm, before screen tilt."""

import json
from pathlib import Path
from depth import REAR_SHIFT

import cadquery as cq

from enclosure import block, pitch
from scene import mesh


def harness(hat=False):
    # Header top changes with the HAT stacking connector. Drop the loom
    # below the header to clear the fan and keep the USB-C bend free.
    dy = REAR_SHIFT
    base = 45.276 if hat else 30.246
    y = base + (5.85 if hat else 6.9)
    m = {}

    def box(name, x0, y0, z0, x1, y1, z1):
        m[name] = block(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0)

    def run(name, r, pts):
        # Quadratic tangencies. Adjacent corners share at most 90% of a leg.
        pts = [cq.Vector(*p) for p in pts]
        edges = []
        p = pts[0]
        for a, b, c in zip(pts, pts[1:], pts[2:]):
            ab, bc = b - a, c - b
            d = min(0.45 * ab.Length, 0.45 * bc.Length, 7)
            start, end = b - ab.normalized() * d, b + bc.normalized() * d
            edges.append(cq.Edge.makeLine(p, start))
            edges.append(cq.Edge.makeBezier([start, b, end]))
            p = end
        edges.append(cq.Edge.makeLine(p, pts[-1]))
        path = cq.Wire.assembleEdges(edges)
        ring = cq.Wire.makeCircle(r, pts[0], pts[1] - pts[0])
        s = cq.Solid.sweep(ring, [], path, True, False)
        assert s.isValid(), name
        m[name] = s

    box("GPIO socket", -31.4, base, -30.04, 19.4, base + 10, -24.96)
    box("GPIO fanout", -31.4, y - 1.85, -34.3, 19.4, y + 1.85, -30.04)
    box("Disconnect Pi", 30.5, 50 + dy, -24, 42.5, 59 + dy, -16)
    box("Disconnect rear", 30.5, 50 + dy, -16, 42.5, 59 + dy, -8)
    run(
        "Pi trunk",
        1.85,
        [
            (19.4, y, -32.35),
            (27, y, -32.35),
            (36.5, 54.5 + dy, -33),
            (36.5, 54.5 + dy, -24),
        ],
    )

    def rear(name, r, pts):
        run(name, r, [(x, y + dy, z) for x, y, z in pts])

    rear(
        "Amplifier input",
        1.5,
        [(34, 55, -8), (34, 62, -5.5), (29, 71, -5.5), (29, 76, -5.5)],
    )
    box("Amp solder row", 20.6, 76 + dy, -6.2, 37.2, 80.42 + dy, -4.72)
    rear(
        "Mic branch",
        1.45,
        [
            (39, 54, -8),
            (39, 54, 9),
            (28, 61, 24),
            (22, 67, 35),
            (20, 70, 46.8),
            (13, 77.5, 47.0),
            (6.95, 77.5, 47.0),
        ],
    )
    box("Mic solder row", -6.95, 72.1 + dy, 45.925, 6.95, 79 + dy, 47.05)
    rear(
        "Speaker pair",
        1.4,
        [
            (28.9, 74, 11),
            (28.9, 74, 17),
            (19, 69, 17),
            (14, 70, 8),
            (14, 70, -18),
            (16.9, 70, -24),
            (16.9, 70, -30),
        ],
    )
    return m


if __name__ == "__main__":
    import sys

    for hat in (False, True):
        tag = "hat" if hat else "pi"
        parts = harness(hat)
        Path(f"audio-{tag}.json").write_text(
            json.dumps({k: mesh(s) for k, s in parts.items()})
        )
        if "--step" in sys.argv:
            ass = cq.Assembly(name="Harness")
            for k, s in parts.items():
                ass.add(pitch(s), name=k)
            ass.export(f"audio-{tag}.step")
