"""Studio photography of the SolidCraft fit models. Run with bpy 4.5 LTS."""
import argparse
import json
import math
import os
from pathlib import Path
import subprocess
import tempfile

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
RENDERS = HERE.parents[2] / "renders"
cli = Path.home() / "opt/solidcraft/solidcraft-cli"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('view', choices=['pair', 'A', 'B'])
parser.add_argument('--width', type=int, default=0)
parser.add_argument('--samples', type=int, default=18)
parser.add_argument('--out', type=Path)
parser.add_argument('--snapshots', type=Path, help="Reuse SolidCraft fitA.json and fitB.json")
parser.add_argument('--angle', type=float, default=None)
parser.add_argument('--rounded', action='store_true', help="Use the removable-cover styling study")
parser.add_argument('--rear', action='store_true', help="Show the back of the product")
parser.add_argument('--tripod', action='store_true', help="B with three separate feet")
parser.add_argument('--power', action='store_true', help="Show the proposed DC lead on B")
parser.add_argument('--moulded', action='store_true', help="B with integral feet")
parser.add_argument('--exploded', action='store_true', help="Separate B along its axis")
parser.add_argument('--underside', action='store_true', help="Tilt B for a rear underside inspection")
parser.add_argument('--service',action='store_true',help='Mechanical B revision')
parser.add_argument('--cutaway',action='store_true',help='Open the left side to show the USB-C link')
parser.add_argument('--carrier',action='store_true',help='Audio carrier detail')
parser.add_argument('--access', action='store_true', help='B with port openings and I2S mic')
parser.add_argument('--studio', action='store_true', help='Graphite studio pair for the port-access build')
parser.add_argument('--uncovered', action='store_true', help='Show the USB and Ethernet bank with its cover removed')
args = parser.parse_args()
if args.cutaway:
    args.access = True
    args.angle = 111
    args.out = args.out or RENDERS / 'Nodie-USB-C-cutaway.png'
if args.uncovered and (not args.access or args.exploded):
    parser.error('Use --uncovered with an assembled --access view')
if args.service or args.carrier:
    args.access = True
if args.studio:
    if not args.access or args.rear or args.underside or args.carrier:
        parser.error('Use --studio with B --access, optionally with --exploded')
    if args.angle is None:
        args.angle = -23
if args.access:
    args.service = True
    args.snapshots = args.snapshots or Path('/tmp/ndfit/access')
    if args.angle is None and not args.underside:
        args.angle = 118 if args.rear else -66
if args.carrier:
    args.service=True
    args.angle=-34
if args.service:
    args.tripod=True
    if args.view!='B' or args.power:
        parser.error('Select B and a service view')
if args.power:
    if args.exploded or args.underside:
        parser.error('Use --power alone')
    args.tripod = args.rear = True
    if args.angle is None:
        args.angle = 108
if args.underside:
    args.rear = True
    args.moulded = not args.tripod
    if args.angle is None:
        args.angle = -151
if args.exploded:
    args.moulded = not args.tripod
    if args.rear:
        parser.error('Exploded view uses the front camera')
if (args.moulded or args.tripod) and (args.view != 'B' or args.rounded or (args.moulded and args.tripod)):
    parser.error('Use B with --moulded or --exploded')
if args.exploded:
    from exploded import layout
    args.angle = -51
if args.angle is None:
    args.angle = -155 if args.rear else (27 if args.view == 'pair' else -24)
pair = args.view == 'pair'
width = args.width or (2600 if args.exploded else 2240 if pair else 1400)
height = int(width * (0.465 if args.exploded else 0.55 if pair else 0.91))
prefix = 'Nodie-round-' if args.rounded else 'Nodie-'
if args.moulded:
    prefix = 'Nodie-exploded-' if args.exploded else 'Nodie-moulded-'
suffix = '-underside' if args.underside else '-rear' if args.rear else ''
if args.tripod:
    prefix = 'Nodie-tripod-'
    if args.power or args.exploded:
        suffix = '-power' if args.power else '-exploded'
if args.service:
    prefix = 'Nodie-access-' if args.access else 'Nodie-service-'
    if args.carrier:suffix='-carrier'
    if args.uncovered:suffix='-uncovered'
if args.studio:
    suffix = '-studio' + suffix
