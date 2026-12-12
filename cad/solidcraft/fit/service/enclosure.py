"""Mechanical B revision. All dimensions in mm, screen normal points towards -Y."""

import math
import cadquery as cq
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pose import TILT, PIVOT, screen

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


def front():
    # Shoulder pilots the sleeve. A soft annulus bears on the metal rim.
    lip = spin(
        [
            (59, -1.8),
            (67, -1.8),
            (69.12, -0.92, 70, 1.2),
            (70, 12),
            (66.7, 12),
            (66.7, 14.3),
            (63.45, 14.3),
            (63.45, 0.45),
            (59, 0.45),
        ]
    )
    put("Face gasket", ring((0, 0.45, 0), Y, 62.4, 60.2, 0.55), "front")
    lock = ring((0, 14.3, 0), Y, 66.65, 47, 3)
    lock = lock.cut(block(-48, 14, -24, 20, 4, 36))
    for i, (x, z) in enumerate([(x, z) for x in (-37.5, 37.5) for z in (-37.5, 37.5)]):
        lock = lock.cut(tube((x, 14, z), 2.25, 4))
        bolt("display " + str(i), (x, 17.3, z), NY, 4, 6, "lock")
    for i, a in enumerate((0, 90, 180, 270)):
        p = polar(65.1, 12, a)
        # Local back relief brings the insert flange into the full wall.
        lip = lip.cut(tube(p, 1.64, 3))
        lip = socket(lip, "rim " + str(i), p, NY, 2, "front")
        lock = lock.cut(tube(p, 1.17, 7))
        bolt("rim " + str(i), polar(65.1, 17.3, a), NY, 2, 8, "lock")
    for i, a in enumerate((45, 135, 225, 315)):
        ear = rotate(block(57.4, 17, -5, 8.85, 14, 10), a)
        lock = lock.fuse(ear)
        lock = socket(
            lock, "side " + str(i), polar(66.25, 24, a), polar(-1, 0, a), 3, "lock", 7.7
        )
        bolt("side " + str(i), polar(69.45, 24, a), polar(-1, 0, a), 3, 10, "case")
    put("Fascia", lip, "front")
    put("Clamp", lock, "lock")
    for i, (x, z) in enumerate([(x, z) for x in (-35, 23) for z in (-27.5, 21.5)]):
        p = (x, 12.4, z)
        put("Riser " + str(i), ring(p, Y, 2.42, 1.32, 14), "spacer")
        bolt("board " + str(i), (x, 27.676, z), NY, 2.5, 18, "pi", (2.25, 1.65))


GRILLE_RADIUS = 1.25
CUP_OUTER = 22.2
CUP_INNER = 20.6
POST_X = 25.9
POST_Y = 66
WIRE_XY = (14, 70)
WIRE_R = 2.1


FRONT_FEET = [(-36, 20), (36, 20)]
DESK_Z = -76


def grille_centres():
    yield 0, 67
    for row in range(1, 5):
        radius, count = 3.6 * row, 6 * row
        for i in range(count):
            a = math.tau * (i + 0.5 * (row % 2)) / count
            yield radius * math.sin(a), 67 + radius * math.cos(a)


def rear_flat():
    # Fair the lower rear surface into the shell around the outlet field.
    # Each station follows the round sleeve at the sides and only extends
    # towards the desk near the centre. The last section shares the bed rim.
    stations = [
        (65, 66),
        (71, 67.1),
        (77, 68.6),
        (81, 70.1),
        (84, 72.2),
        (87, 73.6),
        (90, 73.4),
        (94, 70.2),
    ]
    arc = cq.Edge.makeThreePointArc((70, 12.48, 0), (69.5, 52.64, 0), (54, 94, 0))
    centre = arc.arcCenter()
    sections = []
    for y, depth in stations:
        r = centre.x + math.sqrt(arc.radius() ** 2 - (y - centre.y) ** 2)
        points = []
        for i in range(-9, 10):
            a = math.radians(i * 7)
            fade = math.cos(math.pi * i / 18) ** 2
            z = -(r - 0.45) * math.cos(a) - (depth - r + 0.45) * fade
            points.append((r * math.sin(a), y, z))
        curve = cq.Edge.makeSpline([cq.Vector(*p) for p in points])
        sections.append(
            cq.Wire.assembleEdges([curve, cq.Edge.makeLine(points[-1], points[0])])
        )
    skin = cq.Solid.makeLoft(sections)
    # Keep the original clear bore and merge within the wall thickness.
    skin = skin.cut(spin([(0, 12.48), (68.3, 12.48), (67.8, 52.64, 52.3, 94), (0, 94)]))
    below = pitch(block(-80, 50, DESK_Z - 20, 160, 65, 20), TILT)
    return skin.cut(below)


