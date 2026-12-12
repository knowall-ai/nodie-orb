"""Check the machined passages, clamp access and nominal seals on the exported solids."""

import json
import math
from itertools import combinations
from pathlib import Path

import cadquery as cq

from check import common
from enclosure import (
    CUP_INNER,
    CUP_OUTER,
    GRILLE_RADIUS,
    POST_X,
    POST_Y,
    TILT,
    WIRE_R,
    WIRE_XY,
    Z,
    grille_centres,
    pitch,
    ring,
    tube,
)
from fasteners import cylinders
from vendor import placed


def covers(shape, target):
    # A missing section of the test band (including a disconnected seam) fails.
    missing = sum(abs(s.Volume()) for s in target.cut(shape).Solids())
    assert missing < 1e-4, missing


def verify(edition):
    asm = cq.Assembly.load(f"Nodie-B-{edition}.step")
    pieces = {name.split("/")[-1]: pitch(s.moved(loc), TILT) for s, name, loc, _ in asm}
    sleeve = pieces["Sleeve"]
    centres = list(grille_centres())
    assert len(centres) == 24
    holes = [
        (a.x, a.y)
        for r, a, b in cylinders(sleeve)
        if abs(r - GRILLE_RADIUS) < 0.001 and max(a.z, b.z) < -52 and abs(a.z - b.z) > 1
    ]
    for p in centres:
        assert min(math.dist(p, h) for h in holes) < 0.01, p
    web = min(math.dist(a, b) for a, b in combinations(centres, 2)) - 2 * GRILLE_RADIUS
    throat = min(16 - math.dist(p, (0, 67)) - GRILLE_RADIUS for p in centres)
    assert web > 0.85 and throat > 0.15
    # Probe every complete bore from inside the duct past the outside of the foot.
    bores = cq.Compound.makeCompound(
        [tube((*p, -80), GRILLE_RADIUS, 31, Z) for p in centres]
    )
    assert common(bores, sleeve) < 1e-4
    gap = bores.distance(pieces["Foot 3"])
    assert gap > 0.5, gap
    cup = pieces["Speaker chamber"]
    seat = pieces["Audio hatch"]
    gasket = pieces["Chamber gasket"]
    plug = pieces["Wire seal"]

    # Full annular seat, compressed gasket, cup wall and closed roof.
    def band(z, h):
        return ring((0, 67, z), Z, CUP_OUTER - 0.01, CUP_INNER + 0.01, h)

    covers(seat, band(-42.2, 0.2))
    covers(gasket, band(-42, 0.8))
    covers(cup, band(-41.2, 27.2))
    covers(cup.fuse(plug), tube((0, 67, -14), CUP_OUTER - 0.01, 3, Z))
    covers(pieces["Driver gasket"], ring((0, 67, -42), Z, 19.94, 17.01, 1))
    covers(pieces["Duct seal"], ring((0, 67, -46.25), Z, 17.99, 16.01, 0.75))
    # Driver access with hatch removed. Include amp and the terminal allowance.
    from enclosure import block

    tools = cq.Compound.makeCompound(
        [tube((x, POST_Y, -9.19), 2.5, 70, Z) for x in [-POST_X, POST_X]]
    )
    keepouts = [placed("amp"), block(24.9, 69.4, 4, 8, 10, 7)]
    keepouts.extend(
        v
        for k, v in pieces.items()
        if k.startswith(
            ("Cable", "Screw amp", "Audio hatch", "Mic", "MEMS", "Speaker chamber")
        )
    )
    assert all(common(tools, s) < 1e-5 for s in keepouts)
    # Two insulated Ø1.5 leads through the bare lid before sealing.
    for dx in [-0.85, 0.85]:
        wire = tube((WIRE_XY[0] + dx, WIRE_XY[1], -15), 0.75, 6, Z)
        assert common(wire, cup) < 1e-5
    return {
        "through_bores": len(centres),
        "hole_diameter_mm": GRILLE_RADIUS * 2,
        "open_area_mm2": round(len(centres) * math.pi * GRILLE_RADIUS**2, 2),
        "minimum_foot_gap_mm": round(gap, 3),
        "minimum_web_mm": round(web, 3),
        "minimum_throat_edge_mm": round(throat, 3),
        "screwdriver_clear_diameter_mm": 5,
        "feedthrough_mm": WIRE_R * 2,
        "chamber_contact_bands_complete": True,
    }


if __name__ == "__main__":
    result = {}
    for edition in ("service", "access"):
        result[edition] = verify(edition)
        print(edition, result[edition], flush=True)
    Path("acoustic-check.json").write_text(json.dumps(result, indent=2) + "\n")
