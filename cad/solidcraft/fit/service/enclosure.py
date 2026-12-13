"""Mechanical B revision. All dimensions in mm, screen normal points towards -Y."""

import math
import sys
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from depth import REAR_SHIFT
from pose import PIVOT, TILT, screen

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
NY, NZ = (0, -1, 0), (0, 0, -1)
OR = (0, 0, 0)
parts = {}
groups = {}


def put(name, s, group):
    assert name not in parts
    s = s.clean()
    assert len(s.Solids()) == 1 and s.isValid(), (name, len(s.Solids()))
    parts[name] = s.Solids()[0]
    groups[name] = group
    return s


def delta(p, v, n):
    return tuple(a + n * b for a, b in zip(p, v))


def tube(p, r, h, d=Y):
    return cq.Solid.makeCylinder(r, h, p, d)


def block(x, y, z, a, b, c):
    return cq.Solid.makeBox(a, b, c, (x, y, z))


def ring(p, d, ro, ri, h):
    return tube(p, ro, h, d).cut(tube(delta(p, d, -0.1), ri, h + 0.2, d))


def rotate(s, ang):
    return s.rotate(OR, (0, -1, 0), ang)


def pitch(s, a=-TILT):
    return s.rotate((0, PIVOT, 0), (1, PIVOT, 0), a)


def polar(r, y, a):
    t = math.radians(a)
    return (r * math.cos(t), y, r * math.sin(t))


def spin(points):
    w = cq.Workplane("XY").moveTo(*points[0])
    for p in points[1:]:
        w = w.lineTo(*p) if len(p) == 2 else w.threePointArc(p[:2], p[2:])
    return w.close().revolve(360, (0, 0), (0, 1)).val()


def bolt(tag, p, d, m, L, group, head=None):
    # Simplified head and core diameters. Female threads shown as smooth bores.
    radius, h = (
        head or {2: (1.9, 1.5), 2.5: (2.4, 1.8), 3: (2.9, 1.9), 4: (3.9, 2.2)}[m]
    )
    a = tuple(-i for i in d)
    shaft = tube(p, m * 0.5 - 0.04, L, d)
    cap = tube(p, radius, h, a)
    driver = tube(delta(p, a, h + 0.1), m * 0.32, h * 0.65, d)
    put(f"Screw {tag} M{m}x{L}", shaft.fuse(cap).cut(driver), group)


def socket(s, tag, p, d, m, group, hole=0):
    r, l = {2: (1.6, 3), 2.5: (1.9, 4), 3: (2.1, 5)}[m]
    put("Insert " + tag, ring(p, d, r - 0.01, m * 0.5 + 0.03, l), group)
    return s.cut(
        tube(delta(p, d, -0.05), r, l + 0.05, d),
        tube(delta(p, d, -0.05), m * 0.5 + 0.15, max(hole, l + 0.55) + 0.05, d),
    )


FRONT_JOINT = 12.48  # The fascia and sleeve meet directly at this plane.
RIM_RADIUS = 66.4
RIM_TAB = 2.0
RIM_SLOT = 2.35
SIDE_SEAT = 66.65
SLOPE = math.tan(math.radians(60))


