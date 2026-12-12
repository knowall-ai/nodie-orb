"""Exploded audio subassembly. Run after audio_harness.py with Blender 4.5 bpy."""

import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import bpy
from mathutils import Vector

with_hat = "--hat" in sys.argv[4:]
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
scene.render.resolution_y = round(width * 0.59)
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

socket = mat("Socket", (0.012, 0.016, 0.022), 0.57, 0, 0.11)
steel = mat("Steel", (0.32, 0.36, 0.40), 0.42, 0.72)
brass = mat("Brass", (0.8, 0.38, 0.06), 0.33, 0.73)
grey = mat("Chamber", (0.12, 0.14, 0.17), 0.45, 0, 0.08)
rubber = mat("Pad", (0.022, 0.026, 0.034), 0.7)
base = Path("/tmp/ndfit/access")


def load(k):
    return json.loads(k.read_text())


d = load(base / "assembly.json")["objects"]
data = {k: v[1:] for k, v in d.items() if k in ("6049", "Amp terminal")}
library = load(base / "purchased.json")
data.update(
    {
        k: v
        for k, v in library.items()
        if k in ("Board", "Ports", "Gold", "Pads", "Chip", "amp", "speaker")
    }
)
data.update(load(base / "cooler.json"))
h = load(Path("audio-hat.json" if with_hat else "audio-pi.json"))
data.update(h)
blue = mat("Mic", (0.008, 0.54, 1), 0.34)
red = mat("LS", (1, 0.13, 0.022), 0.37)
amber = mat("Amp", (1, 0.55, 0.023), 0.37)
lime = mat("GPIO", (0.36, 0.79, 0.022), 0.4)
pcb = mat("Pi", (0.009, 0.23, 0.085), 0.51)
part = mat("Breakout", (0.011, 0.14, 0.26), 0.44)
colors = {
    "Board": pcb,
    "Chip": socket,
    "Ports": steel,
    "Gold": brass,
    "Pads": grey,
    "6049": part,
    "amp": part,
    "Amp terminal": pcb,
    "speaker": grey,
    "Heatsink": steel,
    "Fan cover": steel,
    "Impeller": socket,
    "Pi trunk": lime,
    "GPIO fanout": lime,
    "GPIO socket": shell,
    "Disconnect Pi": grey,
    "Disconnect rear": grey,
    "Mic branch": blue,
    "Mic solder row": blue,
    "Amplifier input": amber,
    "Amp solder row": amber,
    "Speaker pair": red,
}


hat = load(base / "hat-visual.json")["hat"] if with_hat else {}
data.update(hat)
colors.update(
    {
        "PCB": pcb,
        "Contacts": brass,
        "Head": steel,
        "Pillar": brass,
        "Fins": steel,
        "Spreader": grey,
        "Header": socket,
        "PCIe": socket,
        "Clips": socket,
        "Chips": socket,
    }
)


def offset(name):
    if with_hat:
        if name in hat:
            return (0, -85, 9)
        if name in ("Board", "Chip", "Ports", "Gold", "Pads") or name in cooler:
            return (0, -166, 14)
        if name in ("Pi trunk", "GPIO socket", "GPIO fanout", "Disconnect Pi"):
            return (0, -22, 0)
        return (0, 57, 0) if name in h else (0, 65, 0)
    if name in ("Board", "Chip", "Ports", "Gold", "Pads") or name in cooler:
        return (0, -103, 14)
    if name in ("Pi trunk", "GPIO socket", "GPIO fanout", "Disconnect Pi"):
        return (0, -8, 0)
    return (0, 55, 0)


cooler = set(load(base / "cooler.json"))
for name, (verts, faces) in data.items():
    mesh = bpy.data.meshes.new(name)
    shift = Vector(offset(name))
    mesh.from_pydata([(Vector(p) + shift) / 100 for p in verts], [], faces)
    mesh.update()
    mesh.shade_smooth()
    mesh.set_sharp_from_angle(angle=math.radians(33))
    ob = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(ob)
    mesh.materials.append(colors.get(name, shell))
    if name in ("Disconnect Pi", "Disconnect rear", "GPIO socket", "Amp terminal"):
        bev = ob.modifiers.new("Soft edge", "BEVEL")
        bev.width = 0.002
        bev.segments = 3
        bev.harden_normals = True


def point(ob, at):
    ob.rotation_euler = (at - ob.location).to_track_quat("-Z", "Y").to_euler()


target, eye, scale = (3, 20, 4), (1, 0.89, 0.32), 253
if with_hat:
    target, scale = (3, -6, 4), 293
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
    lamp.data.energy = watt * 0.47
    lamp.data.shape = "DISK"
    lamp.data.size = size
    lamp.data.color = colour
    point(lamp, target)


light((-1.1, -1.35, 1.7), 1.35, 94, (1, 0.94, 0.87))
light((1.25, -1.4, 0.3), 1.3, 58, (0.75, 0.86, 1))
light((-0.8, 0.5, 1.1), 0.8, 65, (0.69, 0.8, 1))
light((0.8, 1.5, 0.75), 1.1, 95, (1, 0.94, 0.89))
light((-0.14, -1, -0.18), 0.7, 10, (0.86, 0.93, 1))
# Assemble callouts as a second Cycles compositor layer.


