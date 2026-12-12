"""Static desk-contact estimate. Python 3, standard library. See STABILITY.md."""

import json
import struct
from math import atan2, cos, degrees, radians, sin
from pathlib import Path

CHECK = json.loads(Path(__file__).with_name("acoustic-check.json").read_text())[
    "access"
]
CONTACTS = CHECK["desk_contacts"]
TILT = radians(CHECK["screen_back_tilt_deg"])
FLOOR = CONTACTS["Foot FL"]["centre_mm"][2]

# Assumed socket mouth is 1 mm proud of the hatch surface.
USB_MOUTH = (0, 103.5, 0)

# Mass (g), x, y, z in mm in the untilted screen frame. Update after weighing.
PARTS = {
    "fascia": (41.53, -0.01, 5.42, 0.01),
    "clamp": (23.95, 0.46, 17.39, 0.1),
    "cover": (13.43, 61.87, 35.31, -1.51),
    "sleeve": (165.14, -1.59, 64.48, -3.4),
    "hatch": (42.67, 0.28, 94.12, -2.18),
    "cup": (11.79, -0.06, 75.95, -21.12),
    "saddle": (1.58, 0.0, 70.92, 38.07),
    "front feet": (7.5, 0.03, 25.71, -70.05),
    "rear feet": (7.01, 0.02, 84.71, -65.1),
    "foot inserts": (1.08, 0, 54.62, -64.02),
    "foot screws": (3.55, 0, 55.09, -69.34),
    "inserts and spacers": (11.07, -1.59, 39.79, -0.43),
    "screws": (20.49, 1.18, 42.75, 1.26),
    "speaker": (27.3, 0, 75, -26),
    "display": (135, 0, 5, 0),
    "Pi": (46, 13, 30, -3),
    "cooler": (23, -6, 36, -3),
    "mic and amp": (5, 15, 81, 16),
    "wiring and USB": (25, -8, 59, 16),
    "seals": (4, 0, 39, -15),
}


def desk(x, y, z):
    return (
        x,
        44 + (y - 44) * cos(TILT) + z * sin(TILT),
        z * cos(TILT) - (y - 44) * sin(TILT) - FLOOR,
    )


def centre(parts):
    total = sum(row[0] for row in parts)
    coords = [sum(row[0] * row[i] for row in parts) / total for i in (1, 2, 3)]
    return total, desk(*coords)


def assess(mass, com, radius_fraction):
    # The centre of pressure must lie inside every tangent of the contact hull.
    weight = mass * 9.80665 / 1000
    gx, gy, gz = com
    tangents = []
    for i in range(3600):
        angle = radians(i / 10)
        nx, ny = cos(angle), sin(angle)
        bound = max(
            nx * p["centre_mm"][0]
            + ny * p["centre_mm"][1]
            + radius_fraction * p["width_mm"] / 2
            for p in CONTACTS.values()
        )
        tangents.append((nx, ny, bound, bound - nx * gx - ny * gy))

    def threshold(fx, fy, pos, fz=0):
        x, y, h = pos
        limits = []
        for nx, ny, bound, margin in tangents:
            arm = h * (nx * fx + ny * fy) + fz * (bound - nx * x - ny * y)
            if arm > 1e-8:
                limits.append(weight * margin / arm)
        return min(limits)

    def touch(z):
        return threshold(0, cos(TILT), desk(0, 1, z), -sin(TILT))

    mid = (0, 0, 75)
    return {
        "min margin mm": min(t[3] for t in tangents),
        "min tilt deg": degrees(atan2(min(t[3] for t in tangents), gz)),
        "front": threshold(0, -1, mid),
        "rear": threshold(0, 1, mid),
        "left": threshold(-1, 0, mid),
        "right": threshold(1, 0, mid),
        "touch centre": touch(0),
        "touch top": touch(50),
        "USB rear": threshold(0, 1, desk(*USB_MOUTH)),
    }