def front():
    # The shoulder pilots the sleeve. The display seats on its four M4 posts.
    lip = spin(
        [
            (59, -1.8),
            (67, -1.8),
            (69.12, -0.92, 70, 1.2),
            (70, FRONT_JOINT),
            (66.7, FRONT_JOINT),
            (66.7, 14.3),
            (63.45, 14.3),
            (63.45, 0.45),
            (59, 0.45),
        ]
    )
    lock = ring((0, 14.3, 0), Y, 66.65, 47, 3)
    lock = lock.cut(block(-48, 14, -24, 20, 4, 36))
    for i, (x, z) in enumerate([(x, z) for x in (-37.5, 37.5) for z in (-37.5, 37.5)]):
        lock = lock.cut(tube((x, 14, z), 2.25, 4))
        bolt("display " + str(i), (x, 17.3, z), NY, 4, 6, "lock")
    for i, a in enumerate((0, 90, 180, 270)):
        p = polar(RIM_RADIUS, 12, a)
        # Local back relief brings the insert flange into the full wall.
        lip = lip.cut(tube(p, 2.25, 3))
        lip = socket(lip, "rim " + str(i), p, NY, 2, "front")
        lock = lock.fuse(tube(polar(RIM_RADIUS, 14.3, a), RIM_TAB, 3)).cut(
            tube(p, 1.17, 7)
        )
        bolt("rim " + str(i), polar(RIM_RADIUS, 17.3, a), NY, 2, 8, "lock", (1.7, 1.5))
    for i, a in enumerate((45, 135, 225, 315)):
        # Flat contact at the screw axis and a lead-in on the sliding end.
        ear = (
            cq.Workplane("XY", origin=(0, 0, -5))
            .polyline(
                [
                    (57.4, 17),
                    (SIDE_SEAT, 17),
                    (SIDE_SEAT, 29),
                    (SIDE_SEAT - 1, 31),
                    (57.4, 31),
                ]
            )
            .close()
            .extrude(10)
            .val()
        )
        ear = rotate(ear, a)
        lock = lock.fuse(ear)
        lock = socket(
            lock,
            "side " + str(i),
            polar(SIDE_SEAT, 24, a),
            polar(-1, 0, a),
            3,
            "lock",
            7.7,
        )
        bolt("side " + str(i), polar(69.45, 24, a), polar(-1, 0, a), 3, 10, "case")
    put("Fascia", lip, "front")
    put("Clamp", lock, "lock")
    for i, (x, z) in enumerate([(x, z) for x in (-35, 23) for z in (-27.5, 21.5)]):
        p = (x, 12.4, z)
        put("Riser " + str(i), ring(p, Y, 2.42, 1.32, 14), "spacer")
        bolt("board " + str(i), (x, 27.676, z), NY, 2.5, 18, "pi", (2.25, 1.65))


GRILLE_RADIUS = 1.1
GRILLE_ANGLE = math.radians(36)
OUTLET = (0, math.sin(GRILLE_ANGLE), -math.cos(GRILLE_ANGLE))
THROAT_Z = -48.5
DUCT_RADIUS = 16
GRILLE_SKIN = 2.0  # Radial thickness of the perforated dome, in mm.
CUP_OUTER = 22.2
CUP_INNER = 20.6
POST_X = 25.9
POST_Y = 66
WIRE_XY = (14, 70)
WIRE_R = 2.1


# Desk coordinates, as seen from the screen. Each pair of unequal pins
# has a different centre distance, invariant under rotation of the foot.
FEET = {
    "FL": (-36, 20, 52),
    "FR": (36, 20, 80),
    "RL": (-32, 70 + REAR_SHIFT, 112),
    "RR": (32, 70 + REAR_SHIFT, 165),
}
DOME_Y = 45 + REAR_SHIFT
REAR_RIM = 94 + REAR_SHIFT
DUCT_Y = 67 + REAR_SHIFT
DOME_R = math.hypot(54, REAR_RIM - DOME_Y)
DESK_Z = -DOME_R - (DOME_Y - PIVOT) * math.sin(math.radians(TILT)) - 1.5
SEAT_HEIGHT = 8.0


def keys(angle):
    a = math.radians(angle)
    return [(5.35, 0, 1.65), (5.35 * math.cos(a), 5.35 * math.sin(a), 1.15)]


def label(code):
    # Recess simple stroke letters into the sole, clear of the screw recess.
    strokes = {
        "F": [
            (0, 0),
            (0.5, 0),
            (0.5, 1),
            (1.6, 1),
            (1.6, 1.5),
            (0.5, 1.5),
            (0.5, 2.1),
            (1.8, 2.1),
            (1.8, 2.6),
            (0, 2.6),
        ],
        "L": [(0, 0), (1.8, 0), (1.8, 0.5), (0.5, 0.5), (0.5, 2.6), (0, 2.6)],
        "R": [
            (0, 0),
            (0.5, 0),
            (0.5, 0.95),
            (0.8, 0.95),
            (1.35, 0),
            (1.95, 0),
            (1.35, 1.02),
            (1.8, 1.4),
            (1.8, 2.25),
            (1.45, 2.6),
            (0, 2.6),
        ],
    }
    for i, letter in enumerate(code):
        w = cq.Workplane("XY").polyline(strokes[letter]).close()
        if letter == "R":
            w = w.moveTo(0.5, 1.45).rect(0.8, 0.65, centered=False)
        yield (
            w.extrude(0.7).val().translate((-2.15 + i * 2.45, 3.85, -0.1)).mirror("YZ")
        )


