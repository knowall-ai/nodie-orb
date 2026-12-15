"""Exploded power and audio wiring. Use audio_harness and preview_lead for fit studies."""

import json
import math
from pathlib import Path

import bpy
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from .preview_lead import SNAPSHOT


def add_wiring(hat, snapshots, obj, material, socket=None):
    bpy.context.view_layer.update()
    scene = bpy.context.scene
    camera = scene.camera
    scale = camera.data.ortho_scale / 1200
    data = json.loads(
        Path(__file__)
        .with_name("audio-hat.json" if hat else "audio-pi.json")
        .read_text()
    )
    gpio = material("GPIO loom", (0.36, 0.79, 0.022), 0.4)
    amp = material("Amplifier loom", (1, 0.55, 0.023), 0.37)
    mic = material("Mic loom", (0.008, 0.54, 1), 0.34)
    pair = material("Speaker loom", (1, 0.13, 0.022), 0.37)
    plug = material("Inline plug", (0.055, 0.07, 0.1), 0.42)
    board = "HAT PCB" if hat else "Board"

    def pin(part, x, y, z):
        return bpy.data.objects[part].matrix_world @ (Vector((x, y, z)) / 100)

    def guide(x, y, depth):
        # Spread the bends across empty space in the fixed 1200 x 558 view.
        # These points are for illustration. Never derive cut lengths here.
        return camera.matrix_world @ Vector(
            ((x - 600) * scale, (279 - y) * scale, -depth)
        )

    def part(name, mat, transform):
        verts, faces = data[name]
        body = obj(name, [Vector(v) / 100 for v in verts], faces, mat)
        body.matrix_world = transform
        bevel = body.modifiers.new("Edge", "BEVEL")
        bevel.width, bevel.segments = 0.004, 3

    leads = []

    def cable(name, mat, radius, pts):
        line = bpy.data.curves.new(name, "CURVE")
        line.dimensions = "3D"
        line.bevel_depth, line.bevel_resolution = radius / 100, 4
        line.use_fill_caps = True
        spline = line.splines.new("BEZIER")
        spline.bezier_points.add(len(pts) - 1)
        for p, v in zip(spline.bezier_points, pts):
            p.co = v
            p.handle_left_type = p.handle_right_type = "AUTO"
        lead = bpy.data.objects.new(name, line)
        scene.collection.objects.link(lead)
        line.materials.append(mat)
        leads.append(lead)

    if socket:
        # The HAT version has upward solder tails. Rescale only the two
        # rectangular envelopes to the bounds checked by socket_fit.py.
        assert hat
        for key, zone in (
            ("GPIO socket", "GPIO socket"),
            ("GPIO fanout", "tails and insulation"),
        ):
            vertices, faces = data[key]
            bb = socket[zone]["xyz_min_max_mm"]
            lo = list(map(min, zip(*vertices)))
            hi = list(map(max, zip(*vertices)))
            data[key] = (
                [
                    [
                        bb[i] + (v[i] - lo[i]) * (bb[i + 3] - bb[i]) / (hi[i] - lo[i])
                        for i in range(3)
                    ]
                    for v in vertices
                ],
                faces,
            )

    for name, mat, parent in [
        ("GPIO socket", plug, board),
        ("GPIO fanout", gpio, board),
        ("Mic solder row", mic, "6049"),
        ("Amp solder row", amp, "amp"),
    ]:
        transform = bpy.data.objects[parent].matrix_world
        part(name, mat, transform)

    # Use the cutaway's right-angle male moulding on the Pi, even when the
    # GPIO socket is on the optional HAT. The female end moves with the hatch
    # layout. Connect to the actual rear face of its strain relief.
    lead = json.loads((snapshots / SNAPSHOT).read_text())
    power = material("USB-C extension", (0.51, 0.17, 0.95), 0.38)
    data["USB-C right-angle plug"] = lead["plug"]
    part("USB-C right-angle plug", power, bpy.data.objects["Board"].matrix_world)
    housing = "USB socket housing"
    lo, hi = (Vector(bpy.data.objects[housing].bound_box[k]) * 100 for k in (0, 6))
    mid = (lo + hi) / 2
    cable(
        "USB-C power",
        power,
        2.5,
        [
            pin("Board", -11, 28.84, 36.2),
            pin("Board", *lead["wire"][0]),
            pin("Board", -2, 28.84, 36.2),
            guide(439 if hat else 475, 214 if hat else 205, 10.8),
            guide(554, 196, 11.25),
            pin("Sleeve", 0, 0, 19),
            pin("Sleeve", 0, 50, 15),
            pin("Sleeve", 0, 103, 12),
            guide(857 if hat else 822, 193, 12.98 if hat else 12.79),
            guide(902 if hat else 866, 115 if socket else 144, 13.2),
            guide(964 if hat else 938, 113 if socket else 141, 13.35),
            pin(housing, mid.x, lo.y - 10, mid.z),
            pin(housing, mid.x, lo.y, mid.z),
        ],
    )

    # Rotate the inline connector so the halves face one another horizontally.
    x, y = (590, 378) if hat else (523, 392)
    centre = guide(x, y, 11.1)
    for side, name in [(-1, "Disconnect Pi"), (1, "Disconnect rear")]:
        anchor = Vector((36.5, 62.5, -16 + 4 * side)) / 100
        transform = Matrix.Translation(
            centre + Vector((side * 0.12, 0, 0))
        ) @ Matrix.Rotation(math.pi / 2, 4, "Y")
        part(name, plug, transform @ Matrix.Translation(-anchor))
    if socket:
        trunk = [
            pin(board, 18, 55.5, -21),
            pin(board, 19, 55.5, -13),
            pin(board, 31, 55.5, -13),
            pin(board, 33, 55.5, -34),
        ]
    else:
        trunk = [pin(board, 19, 51.126 if hat else 37.146, -32.35)]
    left = centre - Vector((0.155, 0, 0))
    right = centre + Vector((0.155, 0, 0))
    cable(
        "Pi trunk",
        gpio,
        2.4 if socket else 1.85,
        [
            *trunk,
            guide(585 if hat else 455, 351 if hat else 379, 11.15),
            guide(x - 53, y - 8, 11.1),
            left - Vector((0.09, 0, 0)),
            left,
        ],
    )
    cable(
        "Mic branch",
        mic,
        2.05 if socket else 1.45,
        [
            right + Vector((0, 0, 0.025)),
            guide(x + 56, y - 44, 11.65),
            pin("Sleeve", -4, 4, 5),
            pin("Sleeve", -4, 50, 5),
            pin("Sleeve", 2, 95, 0),
            guide(837 if hat else 804, 214, 12.44 if hat else 12.11),
            guide(851 if hat else 818, 152, 12.57),
            pin("6049", -20, 85.5, 47),
            pin("6049", -6.8, 85.5, 47),
        ],
    )
    cable(
        "Amplifier input",
        amp,
        2.05 if socket else 1.5,
        [
            right - Vector((0, 0, 0.025)),
            guide(x + 72, y - 30, 11.7),
            pin("Sleeve", 7, 5, -12),
            pin("Sleeve", 7, 50, -19),
            pin("Sleeve", 7, 94, -18),
            pin("amp", 29, 63, -5.5),
            pin("amp", 29, 84.7, -5.5),
        ],
    )
    if socket:
        # Keep the lead axial through the lifted cup, including its Ø4.2 bore.
        speaker_route = [
            guide(871, 177, 12.64),
            guide(907, 148, 12.95),
            *[pin("Speaker chamber", 14, 78, z) for z in (1, -7, -11, -14, -22, -42)],
            pin("speaker", 16.9, 78, -25),
        ]
    else:
        speaker_route = [
            guide(873 if hat else 841, 204, 12.43),
            guide(880 if hat else 849, 236, 12.61),
            guide(910 if hat else 882, 254, 12.8),
        ]
    cable(
        "Speaker pair",
        pair,
        1.4,
        [
            pin("Amp terminal", 28.9, 82, 10.9),
            pin("Amp terminal", 28.9, 82, 19),
            *speaker_route,
            pin("speaker", 16.9, 78, -30),
            pin("speaker", 14, 78, -33),
        ],
    )
    if socket:
        from .options.a.display_view import exploded

        exploded(pin, obj, cable, material, leads)
    check_exploded_paths(leads, snapshots, socket)
    return x, y


