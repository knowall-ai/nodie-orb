"""Render the Nodie B assembly with Blender Cycles."""

import argparse
import math
from pathlib import Path

import bpy
from mathutils import Vector
from service.render import setup

HERE = Path(__file__).resolve().parent
RENDERS = HERE.parents[2] / "renders"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "view", choices=["B"], default="B", nargs="?", help=argparse.SUPPRESS
)
parser.add_argument("--access", action="store_true", help=argparse.SUPPRESS)
parser.add_argument("--review", action="store_true", help="Render the Option A assembly or print plates")
parser.add_argument("--width", type=int)
parser.add_argument("--samples", type=int, default=18)
parser.add_argument("--out", type=Path)
parser.add_argument(
    "--hat",
    action="store_true",
    help="Show the optional AI HAT+ 2 in the exploded study or power cutaway",
)
parser.add_argument("--snapshots", type=Path, default=Path("/tmp/ndfit/access"))
parser.add_argument("--angle", type=float, help="Override the view angle in degrees")
parser.add_argument(
    "--studio", action="store_true", help="Graphite lighting for front or exploded view"
)
views = parser.add_mutually_exclusive_group()
options = [
    ("display", "Pi 5 display leads with the enclosure open"),
    ("rear", "Rear hatch"),
    ("underside", "Grille and feet"),
    ("section", "Labelled side cutaway"),
    ("cutaway", "Internal power lead"),
    ("socket", "USB-C mounting detail"),
    ("slots", "Empty USB-C mounting slots"),
    ("carrier", "Audio module"),
    ("cooler", "Active Cooler"),
    ("mounted", "Active Cooler on the Pi"),
    ("uncovered", "USB and Ethernet bank"),
    ("ramps", "Rear opening with the three self-supporting ramps highlighted"),
    ("exploded", "Exploded assembly"),
]
for flag, description in options:
    views.add_argument("--" + flag, action="store_true", help=description)
views.add_argument("--plate", choices=["A", "B"], help="Flat MK3S+ project from the print guide")
args = parser.parse_args()
mode = next((key for key, _ in options if getattr(args, key)), "front")
if args.plate and (args.studio or args.angle is not None):
    parser.error("The two plate views use the same fixed camera and lighting")
if args.hat and not ((args.exploded and args.studio) or args.cutaway):
    parser.error("--hat requires --exploded --studio or --cutaway")
if args.studio and mode not in ("front", "exploded"):
    parser.error("Use --studio on its own or with --exploded")
if args.angle is not None and mode in ("section", "exploded"):
    parser.error("Section labels and exploded offsets require the default camera angle")
if args.studio and mode == "front":
    mode = "studio"
# Public filenames remain stable when the rendering code changes.
name, yaw, aspect = {
    "display": ("Nodie-display", 144, 0.91),
    "front": ("Nodie-access-B", -66, 0.91),
    "studio": ("Nodie-access-B-studio", -23, 0.91),
    "exploded": (
        "Nodie-access-B-studio-exploded" if args.studio else "Nodie-access-B-exploded",
        -51,
        0.465,
    ),
    "uncovered": ("Nodie-access-B-uncovered", -66, 0.91),
    "ramps": ("Nodie-sleeve-ramps", 141, 0.91),
    "rear": ("Nodie-access-B-rear", 118, 0.91),
    "underside": ("Nodie-access-B-underside", -151, 0.91),
    "carrier": ("Nodie-access-B-carrier", -34, 0.91),
    "cutaway": ("Nodie-USB-C-cutaway", 102, 0.91),
    "section": ("Nodie-B-cutaway", -70, 0.67),
    "socket": ("Nodie-USB-C-detail", 159, 0.56),
    "slots": ("Nodie-USB-C-slots", 180, 0.56),
    "cooler": ("SC1148-reference", -24, 0.67),
    "mounted": ("Nodie-Pi5-cooler", -24, 0.67),
}[mode]
if args.plate:
    name, aspect = "Nodie-plate-" + args.plate, 0.8