def mount_feet(wall, exterior):
    # Vertical assembly. The cylindrical land takes the clamp load. Trim
    # against the curved skin with clearance so the skirt never sets the angle.
    up = (0, -math.sin(math.radians(TILT)), math.cos(math.radians(TILT)))
    inside = exterior.translate(delta(OR, up, 0.6))
    clearance = exterior.translate(delta(OR, up, -0.35))
    for code, (x, y, angle) in FEET.items():

        def at(dx=0, dy=0, h=SEAT_HEIGHT):
            return screen((x + dx, y + dy, DESK_Z + h))

        name = "foot " + code
        boss = tube(at(), 8.4, 20, up).cut(inside)
        wall = wall.fuse(boss)
        wall = socket(wall, name, at(), up, 3, "case")
        # M3 x 10, 4.6 mm in brass with the head recessed 0.7 mm.
        bolt(name, at(h=2.6), up, 3, 10, "feet")
        foot = cq.Solid.makeSphere(12.5, at(h=10), angleDegrees1=-90)
        foot = foot.cut(clearance, tube(at(), 8.75, 20, up))
        foot = foot.cut(
            tube(at(h=-4), 18, 4, up),
            tube(at(h=-1), 3.25, 3.6, up),
            tube(at(h=2.5), 1.7, 7, up),
        )
        for dx, dy, r in keys(angle):
            wall = wall.cut(tube(at(dx, dy, 7.9), r + 0.25, 2.9, up))
            pin = tube(at(dx, dy, 7.8), r, 2.1, up)
            tip = cq.Solid.makeCone(r, r - 0.35, 0.35, at(dx, dy, 9.9), up)
            foot = foot.fuse(pin, tip)
        for mark in label(code):
            # Both marks are read from underneath with the grille at the top.
            foot = foot.cut(pitch(mark.translate((x, y, DESK_Z)), TILT))
            wall = wall.cut(
                pitch(mark.translate((x, y - 10.3, DESK_Z + SEAT_HEIGHT)), TILT)
            )
        put("Foot " + code, foot, "feet")
    return wall


def grille_centres():
    yield 0, DUCT_Y
    for row in range(1, 5):
        radius, count = 3.6 * row, 6 * row
        for i in range(count):
            a = math.tau * (i + 0.5 * (row % 2)) / count
            yield radius * math.sin(a), DUCT_Y + radius * math.cos(a)


def sound_passage():
    # Continue the round inlet rearwards as a single oblique passage. Stop at
    # a concentric sphere so the curved grille keeps a uniform wall thickness.
    inlet = tube((0, DUCT_Y, -46), DUCT_RADIUS, -46 - THROAT_Z, NZ)
    profile = cq.Wire.makeCircle(DUCT_RADIUS, (0, DUCT_Y, THROAT_Z), Z)
    bend = cq.Solid.extrudeLinear(profile, [], cq.Vector(OUTLET) * 34)
    inside = cq.Solid.makeSphere(
        DOME_R - GRILLE_SKIN, (0, DOME_Y, 0), angleDegrees1=-90
    )
    return inlet.fuse(bend.intersect(inside))


def grille_bore(x, y):
    # Start well inside the common passage, clear of the gasket seat.
    return tube(delta((x, y, THROAT_Z), OUTLET, 5), GRILLE_RADIUS, 30, OUTLET)


