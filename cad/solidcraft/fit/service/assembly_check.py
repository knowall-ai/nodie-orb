"""Check assembly order and tool access on the exported Design B STEP parts."""

import json
from pathlib import Path

import cadquery as cq

from check import common, overlap
from enclosure import RIM_RADIUS, SIDE_SEAT, TILT, block, pitch, polar, rotate, tube
from enclosure import REAR_SHIFT, ENTRY_SLOT_R, ENTRY_TRAVEL, USB_OPENING, USB_X, USB_SEAT, USB_Z
from enclosure import ENTRY_DEPTH, ENTRY_DROP, ENTRY_WEB, ENTRY_SEAT_R, ENTRY_LIP
from fasteners import cylinders
from vendor import bounds

# Obstructions present at the point each joint is tightened. Fit the socket
# off the hatch, and attach the front module to the Pi outside the sleeve.
front = ("Fascia", "Clamp")
rear = ("Audio hatch", "Speaker chamber")
socket = ("USB socket housing", "USB socket rim")
stages = {
    "foot": ("Sleeve", "Foot FL", "Foot FR", "Foot RL", "Foot RR"),
    "rim": front,
    "display": front,
    "board": front + ("Cooler space",),
    "bridge": rear,
    "entry": rear + socket,
    "mic": rear + socket + ("MEMS saddle",),
    "mems": ("MEMS saddle",),
    "amp": rear + socket + ("MEMS saddle", "Amp terminal"),
    "hatch": ("Audio hatch", "Sleeve"),
    "side": ("Sleeve", "Port cover"),
    "cover": ("Sleeve", "Port cover"),
}