def check_exploded_paths(leads, snapshots, socket):
    """Check rendered jackets against the *uncut* sleeve and one another."""
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    _, vertices, faces = json.loads((snapshots / "assembly.json").read_text())[
        "objects"
    ]["Sleeve"]
    transform = bpy.data.objects["Sleeve"].matrix_world
    surfaces = {
        "uncut sleeve": BVHTree.FromPolygons(
            [transform @ (Vector(v) / 100) for v in vertices], faces, all_triangles=True
        )
    }
    if socket:
        for name in (
            "Speaker chamber",
            "Magnet pad",
            "Mic wedge",
            "Driver gasket",
            "Chamber gasket",
            "MEMS seal",
            "Duct seal",
            "Screw bridge 1 M3x8",
            "Screw bridge -1 M3x8",
            "HAT Fins",
            "HAT PCB",
            "Audio hatch",
            "Port cover",
        ):
            ob = bpy.data.objects[name]
            surfaces[name] = BVHTree.FromPolygons(
                [ob.matrix_world @ vert.co for vert in ob.data.vertices],
                [face.vertices[:] for face in ob.data.polygons],
            )
    for lead in leads:
        ob = lead.evaluated_get(deps)
        mesh = ob.to_mesh()
        try:
            tree = BVHTree.FromPolygons(
                [ob.matrix_world @ vert.co for vert in mesh.vertices],
                [face.vertices[:] for face in mesh.polygons],
            )
        finally:
            ob.to_mesh_clear()
        if lead.name in ("Display 5 V", "Display GND", "Display ribbon"):
            for name in ("Clamp", "Board", "Heatsink"):
                ob = bpy.data.objects[name]
                surfaces[name] = BVHTree.FromPolygons(
                    [ob.matrix_world @ v.co for v in ob.data.vertices],
                    [face.vertices[:] for face in ob.data.polygons],
                )
        for name, surface in surfaces.items():
            if tree.overlap(surface):
                raise ValueError(f"{lead.name} intersects {name} in the exploded view")
        surfaces[lead.name] = tree