def shell():
    # Two tangent arcs all the way round. The rear arc is centred on the axis.
    join = 41 + REAR_SHIFT
    radial = math.sqrt(DOME_R**2 - (join - DOME_Y) ** 2)
    dx, dy = 70 - radial, FRONT_JOINT - join
    r = -(dx**2 + dy**2) * DOME_R / (2 * (dx * radial + dy * (join - DOME_Y)))
    cx, cy = radial * (1 - r / DOME_R), join - r * (join - DOME_Y) / DOME_R
    shoulder = (cx + math.sqrt(r**2 - (26 - cy) ** 2), 26, radial, join)
    dome = (DOME_R, DOME_Y, 54, REAR_RIM)
    exterior = spin([(0, FRONT_JOINT), (70, FRONT_JOINT), shoulder, dome, (0, REAR_RIM)])
    wall = spin(
        [(70, FRONT_JOINT), shoulder, dome, (51.9, REAR_RIM), (51.9, 90 + REAR_SHIFT), (66.5, 52.64 + REAR_SHIFT, 67, FRONT_JOINT)]
    )
    # Short open channels admit the four clamp tabs without thinning the
    # full circumference. The tab and screw withdraw through the same slot.
    for a in (0, 90, 180, 270):
        wall = wall.cut(tube(polar(RIM_RADIUS, 12, a), RIM_SLOT, 7.4))
    for a in (45, 135, 225, 315):
        # Rear rim prints first. Grow the pad inwards on a 60 degree ramp.
        pad = (
            cq.Workplane("XY", origin=(0, 0, -5))
            .polyline(
                [
                    (SIDE_SEAT, 19),
                    (69.95, 19),
                    (69.95, 30 + 3.3 * SLOPE),
                    (SIDE_SEAT, 30),
                ]
            )
            .close()
            .extrude(10)
            .val()
        )
        wall = wall.fuse(rotate(pad, a))
        wall = wall.cut(
            tube(polar(65, 24, a), 1.7, 10, polar(1, 0, a)),
            tube(polar(69.45, 24, a), 3.2, 6, polar(1, 0, a)),
        )
    for i, (x, z) in enumerate(stations):
        # Arcuate rear bosses with short webs to the sleeve.
        a = math.degrees(math.atan2(z, x))
        web = rotate(block(math.hypot(x, z) - 0.2, 81 + REAR_SHIFT, -5, 15, 9.5, 10), a).intersect(
            exterior
        )
        wall = wall.fuse(web, tube((x, 81 + REAR_SHIFT, z), 5, 9.5))
        wall = socket(wall, "hatch " + str(i), (x, 90.5 + REAR_SHIFT, z), NY, 3, "case", 7)
    # Duct mouths terminate below the sliding rear assembly.
    duct = block(-19, 49 + REAR_SHIFT, -73, 38, 40.8, 26.75).intersect(exterior)
    wall = wall.fuse(duct).clean().cut(sound_passage())
    holes = [grille_bore(x, y) for x, y in grille_centres()]
    wall = wall.cut(*holes)
    mic = tube((0, DUCT_Y, 47.8), 6.5, 23, Z).intersect(exterior)
    # The rear edge of the mic seat rises from the shell at 60°.
    # Keep the gasket contact plane and circular inlet unchanged.
    end = REAR_RIM - 4.1
    ramp = (
        cq.Workplane("YZ", origin=(-6.5, 0, 0))
        .polyline([
            (DUCT_Y, 47.8), (DUCT_Y + 6.5, 47.8),
            (end, 47.8 + (end - DUCT_Y - 6.5) / SLOPE),
            (end, 66), (DUCT_Y, 66),
        ])
        .close().extrude(13).val().intersect(exterior)
    )
    wall = wall.fuse(mic, ramp).cut(tube((0, DUCT_Y, 47), 2.4, 31, Z))
    wall = mount_feet(wall, exterior)
    from panel import fit_cover

    put("Sleeve", fit_cover(wall, exterior), "case")


stations = [(x, z) for x in (-37, 37) for z in (-24, 24)]