out = args.out or RENDERS / (prefix + args.view + suffix + '.png')
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = args.samples
scene.cycles.use_denoising = True
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
scene.cycles.max_bounces = 5
scene.cycles.diffuse_bounces = 2
scene.cycles.glossy_bounces = 3
scene.cycles.sample_clamp_indirect = 4
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.018
scene.render.resolution_x, scene.render.resolution_y = width, height
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.render.filepath = str(out.resolve())
scene.view_settings.view_transform = 'Khronos PBR Neutral'
scene.render.film_transparent = False
scene.world = bpy.data.worlds.new('Daylight')
scene.world.use_nodes = True
scene.world.node_tree.nodes['Background'].inputs['Color'].default_value = (.19, .22, .27, 1)

# One Blender unit per 100 mm. Material scales below follow this convention.
def material(name, color, rough, metal=0., spec=.5):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value = (*color, 1)
    shader.inputs['Roughness'].default_value = rough
    shader.inputs['Metallic'].default_value = metal
    shader.inputs['Specular IOR Level'].default_value = spec
    return mat


def grain(mat, frequency, strength, depth):
    nt = mat.node_tree
    coords = nt.nodes.new('ShaderNodeTexCoord')
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = frequency
    noise.inputs['Detail'].default_value = 2.
    noise.inputs['Roughness'].default_value = .63
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = strength
    bump.inputs['Distance'].default_value = depth
    nt.links.new(coords.outputs['Object'], noise.inputs['Vector'])
    nt.links.new(noise.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal'])
    return mat


def light_surface(mat, strength, color):
    shader = mat.node_tree.nodes['Principled BSDF']
    shader.inputs['Emission Color'].default_value = (*color, 1)
    shader.inputs['Emission Strength'].default_value = strength
    return mat


shell = grain(material('Matte charcoal polymer', (.028,.032,.038), .53, .035), 258,.55,.003)
lip = grain(material('Anodised graphite', (.063,.068,.079), .32,.64), 525,.16,.001)
rubber = grain(material('Black silicone', (.013,.015,.018), .54, spec=.36), 280,.4,.0024)
glass = material('Black cover glass', (.002,.0025,.0035), .085, spec=.32)
pixels = material('LCD', (.002,.0025,.0035), .085, spec=.32)
metal = material('Satin tin', (.23,.24,.26), .39, .72)
pcb = material('PCB', (.009,.05,.028), .52)
inside = material('Internal polymer', (.012,.014,.017), .53)
floor = grain(material('Warm grey mineral tabletop', (.29,.27,.26), .65, spec=.23), 120,.25,.004)
# Variation in the mineral tabletop, in world units and independent of framing.
def stone(mat):
    nt = mat.node_tree
    tex = nt.nodes.new('ShaderNodeTexCoord')
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 62
    noise.inputs['Detail'].default_value = 4
    noise.inputs['Roughness'].default_value = .72
    nt.links.new(tex.outputs['Object'], noise.inputs[0])
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].color = (.024,.028,.036,1) if args.studio else (.16,.165,.18,1)
    ramp.color_ramp.elements[1].color = (.056,.062,.074,1) if args.studio else (.43,.417,.39,1)
    nt.links.new(noise.outputs['Fac'],ramp.inputs[0])
    xyz = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tex.outputs['Object'], xyz.inputs[0])
    falloff = nt.nodes.new('ShaderNodeMapRange')
    falloff.interpolation_type = 'SMOOTHSTEP'
    falloff.inputs['From Min'].default_value = .28
    falloff.inputs['From Max'].default_value = 2.65
    nt.links.new(xyz.outputs['Y'],falloff.inputs[0])
    tint = nt.nodes.new('ShaderNodeMixRGB')
    nt.links.new(falloff.outputs[0],tint.inputs[0])
    nt.links.new(ramp.outputs[0],tint.inputs[1])
    tint.inputs[2].default_value = (.021,.030,.048,1.) if args.studio else (.135,.15,.17,1.)
    nt.links.new(tint.outputs[0],nt.nodes['Principled BSDF'].inputs[0])

stone(floor)
ring = light_surface(material('Amber', (.3,.033,.002), .31), 2.8,(1,.118,.004))
arc = light_surface(material('Marker', (.3,.05,.003), .31), 5.0,(1,.18,.012))