def labels():
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{scene.render.resolution_y}" viewBox="0 0 1024 604" font-family="Lato, sans-serif" fill="#f6f9ff">'
    ]

    def text(x, y, s, sz=15, c="#f6f9ff", w="bold"):
        svg.append(
            f'<text x="{x}" y="{y}" fill="{c}" font-weight="{w}" font-size="{sz}">{s}</text>'
        )

    def call(x, y, l, points, c="#dbe4ee"):
        a, b = points[-1]
        path = " ".join(f"{u},{v}" for u, v in points)
        svg.append(
            f'<polyline points="{path}" fill="none" stroke="{c}" stroke-width="1.25"/><circle cx="{a}" cy="{b}" r="3.4" fill="{c}" stroke="#192534" stroke-width="1"/>'
        )
        text(x, y, l, 15, c)

    if with_hat:
        text(34, 41, "Nodie Orb   /   Audio and AI", 23)
        text(790, 39, "EXPLODED FIT STUDY", 13, "#c3d0dd")
        for path in [
            "M152 308 L363 378",
            "M261 282 L325 302",
            "M390 379 L562 435",
            "M514 350 L687 404",
            "M584 437 L732 447",
        ]:
            svg.append(
                f'<path stroke="#ccd9e8" stroke-opacity=".64" stroke-width="1.3" stroke-dasharray="4 5" d="{path}"/>'
            )
        call(55, 397, "Pi 5 + Active Cooler", [(194, 376), (218, 349), (218, 253)])
        call(
            375,
            94,
            "Raspberry Pi AI HAT+ 2",
            [(463, 107), (463, 131), (450, 184)],
            "#c4fa76",
        )
        svg.append(
            '<rect x="549" y="75" width="88" height="25" fill="#c4fa76" rx="5"/>'
        )
        text(559, 92, "OPTIONAL", 12, "#19320e")
        call(186, 495, "Stacking header", [(304, 488), (327, 488), (418, 368)])
        call(557, 277, "GPIO socket", [(628, 289), (628, 334), (641, 413)])
        call(
            415, 527, "8-wire harness", [(514, 515), (544, 515), (577, 454)], "#b9f55c"
        )
        call(628, 530, "Disconnect", [(681, 509), (726, 509), (758, 451)])
        call(
            729, 166, "I²S microphone", [(798, 179), (839, 179), (878, 233)], "#83ddff"
        )
        call(863, 306, "I²S amplifier", [(936, 316), (936, 351), (853, 403)], "#ffdb86")
        call(884, 468, "Speaker pair", [(931, 478), (887, 478), (848, 488)], "#ffad92")
        text(
            34,
            584,
            "Proposed GPIO connection above the HAT. Check exposed pin length before assembly. PCIe ribbon omitted.",
            13,
            "#d0dae6",
            "normal",
        )
    else:
        text(42, 40, "Nodie Orb   /   Audio harness", 23)
        text(749, 39, "EXPLODED VIEW     •     PI 5", 13, "#c3d0dd")
        for path in ["M211 332 L500 430", "M336 299 L632 399", "M536 448 L659 448"]:
            svg.append(
                f'<path stroke="#ccd9e8" stroke-opacity=".6" stroke-width="1.3" stroke-dasharray="4 5" d="{path}"/>'
            )
        call(46, 414, "40-pin GPIO header", [(153, 392), (187, 392), (237, 318)])
        call(422, 239, "Low-profile socket", [(487, 250), (487, 299), (566, 413)])
        call(400, 548, "Inline disconnect", [(512, 526), (512, 444)])
        svg.append(
            '<polyline points="533,526 648,526 688,458" fill="none" stroke="#c3d0dd" stroke-width="1.25"/>'
        )
        call(
            670, 132, "I²S microphone", [(733, 145), (776, 145), (822, 204)], "#83ddff"
        )
        call(842, 311, "I²S amplifier", [(900, 321), (900, 349), (801, 386)], "#ffdb86")
        call(888, 402, "Speaker pair", [(926, 411), (926, 419), (798, 460)], "#ffad92")
        call(
            223, 492, "8-wire harness", [(336, 488), (407, 488), (485, 468)], "#b9f55c"
        )
        text(
            42,
            585,
            "Cable colours mark proposed routes. Plug sizes are estimates. Shell and speaker chamber removed for clarity.",
            13,
            "#d0dae6",
            "normal",
        )
    svg.append("</svg>")
    with tempfile.TemporaryDirectory() as folder:
        key = Path(folder) / "key.png"
        subprocess.run(
            ["rsvg-convert", "-o", str(key)], input="".join(svg).encode(), check=True
        )
        im = bpy.data.images.load(str(key))
        im.pack()
    scene.use_nodes = True
    tree = scene.node_tree
    label = tree.nodes.new("CompositorNodeImage")
    label.image = im
    mix = tree.nodes.new("CompositorNodeAlphaOver")
    tree.links.new(tree.nodes["Render Layers"].outputs[0], mix.inputs[1])
    tree.links.new(label.outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], tree.nodes["Composite"].inputs[0])


labels()
bpy.ops.render.render(write_still=True)
