"""Run from the Option A service directory with PYTHONPATH=. and CadQuery 2.8."""

import cadquery as cq
from pathlib import Path
import json
import enclosure as e
from enclosure import block, Y, tube
from check import common

out = Path(__file__).resolve().parent
e.ENTRY_TRAVEL = 1.0


def cut_port(cap):
    mouth = block(-9, 88, -5.5, 18, 9, 11)
    mouth = cq.Workplane(obj=mouth).edges("|Y").fillet(1.0).val()
    # Guide lands at each end keep the clamps from turning with the screws.
    return cap.cut(
        block(-22, 89, -4, 44, 3.1, 8),
        block(-14.5, 89, -5.7, 29, 3.1, 11.4),
        mouth,
        e.entry_seat(17, 0),
        e.entry_seat(-17, 0),
    ).clean()


# Retain the released Option A hatch verbatim outside the previous port pocket.
a = cq.Assembly.load("options/a/Nodie-A.step")
h = next(
    e.pitch(s.moved(loc), e.TILT)
    for s, n, loc, _ in a
    if n.split("/")[-1] == "Audio hatch"
)
blank = h.fuse(block(-20.05, 98.5, -7.05, 40.1, 4, 14.1)).clean()
h = cut_port(blank.translate((0, -e.REAR_SHIFT, 0))).translate((0, e.REAR_SHIFT, 0))
seat = e.USB_SEAT + e.REAR_SHIFT
coupon = cut_port(block(-26, 90.5, -10, 52, 4, 20)).translate((0, e.REAR_SHIFT, 0))
# One reversible part, flat face on print bed, pilot bore faces upwards.
# Back of the flange is at seat-5. Thumb ends turn inwards.
jaw = (
    block(-7, seat - 8.2, -3.7, 10.5, 3.2, 7.4)
    .fuse(block(-3.5, seat - 5.1, -3.7, 7, 5.1, 7.4))
    .cut(tube((0, seat - 6.5, 0), 2.1, 7))
    .clean()
)


def print_part(obj, name, angle):
    assert obj.isValid() and len(obj.Solids()) == 1
    s = obj.rotate(e.OR, e.X, angle)
    bb = s.BoundingBox()
    s = s.translate((0, 0, -bb.zmin))
    s.exportStl(
        str(out / (name + ".stl")),
        tolerance=0.015,
        angularTolerance=0.09,
        relative=False,
        parallel=False,
    )
    print(name, round(obj.Volume(), 2), flush=True)


print_part(coupon, "Socket-test", -90)
print_part(jaw, "Sliding-clamp-print-two", 90)
print_part(h, "Option-A-slotted-hatch", -90)


def screw(x):
    top = e.HATCH_FACE + e.REAR_SHIFT - e.ENTRY_DROP
    return (
        e.entry_screw(x, 0)
        .translate((0, e.REAR_SHIFT, 0))
        .fuse(tube((x, top - 8, 0), e.ENTRY_SHANK_R, 2.05))
        .clean()
    )


def at(s, x):
    return (s if x > 0 else s.rotate(e.OR, Y, 180)).translate((x, 0, 0))


def flange(w):
    return (
        block(-w / 2, seat - 5, -5.1, w, 5, 10.2)
        .fuse(block(-8.2, seat - 35, -5.7, 16.4, 30, 11.4))
        .clean()
    )


def check(name, a, b):
    v = common(a, b)
    assert v < 1e-5, (name, v)


# Include a small side allowance at each width.
results = []
for w in [24.5, 25, 26.5, 28.5]:
    p = w / 2 + 3.75
    f = flange(w)
    check("flange/hatch", f, h)
    a = cq.Assembly(name="Nodie")
    a.add(h, name="Option A hatch", color=cq.Color(0.23, 0.26, 0.30))
    a.add(f, name="Test envelope only", color=cq.Color(0.13, 0.15, 0.17))
    for side in [-1, 1]:
        x = side * p
        j = at(jaw, x)
        s = screw(x)
        for name, obj in [("jaw", j), ("screw", s)]:
            check(name + " hatch", obj, h)
            check(name + " socket", obj, f)
        check("screw pilot", s, j)
        a.add(j, name=f"Slider {side}", color=cq.Color(0.55, 0.85, 0.04))
        a.add(s, name=f"M3x8 {side}", color=cq.Color(0.67, 0.7, 0.75))
        a.add(
            e.ring((x, seat - 5, 0), Y, 2.1, 1.52, 5),
            name=f"Insert pilot {side}",
            color=cq.Color(0.9, 0.55, 0.1),
        )
    results.append(
        dict(
            flange_mm=w,
            screw_centres_mm=2 * p,
            side_gap_mm=0.25,
            neck_gap_mm=round(p - 7 - 8.2, 3),
        )
    )
    print(results[-1], flush=True)
    if w == 25:
        a.export(str(out / "Slotted-hatch.step"))
# Modelled charger approach, including space for a rectangular overmould.
check("approach", block(-8.8, seat, -5.0, 17.6, 10, 10), h)
(out / "checks.json").write_text(json.dumps(results, indent=2) + "\n")