args.socket = args.socket or args.slots
args.rear = args.rear or args.socket or args.underside
args.cooler = args.cooler or args.mounted
if args.angle is None:
    args.angle = yaw
width = args.width or (2600 if args.exploded else 1400)
height = (round if args.section or args.cooler or args.socket else int)(width * aspect)
if args.hat:
    name = (
        "Nodie-optional-HAT-cutaway" if args.cutaway else "Nodie-optional-HAT-exploded"
    )
out = args.out or RENDERS / (name + ".png")
if args.display:
    from service.options.a import views as review

    args.snapshots = review.snapshots()
    out = args.out or review.HERE / "display.png"
if args.review and args.plate:
    out = args.out or HERE / "service/options/a" / f"plate-{args.plate}.png"
elif args.review:
    from service.options.a import views as review
    if not (args.section or (args.studio and args.exploded and args.hat) or args.underside):
        parser.error("--review takes --plate A/B, --section, --studio --exploded --hat or --underside")
    args.snapshots = review.snapshots()
    out = args.out or review.target(args)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = args.samples
scene.cycles.use_denoising = True
scene.cycles.denoiser = "OPENIMAGEDENOISE"
scene.cycles.max_bounces = 5
scene.cycles.diffuse_bounces = 2
scene.cycles.glossy_bounces = 3
scene.cycles.sample_clamp_indirect = 4
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.018
scene.render.resolution_x, scene.render.resolution_y = width, height
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGB"
scene.render.filepath = str(out.resolve())
scene.view_settings.view_transform = "Khronos PBR Neutral"
scene.render.film_transparent = False
scene.world = bpy.data.worlds.new("Daylight")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (
    0.19,
    0.22,
    0.27,
    1,
)


# One Blender unit per 100 mm. Material scales below follow this convention.
def material(name, color, rough, metal=0.0, spec=0.5):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Roughness"].default_value = rough
    shader.inputs["Metallic"].default_value = metal
    shader.inputs["Specular IOR Level"].default_value = spec
    return mat


def grain(mat, frequency, strength, depth):
    nt = mat.node_tree
    coords = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = frequency
    noise.inputs["Detail"].default_value = 2.0
    noise.inputs["Roughness"].default_value = 0.63
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = strength
    bump.inputs["Distance"].default_value = depth
    nt.links.new(coords.outputs["Object"], noise.inputs["Vector"])
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs[0], nt.nodes["Principled BSDF"].inputs["Normal"])
    return mat


def light_surface(mat, strength, color):
    shader = mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Emission Color"].default_value = (*color, 1)
    shader.inputs["Emission Strength"].default_value = strength
    return mat


shell = grain(
    material("Matte charcoal polymer", (0.028, 0.032, 0.038), 0.53, 0.035),
    258,
    0.55,
    0.003,
)
lip = grain(
    material("Anodised graphite", (0.063, 0.068, 0.079), 0.32, 0.64), 525, 0.16, 0.001
)
rubber = grain(
    material("Black silicone", (0.013, 0.015, 0.018), 0.54, spec=0.36), 280, 0.4, 0.0024
)
glass = material("Black cover glass", (0.002, 0.0025, 0.0035), 0.085, spec=0.32)
pixels = material("LCD", (0.002, 0.0025, 0.0035), 0.085, spec=0.32)
metal = material("Satin tin", (0.23, 0.24, 0.26), 0.39, 0.72)
inside = material("Internal polymer", (0.012, 0.014, 0.017), 0.53)
floor = grain(
    material("Warm grey mineral tabletop", (0.29, 0.27, 0.26), 0.65, spec=0.23),
    120,
    0.25,
    0.004,
)


