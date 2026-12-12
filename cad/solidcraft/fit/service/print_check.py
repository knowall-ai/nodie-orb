"""Check Nodie-specific toolpaths in the released MK3S+ SD archive."""

import re
from collections import defaultdict
from math import cos, dist, pi, sin
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from support_volume import volume


def paths(path, through):
    """Yield extruding segments up to a layer height, in PrusaSlicer relative E."""
    x = y = z = 0
    relative = False
    role = ""
    with path.open() as file:
        for line in file:
            if line.startswith(("M82", "M83")):
                relative = line.startswith("M83")
            if line.startswith(";TYPE:"):
                role = line[6:].strip()
            if line.startswith(";Z:"):
                z = float(line[3:])
                if z > through:
                    break
            if not line.startswith("G1 "):
                continue
            fields = dict(re.findall(r" ([XYE])([-0-9.]+)", line.split(";")[0]))
            start = x, y
            x, y = float(fields.get("X", x)), float(fields.get("Y", y))
            if z and float(fields.get("E", 0)) > 0 and start != (x, y):
                assert relative
                yield z, role, start, (x, y)


def samples(a, b):
    count = 1 + int(dist(a, b) * 15)
    for i in range(count + 1):
        yield tuple(x + (y - x) * i / count for x, y in zip(a, b))


def rim(path):
    # Layer centres 10.9–13.7 cover the 3 mm inserts. For a 0.45 mm
    # extrusion, sample one bead centre 0.225 mm outside the pilot radius.
    centres = [(191.4, 105), (58.6, 105), (125, 171.4), (125, 38.6)]
    layers = defaultdict(list)
    for z, role, a, b in paths(path, 13.8):
        if z < 11 or role != "External perimeter":
            continue
        for centre in centres:
            if dist(a, centre) < 2.6 and dist(b, centre) < 2.6:
                layers[z, centre].extend(samples(a, b))
    for i in range(55, 70):
        for centre in centres:
            points = layers[i / 5, centre]
            assert points, (i, centre)
            for deg in range(0, 360, 3):
                t = deg * pi / 180
                p = centre[0] + 1.825 * cos(t), centre[1] + 1.825 * sin(t)
                assert min(dist(p, q) for q in points) < 0.225, (i, centre, deg)
    print("4 fascia pilots surrounded on all 15 layers")


def socket_seats(path, x, y):
    """Check tapered slots on the coupon and nested hatch."""
    # Toolpath centre lines leave half a bead extra around each cavity.
    # Section from the outside face: 0.31 lip, 1.25 taper, 0.84 straight.
    # Check both extremes and the midpoint of each 1 mm slot. Also verify
    # the slicer preserved the thin strip of material beside the USB opening.
    centres = [(x + side * dx, y) for side in (-1, 1) for dx in (8.5, 9, 9.5)]
    strips = [(x - 5, y), (x + 5, y)]
    nearest = defaultdict(lambda: float("inf"))
    for z, _, a, b in paths(path, 2.4):
        if max(a[1], b[1]) < y - 5 or min(a[1], b[1]) > y + 5:
            continue
        if max(a[0], b[0]) < x - 14 or min(a[0], b[0]) > x + 14:
            continue
        points = list(samples(a, b))
        for centre in centres + strips:
            d = min(dist(centre, p) for p in points)
            nearest[z, centre] = min(nearest[z, centre], d)
    for layer in range(1, 13):
        # The first-layer elephant foot compensation widens the slot.
        mid = layer / 5 - 0.1
        radius = max(1.65, 2.9 - max(0, mid - 0.31))
        lo, hi = radius + 0.12, radius + (0.45 if layer == 1 else 0.30)
        for centre in centres:
            gap = nearest[layer / 5, centre]
            assert lo < gap < hi, (path.name, centre, layer, gap)
        for strip in strips:
            assert nearest[layer / 5, strip] < 0.16, (path.name, strip, layer)
    print(path.name, "17–19 mm screw positions and both port strips checked on all 12 layers")


def duct(path):
    # Sample the previously unanchored 37.55 mm edge across the rear lip.
    interface = []
    for z, role, a, b in paths(path, 44.9):
        if not role.startswith("Support material"):
            continue
        if z == 4 and role.endswith("interface") and min(a[1], b[1]) < 60:
            interface.extend(p for p in samples(a, b) if abs(p[1] - 58.525) < 1)
        if 4.8 <= z <= 44.9 and min(a[1], b[1]) < 61 and max(a[1], b[1]) > 30:
            assert not any(
                106.15 < x < 143.95 and 31 < y < 60.5 for x, y in samples(a, b)
            ), (z, a, b)
    edge = samples((106.275, 58.525), (143.825, 58.525))
    assert interface and all(min(dist(p, q) for q in interface) < 0.35 for p in edge)
    print("Duct ledge supported and blocker clear")


def sleeve_ramps(path, x=125, y=105, angle=0):
    """Check support paths in the sleeve frame for plate 03 or compact A."""
    c, s = cos(angle * pi / 180), sin(angle * pi / 180)

    def local(point):
        dx, dy = point[0] - x, point[1] - y
        return dx * c + dy * s, dy * c - dx * s

    roof = False
    for z, role, a, b in paths(path, 81.2):
        if not role.startswith("Support material"):
            continue
        for u, v in samples(local(a), local(b)):
            # Include the bore roofs as well as the former ledge undersides.
            if 12 < z < 30:
                assert not (abs(u) < 4 and 47 < v < 71), ("mic", z, u, v)
            # Above Z53 the open window starts at X54.5. Its supports stay.
            if 15 < z < 66.5 and 49 < u < (54.5 if z >= 53 else 62):
                for centre in (-36.5, 30.5):
                    assert abs(v - centre) >= 4.5, ("cover", z, u, v)
            if 80 <= z <= 81 and 55 < u < 71 and abs(v) < 12 and role.endswith("interface"):
                roof = True
    assert roof, "missing support under the long port roof"
    print("Mic and cover ramps clear, port roof supported")


if __name__ == "__main__":
    folder = Path(__file__).resolve().parents[4] / "print/MK3S"
    names = ["00-FIT", "01-FEET", "02-FACE", "03-SHELL"]
    with (
        TemporaryDirectory() as tmp,
        ZipFile(folder / "Nodie-B-MK3S-PETG-CF-SD.zip") as archive,
    ):
        assert sorted(archive.namelist()) == [name + ".gcode" for name in names]
        jobs = [Path(archive.extract(name + ".gcode", tmp)) for name in names]
        for job in jobs[:3]:
            assert volume(job) == 0, job.name
        socket_seats(jobs[0], 124, 120)
        socket_seats(jobs[2], 125, 105)
        rim(jobs[2])
        duct(jobs[3])
        sleeve_ramps(jobs[3])
        print(f"Sleeve support estimate {volume(jobs[3]) * 1.27:.2f} g")
