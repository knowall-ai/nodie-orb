"""Provisional direct USB-C supply cable, coordinates in SolidCraft mm."""
import math
from math import sin, cos, pi
import json
import sys
from pathlib import Path

# Projection beyond socket, not including the portion inside the connector.
PLUG = (12, 7, 17)
DIAMETER = 5
ORIGIN = (-27.3, 30.1, 26)


def route():
    # Turn up from the socket, then return between the microphone and amp.
    x, y, z = ORIGIN
    z += PLUG[2]
    dx, dy = -14.5-x, 60.1-y
    r = math.hypot(dx,dy)/2
    for i in range(361):
        t = i*pi/360
        k = (1-cos(t))/2
        yield (x+dx*k, y+dy*k, z+r*sin(t))
    # Turn towards the rear plate, then straighten through its centre.
    r = 17
    a = pi/4+math.asin((14.5/r-1)/math.sqrt(2))
    for i in range(181):
        t = i*pi/360
        h = r*(1-cos(t))
        yield (-14.5+h*sin(a),60.1+h*cos(a),-22+r*(1-sin(t)))
    for i in range(1,91):
        t = a*(1-i/90)
        yield (r*(cos(t)-1),60.1+r*(cos(a)+sin(a)-sin(t)),-22)
    yield (0,94,-22)


def check(snapshot):
    import bpy
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    bodies = json.loads(Path(snapshot).read_text())['bodies']
    assert len(bodies) == 44
    from pose import screen
    path = list(map(Vector,route()))
    points = [path[0]]
    length = 0
    for p,q in zip(path,path[1:]):
        length += (q-p).length
        n = max(1,math.ceil((q-p).length/.16))
        points.extend(p.lerp(q,i/n) for i in range(1,n+1))
    # Cover the provisional overmould by 1 mm cubes, then test bounding
    # spheres. Exclude only its intended flush contact with USB C.
    plug = [Vector(ORIGIN)+Vector((i-5.5,j-3,k+.5))
            for i in range(12) for j in range(7) for k in range(17)]
    clear, head = {}, {}
    for body in bodies:
        name = body['name']
        tree = BVHTree.FromPolygons([screen(p) for p in body['positions']],
            [t for f in body['faces'] for t in f['triangles']],all_triangles=True)
        clear[name] = min(tree.find_nearest(p)[3] for p in points) - DIAMETER/2
        if name != 'USB C':
            head[name] = min(tree.find_nearest(p)[3] for p in plug)-math.sqrt(3)/2
    def lowest(d):
        return {k:round(d[k],3) for k in sorted(d,key=d.get)[:10]}
    print(json.dumps(dict(assumed_plug_mm=PLUG, assumed_cable_diameter_mm=DIAMETER,
         internal_lead_after_plug_mm=round(length,2),points=len(points),
         sampled_cable_gaps_mm=lowest(clear),plug_cover_gaps_mm=lowest(head)),indent=2))
    assert min(clear.values())>.09 and min(head.values())>0


if __name__ == '__main__':
    check(sys.argv[1])


def illustrate(parts, material):
    """Render the same proposed path. Remove sleeve and non-physical reserves."""
    import bpy
    from mathutils import Vector
    for key in ('Housing','Foot 1','Foot 2','Foot 3','Amp terminal space',
                'FFC and power reserve','Mic USB extension space'):
        parts[key].hide_render = True
    orange = material('Supply route',(.93,.138,.009),.42)
    for key, color in [('3968 driver',(.22,.24,.26)),('3367 USB mic',(.12,.14,.15)),
                       ('MAX98357A 3006',(.02,.13,.32)),('Amp shelf',(.12,.13,.15))]:
        parts[key].data.materials[0] = material(key,color,.44,.39)
    pose = parts['USB C']
    path = list(route()) + [(0,126,-22)]
    line = bpy.data.curves.new('DC lead','CURVE')
    line.dimensions = '3D'
    line.bevel_depth = DIAMETER/200
    line.bevel_resolution = 6
    line.use_fill_caps = True
    poly = line.splines.new('POLY')
    poly.points.add(len(path)-1)
    for pt,coord in zip(poly.points,path):
        pt.co = (*[v/100 for v in coord],1)
    cord = bpy.data.objects.new('Orange proposed cable',line)
    bpy.context.scene.collection.objects.link(cord)
    cord.parent = pose
    line.materials.append(orange)
    bpy.ops.mesh.primitive_cube_add()
    casing = bpy.context.object
    casing.dimensions = Vector(PLUG)/100
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    casing.parent = pose
    casing.location = (Vector(ORIGIN)+Vector((0,0,PLUG[2]/2)))/100
    casing.data.materials.append(orange)
    mod = casing.modifiers.new('Soft corners','BEVEL')
    mod.width = .012
    mod.segments = 5
    mod.harden_normals = True