def shell():
    arc = (69.5, 52.64, 54, 94)
    exterior = spin([(0, 12.48), (70, 12.48), arc, (0, 94)])
    wall = spin([(70, 12.48), arc, (51.9, 94), (51.9, 90), (66.5, 52.64, 67, 12.48)])
    for a in (45, 135, 225, 315):
        wall = wall.fuse(rotate(block(66.65, 19, -5, 3.3, 11, 10), a))
        wall = wall.cut(
            tube(polar(65, 24, a), 1.7, 10, polar(1, 0, a)),
            tube(polar(69.45, 24, a), 3.2, 6, polar(1, 0, a)),
        )
    for i, (x, z) in enumerate(stations):
        # Arcuate rear bosses with short webs to the sleeve.
        a = math.degrees(math.atan2(z, x))
        web = rotate(block(math.hypot(x, z) - 0.2, 81, -5, 15, 9.5, 10), a).intersect(
            exterior
        )
        wall = wall.fuse(web, tube((x, 81, z), 5, 9.5))
        wall = socket(wall, "hatch " + str(i), (x, 90.5, z), NY, 3, "case", 7)
    # Duct mouths terminate below the sliding rear assembly.
    duct = block(-19, 49, -73, 38, 36, 26.75).intersect(exterior)
    duct = duct.cut(tube((0, 67, -46), 16, 12, NZ))
    wall = wall.fuse(rear_flat()).clean().fuse(duct).clean()
    holes = [tube((x, y, -77), GRILLE_RADIUS, 23, Z) for x, y in grille_centres()]
    wall = wall.cut(*holes)
    mic = tube((0, 67, 47.8), 6.5, 23, Z).intersect(exterior)
    wall = wall.fuse(mic).cut(tube((0, 67, 47), 2.4, 31, Z))
    # Stem passes through the curved seat. Tapered TPU barb pulls through.
    for i, (x, y) in enumerate(FRONT_FEET, 1):
        c = screen((x, y, -66))
        r = math.hypot(c[0], c[2])
        d = (-c[0] / r, 0, -c[2] / r)
        start = delta(c, d, -6)
        seat = cq.Solid.makeSphere(12.5, c, angleDegrees1=-90).cut(exterior)
        # First shell crossing along the radial centreline.
        axis = cq.Edge.makeLine(start, delta(start, d, 33))
        v = axis.intersect(wall).Vertices()
        ds = sorted(math.dist(q.toTuple(), start) for q in v)
        print("foot", i, ds, flush=True)
        assert len(ds) >= 2
        inside = ds[1]
        barb = delta(start, d, inside + 0.55)
        seat = seat.fuse(
            tube(delta(start, d, ds[0] - 2), 3, inside - ds[0] + 2.65, d),
            cq.Solid.makeCone(4.65, 2.55, 3.3, barb, d),
        )
        wall = wall.cut(tube(start, 3.25, inside + 1.1, d))
        sole = pitch(seat).cut(block(-90, -20, DESK_Z - 16, 180, 150, 16))
        put("Foot " + str(i), pitch(sole, TILT), "feet")
    from panel import fit_cover

    put("Sleeve", fit_cover(wall, exterior), "case")


stations = [(x, z) for x in (-37, 37) for z in (-24, 24)]