def check(edition, *, step=None):
    asm = cq.Assembly.load(str(step) if step else f"Nodie-B-{edition}.step")
    parts = {name.split("/")[-1]: pitch(s.moved(loc), TILT) for s, name, loc, _ in asm}
    parts["Cooler space"] = block(-37.75, 30.6, -24.25, 63.5, 13.7, 42.5)
    parts["Amp terminal"] = block(24.9, 69.4 + REAR_SHIFT, 4, 8, 10, 7)
    boxes = {
        key: bounds(parts[key]) for key in set().union(*stages.values()) if key in parts
    }

    def clashes(tool, keys):
        b = bounds(tool)
        return [
            k
            for k in keys
            if k in parts and overlap(b, boxes[k]) and common(tool, parts[k]) > 1e-4
        ]

    issues = []
    tests = 0
    entry = []
    # Audit each full pilot wall, actual insert approach and clamping lands.
    for angle in (0, 90, 180, 270):
        pos = polar(RIM_RADIUS, 9, angle)
        wall = tube(pos, 2.9, 3).cut(tube(pos, 1.6, 3))
        assert abs(common(wall, parts["Fascia"]) - wall.Volume()) < 1e-4
        assert (
            common(tube(polar(RIM_RADIUS, 12, angle), 2.2, 10), parts["Fascia"]) < 1e-5
        )
        # Check matching strips of plastic on either side of the mating plane,
        # beyond the pilot and inside the 10 mm pads.
        for name, rad in [("Sleeve", SIDE_SEAT), ("Clamp", SIDE_SEAT - 0.2)]:
            pad = rotate(block(rad, 21, 2.5, 0.2, 6, 1.5), angle + 45)
            assert abs(common(pad, parts[name]) - pad.Volume()) < 1e-4
    for k, s in parts.items():
        if not k.startswith("Screw "):
            continue
        family = k.split()[1]
        # The longest cylindrical face is the shank, the widest is the head.
        faces = list(cylinders(s))
        r, a, b = max(faces, key=lambda row: row[0])
        _, p, q = max(faces, key=lambda row: (row[2] - row[1]).Length)
        head, seat = sorted(
            [a, b], key=lambda v: (v - (p + q) * 0.5).Length, reverse=True
        )
        axis = (head - seat).normalized()
        if family == "entry":
            # Check the countersink, through-slot and external plug independently.
            hatch = parts["Audio hatch"]
            outer = hatch.BoundingBox().ymax
            mouth = parts["USB socket rim"].BoundingBox().ymax
            plug = block(USB_X - 7, mouth, USB_Z - 4, 14, 30, 8)
            lower = min(
                min(a.y, b.y)
                for radius, a, b in cylinders(hatch)
                if radius == ENTRY_SLOT_R
                and abs(abs(a.x - seat.x) - ENTRY_TRAVEL) < 1e-3
                and abs(a.z - seat.z) < 1e-3
            )
            assert abs(outer - lower - ENTRY_WEB) < 0.001
            assert abs(outer - seat.y - ENTRY_DROP - ENTRY_LIP) < 0.001
            crown = s.BoundingBox().ymax
            assert abs(crown - outer + ENTRY_DROP) < 1e-4
            assert mouth - crown >= 1.1 - 1e-5
            assert common(plug, hatch) < 1e-5
            assert abs(lower - s.BoundingBox().ymin - 3.7) < 0.001
            # The female part is provisional. Test each extreme with the
            # screw and its threaded centre moving together relative to the hatch.
            pitches = []
            for dx in (-ENTRY_TRAVEL, 0, ENTRY_TRAVEL):
                px = seat.x + dx
                pitches.append(round(2 * abs(px - USB_X), 3))
                screw = s.translate((dx, 0, 0))
                assert common(screw, hatch) < 1e-5
                assert common(plug, screw) < 1e-5
                # A further 0.05 mm of travel must contact both tapered lands.
                deeper = screw.translate((0, -0.05, 0))
                for sign in (-1, 1):
                    land = block(px - 0.25, lower, seat.z + sign * 2.2 - 0.3, 0.5, ENTRY_WEB, 0.6)
                    assert common(deeper, hatch.intersect(land)) > 0.005
                assert common(tube((px, lower, seat.z), ENTRY_SLOT_R, ENTRY_WEB + 0.01), hatch) < 1e-5
                for sign in (-1, 1):
                    pad = block(px - 0.7, lower, seat.z + sign * 2.2 - 0.3, 1.4, ENTRY_WEB - ENTRY_DEPTH, 0.6)
                    assert abs(common(pad, hatch) - pad.Volume()) < 1e-4
            assert sorted(pitches) == [17, 18, 19]
            gap = abs(seat.x - USB_X) - USB_OPENING / 2 - ENTRY_SEAT_R - ENTRY_TRAVEL
            assert gap >= 0.85 - 1e-5
            # Verify the ligament between each seat and the USB opening.
            x = min(seat.x, USB_X) + (ENTRY_SEAT_R + ENTRY_TRAVEL if seat.x < USB_X else USB_OPENING / 2)
            web = block(x, lower, seat.z - 0.2, gap, outer - lower, 0.4)
            assert abs(common(web, hatch) - web.Volume()) < 1e-4
            assert common(s, hatch) < 1e-5
            entry.append(
                {
                    "x_mm": round(seat.x, 2),
                    "checked_pitches_mm": sorted(pitches),
                    "head_above_surface_mm": round(crown - outer, 4),
                    "assumed_socket_projection_mm": round(mouth - outer, 4),
                    "plug_shroud_width_height_mm": [14, 8],
                    "axial_clearance_to_shroud_mm": round(mouth - crown, 4),
                    "web_mm": round(outer - lower, 3),
                    "straight_slot_depth_mm": round(outer - lower - ENTRY_DEPTH, 3),
                    "thread_reach_mm": round(lower - s.BoundingBox().ymin, 3),
                    "opening_ligament_mm": round(gap, 3),
                }
            )
            # The widest part of the head enters the short straight lip.
            seat = head
        # Allow for the head entering its counterbore and a slim straight driver.
        tool = tube((seat + axis * 0.01).toTuple(), max(r, 1.75), 80, axis.toTuple())
        hits = clashes(tool, stages[family])
        if hits:
            issues.append([k, hits])
        tests += 1
    # Advance the full flange to its inside bearing face and test the
    # narrower projecting nose through the remaining hatch thickness.
    path = block(USB_X - 18.5, 42, USB_Z - 6, 37, USB_SEAT + REAR_SHIFT - 42, 12)
    assert abs(parts["USB socket housing"].BoundingBox().ymax - USB_SEAT - REAR_SHIFT) < 1e-4
    assert common(parts["USB socket rim"], parts["Audio hatch"]) < 1e-5
    hits = clashes(path, rear + ("MEMS saddle",))
    if hits:
        issues.append(["socket approach", hits])
    assert len(entry) == 2
    print(edition, tests, issues, entry, flush=True)
    return {
        "screw_approaches": tests,
        "rim_pilot_full_wall_checked_mm": 1.3,
        "side_joint_bearing_pads_checked": 4,
        "conflicts_in_staged_order": issues,
        "socket_envelope_only": True,
        "socket_head_checks": entry,
    }


if __name__ == "__main__":
    results = {s: check(s) for s in ("access",)}
    assert all(not v["conflicts_in_staged_order"] for v in results.values())
    Path("assembly-check.json").write_text(json.dumps(results, indent=2) + "\n")