# Variation in the mineral tabletop, in world units and independent of framing.
def stone(mat):
    nt = mat.node_tree
    tex = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 62
    noise.inputs["Detail"].default_value = 4
    noise.inputs["Roughness"].default_value = 0.72
    nt.links.new(tex.outputs["Object"], noise.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (
        (0.024, 0.028, 0.036, 1) if args.studio else (0.16, 0.165, 0.18, 1)
    )
    ramp.color_ramp.elements[1].color = (
        (0.056, 0.062, 0.074, 1) if args.studio else (0.43, 0.417, 0.39, 1)
    )
    nt.links.new(noise.outputs["Fac"], ramp.inputs[0])
    xyz = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tex.outputs["Object"], xyz.inputs[0])
    falloff = nt.nodes.new("ShaderNodeMapRange")
    falloff.interpolation_type = "SMOOTHSTEP"
    falloff.inputs["From Min"].default_value = 0.28
    falloff.inputs["From Max"].default_value = 2.65
    nt.links.new(xyz.outputs["Y"], falloff.inputs[0])
    tint = nt.nodes.new("ShaderNodeMixRGB")
    nt.links.new(falloff.outputs[0], tint.inputs[0])
    nt.links.new(ramp.outputs[0], tint.inputs[1])
    tint.inputs[2].default_value = (
        (0.021, 0.030, 0.048, 1.0) if args.studio else (0.135, 0.15, 0.17, 1.0)
    )
    nt.links.new(tint.outputs[0], nt.nodes["Principled BSDF"].inputs[0])


stone(floor)
ring = light_surface(
    material("Amber", (0.3, 0.033, 0.002), 0.31), 2.8, (1, 0.118, 0.004)
)
arc = light_surface(material("Marker", (0.3, 0.05, 0.003), 0.31), 5.0, (1, 0.18, 0.012))


# Sample only the portrait from the original concept as an LCD texture. Use
# screen-local coordinates so the portrait follows the display in every view.
def display_texture():
    nt = pixels.node_tree
    image = nt.nodes.new("ShaderNodeTexImage")
    image.image = bpy.data.images.load(str(HERE / "assets" / "display-source.png"))
    uv = nt.nodes.new("ShaderNodeTexCoord")
    nt.links.new(uv.outputs["UV"], image.inputs["Vector"])
    dist = nt.nodes.new("ShaderNodeVectorMath")
    dist.operation = "LENGTH"
    nt.links.new(uv.outputs["Object"], dist.inputs[0])
    fade = nt.nodes.new("ShaderNodeMapRange")
    fade.interpolation_type = "SMOOTHSTEP"
    for key, value in [
        ("From Min", 0.416),
        ("From Max", 0.482),
        ("To Min", 1.0),
        ("To Max", 0.0),
    ]:
        fade.inputs[key].default_value = value
    nt.links.new(dist.outputs["Value"], fade.inputs[0])
    blend = nt.nodes.new("ShaderNodeMixRGB")
    blend.inputs[1].default_value = (0, 0, 0, 1)
    nt.links.new(fade.outputs[0], blend.inputs[0])
    nt.links.new(image.outputs["Color"], blend.inputs[2])
    sh = nt.nodes["Principled BSDF"]
    nt.links.new(blend.outputs[0], sh.inputs["Emission Color"])
    sh.inputs["Emission Strength"].default_value = 1.05


display_texture()


def assign(name):
    if name.startswith("Foot"):
        return shell
    if name.startswith(("M2.", "M4 ", "USB ", "HDMI")):
        return metal
    return {
        "Active pixels": pixels,
        "Waveshare 4 DSI C": glass,
        "Voice ring": ring,
        "Progress arc": arc,
    }.get(name, inside)


def obj(name, vertices, faces, mat):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    ob = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(ob)
    mesh.materials.append(mat)
    return ob