def rear():
    # A single sliding access module carries all three audio devices.
    cap = tube((0, 90.5, 0), 51.4, 4)
    cap = cq.Workplane("XY").newObject([cap]).edges(">Y").fillet(0.7).val()
    for i, (x, z) in enumerate(stations):
        cap = cap.cut(tube((x, 90, z), 1.7, 6), tube((x, 92.55, z), 3.15, 3))
        bolt("hatch " + str(i), (x, 92.55, z), NY, 3, 8, "rear")
    for z in (14, 19, 24, 29):
        cap = cap.cut(
            block(-25, 89, z - 1.35, 50, 7, 2.7),
            tube((-25, 89, z), 1.35, 7),
            tube((25, 89, z), 1.35, 7),
        )
    # Top mic and bottom speaker load from opposite ends of the panel.
    cap = sound(cap)
    cap = mic(cap)
    cap = power(cap)
    for i, x in enumerate((22.54, 35.24)):
        cap = cap.fuse(tube((x, 82, 8.51), 3.1, 9))
        cap = socket(cap, "amp " + str(i), (x, 82, 8.51), Y, 2, "rear", 5)
        bolt("amp " + str(i), (x, 80.43, 8.51), Y, 2, 6, "amp")
    put("Audio hatch", cap, "rear")


def sound(cap):
    # Seat and widened bosses stay inside the removable hatch silhouette.
    seat = block(-22.6, 44.3, -45.5, 45.2, 47.2, 3.5).cut(tube((0, 67, -47), 17, 8, Z))
    limit = tube((0, 55, 0), 51.10, 22, Y)
    # The cup roof replaces the flat bridge and still seats on metal inserts.
    cup = tube((0, 67, -41.2), CUP_OUTER, 30.2, Z).cut(
        tube((0, 67, -42), CUP_INNER, 28, Z)
    )
    for side in (-1, 1):
        x = side * POST_X
        wing = block(21 if side > 0 else -29.1, POST_Y - 3.25, -45.5, 8.1, 6.5, 3.5)
        post = tube((x, POST_Y, -43), 3.2, 29, Z)
        seat = seat.fuse(wing.fuse(post).intersect(limit))
        seat = socket(seat, "bridge " + str(side), (x, POST_Y, -14), NZ, 2.5, "rear", 6)
        lug = block(
            18 if side > 0 else -POST_X, POST_Y - 3.45, -14, POST_X - 18, 6.9, 3
        )
        lug = lug.fuse(tube((x, POST_Y, -14), 3.45, 3, Z))
        cup = cup.fuse(lug).cut(tube((x, POST_Y, -15), 1.4, 6, Z))
        bolt("bridge " + str(side), (x, POST_Y, -11), NZ, 2.5, 8, "speaker")
    cup = cup.cut(tube((*WIRE_XY, -15), WIRE_R, 6, Z))
    put("Speaker chamber", cup, "speaker")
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


def power(cap):
    # Interchangeable rear interface. Two screws secure the feed-through
    # carrier to the plate. The cap grips only the jacket of the LV cable.
    cap = cap.cut(block(-33, 89, -2, 18, 8, 12))
    base = block(-37, 75, -4.5, 26, 15.5, 8.5)
    top = block(-37, 75, 4.1, 26, 11, 5)
    # Mating insert is split through the axis. A compliant liner surrounds the jacket.
    for i, x in enumerate((-34, -14)):
        base = socket(base, "relief " + str(i), (x, 75 + 5, 4), NZ, 2, "cable", 5)
        top = top.cut(tube((x, 80, 3), 1.2, 8, Z))
        bolt("relief " + str(i), (x, 80, 9.1), NZ, 2, 10, "cable")
    # Two ears reach beyond plug opening, away from clamp screws.
    for i, x in enumerate((-38.5, -9.5)):
        base = base.fuse(tube((x, 86, 4), 3.55, 4.5))
        base = socket(base, "entry " + str(i), (x, 90.5, 4), NY, 2, "cable", 4.1)
        cap = cap.cut(tube((x, 89, 4), 1.2, 7))
        bolt("entry " + str(i), (x, 94.5, 4), NY, 2, 8, "cable")
    through = tube((-24, 74, 4), 3.15, 18)
    put("Cable shoe", base.cut(through), "cable")
    put("Cable jaw", top.cut(through), "cable")
    put("Jacket liner", ring((-24, 75, 4), Y, 3.15, 2.5, 11), "cable")
    return cap


def build():
    front()
    put("Edge seal", ring((0, 12, 0), Y, 69.75, 67.15, 0.48), "front")
    shell()
    rear()


if __name__ == "__main__":
    # The cover and mic helpers must share the same part registry.
    sys.modules["enclosure"] = sys.modules[__name__]
    build()
    print(len(parts), list(parts))
