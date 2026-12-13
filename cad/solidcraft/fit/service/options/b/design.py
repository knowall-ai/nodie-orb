"""Rear service hatch with front-facing transducers. Work in the level frame."""

from pathlib import Path

import cadquery as cq

from enclosure import (
    CUP_INNER,
    CUP_OUTER,
    OR,
    POST_X,
    TILT,
    WIRE_R,
    X,
    Y,
    Z,
    block,
    pitch,
    ring,
    tube,
)
from option_export import save

HERE = Path(__file__).resolve().parent
CAP = 98.5
SZ, MZ = -29.25, 42.6
SY, MY = CAP - 27, 81.5
CLAMP = SY - 4
DUCT_LAND = CLAMP + 0.30 - 0.75
MIC_LAND = MY - 0.07 - 1.87
FRONT = 56.25


def speaker(s):
    return s.translate((0, -75, 41)).rotate(OR, X, -90).translate((0, SY, SZ))


def mic(s):
    return s.translate((0, -75.5, -45.85)).rotate(OR, X, 90).translate((0, MY, MZ))


def hatch(p):
    # Remove original shelf and saddle rails at the backplate datum.
    cap = (
        p["Audio hatch"]
        .cut(
            block(-31, 43, -55, 62, CAP - 43, 48), block(-17, 60, 32, 34, CAP - 60, 13)
        )
        .clean()
    )
    for k in list(p):
        if k == "MEMS saddle" or " mic " in k:
            del p[k]
        elif " mems " in k:
            p[k] = mic(p[k])
        elif " bridge " in k:
            p[k] = (
                p[k].translate((0, -74, 11)).rotate(OR, X, 90).translate((0, CLAMP, SZ))
            )
        elif k in ("Magnet pad", "Chamber gasket", "Driver gasket"):
            p[k] = speaker(p[k])

    # Cup grows from the inside face. Plug the short diagonal wire exit after routing.
    start = SY - 0.20
    cup = ring((0, start, SZ), Y, CUP_OUTER, CUP_INNER, CAP - start)
    hole = tube((0, 86, SZ), WIRE_R, 28, (0.8, 0, 0.6))
    p["Wire seal"] = cup.intersect(hole)
    cap = cap.fuse(cup.cut(hole))
    # Positive stops for the annular retainer are 0.8 mm proud of the cup.
    stop = CLAMP + 3
    clamp = ring((0, CLAMP, SZ), Y, CUP_OUTER, 15.5, 3)
    for side in (-1, 1):
        x = side * POST_X
        boss = tube((x, stop, SZ), 3.5, CAP - stop)
        web = block(
            21 if side > 0 else -POST_X, start, SZ - 3, POST_X - 21, CAP - start, 6
        )
        cap = cap.fuse(boss, web).cut(
            tube((x, stop - 0.1, SZ), 1.9, 4.1), tube((x, stop - 0.1, SZ), 1.4, 6.1)
        )
        ear = block(19 if side > 0 else -POST_X, CLAMP, SZ - 3, POST_X - 19, 3, 6)
        clamp = clamp.fuse(ear, tube((x, CLAMP, SZ), 3.5, 3)).cut(
            tube((x, CLAMP - 0.1, SZ), 1.4, 3.2)
        )
        mx, mz = side * 5.715, MZ - 2.3385
        seat = MY + 1.57
        cap = cap.fuse(tube((mx, seat, mz), 2.46, CAP - seat)).cut(
            tube((mx, seat - 0.1, mz), 1.6, 3.1), tube((mx, seat - 0.1, mz), 1.15, 5.1)
        )
    clamp = clamp.cut(ring((0, CLAMP - 0.1, SZ), Y, 18.2, 15.8, 0.4))
    p["Speaker chamber"] = clamp.clean()
    p["Audio hatch"] = cap.clean()
    p["Duct seal"] = ring((0, DUCT_LAND, SZ), Y, 18, 16, 0.75)
    p["MEMS seal"] = ring((0, MIC_LAND, MZ), Y, 3.2, 2.3, 1.87)


def sleeve(s):
    # Reuse the oblique passage below the swept hatch cylinder. Bridge across
    # the old inlet, then machine the new elbow above the perforated dome.
    cover = block(-18, 57.1, -54, 36, 38, 7.75)
    trim = tube((0, DUCT_LAND, 0), 52, 31).intersect(block(-20, 66, -55, 40, 32, 10))
    s = s.fuse(cover).cut(trim)
    h = DUCT_LAND - FRONT
    face = tube((0, FRONT, SZ), 19.75, h)
    throat = block(-17, FRONT, -55, 34, h, 55 + SZ)
    s = s.fuse(face, throat).cut(
        tube((0, FRONT + 1.5, SZ), 15.5, h),
        block(-15, FRONT + 1.5, -58, 30, h - 3, 58 + SZ),
        block(-15, FRONT + 1.5, -58, 30, 27, 4),
    )
    # Retain the vertical microphone entry and turn it towards the new board.
    s = s.cut(block(-7, MIC_LAND + 0.4, 46, 14, 19, 6))
    nose = tube((0, 70, MZ), 3.65, MIC_LAND + 0.4 - 70)
    body = block(-3.65, 70, MZ, 7.30, MIC_LAND + 0.4 - 70, 53 - MZ)
    s = s.fuse(nose, body).cut(
        tube((0, 75, MZ), 2.4, 11, Z),
        tube((0, 75, MZ), 1.8, 6),
        tube((0, MIC_LAND, MZ), 3.4, 2),
    )
    return s.clean()


def build():
    p = {
        n.split("/")[-1]: pitch(s.moved(loc), TILT)
        for s, n, loc, _ in cq.Assembly.load("Nodie-B-access.step")
    }
    hatch(p)
    p["Sleeve"] = sleeve(p["Sleeve"])
    return p


if __name__ == "__main__":
    save(build(), "b")
