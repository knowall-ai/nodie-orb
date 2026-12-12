"""Flush service cover. Dimensions use the unpitched screen frame in mm."""

import cadquery as cq

from enclosure import SLOPE, X, block, bolt, put, socket, tube

SEAT = 54.5
GAP = 0.35
SCREW_Y = 37.5
SCREW_Z = (-36.5, 30.5)
INWARD = (-1, 0, 0)


def window(gap=0):
    # A positive gap offsets all four edges and the arcs, keeping their centres.
    rect = block(SEAT, 21 + gap, -41.5 + gap, 25, 28 - 2 * gap, 77 - 2 * gap)
    return cq.Workplane().newObject([rect]).edges("|X").fillet(7.5 - gap).val()


def fit_cover(wall, exterior):
    # Short ledges grow from the rear of the opening in the print direction.
    # Their front ends stop behind the clamp ears. Leave the entire connector
    # corridor between them clear. The outer skin and lid share one surface.
    for z in SCREW_Z:
        # Grow inwards at 60° from the bed, reaching full depth 4.5 mm
        # before the insert centre. Keep the seating face at X54.5.
        start = SCREW_Y + 4.5
        pad = (
            cq.Workplane("XY", origin=(0, 0, z - 4.5))
            .polyline([
                (49.2, 32.5), (74.2, 32.5), (74.2, start + 16 * SLOPE),
                (65.2, start + 16 * SLOPE), (49.2, start),
            ])
            .close().extrude(9).val().intersect(exterior)
        )
        wall = wall.fuse(pad)
    wall = wall.cut(window()).clean()
    cover = exterior.intersect(window(GAP))
    for i, z in enumerate(SCREW_Z):
        tag = f"cover {i}"
        wall = socket(wall, tag, (SEAT, SCREW_Y, z), INWARD, 2, "case", 4)
        shoulder = (SEAT + 3, SCREW_Y, z)
        cover = cover.cut(
            tube((SEAT - 1, SCREW_Y, z), 1.2, 6, X),
            tube(shoulder, 2.3, 20, X),
        )
        bolt(tag, shoulder, INWARD, 2, 6, "cover")
    put("Port cover", cover, "cover")
    return wall.clean()
