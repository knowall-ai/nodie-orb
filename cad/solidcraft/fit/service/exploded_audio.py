"""Audio leads in the separated studio assembly. See audio_harness for fit geometry."""

import json
import math
from pathlib import Path

import bpy
from mathutils import Matrix, Vector


def add_audio(hat, obj, material):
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

    for name, mat, parent in [
        ("GPIO socket", plug, board),
        ("GPIO fanout", gpio, board),
        ("Mic solder row", mic, "6049"),
        ("Amp solder row", amp, "amp"),
    ]:
        part(name, mat, bpy.data.objects[parent].matrix_world)

    # Rotate the inline connector so the halves face one another horizontally.
    x, y = (590, 421) if hat else (526, 436)
    centre = guide(x, y, 10.7)
    for side, name in [(-1, "Disconnect Pi"), (1, "Disconnect rear")]:
        anchor = Vector((36.5, 54.5 + 8 * hat, -16 + 4 * side)) / 100
        transform = Matrix.Translation(
            centre + Vector((side * 0.12, 0, 0))
        ) @ Matrix.Rotation(math.pi / 2, 4, "Y")
        part(name, plug, transform @ Matrix.Translation(-anchor))
    start = pin(board, 19, 51.126 if hat else 37.146, -32.35)
    left = centre - Vector((0.155, 0, 0))
    right = centre + Vector((0.155, 0, 0))
    cable(
        "Pi trunk",
        gpio,
        1.85,
        [
            start,
            guide(594 if hat else 460, 370 if hat else 400, 10.86),
            guide(x - 53, y - 10, 10.7),
            left - Vector((0.09, 0, 0)),
            left,
        ],
    )
    cable(
        "Mic branch",
        mic,
        1.45,
        [
            right - Vector((0, 0, 0.025)),
            guide(x + 80, y + (10 if hat else 20), 10.7),
            guide(734, 469 if hat else 494, 10.85),
            guide(912, 415 if hat else 440, 11.1),
            guide(982 if hat else 961, 310, 11.8),
            guide(962 if hat else 937, 144, 12.6),
            pin("6049", 22, 77.5, 47),
            pin("6049", 6.8, 77.5, 47),
        ],
    )
    cable(
        "Amplifier input",
        amp,
        1.5,
        [
            right + Vector((0, 0, 0.025)),
            guide(x + 80, y + (-2 if hat else 7), 10.7),
            guide(725, 451 if hat else 477, 10.85),
            guide(866 if hat else 835, 402 if hat else 430, 11.3),
            guide(892 if hat else 861, 327, 11.96),
            guide(884 if hat else 852, 270, 12.23),
            pin("amp", 29, 76.7, -5.5),
        ],
    )
    cable(
        "Speaker pair",
        pair,
        1.4,
        [
            pin("Amp terminal", 28.9, 74, 10.9),
            pin("Amp terminal", 28.9, 74, 19),
            guide(873 if hat else 841, 204, 12.43),
            guide(880 if hat else 849, 236, 12.61),
            guide(910 if hat else 882, 254, 12.8),
            pin("speaker", 16.9, 70, -30),
            pin("speaker", 14, 70, -33),
        ],
    )
    return x, y
