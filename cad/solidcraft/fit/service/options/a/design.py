"""Rear hatch with opposed inclined acoustic joints. Millimetres, untilted frame."""

import sys
from math import cos, radians, tan
from pathlib import Path

import cadquery as cq
from shared_mount import p4_parts, shared_clamp

import enclosure
from enclosure import DUCT_Y, REAR_SHIFT, TILT, Z, flat_cup, pitch, ring, tube
from option_export import mechanical, save

HERE = Path(__file__).resolve().parent
D = DUCT_Y
CUP_INSET = 1.0
DUCT_DEG, MIC_DEG = 3.5, 8.0
LIP, PLAY = 0.40, 0.15  # vertical depth and nominal radial clearance
GAP = 0.75  # installed vertical separation, nominal free foam thickness 1
FLOOR, ROOF = -46.25, 48.4  # fixed faces at the bore centres


def duct(y):
    return FLOOR - (y - D) * tan(radians(DUCT_DEG))


def mic(y):
    return ROOF + (y - D) * tan(radians(MIC_DEG))


def slab(half_width, y0, y1, plane, other):
    """Solid between a constant height and a ramp, extruded along X."""
    points = [(y0, plane(y0)), (y1, plane(y1)), (y1, other), (y0, other)]
    return (
        cq.Workplane("YZ", origin=(-half_width, 0, 0))
        .polyline(points)
        .close()
        .extrude(2 * half_width)
        .val()
    )


def washer(outer, inner, low, high):
    # A cylindrical bore leaves the original acoustic axis vertical.
    annulus = ring((0, D, low(D) - 3), Z, outer, inner, 7)
    blank = slab(outer + 1, D - outer - 1, D + outer + 1, low, low(D) + 4)
    return (
        annulus.intersect(blank)
        .cut(slab(outer + 1, D - outer - 1, D + outer + 1, high, high(D) + 6))
        .clean()
    )


def modify(parts):
    # Recut the flat in the hatch frame, leaving the acoustic axis and ears fixed.
    cup = parts["Speaker chamber"].translate((0, -REAR_SHIFT, 0))
    parts["Speaker chamber"] = flat_cup(cup, CUP_INSET).translate((0, REAR_SHIFT, 0))

    # Keep the mouth at the grille and the entire transition below z=-48.5.
    forward = slab(19, D - 19, D, duct, FLOOR - 1.30).cut(tube((0, D, -48), 16, 5, Z))
    sleeve = parts["Sleeve"].fuse(forward).cut(slab(19.1, D, D + 23, duct, -42))
    # Build the pocket walls outside the seal. The original foam gap stays intact.
    lip = washer(19, 18 + PLAY, lambda y: duct(y) - 0.1, lambda y: duct(y) + LIP)
    sleeve = sleeve.fuse(lip)
    # Relieve the inlet and part of its original 60 degree lead-in.
    parts["Sleeve"] = sleeve.cut(slab(4.7, D - 4.7, D + 15, mic, 45)).clean()

    def shelf(y):
        return duct(y) + GAP

    # Preserve the bridge over the front of the aperture, cup seat and posts.
    rear = slab(19.4, D, D + 23.5, shelf, -45.2).cut(tube((0, D, -48), 17, 5, Z))
    parts["Audio hatch"] = (
        parts["Audio hatch"].fuse(rear).cut(slab(19.4, D - 24, D, shelf, -49)).clean()
    )
    parts["Duct seal"] = washer(18, 16, duct, shelf)

    def adapter(y):
        return mic(y) - GAP

    # Adafruit PCB top near the port is z=45.90–45.92. Reserve ~0.1 for bond.
    wedge = washer(4.5, 2.3, lambda y: 46.0, adapter)
    rim = washer(
        4.5, 3.6 + PLAY, lambda y: adapter(y) - 0.1, lambda y: adapter(y) + LIP
    )
    for x in (-5.715, 5.715):
        # Clear both M2 heads and stop the rim before it becomes a thin sliver.
        wedge = wedge.cut(tube((x, D - 1.8385, 45.9), 2.22, 4, Z))
        rim = rim.cut(tube((x, D - 1.8385, 45.9), 3.15, 4, Z))
    parts["Mic wedge"] = wedge.fuse(rim).clean()
    parts["MEMS seal"] = washer(3.6, 2.5, adapter, mic)
    for name in [
        "Sleeve",
        "Audio hatch",
        "Speaker chamber",
        "Duct seal",
        "Mic wedge",
        "MEMS seal",
    ]:
        obj = parts[name]
        print(name, obj.isValid(), len(obj.Solids()), obj.Volume(), flush=True)
        assert obj.isValid() and len(obj.Solids()) == 1


def template():
    # Flattening the slope stretches only the direction of insertion.
    def contours(x, rs, angle):
        return "".join(
            f'<ellipse cx="{x}" cy="36" rx="{r}" ry="{r / cos(radians(angle)):.4f}"/>'
            for r in rs
        )

    (
        HERE / "foam.svg"
    ).write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">
  <title>Option A • adhesive foam cutting template</title>
  <g fill="none" stroke="#111" stroke-width="0.13">
    {contours(34, [18, 16], DUCT_DEG)}
    {contours(73, [3.6, 2.5], MIC_DEG)}
    <path d="M 15,78 h 100 m -100,-2 v 4 m 100,-4 v 4 M 94,46 V 26 m -2,3 2,-3 2,3"/>
  </g>
  <g font-family="sans-serif" font-size="3.5">
    <text x="15" y="13">Nodie • Option A • 1 mm adhesive foam, including backing adhesive</text>
    <text x="25" y="61">Duct ring</text><text x="67" y="61">Mic ring</text><text x="99" y="28">Rear of hatch</text>
    <text x="15" y="85">Print at 100%. Check that the line above measures 100 mm.</text>
  </g>
</svg>
""")


def main():
    assembly = cq.Assembly.load("Nodie-B-access.step")
    parts = {n.split("/")[-1]: pitch(s.moved(loc), TILT) for s, n, loc, _ in assembly}
    # Generate the matching hatch, cup and hardware as a set. The baseline
    # STEP uses M2.5 chamber posts and retains its own print files.
    enclosure.rear(chamber_thread=3)
    for side in (-1, 1):
        del parts[f"Screw bridge {side} M2.5x8"]
    for name, body in enclosure.parts.items():
        if name in ("Audio hatch", "Speaker chamber") or " bridge " in name:
            parts[name] = body
    modify(parts)
    parts["Clamp"] = shared_clamp(parts["Clamp"])
    template()
    if "--mechanical-only" in sys.argv:
        mechanical(parts, HERE / "Nodie-A.step", "Nodie_option_A")
    else:
        save(parts, "a")
    mechanical(p4_parts(parts), HERE / "Nodie-A-P4.step", "Nodie_P4")


if __name__ == "__main__":
    main()
