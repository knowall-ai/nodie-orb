"""Check the machined passages, clamp access and nominal seals on the exported solids."""

import json
import math
from itertools import combinations
from pathlib import Path

import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Surface

from check import common
from enclosure import (
    CUP_INNER,
    CUP_OUTER,
    DESK_Z,
    DOME_R,
    DOME_Y,
    DUCT_Y,
    REAR_SHIFT,
    flat_cup,
    DUCT_RADIUS,
    FEET,
    GRILLE_ANGLE,
    GRILLE_RADIUS,
    GRILLE_SKIN,
    OUTLET,
    POST_X,
    POST_Y,
    THROAT_Z,
    TILT,
    WIRE_R,
    WIRE_XY,
    Z,
    grille_bore,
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
    assert len(centres) == 61
    axis = cq.Vector(OUTLET)
    axes = [
        a
        for r, a, b in cylinders(sleeve)
        if abs(r - GRILLE_RADIUS) < 0.001 and abs((a - b).dot(axis)) > 1
    ]
    assert len(axes) == len(centres)
    lengths = []
    for x, y in centres:
        c = cq.Vector(x, y, THROAT_Z)
        assert min((c - a).cross(axis).Length for a in axes) < 0.01
        # The curved grille is bounded by two concentric spherical faces.
        radial = c - cq.Vector(0, DOME_Y, 0)
        d = radial.dot(axis)
        offset2 = radial.dot(radial) - d**2
        lengths.append(
            math.sqrt(DOME_R**2 - offset2)
            - math.sqrt((DOME_R - GRILLE_SKIN) ** 2 - offset2)
        )
    assert min(lengths) >= GRILLE_SKIN - 1e-4 and max(lengths) < 2.3
    # Probe the full shared air volume and a continuous guard band on the
    # outside of the passage, from the gasket seat to the inside of the skin.
    skin = cq.Solid.makeSphere(DOME_R - GRILLE_SKIN, (0, DOME_Y, 0), angleDegrees1=-90)

    def passage(r):
        section = cq.Wire.makeCircle(r, (0, DUCT_Y, THROAT_Z), Z)
        body = cq.Solid.extrudeLinear(section, [], axis * 34).intersect(skin)
        neck = tube((0, DUCT_Y, THROAT_Z), r, -46.25 - THROAT_Z, Z)
        return neck.fuse(body)

    air = passage(DUCT_RADIUS - 0.01)
    assert common(air, sleeve) < 1e-4
    covers(sleeve, passage(DUCT_RADIUS + 1.5).cut(passage(DUCT_RADIUS + 0.01)))
    web = (
        min(
            math.hypot(x - u, (y - v) * math.cos(GRILLE_ANGLE))
            for (x, y), (u, v) in combinations(centres, 2)
        )
        - 2 * GRILLE_RADIUS
    )
    throat = min(
        DUCT_RADIUS - math.dist(p, (0, DUCT_Y)) - GRILLE_RADIUS / math.cos(GRILLE_ANGLE)
        for p in centres
    )
    assert web > 0.7 and throat > 0.15
    bores = cq.Compound.makeCompound([grille_bore(*p) for p in centres])
    assert common(bores, sleeve) < 1e-4
    # Measure the face normal directly in the installed STEP.
    fascia = pitch(pieces["Fascia"])
    face = max(
        (
            f
            for f in fascia.Faces()
            if f.geomType() == "PLANE" and f.normalAt().y < -0.99
        ),
        key=lambda f: f.Area(),
    )
    angle = math.degrees(math.asin(face.normalAt().z))
    assert abs(angle - 5) < 0.001
    feet = {"Foot " + code for code in FEET}
    assert {k for k in pieces if k.startswith("Foot ")} == feet
    assert min(v.z for v in pitch(sleeve).tessellate(0.025, 0.1)[0]) > DESK_Z + 1.49
    contacts = {}
    for k in sorted(feet):
        solid = pitch(pieces[k])
        assert abs(min(v.z for v in solid.tessellate(0.025, 0.1)[0]) - DESK_Z) < 0.001
        flats = [
            f
            for f in solid.Faces()
            if f.geomType() == "PLANE"
            and abs(f.Center().z - DESK_Z) < 0.001
            and f.normalAt().z < -0.999
        ]
        # The small islands in the recessed R markings also touch the desk.
        sole = max(flats, key=lambda f: f.Area())
        circle = max(
            (e for e in sole.Edges() if e.geomType() == "CIRCLE"),
            key=lambda e: e.radius(),
        )
        centre = circle.arcCenter()
        diameter = 2 * circle.radius()
        x, y, _ = FEET[k.split()[1]]
        assert abs(diameter - 15) < 0.001
        assert abs(centre.x - x) < 0.001 and abs(centre.y - y) < 0.001
        contacts[k] = {
            "width_mm": round(diameter, 2),
            "depth_mm": round(diameter, 2),
            "area_mm2": round(sum(f.Area() for f in flats), 2),
            "centre_mm": [round(q, 2) for q in centre.toTuple()],
        }
    # Sample the outer edge of each bore at the actual exterior in the STEP.
    # All exits lie on the revolved skin. Check their lowest points by
    # sampling the trimmed curved faces for desk clearance.
    rims = []
    centre = cq.Vector(0, DOME_Y, 0)
    for face in sleeve.Faces():
        if face.geomType() != "CYLINDER":
            continue

        cylinder = BRepAdaptor_Surface(face.wrapped).Cylinder()
        if (
            abs(cylinder.Radius() - GRILLE_RADIUS) > 0.001
            or abs(cylinder.Axis().Direction().Z()) < 0.8
        ):
            continue
        if face.Center().z < -51:
            # Each trimmed hole must run between the actual STEP skin faces.
            radii = [(v.Center() - centre).Length for v in face.Vertices()]
            assert abs(min(radii) - (DOME_R - GRILLE_SKIN)) < 0.001, radii
            assert abs(max(radii) - DOME_R) < 0.001, radii
            rims.append(
                min(v.z for v in pitch(face).tessellate(0.01, 0.08)[0]) - DESK_Z
            )

    assert len(rims) == len(centres) and min(rims) > 1, rims
    cup = pieces["Speaker chamber"]
    seat = pieces["Audio hatch"]
    gasket = pieces["Chamber gasket"]
    plug = pieces["Wire seal"]

    # Full annular seat, compressed gasket, cup wall and closed roof.
    def band(z, h):
        return ring((0, DUCT_Y, z), Z, CUP_OUTER - 0.01, CUP_INNER + 0.01, h)

    # The faceted baffle roof must retain the full duct and sealing face.
    assert common(seat, tube((0, DUCT_Y, -45.5), DUCT_RADIUS, 3.5, Z)) < 1e-5
    covers(seat, ring((0, DUCT_Y, -42.2), Z, 19.94, 17.01, 0.2))
    covers(seat, band(-42.2, 0.2))
    covers(gasket, band(-42, 0.8))
    # The cup has a D-shaped section with a sloped transition at the rim.
    # Probe its complete closed skin, including the new flat and plugged roof.
    from enclosure import NZ

    shell = tube((0, 67, -11), CUP_OUTER, 30.2, NZ).cut(
        tube((0, 67, -14), CUP_INNER, 28, NZ)
    )
    covers(cup.fuse(plug), flat_cup(shell).translate((0, REAR_SHIFT, 0)))
    covers(pieces["Driver gasket"], ring((0, DUCT_Y, -42), Z, 19.94, 17.01, 1))
    covers(pieces["Duct seal"], ring((0, DUCT_Y, -46.25), Z, 17.99, 16.01, 0.75))
    # Driver access with hatch removed. Include amp and the terminal allowance.
    from enclosure import block

    tools = cq.Compound.makeCompound(
        [tube((x, POST_Y + REAR_SHIFT, -9.19), 2.5, 70, Z) for x in [-POST_X, POST_X]]
    )
    keepouts = [placed("amp"), block(24.9, 69.4 + REAR_SHIFT, 4, 8, 10, 7)]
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
        wire = tube((WIRE_XY[0] + dx, WIRE_XY[1] + REAR_SHIFT, -15), 0.75, 6, Z)
        assert common(wire, cup) < 1e-5
    return {
        "shared_inlet_mm": DUCT_RADIUS * 2,
        "common_passage_clear": True,
        "continuous_side_band_checked_mm": 1.5,
        "radial_grille_thickness_mm": GRILLE_SKIN,
        "through_bores": len(centres),
        "bore_axis_length_range_mm": [round(f(lengths), 3) for f in (min, max)],
        "hole_diameter_mm": GRILLE_RADIUS * 2,
        "open_area_mm2": round(len(centres) * math.pi * GRILLE_RADIUS**2, 2),
        "screen_back_tilt_deg": round(angle, 3),
        "grille_axis_deg_from_vertical": round(math.degrees(GRILLE_ANGLE) - TILT, 2),
        "minimum_outlet_desk_gap_mm": round(min(rims), 3),
        "desk_contacts": contacts,
        "minimum_web_mm": round(web, 3),
        "minimum_throat_edge_mm": round(throat, 3),
        "screwdriver_clear_diameter_mm": 5,
        "feedthrough_mm": WIRE_R * 2,
        "chamber_contact_bands_complete": True,
    }


if __name__ == "__main__":
    result = {}
    for edition in ("access",):
        result[edition] = verify(edition)
        print(edition, result[edition], flush=True)
    Path("acoustic-check.json").write_text(json.dumps(result, indent=2) + "\n")