def reflection_card(offset):
    if args.rear or args.exploded or args.carrier or args.cutaway or args.cooler:
        return
    # A flagged strip light below the lens appears only in glossy reflections.
    a = math.radians(args.angle)
    x = Vector((math.cos(a), math.sin(a), 0))
    z = Vector((0, 0, 1))
    n = Vector((math.sin(a), -math.cos(a), 0))
    v = Vector((0, -9, 1.215)).normalized()
    r = 2 * v.dot(n) * n - v
    c = Vector((offset, 0, 0)) + 0.40 * n + 1.7 * r
    mat = bpy.data.materials.new("Silk")
    mat.use_nodes = True
    nt = mat.node_tree
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs[0].default_value = (0.93, 0.96, 1, 1)
    e.inputs[1].default_value = 2.25
    nt.links.new(e.outputs[0], nt.nodes["Material Output"].inputs[0])

    def corner(u, h):
        return c + u * x + (h - 0.72 * u) * z

    card = obj(
        "Window reflection",
        [
            corner(-0.95, 0.51),
            corner(0.95, 0.51),
            corner(0.95, 0.735),
            corner(-0.95, 0.735),
        ],
        [(0, 1, 2, 3)],
        mat,
    )
    card.visible_camera = card.visible_diffuse = card.visible_shadow = False
    card.visible_transmission = card.visible_volume_scatter = False
    mat.cycles.emission_sampling = "NONE"


if args.ramps:
    from service.render import sleeve_ramps

    sleeve_ramps(args, obj, shell, material)
elif args.plate:
    from service.plate_view import add_plate

    if args.review:
        project = HERE / "service/options/a/print" / f"Nodie-Orb-Plate-{args.plate}.3mf"
    else:
        project = HERE.parents[2] / "print/MK3S/compact" / f"Nodie-Two-Plates-{args.plate}.3mf"
    add_plate(project, obj, shell, material, grain)
else:
    reflection_card(0)
    setup(args, obj, assign, material, shell, inside, metal, lip, rubber)

# Read the desk plane directly from the assembled foot mesh.
floor_z = -0.76005
if args.plate:
    floor_z = -0.021
elif args.ramps:
    bpy.context.view_layer.update()
    sleeve = bpy.data.objects["Sleeve"]
    floor_z = min((sleeve.matrix_world @ v.co).z for v in sleeve.data.vertices) - 0.00005
elif not (args.exploded or args.carrier or args.underside or args.cooler or args.display):
    foot = bpy.data.objects["Foot FL"]
    bpy.context.view_layer.update()
    floor_z = min((foot.matrix_world @ v.co).z for v in foot.data.vertices) - 0.00005
profile = [(-40, floor_z), (2.4, floor_z)]
for i in range(1, 49):
    a = i * math.pi / 96
    profile.append((2.4 + 2 * math.sin(a), floor_z + 2 - 2 * math.cos(a)))
profile.append((4.4, 10))
sweep = obj(
    "Sweep",
    [(x, y, z) for y, z in profile for x in (-16, 16)],
    [(i, i + 1, i + 3, i + 2) for i in range(0, len(profile) * 2 - 2, 2)],
    floor,
)
sweep.data.shade_smooth()
if args.underside:
    sweep.location.z = -0.36
if args.exploded:
    sweep.location.z = -0.59
    sweep.scale.y = 1.27


def point_to(ob, target):
    ob.rotation_euler = (
        (Vector(target) - ob.location).to_track_quat("-Z", "Y").to_euler()
    )


def softbox(name, xyz, target, size, power, tint):
    data = bpy.data.lights.new(name, "AREA")
    data.shape = "RECTANGLE"
    data.size, data.size_y = size
    data.color, data.energy = tint, power
    ob = bpy.data.objects.new(name, data)
    scene.collection.objects.link(ob)
    ob.location = xyz
    point_to(ob, target)