# Sample only the portrait from the original concept as an LCD texture. Use
# screen-local coordinates so the portrait follows the display in every view.
def display_texture():
    nt = pixels.node_tree
    image = nt.nodes.new('ShaderNodeTexImage')
    image.image = bpy.data.images.load(str(RENDERS/'render_cad_hero.png'))
    uv = nt.nodes.new('ShaderNodeTexCoord')
    nt.links.new(uv.outputs['UV'], image.inputs['Vector'])
    dist = nt.nodes.new('ShaderNodeVectorMath')
    dist.operation = 'LENGTH'
    nt.links.new(uv.outputs['Object'], dist.inputs[0])
    fade = nt.nodes.new('ShaderNodeMapRange')
    fade.interpolation_type = 'SMOOTHSTEP'
    for key,value in [('From Min',.416), ('From Max',.482), ('To Min',1.), ('To Max',0.)]:
        fade.inputs[key].default_value = value
    nt.links.new(dist.outputs['Value'], fade.inputs[0])
    blend = nt.nodes.new('ShaderNodeMixRGB')
    blend.inputs[1].default_value = (0,0,0,1)
    nt.links.new(fade.outputs[0], blend.inputs[0])
    nt.links.new(image.outputs['Color'], blend.inputs[2])
    sh = nt.nodes['Principled BSDF']
    nt.links.new(blend.outputs[0], sh.inputs['Emission Color'])
    sh.inputs['Emission Strength'].default_value = 1.05


display_texture()


