"""Option C. Fasten both acoustic modules to the sleeve normal to their seals."""

import cadquery as cq

import enclosure as enc
from enclosure import DOME_R, DOME_Y, NZ, TILT, Z, block, bolt, pitch, socket, tube
from option_export import save

# Millimetres in the unpitched mechanical frame. Z is parallel to the face.
SX, SY, SZ = 24.5, 65, -45.5
MX, MY, MZ = 12.85, 75.5, 44
SIDES = (-1, 1)
LAND = 5  # axial thickness under both types of screw head


def build():
    enc.parts.clear()
    enc.groups.clear()
    parts = {
        n.split("/")[-1]: pitch(s.moved(loc), TILT)
        for s, n, loc, c in cq.Assembly.load("Nodie-B-access.step")
    }
    hatch = parts["Audio hatch"]
    # Separate from the hatch. Preserve the acoustic throat and bridge posts.
    shelf = hatch.intersect(block(-32, 45, -47, 64, 52.5, 37))
    parts["Audio hatch"] = hatch.cut(
        block(-32, 45, -47, 64, 53.5, 37), block(-17, 60, 32, 34, 38.5, 12)
    ).clean()
    # Keep the MEMS PCB datum, mounting bores and clearance underneath.
    saddle = parts["MEMS saddle"].intersect(block(-8.6, 67, 33, 17.2, 9, 13))
    saddle = saddle.fuse(block(-16.35, 67.8, 33, 32.7, 11.2, 5))
    dome = cq.Solid.makeSphere(DOME_R, (0, DOME_Y, 0), angleDegrees1=-90)
    pads, drills = [], []
    for side in SIDES:
        x = side * SX
        # Remove the former cantilever rib back to the end of the wing.
        shelf = shelf.cut(block(22.6 if side > 0 else -32, 77.25, -46, 9.4, 21, 36))
        tag = f"shelf {side}"
        # Fill the foot of each wing flat to the shelf datum for bed contact.
        shelf = shelf.fuse(
            block(x - 5, SY - 5, SZ, 10, 17, 3.5), tube((x, SY, SZ), 4, 7, Z)
        )
        shelf = socket(shelf, tag, (x, SY, SZ), Z, 3, "speaker")
        bolt(tag, (x, SY, SZ - LAND), Z, 3, 10, "speaker")
        # Web into the rear wall. Keep clear of the keyed sockets on the skin.
        pads.append(
            cq.Workplane("YZ", origin=(x - 4, 0, 0))
            .polyline(
                [
                    (SY - 5, SZ),
                    (SY + 10, SZ),
                    (91, -54.75),
                    (91, -55),
                    (SY + 10, -55),
                    (SY + 10, -74),
                    (SY - 5, -74),
                ]
            )
            .close()
            .extrude(8)
            .val()
            .intersect(dome)
        )
        drills.extend(
            [
                tube((x, SY, SZ + 0.2), 1.7, 30, NZ),
                tube((x, SY, SZ - LAND), 3.3, 26, NZ),
            ]
        )

        x = side * MX
        tag = f"mic {x}"
        saddle = saddle.fuse(tube((x, MY, 33), 3.5, MZ - 33, Z))
        saddle = socket(saddle, tag, (x, MY, MZ), NZ, 2, "mic")
        bolt(tag, (x, MY, MZ + LAND), NZ, 2, 8, "mic")
        pads.append(
            cq.Workplane("YZ", origin=(x - 3.8, 0, 0))
            .polyline(
                [(MY - 3.8, MZ), (MY + 3.8, MZ), (97, 54.25), (97, 74), (MY - 3.8, 74)]
            )
            .close()
            .extrude(7.6)
            .val()
            .intersect(dome)
        )
        drills.extend(
            [tube((x, MY, MZ - 0.2), 1.2, 30, Z), tube((x, MY, MZ + LAND), 2.4, 26, Z)]
        )
    parts.update(enc.parts)
    parts["Speaker shelf"] = shelf.clean()
    parts["MEMS saddle"] = saddle.clean()
    parts["Sleeve"] = parts["Sleeve"].fuse(*pads).cut(*drills).clean()
    return parts


if __name__ == "__main__":
    from verify import verify

    parts = build()
    verify(parts)
    save(parts, "c")
