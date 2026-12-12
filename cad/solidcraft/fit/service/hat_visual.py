"""Generate meshes for the optional AI HAT+ 2 exploded views.

The heat spreader, fins and pin tips are illustrative detail inside the study
layout. Keep the conservative solid heatsink in audio_fit.py for fit checks.
"""

import json

import cadquery as cq

import enclosure as e
from audio_fit import centre_route, flat_cup, hat_study
from enclosure import Y, block, tube
from scene import mesh
from vendor import CACHE


def board():
    h = hat_study()
    edge = h["PCB"].BoundingBox().ymax
    # RP-009655-MM-6 p.4. Pin engagement above the board is unverified.
    parts = {"PCB": h["PCB"], "Header": h["Header base"]}
    parts["Contacts"] = cq.Compound.makeCompound(
        [
            block(-30.13 + 2.54 * i - 0.32, edge, z - 0.32, 0.64, 4.8, 0.64)
            for i in range(20)
            for z in (-28.77, -26.23)
        ]
    )
    for kind in ("Pillar", "Head"):
        parts[kind] = cq.Compound.makeCompound(
            [s for name, s in h.items() if name.startswith(kind + " ")]
        )
    parts["Clips"] = cq.Compound.makeCompound(
        [tube((x, edge + 2.7, z), 2.3, 6.2, Y) for x, z in [(-35, 15.5), (23, -21.5)]]
    )
    # Use the same outline as the collision envelope. The ribs reflect the
    # manufacturer's fin pattern, not measured extrusion dimensions.
    parts["Spreader"] = h["Sink"].intersect(block(-40, edge + 1.8, -25, 70, 1.4, 45))
    parts["Fins"] = cq.Compound.makeCompound(
        [
            block(-32.8 + i * 3.35, edge + 3.2, -24 + j * 4.89, 1.85, 2.0, 3.1)
            for i in range(18)
            for j in range(9)
            if not (i >= 12 and j >= 6) and not (i >= 16 and j == 0)
        ]
    )
    parts["Chips"] = cq.Compound.makeCompound(
        [block(-19, edge, -10, 15, 1.8, 15), block(0.5, edge, -10, 10, 1.8, 14.5)]
    )
    parts["PCIe"] = block(-33.45, edge, -12, 2.15, 1.7, 14)
    return parts


if __name__ == "__main__":
    snapshots = CACHE / "access"
    # Build the same centred rear assembly used by audio_fit. Keep the
    # standard Pi-only snapshot unchanged. The exploded offsets separate
    # parts, so the existing sleeve is shown only for orientation.
    e.USB_X = e.USB_Z = 0
    e.rear()
    e.parts["Speaker chamber"] = flat_cup(e.parts["Speaker chamber"])
    payload = {
        "wire": list(centre_route(8)),
        "hat": {name: mesh(s) for name, s in board().items()},
        "rear": {
            name: [e.groups[name], *mesh(shape)] for name, shape in e.parts.items()
        },
    }
    (snapshots / "hat-visual.json").write_text(json.dumps(payload))