def exterior():
    """Undo export.py print rotations. Feet are already in desk coordinates."""
    for name, restore in (
        ("Sleeve-access", lambda x, y, z: desk(x, 102 - z, y)),
        ("Fascia", lambda x, y, z: desk(x, z - 1.8, -y)),
        ("Audio-hatch", lambda x, y, z: desk(x, 102.5 - z, y)),
        ("Port-cover", lambda x, y, z: desk(z + 54.5, y, -x)),
        *((name.replace(" ", "-"), lambda x, y, z: (x, y, z)) for name in CONTACTS),
    ):
        raw = (Path(__file__).parent / "print" / (name + ".stl")).read_bytes()
        assert len(raw) == 84 + 50 * struct.unpack_from("<I", raw, 80)[0]
        for tri in struct.iter_unpack("<12fH", raw[84:]):
            for i in (3, 6, 9):
                yield restore(*tri[i : i + 3])


def hull(points):
    """Lower convex envelope of a vertical projection of the body."""
    result = []
    for x, z in sorted(set(points)):
        while len(result) > 1:
            (a, b), (c, d) = result[-2:]
            if (c - a) * (z - b) > (d - b) * (x - a):
                break
            result.pop()
        result.append((x, z))
    return result


def roll(profile, offset, height):
    # Raise the tilted device just enough for its lowest point to touch the desk.
    for step in range(901):
        angle = radians(step / 10)
        co, si = cos(angle), sin(angle)
        rise = max((x - offset) * si + (height - z) * co for x, z in profile) - height
        yield rise, step / 10


def cable_pull(profile, mass, com):
    """Horizontal pull through the socket centre, with no slip or yaw."""
    weight = mass * 9.80665 / 1000
    _, y_socket, z_socket = desk(*USB_MOUTH)
    _, y_mass, z_mass = com
    first = assess(mass, com, 1)["USB rear"]
    # For each tilt up to the gravity peak, balance the cable moment against
    # the restoring moment about the current lowest point on the curved shell.
    peak = max(roll(profile, y_mass, z_mass))[1]
    forces = {0: first}
    for step in range(1, round(peak * 10) + 1):
        a = radians(step / 10)
        co, si = cos(a), sin(a)
        y, z = max(profile, key=lambda p: p[0] * si - p[1] * co)
        lever = (z_socket - z) * co - (y_socket - y) * si
        restoring = (y - y_mass) * co + (z - z_mass) * si
        if lever <= 0:
            raise ValueError("Socket reaches the desk before the gravity peak")
        forces[step] = weight * max(restoring, 0) / lever
    return {
        "onset N": first,
        "required grip at onset (F/W)": first / weight,
        "largest balancing force N": max(forces.values()),
        **{
            f"at {i // 10} degrees N": forces[i] for i in (100, 200, 300) if i in forces
        },
    }


if __name__ == "__main__":
    points = set(exterior())
    assert abs(min(p[2] for p in points)) < 0.01
    directions = {"rear": (0, 1), "front": (0, -1), "right": (1, 0), "left": (-1, 0)}
    profiles = {
        k: hull((dx * x + dy * y, z) for x, y, z in points)
        for k, (dx, dy) in directions.items()
    }
    nominal = (PARTS["display"][0], PARTS["wiring and USB"][0])
    for display, cables in [nominal, (90, 45), (180, 15)]:
        case = dict(PARTS)
        case["display"] = (display, *PARTS["display"][1:])
        case["wiring and USB"] = (cables, *PARTS["wiring and USB"][1:])
        mass, com = centre(case.values())
        print(
            "Display, wiring, total (g), COM (mm)",
            display,
            cables,
            round(mass),
            tuple(round(i, 1) for i in com),
        )
        cable = cable_pull(profiles["rear"], mass, com)
        print("Cable pull", {k: round(v, 3) for k, v in cable.items()})
        for fraction in [1, 0.5, 0]:
            print(
                fraction,
                {k: round(v, 2) for k, v in assess(mass, com, fraction).items()},
            )

        for k, (dx, dy) in directions.items():
            rise, angle = max(roll(profiles[k], dx * com[0] + dy * com[1], com[2]))
            print(
                f"{k} peak {angle:.1f} deg, rise {rise:.2f} mm, {mass * 9.80665 * rise / 1e6:.3f} J"
            )
