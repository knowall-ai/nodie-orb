"""Display supplier reference surfaces and the mechanical B design in the studio."""

import json
import math
from pathlib import Path

from mathutils import Matrix, Vector
from pose import PIVOT, TILT

from .gasket_style import GASKET_RGB, GASKETS
from .preview_lead import SNAPSHOT


def cut_solid(name, vertices, triangles, plane, direction, window=False):
    """Weld coincident CAD face seams, then trim and cap the solid in mm."""
    import manifold3d as md
    import numpy as np

    vertices, indices = np.unique(vertices, axis=0, return_inverse=True)
    faces = indices.reshape(-1)[np.asarray(triangles)]
    solid = md.Manifold(md.Mesh64(vertices, faces.astype(np.uint64)))
    if solid.status() != md.Error.NoError:
        raise ValueError(f"{name} is not a closed mesh: {solid.status()}")
    trimmed = solid.trim_by_plane((direction, 0, 0), plane * direction)
    window_half_height = 42
    if window:
        # Open just the near side between the upper and lower shoulders.
        # Keep the original sleeve mesh for the wire clearance check.
        for sign in (1, -1):
            trimmed = trimmed + solid.trim_by_plane((0, 0, sign), window_half_height)
    if name == "Sleeve" and direction == 1:
        # Retain a continuous floor under the feet and the rear screw bosses.
        trimmed = trimmed + solid.trim_by_plane((0, 0, -1), 51)
        trimmed = trimmed + solid.trim_by_plane((0, 1, 0), 92)
    if name == "Clamp" and direction == 1:
        trimmed = trimmed + solid.trim_by_plane((0, -1, 0), -19)
    if trimmed.status() != md.Error.NoError or trimmed.volume() <= 0:
        raise ValueError(f"Invalid section through {name}")
    mesh = trimmed.to_mesh64()
    points, faces = mesh.vert_properties[:, :3], mesh.tri_verts
    cut = np.all(abs(points[faces, 0] - plane) < 1e-6, axis=1)
    if window:
        cut |= np.all(abs(abs(points[faces, 2]) - window_half_height) < 1e-6, axis=1)
    if name == "Sleeve" and direction == 1:
        cut |= np.all(abs(points[faces, 2] + 51) < 1e-6, axis=1)
        cut |= np.all(abs(points[faces, 1] - 92) < 1e-6, axis=1)
    if name == "Clamp" and direction == 1:
        cut |= np.all(abs(points[faces, 1] - 19) < 1e-6, axis=1)
    caps = np.flatnonzero(cut)
    if not len(caps):
        raise ValueError(f"Missing cut face on {name}")
    print(f"Closed section: {name}, {len(caps)} cap triangles", flush=True)
    return points.tolist(), faces.tolist(), caps.tolist()


