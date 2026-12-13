import cadquery as c, json

a = c.Assembly.load("Slotted-hatch.step")
shapes = {n.split("/")[-1]: s.moved(l) for s, n, l, col in a}


def rounded(w, h, start, length, r):
    s = c.Solid.makeBox(w, length, h, (-w / 2, start, -h / 2))
    return c.Workplane(obj=s).edges("|Y").fillet(r).val()


# Cosmetic face details of a flush USB-C socket in the nominal clearance block.
shapes["Face detail"] = shapes["Test envelope only"].cut(
    rounded(9.32, 3.85, 93, 8, 1.88)
)
shapes["Receptacle"] = rounded(9.12, 3.65, 93, 7.1, 1.81).cut(
    rounded(8.36, 2.75, 92, 9, 1.36)
)
shapes["Tongue"] = rounded(6.7, 0.71, 93, 6.15, 0.30)


def mesh(s):
    v, t = s.tessellate(0.006, 0.075)
    return [[list(p) for p in v], t]


result = {k: mesh(s) for k, s in shapes.items()}
for k, s in shapes.items():
    b = s.BoundingBox()
    print(
        k,
        [round(i, 3) for i in (b.xmin, b.ymin, b.zmin, b.xmax, b.ymax, b.zmax)],
        len(result[k][1]),
    )
json.dump(result, open("mesh.json", "w"))
