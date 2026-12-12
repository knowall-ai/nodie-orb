"""Cycles views of the hatch study. Distances in the CAD snapshot are mm."""

import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

data = json.loads(Path("local/scene.json").read_text())
slide = "Sliding carrier" in data
mode = sys.argv[1]
width = int(sys.argv[2]) if len(sys.argv) > 2 else 1360
samples = int(sys.argv[3]) if len(sys.argv) > 3 else 12
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = samples
scene.cycles.max_bounces = 5
scene.cycles.use_denoising = True
scene.cycles.sample_clamp_indirect = 3
scene.render.resolution_x = width
scene.render.resolution_y = round(width * 0.61)
scene.render.resolution_percentage = 100
scene.view_settings.view_transform = "Khronos PBR Neutral"
scene.world = bpy.data.worlds.new("Studio")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (
    0.15,
    0.19,
    0.25,
    1,
)
scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.52
scene.render.filepath = str(Path(f"{mode}.png").resolve())
scene.render.image_settings.color_mode = "RGB"


def mat(name, rgb, rough, metal=0, grain=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    tree = m.node_tree
    bs = tree.nodes.get("Principled BSDF")
    for key, value in zip(
        ["Base Color", "Metallic", "Roughness"], [(*rgb, 1), metal, rough]
    ):
        bs.inputs[key].default_value = value
    if grain:
        tex = tree.nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = 550
        bump = tree.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = grain
        bump.inputs["Distance"].default_value = 0.00055
        coords = tree.nodes.new("ShaderNodeTexCoord")
        tree.links.new(coords.outputs["Object"], tex.inputs["Vector"])
        tree.links.new(tex.outputs["Fac"], bump.inputs["Height"])
        tree.links.new(bump.outputs["Normal"], bs.inputs["Normal"])
    return m


shell = mat("Graphite", (0.08, 0.096, 0.125), 0.49, 0, 0.18)
green = mat("Retainer", (0.27, 0.68, 0.008), 0.38, 0, 0.12)
socket = mat("Socket", (0.012, 0.016, 0.022), 0.57, 0, 0.11)
steel = mat("Steel", (0.54, 0.59, 0.68), 0.29, 0.82)
brass = mat("Brass", (0.8, 0.38, 0.06), 0.33, 0.73)
grey = mat("Chamber", (0.12, 0.14, 0.17), 0.45, 0, 0.08)
rubber = mat("Pad", (0.022, 0.026, 0.034), 0.7)
for name, (verts, faces) in data.items():
    if name.startswith(
        (
            "Screw hatch",
            "Screw amp",
            "Insert amp",
            "Screw mic",
            "Insert mic",
            "Screw mems",
            "Insert mems",
            "MEMS",
        )
    ):
        continue
    if mode == "exploded" and name.startswith(
        ("Speaker", "Wire", "Screw bridge", "Chamber", "Duct", "Driver", "Magnet")
    ):
        continue
    color = shell
    if name in ("Clamp bridge", "Sliding carrier"):
        color = green
    elif name in ("Tongue", "Speaker chamber"):
        color = grey
    elif name == "Socket":
        color = socket
    elif name.startswith(("Screw", "Liner")):
        color = steel
    elif name.startswith("Insert"):
        color = brass
    elif name.endswith(("pad", "seal", "gasket")) or name.startswith("Pad"):
        color = rubber
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([[x / 100 for x in p] for p in verts], [], faces)
    mesh.update()
    mesh.shade_smooth()
    mesh.set_sharp_from_angle(angle=math.radians(32))
    ob = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(ob)
    mesh.materials.append(color)
    if name not in ("Liner", "Tongue"):
        bev = ob.modifiers.new("Edge highlight", "BEVEL")
        bev.width = 0.00085
        bev.segments = 3
        bev.limit_method = "ANGLE"
        bev.harden_normals = True
    if mode == "exploded":
        if slide and name.startswith(("Socket", "Liner", "Tongue", "Sliding", "Pad")):
            ob.location.x = -0.485
        if not slide:
            if name in ("Socket", "Liner", "Tongue"):
                ob.location.y = -0.275
            if name.startswith("Pad"):
                ob.location.y = -0.475
            if name == "Clamp bridge":
                ob.location.y = -0.58
            if name.startswith("Screw clamp"):
                ob.location.y = -0.75

if mode == "inside":
    # An illustrative local tail only, not a routed harness.
    curve = bpy.data.curves.new("Cable exit", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.025
    curve.bevel_resolution = 5
    line = curve.splines.new("POLY")
    pts = [(-24, 74, -1.5), (-24, 70, -1.5)]
    for i in range(1, 91):
        t = math.radians(i)
        pts.append((-24 - 15 * (1 - math.cos(t)), 70 - 15 * math.sin(t), -1.5))
    pts.append((-100, 55, -1.5))
    line.points.add(len(pts) - 1)
    for pt, xyz in zip(line.points, pts):
        pt.co = (*[q / 100 for q in xyz], 1)
    curve.materials.append(rubber)
    scene.collection.objects.link(bpy.data.objects.new("Lead", curve))


def point(ob, at):
    ob.rotation_euler = (at - ob.location).to_track_quat("-Z", "Y").to_euler()


views = {
    "inside": ((-24, 86, -1.5), (-0.48, -1, 0.37), 78),
    "outside": ((-24, 93, -1.5), (0.12, 1, 0.16), 44),
    "exploded": ((-51, 86, -1.5), (-0.28, -1, 0.55), 108)
    if slide
    else ((-24, 52, -1.5), (-1, -0.49, 0.53), 118),
}
target, eye, scale = views[mode]
target = Vector(target) / 100
bpy.ops.object.camera_add(location=target + Vector(eye).normalized() * 5)
cam = bpy.context.object
cam.data.type = "ORTHO"
cam.data.ortho_scale = scale / 100
point(cam, target)
scene.camera = cam


def light(offset, size, watt, colour):
    bpy.ops.object.light_add(type="AREA", location=target + Vector(offset))
    lamp = bpy.context.object
    lamp.data.energy = watt * (0.195 if mode == "outside" else 0.33)
    lamp.data.shape = "DISK"
    lamp.data.size = size
    lamp.data.color = colour
    point(lamp, target)


light((-1.1, -1.35, 1.7), 1.35, 94, (1, 0.94, 0.87))
light((1.25, -1.4, 0.3), 1.3, 58, (0.75, 0.86, 1))
light((-0.8, 0.5, 1.1), 0.8, 65, (0.69, 0.8, 1))
light((0.8, 1.5, 0.75), 1.1, 95, (1, 0.94, 0.89))
light((-0.14, -1, -0.18), 0.7, 10, (0.86, 0.93, 1))
if mode == "outside":
    light((-0.4, 1, -0.36), 0.8, 36, (0.84, 0.89, 1))
bpy.ops.render.render(write_still=True)
