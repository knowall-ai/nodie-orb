"""Measure the pins and receiver bores in the exported, tilted STEP assembly."""

import json
import math
from pathlib import Path

import cadquery as cq

from enclosure import DESK_Z, FEET, SEAT_HEIGHT
from fasteners import cylinders


def pattern(solid, x, y, radii, height):
    pins = []
    for radius, a, b in cylinders(solid):
        lo, hi = sorted([a.z, b.z])
        if radius not in radii or abs(lo - DESK_Z - SEAT_HEIGHT) > 0.001:
            continue
        if math.hypot(a.x - x, a.y - y) > 6:
            continue
        assert abs(hi - lo - height) < 0.001
        pins.append((radius, a.x - x, a.y - y))
    assert sorted(p[0] for p in pins) == sorted(radii), pins
    return sorted(pins, reverse=True)


def spacing(pair):
    return math.dist(pair[0][1:], pair[1][1:])


def verify():
    model = cq.Assembly.load("Nodie-B-access.step")
    parts = {name.split("/")[-1]: s.moved(loc) for s, name, loc, _ in model}
    sockets, pins = {}, {}
    for key, (x, y, _) in FEET.items():
        pins[key] = pattern(parts["Foot " + key], x, y, (1.65, 1.15), 1.9)
        sockets[key] = pattern(parts["Sleeve"], x, y, (1.90, 1.40), 2.8)
        screw = parts[f"Screw foot {key} M3x10"]
        assert abs(screw.BoundingBox().zmin - DESK_Z - 0.7) < 0.001
    results = {}
    for key, pair in pins.items():
        fits = []
        for seat, holes in sockets.items():
            # The large pin cannot enter the small hole. Even arbitrary rotation
            # and translation preserve the distance between the two pin axes.
            assert pair[0][0] > holes[1][0]
            clearance = sum(h[0] - p[0] for h, p in zip(holes, pair))
            if abs(spacing(pair) - spacing(holes)) <= clearance:
                assert all(math.dist(h[1:], p[1:]) < 0.001 for h, p in zip(holes, pair))
                fits.append(seat)
        assert fits == [key], (key, fits)
        results[key] = dict(pin_spacing_mm=round(spacing(pair), 3), fits=fits)
    return results


if __name__ == "__main__":
    result = verify()
    print(result)
    Path("foot-check.json").write_text(json.dumps(result, indent=2) + "\n")