softbox("Key", (-3.1, -3.6, 4.4), (0, 0, 0), (4, 2.6), 460, (1, 0.92, 0.84))
softbox("Top edge", (1.2, 1.8, 3), (0, 0, 0.15), (4.8, 1.2), 480, (0.85, 0.91, 1))
softbox("Side strip", (-3.8, 0.65, 1.2), (0, 0.1, 0), (0.85, 3.2), 90, (0.78, 0.88, 1))
softbox("Fill", (3.6, -1.8, 1.6), (0, 0, 0), (1.8, 2.8), 140, (1, 0.98, 0.94))

if args.underside:
    softbox(
        "Sole highlight",
        (-1.6, -2.4, 1.8),
        (0, 0, -0.5),
        (1.6, 2.1),
        65,
        (1, 0.96, 0.91),
    )
if args.rear:
    softbox(
        "Low bounce", (0, -2.8, -0.25), (0, 0, -0.49), (4, 1.1), 57, (1, 0.98, 0.94)
    )

camera = bpy.data.objects.new("Product camera", bpy.data.cameras.new("Product camera"))
scene.collection.objects.link(camera)
scene.camera = camera
camera.data.type = "ORTHO"
camera.data.ortho_scale = 2.17
camera.location = (0, -24, 0.68) if args.rear else (0, -9, 1.16)
point_to(camera, (0, 0, -0.055))
if args.plate:
    camera.data.ortho_scale = 2.86
    camera.location = (0, -4, 10)
    point_to(camera, (0, 0, 0))
    softbox("Raking light", (-2.2, 1.6, 1.2), (0, 0, 0), (1, 2), 95, (0.78, 0.89, 1))
elif args.ramps:
    camera.data.ortho_scale = 2.02
    softbox("Interior fill", (0, -3, 0.15), (0, 0, 0), (1.5, 1.5), 145, (1, 0.98, 0.91))
elif not (args.carrier or args.underside or args.exploded):
    camera.location = (0, -9, 2.95)
    point_to(camera, (0, 0, -0.04))
    softbox("Ports", (0.4, -3, 0.5), (0, 0, 0), (1.2, 0.82), 70, (0.94, 0.97, 1))
if args.exploded:
    softbox("Sweep light", (0, 3.3, 1.2), (0, 5.5, 0), (8, 2.8), 330, (0.84, 0.92, 1))
    softbox("Back plate", (4.3, -0.4, 2.8), (2.8, 2, 0.2), (2, 2), 162, (0.95, 0.96, 1))
    softbox("Cooler rim", (3, 2, 2.5), (1, 0, 0.2), (2.6, 1.4), 190, (1, 0.94, 0.87))
    softbox("Face", (-2, -4, 0.7), (0, 0, 0), (3, 1.8), 110, (0.91, 0.96, 1))
    camera.data.ortho_scale = 7.05
    camera.location = (0, -11, 3.25)
    point_to(camera, (0, 0, 0))
if args.carrier:
    camera.data.ortho_scale = 1.42
    camera.location = (0, -7, 2.1)
    point_to(camera, (0, 0, 0))
if args.studio:
    # Grazing strips define the perimeter without flattening the black polymer.
    for lamp in bpy.data.lights:
        lamp.energy *= {
            "Top edge": 0.36,
            "Fill": 0.45,
            "Key": 0.58,
            "Ports": 0.35,
            "Sweep light": 0.48,
        }.get(lamp.name, 0.85)
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.42
    softbox(
        "Copper edge", (-2.7, 1.85, 1.15), (0, 0, 0), (0.38, 2.2), 155, (1, 0.45, 0.20)
    )
    softbox("Cool edge", (2.4, 2.5, 1.15), (0, 0, 0), (0.38, 2.4), 225, (0.52, 0.73, 1))
    if args.exploded:
        softbox("Parts fill", (0.1, -4, 1.5), (0, 0, 0), (6, 1.5), 155, (0.93, 0.96, 1))
        softbox(
            "Hatch fill",
            (2.2, 0.2, 1.9),
            (2.85, 2.1, 0),
            (1.45, 1.4),
            65,
            (1, 0.91, 0.84),
        )
        camera.data.ortho_scale = 8.44 if args.hat else 7.49
        point_to(camera, (0.10, 0, 0))
    else:
        softbox(
            "Table bounce",
            (0.65, -2.4, -0.46),
            (0, 0, -0.63),
            (2.8, 0.38),
            22,
            (1, 0.91, 0.83),
        )
        camera.data.type = "PERSP"
        camera.data.lens = 118
        camera.location = (0, -6.93, 1.29)
        point_to(camera, (-0.055, 0, -0.041))
