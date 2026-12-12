"""Presentation positions and illustrative surface detail for the B exploded render.

All offsets are in mm. Electronic detail is deliberately render-only. Retain
the conservative SolidCraft volumes for engineering clearance checks.
"""
import math
import bpy
from mathutils import Vector, Matrix


def layout(parts, yaw, material, metal, inside, rubber, lip):
    gold = material('Contact plating', (.66,.36,.074), .28, .74)
    tin = material('Tinned pads', (.53,.57,.61), .3, .75)
    copper = material('Voice coil', (.46,.13,.038), .31, .63)
    ceramic = material('Ceramic', (.40,.28,.16), .54)
    chip = material('Epoxy', (.015,.018,.022), .57)
    blue = material('USB blue', (.012,.092,.48), .47)
    anodised = material('Aluminium', (.39,.42,.46), .36, .73)
    teal = material('Solder mask', (.007,.14,.072), .41)
    darkgreen = material('Trace', (.008,.072,.036), .47)
    black = material('Socket', (.002,.003,.004), .58)
    assigned = set()

    def group(label, x, datum, z, names, turn=False):
        anchor = bpy.data.objects.new(label, None)
        bpy.context.scene.collection.objects.link(anchor)
        anchor.rotation_euler.z = yaw + (math.pi if turn else 0)
        anchor.location = Vector((x, -x/math.tan(yaw), z)) / 100
        anchor.location -= Matrix.Rotation(anchor.rotation_euler.z, 3, 'Z') @ (Vector(datum)/100)
        for key in names:
            assert key not in assigned
            assigned.add(key)
            ob = parts[key]
            ob.parent = anchor
            ob.location = (0,0,0)
            ob.rotation_euler.z = 0
        return anchor

    def mesh(parent, name, verts, faces, mat, bevel=0):
        data = bpy.data.meshes.new(name)
        data.from_pydata([tuple(a/100 for a in v) for v in verts], [], faces)
        data.update()
        ob = bpy.data.objects.new(name, data)
        bpy.context.scene.collection.objects.link(ob)
        data.materials.append(mat)
        ob.parent = parent
        if bevel:
            mod = ob.modifiers.new('Edge glint','BEVEL')
            mod.width = bevel/100
            mod.segments = 3
            mod.harden_normals = True
        return ob

    def box(parent, name, pos, size, mat, bevel=.04):
        v = [(pos[0]+a*size[0]/2,pos[1]+b*size[1]/2,pos[2]+c*size[2]/2)
             for c in (-1,1) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
        return mesh(parent, name, v, [(3,2,1,0),(4,5,6,7),(0,1,5,4),
                     (1,2,6,5),(2,3,7,6),(3,0,4,7)], mat, bevel)

    def disc(parent, name, xyz, r, h, mat, axis='Y', segments=48):
        # Positive winding about the local cylinder axis.
        v, faces = [], []
        for t in (-h/2,h/2):
            for i in range(segments):
                a = math.tau*i/segments
                u,w = r*math.cos(a),r*math.sin(a)
                offset = (u,-t,w) if axis=='Y' else (u,w,t)
                v.append(Vector(xyz)+Vector(offset))
        faces.extend([tuple(reversed(range(segments))),tuple(range(segments,segments*2))])
        for i in range(segments):
            j = (i+1)%segments
            faces.append((i,j,j+segments,i+segments))
        return mesh(parent, name, v, faces, mat)

    def recolour(name, mat):
        parts[name].data.materials[0] = mat

    # Keep the luminous pixels in their physical LCD plane. The collar and
    # bezel stay with the screen so they do not obscure the face.
    front = ['Collar','Seam','Bezel','Active pixels','Voice ring','Progress arc',
             'Waveshare 4 DSI C','FFC and power reserve']
    front += [k for k in parts if k.startswith('M4') or (k.startswith('M2') and not k.endswith('riser'))]
    group('01 Touchscreen and bezel', -274, [0,5,0], 0, front)
    group('02 Clamp', -181, [0,15,0], 0, ['Display clamp'])
    group('03 Spacers', -133, [0,19,0], 0, [k for k in parts if k.endswith('riser')])
    for k in parts:
        if k.startswith(('M4','M2')):
            recolour(k, gold)
    recolour('Display clamp', lip)
    pi = group('04 Pi 5', -86, [0,30,0], 0,
               ['Pi 5','GPIO','USB and LAN bank','USB C','HDMI 0','HDMI 1'])
    recolour('Pi 5',teal)
    # Illustrate the underside of the board facing the display.
    for i in range(20):
        for z in (-28.75,-26.21):
            pos = (-30.2+i*2.54,25.9,z)
            disc(pi,'Header pad',pos,.86,.24,gold,segments=12)
            disc(pi,'Pin',(pos[0],25.58,z),.38,.5,tin,segments=10)
    for i in range(14):
        x=-36+4*i
        for z in (-19,11):
            box(pi,'Track',(x,25.965,z),(.27,.075,9+(i%4)*1.4),darkgreen,0)
            disc(pi,'Via',(x,25.88,z+4.4),.4,.18,gold,segments=10)
    for x,z in [(-18,10),(-12,-12),(7,12),(14,-9),(18,5),(29,10),(36,-14),(0,0)]:
        for i in range(4):
            box(pi,'SMD',(x+i*1.7,25.67,z),(.92,.6,2.35),tin)
            box(pi,'Capacitor',(x+i*1.7,25.55,z),(1,.55,1.55),ceramic)
    for i in range(11):
        for j in range(5):
            x,z = -21+3.9*i, -18+1.5*j
            if i in [2,3,6] and j>=2:
                continue
            box(pi,'SMT pad',(x,25.91,z),(1.7,.17,.68),tin,0)
            box(pi,'Resistor',(x,25.78,z),(1.1,.26,.69),chip,0)
    for i in range(3):
        for j in range(7):
            disc(pi,'Test point',(38-3.8*i,25.92,-23+7*j),.85,.2,gold,segments=16)
    for x,z,w,h in [(-12,0,7,5),(4,-11,5,6),(18,16,7,3),(27,-17,3,6)]:
        box(pi,'Controller',(x,25.4,z),(w,1.2,h),chip,.18)
        for i in range(4):
            box(pi,'Lead',(x,25.8,z+(.23*i-.35)*h),(w+1.2,.32,.45),tin)
    box(pi,'Card socket',(-29,24.9,-3),(16,2.2,13.5),anodised,.45)
    box(pi,'Card slot',(-36.6,24.8,-3),(1.3,1.4,11.8),chip)
    for z in (-8,-5,0,3):
        box(pi,'Socket tab',(-27,23.75,z),(4,.15,.7),metal)
    parts['USB and LAN bank'].hide_render = True
    for i,z in enumerate((-21.5,-3,15.5)):
        box(pi,'Shield',(37.75,35.6,z),(21.5,16,17.1),anodised,.44)
        for y in ([35.6] if i==2 else [32.2,39.1]):
            box(pi,'Connector',(48.53,y,z),(.15,11.6 if i==2 else 5.4,13),black)
            if i < 2:
                box(pi,'USB key',(48.66,y-.95,z),(.27,1.85,11),blue if i==1 else inside)
            else:
                for j in range(8):
                    box(pi,'Ethernet contact',(48.63,y+3,z-3.5+j),(.18,2,.38),gold)
    for x,w in [(-27.3,8),(-12.7,6),(.7,6)]:
        box(pi,'Connector mouth',(x,30.1,26.01),(w,2.8,.15),black)
    # Turn the cooler over for inspection, leaving its place in the stack clear.
    cooler = group('05 Active Cooler', -13, [-6,37.45,-3], 0, ['Active Cooler'], turn=True)
    parts['Active Cooler'].hide_render = True
    box(cooler,'Heatsink base',(-6,32,-3),(63.5,2.8,42.5),anodised,.75)
    for i in range(14):
        box(cooler,'Cooling fin',(-35.8+2.32*i,38.8,-3),(.85,10.8,40),tin,.18)
    for i in range(3):
        box(cooler,'Short fin',(10,38.3,-22+i*2.1),(29,9,.9),tin,.15)
    disc(cooler,'Blower',(10,38,-.6),15.5,9.2,chip)
    disc(cooler,'Intake',(10,42.85,-.6),13.7,.55,black)
    for i in range(21):
        a = math.tau*i/21
        blade = box(cooler,'Impeller',(10+9.2*math.cos(a),43.4,-.6+9.2*math.sin(a)),
                    (7.6,.53,1.12),lip,.12)
        pivot = Vector((10+9.2*math.cos(a),43.4,-.6+9.2*math.sin(a)))/100
        blade.data.transform(Matrix.Translation(pivot) @ Matrix.Rotation(-a-.45,4,'Y') @ Matrix.Translation(-pivot))
    for x,z in [(-34,-21),(-8,15.2)]:
        disc(cooler,'Retainer',(x,43.9,z),2.4,1.3,inside)
        disc(cooler,'Fastener',(x,44.63,z),1.5,.3,metal)
    disc(cooler,'Motor',(10,43.55,-.6),5.85,.85,inside)
    disc(cooler,'Motor button',(10,44.03,-.6),1.3,.18,tin)

    mic = group('06 Microphone', 50, [0,61,50.9], 51, ['3367 USB mic','Mic USB extension space'])
    parts['Mic USB extension space'].hide_render = True
    parts['3367 USB mic'].hide_render = True
    box(mic,'USB microphone',(0,61,56.5),(18.3,7,11),inside,1.9)
    box(mic,'Plug',(0,61,45.4),(12,4.5,11.2),metal,.35)
    for x in [-3,3]:
        box(mic,'USB detent',(x,58.7,44.6),(2,.22,1.8),black)
    for i in range(-2,3):
        disc(mic,'Mic inlet',(i*2.25,61,62),.68,.2,black,'Z')
    amp = group('07 I2S amp', 51, [-30,73,0], 8, ['MAX98357A 3006','Amp shelf','Amp terminal space'])
    parts['Amp terminal space'].hide_render = True
    recolour('MAX98357A 3006',blue)
    box(amp,'Amplifier IC',(-30,72,.06),(6,6,2.3),chip,.3)
    box(amp,'Wire terminals',(-30,79,3),(14,5,8),teal,.55)
    for x in (-33,-27):
        disc(amp,'Terminal screw',(x,79,7.1),1.6,.25,tin,'Z')
    for i in range(7):
        disc(amp,'Through hole',(-37.5+2.5*i,65.9,-.9),.78,.35,gold,'Z',18)
    driver = group('08 Speaker', 54, [0,65.5,-38.25], -28, ['3968 driver'])
    parts['3968 driver'].hide_render = True
    for z,r,h,mat in [(-47,20.1,4,rubber),(-43.5,18.7,3,metal),
                      (-40,16.4,4,chip),(-37,14.5,2,copper),(-32,13.1,8,metal),
                      (-27.8,11.8,.6,lip)]:
        disc(driver,'Driver basket',(0,65.5,z),r,h,mat,'Z',80)
    group('09 Baffle', 54, [0,65.5,-51], -61, ['Driver baffle','Driver throat'])
    group('10 Body', 158, [0,51,0], 0, ['Housing'])
    if 'Foot 1' in parts:
        group('Front feet', 158, [0,51,0], -35, ['Foot 1','Foot 2'])
        group('Rear foot', 198, [0,60,0], -43, ['Foot 3'])
        group('11 Mesh and insert', 243, [0,90,0], 0, ['Vent mesh','Left insert','Right insert'])
    else:
        group('11 Mesh and socket', 243, [0,90,0], 0, ['Vent mesh','Nickel','Tongue','Well'])
    group('12 Back plate', 302, [0,92,0], 0, ['Back plate'])
    assert set(parts) == assigned, set(parts)-assigned