def stepped_seat(s, x, z, seat, head, bore):
    # Printed face down. Bridge across the sides of the recess, then across
    # the narrower slot one layer later. The last step leaves a round bore.
    recess = tube((x, seat, z), head, 3)
    slot = tube((x, seat - 0.2, z), head, 0.3).intersect(
        block(x - head - 1, seat - 0.3, z - bore, 2 * head + 2, 0.5, 2 * bore)
    )
    square = block(x - bore, seat - 0.4, z - bore, 2 * bore, 0.5, 2 * bore)
    return s.cut(recess, slot, square, tube((x, 90, z), bore, 6)).clean()


def flat_cup(original, inset=0.0):
    # Replace part of the wall. Keep the gasket and full bottom rim.
    def trim(flat, offset):
        return (
            cq.Workplane("YZ", origin=(-32, 0, 0))
            .polyline(
                [
                    (33, -45),
                    (offset - 45, -45),
                    (flat, flat - offset),
                    (flat, 0),
                    (33, 0),
                ]
            )
            .close()
            .extrude(64)
            .val()
        )

    inside = tube((0, 67, -41.2), 20.6, 27.2, Z)
    # Move both faces equally. Fixed 45 degree planes keep the lower rim intact.
    outer = 50.5 + inset
    return (
        original.fuse(inside.intersect(trim(outer + 1.6, 83.3)))
        .cut(trim(outer, 81))
        .clean()
    )


def rear(chamber_thread=2.5):
    before = set(parts)
    _rear_local(chamber_thread)
    for key in parts.keys() - before:
        parts[key] = parts[key].translate((0, REAR_SHIFT, 0))


def _rear_local(chamber_thread):
    # A single sliding access module carries all three audio devices.
    cap = tube((0, 90.5, 0), 51.4, 4)
    cap = cq.Workplane("XY").newObject([cap]).edges(">Y").fillet(0.7).val()
    for i, (x, z) in enumerate(stations):
        cap = stepped_seat(cap, x, z, 92.5, 3.15, 1.7)
        bolt("hatch " + str(i), (x, 92.5, z), NY, 3, 8, "rear")
    for z in (14, 19, 24, 29):
        cap = cap.cut(
            block(-25, 89, z - 1.35, 50, 7, 2.7),
            tube((-25, 89, z), 1.35, 7),
            tube((25, 89, z), 1.35, 7),
        )
    # Top mic and bottom speaker load from opposite ends of the panel.
    cap = sound(cap, chamber_thread)
    cap = mic(cap)
    cap = power(cap)
    for i, x in enumerate((22.54, 35.24)):
        cap = cap.fuse(tube((x, 82, 8.51), 3.1, 9))
        cap = socket(cap, "amp " + str(i), (x, 82, 8.51), Y, 2, "rear", 5)
        bolt("amp " + str(i), (x, 80.43, 8.51), Y, 2, 6, "amp")
    put("Audio hatch", cap, "rear")


