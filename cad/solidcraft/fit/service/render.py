"""Display supplier reference surfaces and the mechanical B design in the studio."""

import json, math
from mathutils import Matrix, Vector
from pathlib import Path
from pose import PIVOT, TILT


def setup(args, obj, assign, material, shell, inside, metal, lip, rubber):
    folder = args.snapshots or Path("/tmp/ndfit")
    a = json.loads((folder / "assembly.json").read_text())
    purchased = json.loads((folder / "purchased.json").read_text())
    brass = material("Knurled brass", (0.58, 0.31, 0.07), 0.28, 0.73)
    blue = material("I2S", (0.025, 0.16, 0.34), 0.33)
    green = material("Solder mask", (0.012, 0.21, 0.089), 0.37)
    grey = material("Nylon", (0.088, 0.099, 0.112), 0.49)
    palette = {
        "screen": assign("Waveshare 4 DSI C"),
        "Board": green,
        "Ports": metal,
        "Chip": inside,
        "Gold": brass,
        "Pads": metal,
        "amp": blue,
        "6049": blue,
        "speaker": lip,
        "Sleeve": shell,
        "Port cover": shell,
        "Clamp": grey,
        "Fascia": shell,
        "Audio hatch": shell,
        "Cooler space": metal,
        "Speaker chamber": grey,
        "Wire seal": rubber,
        "Chamber gasket": rubber,
        "Amp terminal": green,
    }
    data = a["objects"]
    for name, (v, t) in purchased.items():
        group = {
            "screen": "front",
            "speaker": "speaker",
            "amp": "amp",
            "Active pixels": "front",
            "Voice ring": "front",
            "Progress arc": "front",
        }.get(name, "pi")
        data[name] = [group, v, t]
    yaw = math.radians(args.angle)
    rot = Matrix.Rotation(yaw, 3, "Z")
    tilt = Matrix.Rotation(math.radians(-TILT), 3, "X")
    origin = Vector((0, PIVOT / 100, 0))
    layout = {
        "front": (-278, 6, 0),
        "lock": (-180, 17, 0),
        "spacer": (-129, 19, 0),
        "pi": (-87, 30, 0),
        "cooler": (-26, 37, 0),
        "case": (73, 51, 0),
        "cover": (73, 51, 0),
        "feet": (73, 51, -35),
        "mic": (174, 68, 48),
        "amp": (139, 82, 0),
        "speaker": (192, 67, -30),
        "cable": (250, 80, 0),
        "rear": (298, 92, 0),
    }
    for name, (group, v, t) in data.items():
        if group == "lead" or (args.uncovered and group == "cover"):
            continue
        if args.carrier and group not in ("rear", "cable", "amp", "mic", "speaker"):
            continue
        m = palette.get(name, assign(name))
        if name.startswith("Insert"):
            m = brass
        if name.startswith(("Screw", "Riser")):
            m = metal
        ob = obj(name, [(x / 100, y / 100, z / 100) for x, y, z in v], t, m)
        ob.data.shade_smooth()
        ob.data.set_sharp_from_angle(angle=math.radians(32))
        ob.rotation_euler.z = yaw
        if args.exploded:
            x, y, z = layout[group]
            if name in (
                "Speaker chamber",
                "Wire seal",
                "Magnet pad",
                "Chamber gasket",
            ) or name.startswith("Screw bridge"):
                z += 48
                if name.startswith("Screw bridge"):
                    z += 11
            if group == "cover":
                distance = 0.94 if name.startswith("Screw") else 0.76
                ob.location += rot @ Vector((distance, 0, -0.26))
            if name.startswith("Screw hatch"):
                x += 22
            if name.startswith("Screw display"):
                x += 16
            if name.startswith("Screw rim"):
                x += 15
            if name.startswith("Screw board"):
                x += 19
            if name.startswith("Screw side"):
                pos = Vector(tuple((min(col) + max(col)) / 2 for col in zip(*v)))
                pos.y = 0
                ob.location += rot @ (pos.normalized() * 0.20)
            ob.location += Vector((x, -x / math.tan(yaw), z)) / 100 - rot @ Vector(
                (0, y / 100, 0)
            )
        elif args.carrier:
            ob.location = rot @ Vector((0, -0.75, 0))
        else:
            ob.rotation_euler.x = -math.radians(TILT)
            ob.location = rot @ (origin - tilt @ origin - Vector((0, 0.44, 0)))
            if args.underside:
                ob.rotation_euler.x += math.radians(44)
                ob.location = -(ob.rotation_euler.to_matrix() @ origin)
        if name == "Active pixels":
            tex = ob.data.uv_layers.new()
            for loop in ob.data.loops:
                x, y, z = ob.data.vertices[loop.vertex_index].co
                tex.data[loop.index].uv = (
                    (474 + 491 * x + 77 * z) / 1024,
                    1 - (407 - 519 * z) / 1024,
                )