def setup(args, obj, assign, material, shell, inside, metal, lip, rubber):
    folder = args.snapshots or Path("/tmp/ndfit")
    a = json.loads((folder / "assembly.json").read_text())
    purchased = json.loads((folder / "purchased.json").read_text())
    brass = material("Knurled brass", (0.58, 0.31, 0.07), 0.28, 0.73)
    black_steel = material("Black steel", (0.023, 0.027, 0.034), 0.36, 0.62)
    blue = material("I2S", (0.025, 0.16, 0.34), 0.33)
    green = material("Solder mask", (0.012, 0.21, 0.089), 0.37)
    grey = material("Nylon", (0.088, 0.099, 0.112), 0.49)
    gasket = material("Red foam gasket", GASKET_RGB, 0.72)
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
        "USB socket rim": metal,
        "USB socket tongue": grey,
        "USB socket housing": rubber,
        "Sleeve": shell,
        "Port cover": shell,
        "Clamp": grey,
        "Fascia": shell,
        "Audio hatch": shell,
        "Speaker chamber": grey,
        "Wire seal": rubber,
        **dict.fromkeys(GASKETS, gasket),
        "Amp terminal": green,
    }
    data = a["objects"]
    # Keep the rectangular clearance volume in the engineering checks only.
    del data["Cooler space"]
    for key, (verts, faces) in json.loads((folder / "cooler.json").read_text()).items():
        data[key] = ["cooler", verts, faces]
    aluminium = material("Anodised aluminium", (0.53, 0.56, 0.59), 0.35, 0.72)
    palette.update(
        {
            "Heatsink": aluminium,
            "Fan cover": aluminium,
            "Blower": inside,
            "Impeller": grey,
            "Fan screws": metal,
        }
    )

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
        "speaker": (201 if args.studio else 192, 67, -30),
        "cable": ((257 if args.hat else 267) if args.studio else 250, 80, 0),
        "rear": (298, 92, 0),
    }
    if args.hat:
        study = json.loads((folder / "hat-visual.json").read_text())
        for name, (x, y, z) in layout.items():
            layout[name] = (x + (-42 if x < 0 else 42), y, z)
        layout["hat"] = (0, 44, 0)
        materials = {
            "PCB": green,
            "Contacts": brass,
            "Pillar": brass,
            "Head": metal,
            "Fins": aluminium,
            "Spreader": grey,
        }
        for name, (v, t) in study["hat"].items():
            data["HAT " + name] = ["hat", v, t]
            palette["HAT " + name] = materials.get(name, inside)
    if args.review:
        from .options.a import views as review
        review.configure(data, palette, layout, material, gasket)
    wired = args.studio and args.exploded
    if wired or args.cutaway or args.section:
        section_face = material("Cut polymer", (0.26, 0.31, 0.36), 0.68)
    if args.cutaway or args.section:
        import bpy

        if folder.name == "option-a":
            from .options.a.display_view import add_display

            add_display(folder, args.hat, data, palette, material, inside)
        # Use the same estimated extension as the power diagram.
        lead = a
        if "Screw entry 1 M3x6" in data:
            lead = json.loads((folder / SNAPSHOT).read_text())
            data["USB power plug"] = ["lead", *lead["plug"]]
        orange = material("Power route", (1, 0.18, 0.018), 0.36)
        line = bpy.data.curves.new("Adapter jacket", "CURVE")
        line.dimensions = "3D"
        line.bevel_depth, line.bevel_resolution = 0.025, 5
        line.use_fill_caps = True
        path = line.splines.new("POLY")
        path.points.add(len(lead["wire"]) - 1)
        for pt, p in zip(path.points, lead["wire"]):
            pt.co = (*[q / 100 for q in p], 1)
        wire = bpy.data.objects.new("Internal USB-C", line)
        bpy.context.scene.collection.objects.link(wire)
        line.materials.append(orange)
        wire.rotation_euler = (-math.radians(TILT), 0, yaw)
        wire.location = rot @ (origin - tilt @ origin - Vector((0, 0.44, 0)))
        palette["USB power plug"] = orange
        palette["USB socket housing"] = orange

    if args.display:
        from .options.a.display_view import add_display

        add_display(folder, False, data, palette, material, inside)

    for name, (group, v, t) in data.items():
        if args.display and group not in ("front", "lock", "spacer", "pi", "cooler", "display"):
            continue
        if args.hat:
            if name.startswith("Screw board"):
                continue
        # The amplifier mounts on the removed half of the hatch.
        if args.section and (group == "amp" or name.startswith("Insert amp")):
            continue
        if (
            args.section
            and name.startswith(("Screw hatch", "Insert mic", "Screw mic"))
            and min(p[0] for p in v) > 4
        ):
            continue
        if (
            args.cooler
            and group != "cooler"
            and not (args.mounted and group == "pi" and name in purchased)
        ):
            continue
        if (group == "lead" and not (args.cutaway or args.section)) or (
            args.uncovered and group == "cover"
        ):
            continue
        if args.carrier and (
            group not in ("rear", "cable", "amp", "mic", "speaker") or name == "Duct seal"
        ):
            continue
        m = palette.get(name, assign(name))
        if name.startswith(("Insert", "Thread")):
            m = brass
        if name.startswith(("Screw", "Riser")):
            m = black_steel if name.startswith("Screw entry ") else metal
        if group == "cooler" and name.startswith(("Pin", "Spring")):
            m = metal if name.startswith("Spring") else grey
        caps = []
        if wired and name == "Sleeve":
            v, t, caps = cut_solid(name, v, t, 0, -1, window=True)
        if wired and not args.review and name in (
            "Insert hatch 2",
            "Insert hatch 3",
            "Insert cover 0",
            "Insert cover 1",
        ):
            continue
        profile = args.section and (
            (args.review and name in review.SECTION)
            or group in ("case", "cover", "lock")
            or name in ("Audio hatch", "Speaker chamber", "Chamber gasket", "Duct seal", "Driver gasket", "Magnet pad")
            or name.startswith(("Insert bridge", "Screw bridge"))
        )
        if profile or (
            args.cutaway
            and (
                name in ("Sleeve", "Clamp")
                or name.startswith(("Screw side", "Insert side"))
            )
        ):
            plane, direction = (4, -1) if profile else (-8, 1)
            distances = [(point[0] - plane) * direction for point in v]
            if max(distances) <= 0:
                continue
            if min(distances) < 0:
                v, t, caps = cut_solid(
                    name, v, t, plane, direction
                )
        ob = obj(name, [(x / 100, y / 100, z / 100) for x, y, z in v], t, m)
        ob.data.shade_smooth()
        ob.data.set_sharp_from_angle(angle=math.radians(32))
        if caps and name in (
            *(review.SECTION if args.review else ()),
            "Sleeve",
            "Audio hatch",
            "Fascia",
            "Clamp",
            "Speaker chamber",
            "Port cover",
        ):
            ob.data.materials.append(section_face)
            for index in caps:
                face = ob.data.polygons[index]
                face.material_index = 1
                face.use_smooth = False
        ob.rotation_euler.z = yaw
        if args.exploded:
            x, y, z = layout[group]
            if name in ("Speaker chamber", "Wire seal") or name.startswith("Screw bridge"):
                z += 48
                if name.startswith("Screw bridge"):
                    z += 11
            # Pull each seal off its mating parts. The two concentric
            # speaker rings share one shelf and separate here for clarity.
            if name == "Fascia":
                x -= 25
                z -= 10
            elif group == "front":
                x += 58
            if name == "MEMS seal":
                z += 13
            if name == "Magnet pad":
                z += 9
            if name in ("Chamber gasket", "Driver gasket", "Duct seal"):
                z -= {"Chamber gasket": 12, "Driver gasket": 29, "Duct seal": 42}[name]
            if group == "cover":
                distance = 0.94 if name.startswith("Screw") else 0.76
                ob.location += rot @ Vector((distance, 0, -0.26))
            if name.startswith("Screw foot"):
                z -= 16
            if name.startswith("Screw entry"):
                x, y, z = layout["rear"]
                x += 64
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
            if args.review:
                x, y, z = review.separate(name, x, y, z, layout)
            ob.location += Vector((x, -x / math.tan(yaw), z)) / 100 - rot @ Vector(
                (0, y / 100, 0)
            )
        elif args.cooler:
            ob.rotation_euler.x = math.radians(90)
            centre = (0.04, 0.2492, -0.03) if args.mounted else (-0.06, 0.2632, -0.03)
            ob.location = -(ob.rotation_euler.to_matrix() @ Vector(centre))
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


def sleeve_ramps(args, obj, shell, material):
    """View the three 60° slopes through the open rear of the uncut sleeve."""
    assembly = json.loads((args.snapshots / "assembly.json").read_text())
    _, points, faces = assembly["objects"]["Sleeve"]
    body = obj("Sleeve", [(x / 100, (y - 54) / 100, z / 100) for x, y, z in points], faces, shell)
    body.data.shade_smooth()
    body.data.set_sharp_from_angle(angle=math.radians(32))
    body.data.materials.append(material("Ramp highlight", (0.42, 0.85, 0.055), 0.48))
    # The rear-to-front print direction is -Y in the assembly coordinate frame.
    slope = math.sin(math.radians(60))
    targets = (Vector((-slope, 0.5, 0)), Vector((0, 0.5, -slope)))
    areas = [0, 0, 0]
    for face in body.data.polygons:
        for i, target in enumerate(targets):
            if (face.normal - target).length < 0.0001:
                face.material_index = 1
                areas[2 if i else int(face.center.z > 0)] += face.area * 10000
    if min(areas) < 100:
        raise ValueError(f"Missing ramp surface, areas in mm² {areas}")
    body.rotation_euler.x = math.radians(15)
    body.rotation_euler.z = math.radians(args.angle)