def sound(cap, thread=2.5):
    # The M3 pilot is 0.4 mm wider. Keep the same 1.3 mm radial wall
    # and 60 degree rib lead-in. The hatch outline and screw axes stay fixed.
    post_r, clearance = {2.5: (3.2, 1.4), 3: (3.4, 1.7)}[thread]
    # Seat and widened bosses stay inside the removable hatch silhouette.
    # Preserve the full 32 mm acoustic throat and both gasket lands. Two
    # 37 degree chords and a short bridge replace the top of the 34 mm arc.
    opening = tube((0, 67, -47), 17, 8, Z).intersect(
        cq.Workplane("XY", origin=(0, 0, -48))
        .polyline(
            [
                (-22, 90),
                (-22, 63.315),
                (-5.5, 50.94),
                (5.5, 50.94),
                (22, 63.315),
                (22, 90),
            ]
        )
        .close()
        .extrude(10)
        .val()
    )
    seat = block(-22.6, 44.3, -45.5, 45.2, 47.2, 3.5).cut(opening)
    limit = tube((0, 55, 0), 51.10, 37, Y)
    # The cup roof replaces the flat bridge and still seats on metal inserts.
    cup = tube((0, 67, -41.2), CUP_OUTER, 30.2, Z).cut(
        tube((0, 67, -42), CUP_INNER, 28, Z)
    )
    for side in (-1, 1):
        x = side * POST_X
        wing = block(21 if side > 0 else -29.1, POST_Y - 3.25, -45.5, 8.1, 6.5, 3.5)
        post = tube((x, POST_Y, -43), post_r, 29, Z)
        # A narrow spine grows straight out of the inside face. Flare it
        # at 60 degrees into each insert post and into the baffle edge.
        spread = POST_Y + (post_r - 1.2) * SLOPE
        rib = (
            cq.Workplane("XY", origin=(x, 0, -42.5))
            .polyline(
                [
                    (-1.2, 91),
                    (1.2, 91),
                    (1.2, spread),
                    (post_r, POST_Y),
                    (-post_r, POST_Y),
                    (-1.2, spread),
                ]
            )
            .close()
            .extrude(28.5)
            .val()
        )
        gusset = (
            cq.Workplane("XY", origin=(0, 0, -45.5))
            .polyline(
                [
                    (side * 22, 68),
                    (side * 29.1, 68),
                    (side * 29.1, 69.25),
                    (side * 22, 69.25 + 7.1 * SLOPE),
                ]
            )
            .close()
            .extrude(3.5)
            .val()
        )
        seat = seat.fuse(wing.fuse(post, rib, gusset).intersect(limit))
        seat = socket(seat, "bridge " + str(side), (x, POST_Y, -14), NZ, thread, "rear", 6)
        lug = block(
            18 if side > 0 else -POST_X, POST_Y - 3.45, -14, POST_X - 18, 6.9, 3
        )
        lug = lug.fuse(tube((x, POST_Y, -14), 3.45, 3, Z))
        cup = cup.fuse(lug).cut(tube((x, POST_Y, -15), clearance, 6, Z))
        bolt("bridge " + str(side), (x, POST_Y, -11), NZ, thread, 8, "speaker")
    cup = cup.cut(tube((*WIRE_XY, -15), WIRE_R, 6, Z))
    put("Speaker chamber", flat_cup(cup), "speaker")
    # Installed closed-cell foam and cured sealant envelopes. Wire omitted.
    put("Chamber gasket", ring((0, 67, -42), Z, CUP_OUTER, CUP_INNER, 0.8), "speaker")
    put("Wire seal", tube((*WIRE_XY, -14), WIRE_R, 3, Z), "speaker")
    put("Magnet pad", block(-7, 64, -16, 14, 6, 2), "speaker")
    put("Driver gasket", ring((0, 67, -42), Z, 19.95, 17, 1), "speaker")
    put("Duct seal", ring((0, 67, -46.25), Z, 18, 16, 0.75), "speaker")
    return cap.fuse(seat)


def mic(cap):
    # Saddle open towards the display. Pad thickness sets mic preload.
    cradle = block(-16, 62.8, 33.0, 32, 28.7, 10)
    cradle = cradle.cut(block(-9.6, 61, 31, 19.2, 10, 14))
    for x in (-12.85, 12.85):
        cradle = socket(cradle, "mic " + str(x), (x, 62.8, 38), Y, 2, "rear", 6)
        bolt("mic " + str(x), (x, 59.8, 38), Y, 2, 8, "mic")
    from mems import saddle

    saddle()
    return cap.fuse(cradle)


# Provisional CAB0909 pitch from the supplier photo. The socket and cable
# remain clearance envelopes until the flange and plug can be measured.
USB_X, USB_Z = 0, 0
USB_PITCH = 18  # nominal, centred in the slots
ENTRY_TRAVEL = 0.5  # ±0.5 mm per screw gives 17–19 mm centres
USB_OPENING = 9.5
HATCH_FACE = 94.5
# Provisional CAB0909 nose and DIN 965-style, cross-recess M3 screws.
# Length includes the head. Verify the cable and fasteners on Power-test.
ENTRY_WEB = 2.4
USB_SEAT, USB_END = HATCH_FACE - ENTRY_WEB, 73.5
USB_MOUTH = USB_SEAT + 3.4
ENTRY_SLOT_R, ENTRY_SEAT_R = 1.65, 2.9
ENTRY_HEAD_R, ENTRY_HEAD_H, ENTRY_SHANK_R = 2.8, 1.65, 1.46
ENTRY_LIP = ENTRY_HEAD_H - (ENTRY_HEAD_R - ENTRY_SHANK_R)
ENTRY_DROP = ENTRY_SEAT_R - ENTRY_HEAD_R
ENTRY_DEPTH = ENTRY_LIP + ENTRY_SEAT_R - ENTRY_SLOT_R