def grille():
    mesh = material('Woven backing',(.012,.012,.012),.62)
    nt = mesh.node_tree
    tex = nt.nodes.new("ShaderNodeTexCoord")
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.feature = "DISTANCE_TO_EDGE"
    vor.inputs["Scale"].default_value = 93
    vor.inputs["Randomness"].default_value = .37
    nt.links.new(tex.outputs['Object'],vor.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (.059,.062,.065,1)
    ramp.color_ramp.elements[1].color = (.001,.001,.001,1)
    ramp.color_ramp.elements[1].position = .11
    nt.links.new(vor.outputs[0],ramp.inputs[0])
    nt.links.new(ramp.outputs[0],nt.nodes['Principled BSDF'].inputs[0])
    return mesh


liner = grille()


def assign(name):
    if name in ('Back plate','Collar'):
        return shell
    if name == "Vent mesh":
        return liner
    if name == "Nickel":
        return metal
    if name == "Tongue":
        return lip
    if name.startswith('Foot'):
        return rubber
    if name.startswith(('M2.', 'M4 ', 'USB ', 'HDMI', 'Active Cooler')):
        return metal
    return {'Housing':shell, 'Bezel':lip, 'Active pixels':pixels,
            'Waveshare 4 DSI C':glass, 'Voice ring':ring, 'Progress arc':arc,
            'Pi 5':pcb}.get(name, inside)


def obj(name, vertices, faces, mat):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    ob = bpy.data.objects.new(name, mesh)
    scene.collection.objects.link(ob)
    mesh.materials.append(mat)
    return ob


def import_model(letter, xoffset):
    if args.service:
        from service.render import setup
        return setup(args,obj,assign,material,shell,inside,metal,lip,rubber)
    model = 'B-tripod' if args.tripod else 'B-moulded' if args.moulded else 'Round-'+letter if args.rounded else letter
    with tempfile.TemporaryDirectory() as temp:
        path = (args.snapshots or Path(temp)) / f'fit{model}.json'
        if not args.snapshots:
            subprocess.run([os.getenv('SOLIDCRAFT_CLI', str(cli) if cli.exists() else 'solidcraft-cli'),
                            'export-snapshot', HERE/f'{model}.sc', '--out', path,
                            '--tolerance', '0.018' if args.rounded or args.moulded or args.tripod else '0.012'], check=True)
        s = json.loads(path.read_text())
    assert s['design'] == model and s['unit'] == 'mm' and not s['failures']
    counts = (22,23) if args.rounded else (40,39)
    assert len(s['bodies']) == (44 if args.tripod else 42 if args.moulded else counts[letter == 'B'])
    yaw = math.radians(args.angle)
    elements = {}
    for b in s['bodies']:
        name = b['name']
        positions = b['positions']
        if args.tripod:
            # Unpitch into screen coordinates for display UVs and the diagram
            # layouts. Restore the CAD pitch about the same axis for assembly.
            from pose import PIVOT, TILT, screen
            positions = map(screen, positions)
        ob = obj(letter+' '+name, [(x/100,y/100,z/100) for x,y,z in positions],
                 [tri for f in b['faces'] for tri in f['triangles']], assign(name))
        elements[name] = ob
        mesh = ob.data
        mesh.shade_smooth()
        mesh.set_sharp_from_angle(angle=math.radians(33))
        # Centre both front faces consistently without scaling their depth.
        ob.rotation_euler.z = yaw
        pivot = .53 if args.rear else .40
        ob.location = (xoffset + pivot*math.sin(yaw), -pivot*math.cos(yaw), 0)
        if args.underside:
            ob.rotation_euler.x = math.radians(44)
            ob.location = -(ob.rotation_euler.to_matrix() @ Vector((0,.47,0)))
        if args.tripod and not (args.exploded or args.power):
            from mathutils import Matrix
            pivot3 = Vector((0,PIVOT/100,0))
            tilt = Matrix.Rotation(math.radians(-TILT),3,'X')
            ob.location += ob.rotation_euler.to_matrix() @ (pivot3 - tilt @ pivot3)
            ob.rotation_euler.x -= math.radians(TILT)
        if name == 'Active pixels':
            tex = mesh.uv_layers.new()
            for loop in mesh.loops:
                x,y,z = mesh.vertices[loop.vertex_index].co
                tex.data[loop.index].uv = ((474+491*x+77*z)/1024, 1-(407-519*z)/1024)


    if args.exploded:
        layout(elements, yaw, material, metal, inside, rubber, lip)
    if args.power:
        from power import illustrate
        illustrate(elements, material)


def reflection_card(offset):
    if args.rear or args.exploded or args.carrier or args.cutaway:
        return
    # A flagged strip light below the lens appears only in glossy reflections.
    a = math.radians(args.angle)
    x = Vector((math.cos(a),math.sin(a),0))
    z = Vector((0,0,1))
    n = Vector((math.sin(a),-math.cos(a),0))
    v = Vector((0,-9,1.215)).normalized()
    r = 2*v.dot(n)*n-v
    c = Vector((offset,0,0)) + .40*n + 1.7*r
    mat = bpy.data.materials.new('Silk')
    mat.use_nodes = True
    nt = mat.node_tree
    e = nt.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value = (.93,.96,1,1)
    e.inputs[1].default_value = 2.25
    nt.links.new(e.outputs[0],nt.nodes['Material Output'].inputs[0])
    def corner(u,h):
        return c + u*x + (h-.72*u)*z
    card = obj('Window reflection', [corner(-.95,.51),corner(.95,.51),
                corner(.95,.735),corner(-.95,.735)], [(0,1,2,3)], mat)
    card.visible_camera = card.visible_diffuse = card.visible_shadow = False
    card.visible_transmission = card.visible_volume_scatter = False
    mat.cycles.emission_sampling = 'NONE'


if pair:
    reflection_card(-.96)
    reflection_card(.96)
    import_model('A', -.96)
    import_model('B', .96)
else:
    reflection_card(0)
    import_model(args.view, 0.)

# Read the desk plane directly from the assembled foot mesh.
floor_z = -.76005
if args.access and not (args.exploded or args.carrier or args.underside):
    foot = bpy.data.objects['Foot 1']
    bpy.context.view_layer.update()
    floor_z = min((foot.matrix_world @ v.co).z for v in foot.data.vertices) - .00005
profile = [(-40,floor_z), (2.4,floor_z)]
for i in range(1, 49):
    a = i*math.pi/96
    profile.append((2.4+2*math.sin(a), floor_z+2-2*math.cos(a)))
profile.append((4.4,10))
sweep = obj('Sweep', [(x,y,z) for y,z in profile for x in (-16,16)],
            [(i,i+1,i+3,i+2) for i in range(0,len(profile)*2-2,2)],floor)
sweep.data.shade_smooth()
if args.underside:
    sweep.location.z = -.36
if args.exploded:
    sweep.location.z = -.59
    sweep.scale.y = 1.27


def point_to(ob, target):
    ob.rotation_euler = (Vector(target)-ob.location).to_track_quat('-Z','Y').to_euler()


def softbox(name, xyz, target, size, power, tint):
    data = bpy.data.lights.new(name, 'AREA')
    data.shape='RECTANGLE'
    data.size, data.size_y = size
    data.color, data.energy = tint, power
    ob = bpy.data.objects.new(name, data)
    scene.collection.objects.link(ob)
    ob.location = xyz
    point_to(ob, target)


softbox('Key', (-3.1,-3.6,4.4), (0,0,0), (4,2.6), 460, (1,.92,.84))
softbox('Top edge', (1.2,1.8,3), (0,0,.15), (4.8,1.2), 480, (.85,.91,1))
softbox('Side strip', (-3.8,.65,1.2), (0,.1,0), (.85,3.2), 90, (.78,.88,1))
softbox('Fill', (3.6,-1.8,1.6), (0,0,0), (1.8,2.8), 140, (1,.98,.94))

if args.underside:
    softbox("Sole highlight", (-1.6,-2.4,1.8), (0,0,-.5), (1.6,2.1), 65, (1,.96,.91))
if args.rear:
    softbox("Low bounce", (0,-2.8,-.25), (0,0,-.49), (4,1.1), 57, (1,.98,.94))

camera = bpy.data.objects.new('Product camera', bpy.data.cameras.new('Product camera'))
scene.collection.objects.link(camera)
scene.camera = camera
camera.data.type = 'ORTHO'
camera.data.ortho_scale = 4.12 if pair else 2.17
camera.location = (0,-24,.68) if args.rear else (0,-9,1.16)
point_to(camera,(0,0,-.055))
if args.access and not (args.carrier or args.underside or args.exploded):
    camera.location = (0, -9, 2.95)
    point_to(camera, (0, 0, -.04))
    softbox('Ports', (.4, -3, .5), (0,0,0), (1.2,.82), 70, (.94,.97,1))
if args.exploded:
    softbox("Sweep light", (0, 3.3, 1.2), (0,5.5,0), (8,2.8), 330, (.84,.92,1))
    softbox("Back plate", (4.3,-.4,2.8), (2.8,2,.2), (2,2), 162, (.95,.96,1))
    softbox("Cooler rim", (3,2,2.5), (1,0,.2), (2.6,1.4), 190, (1,.94,.87))
    softbox("Face", (-2,-4,.7), (0,0,0), (3,1.8), 110, (.91,.96,1))
    camera.data.ortho_scale = 7.05
    camera.location = (0,-11,3.25)
    point_to(camera, (0,0,0))
if args.power:
    camera.data.ortho_scale = 1.95
    point_to(camera, (.055,0,0))
    sweep.location.z = -.17
if args.carrier:
    camera.data.ortho_scale=1.42
    camera.location=(0,-7,2.1)
    point_to(camera,(0,0,0))
if args.studio:
    # Grazing strips define the perimeter without flattening the black polymer.
    for lamp in bpy.data.lights:
        lamp.energy *= {'Top edge': .36, 'Fill': .45, 'Key': .58,
                        'Ports': .35, 'Sweep light': .48}.get(lamp.name, .85)
    scene.world.node_tree.nodes['Background'].inputs['Strength'].default_value = .42
    softbox('Copper edge', (-2.7, 1.85, 1.15), (0,0,0), (.38,2.2), 155, (1,.45,.20))
    softbox('Cool edge', (2.4, 2.5, 1.15), (0,0,0), (.38,2.4), 225, (.52,.73,1))
    if args.exploded:
        softbox('Parts fill', (.1,-4,1.5), (0,0,0), (6,1.5), 155, (.93,.96,1))
        softbox('Hatch fill', (2.2,.2,1.9), (2.85,2.1,0), (1.45,1.4), 65, (1,.91,.84))
        camera.data.ortho_scale = 7.49
        point_to(camera, (.10,0,0))
    else:
        softbox('Table bounce', (.65,-2.4,-.46), (0,0,-.63), (2.8,.38), 22, (1,.91,.83))
        camera.data.type = 'PERSP'
        camera.data.lens = 118
        camera.location = (0,-6.93,1.29)
        point_to(camera, (-.055,0,-.041))
if args.cutaway:
    camera.location = (0, -9, 1.7)
    camera.data.ortho_scale = 1.99
    point_to(camera, (0, 0, 0))
    softbox("Section", (-1.6,-2,1.3), (0,0,0), (2,2), 105, (.89,.96,1))
scene.use_nodes = True
tree = scene.node_tree
glare = tree.nodes.new('CompositorNodeGlare')
glare.glare_type = 'FOG_GLOW'
glare.quality = 'HIGH'
glare.inputs['Threshold'].default_value = 1.1
glare.inputs['Strength'].default_value = .56
glare.inputs['Size'].default_value = .39
tree.links.new(tree.nodes['Render Layers'].outputs[0],glare.inputs[0])
tree.links.new(glare.outputs[0], tree.nodes['Composite'].inputs[0])
bpy.ops.render.render(write_still=True)
