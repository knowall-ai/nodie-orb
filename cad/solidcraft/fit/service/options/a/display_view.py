"""Common display colours and overlay meshes for the current gallery."""

import json
from itertools import pairwise


def colours(material):
    return {
        "22-pin DSI": material("DSI ribbon", (0.025, 0.79, 0.74), 0.31),
        "Display 5 V": material("Display supply", (1, 0.056, 0.18), 0.36),
        "Display GND": material("Display return", (0.92, 0.95, 1), 0.37),
    }


def add_display(folder, hat, data, palette, material, inside):
    layout = "hat" if hat else "pi"
    palette.update(colours(material))
    palette["GPIO socket"] = inside
    palette["tails and insulation"] = inside
    for name, mesh in json.loads(
        (folder / f"display-{layout}.json").read_text()
    ).items():
        data[name] = ["display", *mesh]


def exploded(pin, obj, cable, material, leads):
    """Open up both leads with the front stack. These are schematic spans."""
    from mathutils import Vector

    mats = colours(material)
    for name, x, sign in (("Display 5 V", -30.13, -1), ("Display GND", -25.05, 1)):
        cable(
            name,
            mats[name],
            0.79,
            [
                pin("screen", -28.1, 7.6, -18 + sign),
                pin("screen", -39, 12, -18 + 2 * sign),
                pin("Clamp", -32, 16, -20 + 2 * sign),
                pin("Board", -23, -22, -40 + 2 * sign),
                pin("Board", -19, 32, -47 + 2 * sign),
                pin("Heatsink", -26, 37, -43 + 2 * sign),
                pin("HAT PCB", -45 + sign * 2, 44 - sign * 2, -36),
                pin("HAT PCB", -42 + sign * 2, 57 - sign * 2, -15 + sign * 2),
                pin("HAT PCB", x, 55.1 - sign * 2, -14 + sign * 2),
                pin("HAT PCB", x, 55.1, -20),
            ],
        )
    controls = [
        pin("screen", -28.01, 7.15, -1.685),
        pin("screen", -39, 11, -1.685),
        pin("Clamp", -32, 16, 4),
        pin("Board", -34, -44, 39),
        pin("Board", -45, 18, 48),
        pin("Board", -35, 50, 43),
        pin("Board", 3, 55, 24),
        pin("Board", 10.5, 47, 16.5),
        pin("Board", 10.5, 31.656, 16.5),
    ]
    verts = []
    faces = []
    for i, (b, c) in enumerate(pairwise(controls)):
        a = controls[max(i - 1, 0)]
        d = controls[min(i + 2, len(controls) - 1)]
        for j in range(17 if i == len(controls) - 2 else 16):
            t = j / 16
            p = b + 0.5 * t * (
                c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a))
            )
            k = len(verts)
            verts.extend((p - Vector((0, 0, 0.065)), p + Vector((0, 0, 0.065))))
            if k:
                faces.append((k - 2, k - 1, k + 1, k))
    strip = obj("Display ribbon", verts, faces, mats["22-pin DSI"])
    strip.data.shade_smooth()
    strip.modifiers.new("Ribbon thickness", "SOLIDIFY").thickness = 0.006
    leads.append(strip)