def entry_seat(px, z):
    # Ruled surfaces keep the half-angle at 45° along the flats and
    # around both ends. Keep the 1 mm travel constant through the taper.
    outer = 2 * ENTRY_SEAT_R
    bore = 2 * ENTRY_SLOT_R
    travel = 2 * ENTRY_TRAVEL
    return (
        cq.Workplane("XZ", origin=(px, HATCH_FACE + 1, z))
        .slot2D(outer + travel, outer)
        .workplane(offset=1 + ENTRY_LIP).slot2D(outer + travel, outer)
        .workplane(offset=ENTRY_SEAT_R - ENTRY_SLOT_R).slot2D(bore + travel, bore)
        .workplane(offset=ENTRY_WEB - ENTRY_DEPTH + 1).slot2D(bore + travel, bore)
        .loft(ruled=True).val()
    )


def entry_screw(px, z):
    top = HATCH_FACE - ENTRY_DROP
    neck = top - ENTRY_HEAD_H
    shaft = tube((px, neck, z), ENTRY_SHANK_R, 6 - ENTRY_HEAD_H, NY)
    cone = cq.Solid.makeCone(ENTRY_SHANK_R, ENTRY_HEAD_R, ENTRY_HEAD_H - ENTRY_LIP, (px, neck, z), Y)
    rim = tube((px, top, z), ENTRY_HEAD_R, ENTRY_LIP, NY)
    # Simplified cross recess, independent of the bearing geometry.
    driver = block(px - 1.65, top - 0.8, z - 0.38, 3.3, 1, 0.76).fuse(
        block(px - 0.38, top - 0.8, z - 1.65, 0.76, 1, 3.3)
    )
    return shaft.fuse(cone, rim).cut(driver)


def power(cap):
    x, z = USB_X, USB_Z

    def rounded(w, h, y, depth, radius):
        body = block(x - w / 2, y, z - h / 2, w, depth, h)
        return cq.Workplane().newObject([body]).edges("|Y").fillet(radius).val()

    cap = cap.cut(
        block(x - 20, 90, z - 7, 40, USB_SEAT - 90, 14), rounded(USB_OPENING, 5.4, 90, 6, 2.5)
    )
    # Keep the original cable exit and reserve the intervening strain relief.
    body = rounded(37, 12, USB_SEAT - 7, 7, 2).fuse(rounded(14, 10, USB_END, USB_SEAT - 6 - USB_END, 2))
    body = body.cut(rounded(9, 3.5, 87, 9, 1.7))
    rim = rounded(9, 3.5, 87, USB_MOUTH - 87, 1.7).cut(rounded(8.34, 2.56, 86, USB_MOUTH - 85, 1.26))
    put("USB socket rim", rim, "cable")
    put("USB socket tongue", block(x - 3.3, 87, z - 0.35, 6.6, USB_MOUTH - 87 - 0.8, 0.7), "cable")
    for side in (-1, 1):
        px = x + side * USB_PITCH / 2
        assert USB_PITCH / 2 - ENTRY_TRAVEL - ENTRY_SEAT_R - USB_OPENING / 2 >= 0.8
        cap = cap.cut(entry_seat(px, z))
        body = body.cut(tube((px, USB_SEAT - 7.5, z), 2.35, 8))
        put(f"Thread {side} M3", ring((px, USB_SEAT - 6, z), Y, 2.3, 1.53, 6), "cable")
        put(f"Screw entry {side} M3x6", entry_screw(px, z), "cable")
    put("USB socket housing", body, "cable")
    return cap


def build():
    front()
    shell()
    rear()


if __name__ == "__main__":
    # The cover and mic helpers must share the same part registry.
    sys.modules["enclosure"] = sys.modules[__name__]
    build()
    print(len(parts), list(parts))
