"""Check straight heat-set tool access to the loose printed parts in Option A."""

import json
from collections import Counter
from itertools import pairwise
from pathlib import Path

import cadquery as cq

from acoustic_check import covers
from assembly_check import check as approaches
from check import common, overlap
from enclosure import pitch, ring, tube
from fasteners import audit, cylinders
from vendor import bounds, placed

HERE = Path(__file__).resolve().parent
# Family -> printed part, thread, quantity
MOUNTS = {
    "rim": ("Fascia", 2, 4),
    "side": ("Clamp", 3, 4),
    "hatch": ("Sleeve", 3, 4),
    "foot": ("Sleeve", 3, 4),
    "cover": ("Sleeve", 2, 2),
    "bridge": ("Audio hatch", 3, 2),
    "mic": ("Audio hatch", 2, 2),
    "amp": ("Audio hatch", 2, 2),
    "mems": ("MEMS saddle", 2, 2),
}
# Each pair gives distance from the press face and outside diameter in mm.
# Assumed clearance gauges, not dimensions of a specific soldering iron.
PROFILES = {
    "long": [(5, 7), (15, 16), (65, 32)],
    "short": [(5, 7), (15, 12), (55, 28)],
}
TOLERANCE = 0.0001


def approach(insert, screw):
    """Find the insert end facing the screw, and the axis pointing outwards."""
    radius, a, b = min(cylinders(insert), key=lambda row: row[0])
    if (screw.Center() - a).Length > (screw.Center() - b).Length:
        a, b = b, a
    return a, (a - b).normalized(), round(2 * (radius - 0.03), 3)


def check():
    pieces = {
        n.split("/")[-1]: s.moved(loc)
        for s, n, loc, _ in cq.Assembly.load(str(HERE / "Nodie-A.step"))
    }
    rows = []
    for key, insert in pieces.items():
        if not key.startswith("Insert "):
            continue
        tag = key.removeprefix("Insert ")
        family = tag.split()[0]
        part, thread, _ = MOUNTS[family]
        host = pieces[part]
        [screw] = [s for n, s in pieces.items() if n.startswith(f"Screw {tag} M")]
        face, axis, nominal = approach(insert, screw)
        assert nominal == thread
        radius, start, end = max(cylinders(insert), key=lambda row: row[0])
        length = {2: 3, 3: 5}[thread]
        assert abs((end - start).Length - length) < 0.001
        assert abs(radius - {2: 1.59, 3: 2.09}[thread]) < 0.001
        if family == "bridge":
            # Check both full-height boss walls, pilots, clearance holes and
            # the bearing area under each 5.8 mm low-profile screw head.
            cup = pieces["Speaker chamber"]
            covers(host, ring(face, -axis, 3.4, 2.1, 5))
            covers(cup, ring(face, axis, 2.9, 1.7, 3))
            assert common(tube(face, 2.1, 5, -axis), host) < TOLERANCE
            assert common(tube(face, 1.7, 3, axis), cup) < TOLERANCE
            for solid in (host, cup, insert):
                assert common(screw, solid) < TOLERANCE
        # No approach can start inside the surrounding plastic. Skip only
        # the coincident seating face. Diameters increase away from the tip,
        # so the final position also covers the incoming stroke through the part.
        tip = 4 if thread == 2 else 5
        obstacles = {}
        cache = {}
        for label, steps in PROFILES.items():
            profile = [(0, tip), *steps, (200, 0)]
            hits = []
            for (start, diameter), (end, _) in pairwise(profile):
                z = start or 0.01
                k = z, end, diameter
                if k not in cache:
                    tool = tube(face + axis * z, diameter / 2, end - z, axis)
                    cache[k] = (
                        common(host, tool) if overlap(bounds(host), bounds(tool)) else 0
                    )
                if cache[k] > TOLERANCE:
                    hits.append(
                        {
                            "from_mm": start,
                            "diameter_mm": diameter,
                            "overlap_mm3": round(cache[k], 4),
                        }
                    )
            if hits:
                obstacles[label] = hits
        print(tag, obstacles, flush=True)
        rows.append(
            {
                "insert": tag,
                "host": part,
                "thread": f"M{thread}",
                "tip_diameter_mm": tip,
                "collisions": obstacles,
            }
        )
    assert Counter(r["insert"].split()[0] for r in rows) == Counter(
        {k: v[2] for k, v in MOUNTS.items()}
    )
    step = HERE / "Nodie-A.step"
    fasteners = audit("A", pitch(placed("screen")), step=step)
    assert fasteners["minimum_axial_overlap_mm"]["bridge"] == 5
    drivers = approaches("A", step=step)
    assert (
        drivers["screw_approaches"] == 36 and not drivers["conflicts_in_staged_order"]
    )
    result = {
        "fasteners": fasteners,
        "driver_check": drivers,
        "speaker_post_wall_mm": 1.3,
        "assembly": "Nodie-A.step",
        "profiles_offset_diameter_mm": PROFILES,
        "clear_count": {
            k: sum(k not in row["collisions"] for row in rows) for k in PROFILES
        },
        "inserts": rows,
    }
    print(result["clear_count"])
    assert result["clear_count"]["long"] == len(rows)
    (HERE / "insert-access.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    check()
