import bpy as b, bmesh, math, sys, json
from mathutils import Vector as V, Matrix

b.ops.wm.read_factory_settings(use_empty=True)
s = b.context.scene
s.render.engine = "CYCLES"
s.cycles.samples = int(sys.argv[1])
s.cycles.use_denoising = True
s.cycles.max_bounces = 5
s.cycles.adaptive_threshold = 0.028
s.render.threads_mode = "FIXED"
s.render.threads = 10
s.render.resolution_percentage = 100
s.render.image_settings.file_format = "PNG"
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
s.world = b.data.worlds.new("Studio")
s.world.use_nodes = True
s.world.node_tree.nodes["Background"].inputs[0].default_value = (0.37, 0.44, 0.55, 1)
s.world.node_tree.nodes["Background"].inputs[1].default_value = 0.45


def material(n, c, r, m=0, bump=0):
    a = b.data.materials.new(n)
    a.use_nodes = True
    nodes = a.node_tree.nodes
    link = a.node_tree.links.new
    bs = nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*c, 1)
    bs.inputs["Roughness"].default_value = r
    bs.inputs["Metallic"].default_value = m
    if bump:
        tex = nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = 560
        tex.inputs["Detail"].default_value = 2
        link(nodes.new("ShaderNodeTexCoord").outputs["Object"], tex.inputs["Vector"])
        bu = nodes.new("ShaderNodeBump")
        bu.inputs["Strength"].default_value = bump
        bu.inputs["Distance"].default_value = 0.00031
        link(tex.outputs["Fac"], bu.inputs["Height"])
        link(bu.outputs["Normal"], bs.inputs["Normal"])
    return a


case = material("Carbon", (0.078, 0.087, 0.101), 0.48, 0.04, 0.32)
black = material("Cable", (0.012, 0.014, 0.019), 0.47, 0.1, 0.13)
silver = material("Steel", (0.48, 0.51, 0.55), 0.28, 0.84)
dark = material("Black oxide", (0.037, 0.043, 0.058), 0.32, 0.68)
lime = material("Lime", (0.47, 0.93, 0.007), 0.39, 0.05, 0.17)
gold = material("Brass", (0.76, 0.37, 0.072), 0.29, 0.77)
desk = material("Studio seamless", (0.33, 0.389, 0.48), 0.78)


def mesh(k, data, mat, rot, grp):
    v, f = data
    m = b.data.meshes.new(k)
    m.from_pydata([rot @ ((V(p) - V((0, 44, 0))) * 0.01) for p in v], [], f)
    m.update()
    bm = bmesh.new()
    bm.from_mesh(m)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.000001)
    bm.normal_update()
    for t in bm.faces:
        t.smooth = True
    for e in bm.edges:
        e.smooth = e.is_manifold and e.calc_face_angle(0) < 0.48
    bm.to_mesh(m)
    bm.free()
    obj = b.data.objects.new(k, m)
    s.collection.objects.link(obj)
    obj.data.materials.append(mat)
    obj["group"] = grp
    if mat in (lime, black) and k in (
        "Slider 1",
        "Slider -1",
        "Test envelope only",
        "Face detail",
    ):
        mod = obj.modifiers.new("Edge highlight", "BEVEL")
        mod.width = 0.0009
        mod.segments = 3
        mod.harden_normals = True
    return obj


R = Matrix.Rotation(math.radians(-5), 3, "X")
env = json.load(open("/tmp/ndfit/option-a/assembly.json"))["objects"]
for k, (g, v, f) in env.items():
    if k in (
        "Sleeve",
        "Fascia",
        "Port cover",
        "Clamp",
        "Speaker chamber",
    ) or k.startswith(
        (
            "Screw hatch",
            "Foot ",
            "Screw side",
            "Screw cover",
            "Insert amp",
            "Insert bridge",
            "Insert mic",
        )
    ):
        mat = (
            gold
            if k.startswith("Insert")
            else silver
            if k.startswith("Screw")
            else black
            if k.startswith("Foot")
            else case
        )
        mesh(k, (v, f), mat, R, "case" if mat != gold else "bodyinsert")