if args.cutaway:
    camera.location = (0, -9, 0.38)
    camera.data.ortho_scale = 2.24 if args.hat else 1.99
    point_to(camera, (0, 0, 0))
    softbox("Section", (-1.6, -2, 1.3), (0, 0, 0), (2, 2), 105, (0.89, 0.96, 1))
if args.section:
    camera.location = (0, -10, 0.84)
    camera.data.ortho_scale = 2.58
    point_to(camera, (-0.032, 0, 0))
    softbox("Interior", (0.9, -2, 0.2), (0, 0, 0), (1.4, 1.6), 80, (1, 0.94, 0.86))
    softbox("Cut edge", (2, 1.2, 2), (0, 0, 0), (0.35, 2.1), 155, (0.68, 0.83, 1))
if args.cooler:
    camera.location = (0, -9, 12.5)
    camera.data.ortho_scale = 1.42 if args.mounted else 1.01
    point_to(camera, (0, 0, 0.06))
    sweep.location.z = 0.76001
    for lamp in bpy.data.lights:
        lamp.energy *= 0.18
    scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.42
if args.socket:
    bpy.context.view_layer.update()
    port = bpy.data.objects["USB socket rim"]
    target = port.matrix_world @ Vector((0, 1.025, 0))
    if args.slots:
        for ob in bpy.data.objects:
            if ob.name.startswith(("Screw entry ", "Thread ", "USB socket ")):
                ob.hide_render = True
    camera.data.ortho_scale = 0.46 if args.slots else 0.71
    camera.location = target + Vector((0, -9, 1.3))
    point_to(camera, target)
if args.display:
    camera.location = (0, -9, 1.2)
    camera.data.ortho_scale = 1.84
    point_to(camera, (0.055, 0, 0.015))
    softbox("Lead fill", (1.1, -2.2, -0.3), (0, 0, 0), (1.8, 1.0), 49, (1, 0.97, 0.92))
if args.review and args.exploded:
    review.arrange_inserts(camera)
scene.use_nodes = True
tree = scene.node_tree
glare = tree.nodes.new("CompositorNodeGlare")
glare.glare_type = "FOG_GLOW"
glare.quality = "HIGH"
glare.inputs["Threshold"].default_value = 1.1
glare.inputs["Strength"].default_value = 0.56
glare.inputs["Size"].default_value = 0.39
tree.links.new(tree.nodes["Render Layers"].outputs[0], glare.inputs[0])
image_output = glare.outputs[0]
if args.section and not args.review:
    from service.section_labels import layer

    image_output = layer(tree, image_output, width, height)
if args.studio and args.exploded:
    from service.exploded_audio import add_wiring
    from service.section_labels import exploded_layer

    socket = review.socket_layout() if args.review else None
    join = add_wiring(args.hat, args.snapshots, obj, material, socket)
    if not args.review:
        image_output = exploded_layer(tree, image_output, width, height, args.hat, join)
if args.review and not args.plate:
    image_output = review.labels(args, tree, image_output, width, height, join if args.exploded else None)
elif args.section or args.cutaway:
    from service.section_labels import cutaway_key

    image_output = cutaway_key(tree, image_output, width, height, args.hat, args.section)
tree.links.new(image_output, tree.nodes["Composite"].inputs[0])
bpy.ops.render.render(write_still=True)