for k, d in json.load(open("/tmp/ndfit/option-a/purchased.json")).items():
    if "Rear" in sys.argv and k in ("screen", "Board", "Ports", "Chip"):
        mesh(k, d, black if k != "Ports" else silver, R, "case")
for k, d in json.load(open("mesh.json")).items():
    mat = (
        case
        if k.startswith("Option")
        else silver
        if k == "Receptacle"
        else lime
        if k.startswith("Slider")
        else gold
        if k.startswith("Insert")
        else dark
        if k.startswith("M3")
        else black
    )
    grp = (
        "plate"
        if k.startswith("Option")
        else "plain"
        if k.startswith("Test")
        else "illustration"
        if k in ("Receptacle", "Face detail", "Tongue")
        else "hardware"
    )
    mesh(k, d, mat, R, grp)
base = min(
    p.co.z for ob in s.objects if ob.name.startswith("Foot ") for p in ob.data.vertices
)
b.ops.mesh.primitive_plane_add(size=200, location=(0, 0, base - 0.00005))
floor = b.context.object
floor.data.materials.append(desk)
floor["group"] = "floor"
cam = b.data.cameras.new("Camera")
obj = b.data.objects.new("Camera", cam)
s.collection.objects.link(obj)
s.camera = obj
cam.lens = 85
cam.clip_start = 0.01
cam.clip_end = 300


def light(n, p, power, x, y, c):
    a = b.data.lights.new(n, "AREA")
    a.energy = power
    a.shape = "RECTANGLE"
    a.size = x
    a.size_y = y
    a.color = c
    o = b.data.objects.new(n, a)
    s.collection.objects.link(o)
    o.location = V(p)
    o.rotation_euler = (-o.location).to_track_quat("-Z", "Y").to_euler()


light("Softbox", (2.6, 2.5, 3.5), 245, 3.2, 2.7, (1, 0.955, 0.9))
light("Upper strip", (0.2, 2.5, 1.7), 60, 2.6, 0.38, (1, 0.91, 0.80))
light("Strip", (-1.5, -1.2, 2.65), 290, 3, 0.9, (0.72, 0.84, 1))
light("Fill", (-2.9, 2.2, 0.85), 128, 2, 2.6, (0.69, 0.82, 1))
light("Rim", (2.6, -2.4, 1.6), 125, 1, 2.2, (1, 0.9, 0.8))


def shot(name, target, axis, width, aspect, show, ground=False):
    for o in s.objects:
        if "group" in o:
            o.hide_render = o["group"] not in show
    floor.location.z = (
        base - 0.00005
        if ground
        else min(p.co.z for p in b.data.objects["Option A hatch"].data.vertices)
        - 0.0001
    )
    p = R @ ((V(target) - V((0, 44, 0))) * 0.01)
    direction = V(axis).normalized()
    obj.location = p + direction * (width * 0.01 * cam.lens / 36)
    obj.rotation_euler = (-direction).to_track_quat("-Z", "Y").to_euler()
    s.render.resolution_x = int(sys.argv[2])
    s.render.resolution_y = round(s.render.resolution_x / aspect)
    s.render.filepath = name + ".png"
    b.ops.render.render(write_still=True)


for name in sys.argv[3:]:
    if name == "Rear":
        shot(
            name,
            (0, 46, -3),
            (-0.435, 1, 0.268),
            218,
            1.15,
            "case plate hardware illustration bodyinsert floor",
            True,
        )
    if name == "Close":
        shot(
            name,
            (0, 101, 1),
            (-0.155, 1, 0.162),
            55,
            2.25,
            "case plate hardware illustration bodyinsert floor",
            True,
        )
    if name == "Inside":
        shot(
            name,
            (0, 86, 0),
            (0.11, -1, 0.40),
            149,
            1.2,
            "plate hardware plain bodyinsert floor",
        )
    if name == "Plate":
        shot(name, (0, 96, -1), (-0.34, 1, 0.275), 153, 1.22, "plate floor")
    if name == "Detail":
        shot(
            name,
            (0, 92, 0),
            (0.05, -1, 0.29),
            56,
            1.67,
            "plate hardware plain bodyinsert floor",
        )
