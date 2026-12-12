"""Separate removable-shell styling proposal. No electronics in these exterior studies."""
import subprocess
import json
import sys

from build import Model, CLI, ROOT, METAL, display, feet


def collar(m):
    m.cyl("Collar", 140, 12, [0,0,0])
    m.add("solid.fillet", body="Collar", edges=[[70,0,0]], radius=3, name="Front edge")
    m.cut_cyl("Collar opening", 134, 14, [0,-1,0], target="Collar")
    m.cyl("Seam", 138, .48, [0,12,0], color="#111114")
    m.cut_cyl("Seam opening", 134, 2, [0,11.5,0], target="Seam")


def sleeve(m, d, r):
    collar(m)
    # Annular section. Outside and inside follow shallow circular arcs.
    m.add("sketch.create", plane="XY", name="Meridian")
    m.add("sketch.arc.three_point", start=[70,12.48], through=[69.5,d*.56], end=[r+3,d])
    m.add("sketch.line", points=[[r+3,d],[r,d],[r,d-4]])
    m.add("sketch.arc.three_point", start=[r,d-4], through=[66.5,d*.56], end=[67,12.48])
    m.add("sketch.line", points=[[67,12.48],[70,12.48]])
    m.add("sketch.finish")
    m.add("solid.revolve", name="Swept shell", sketch="Meridian",
          axis={"type":"world","axis":"Y"}, angle=360, operation="new", body_name="Housing")
    m.colors["Housing"] = "#2b2e34"
    perforations(m, d)


def perforations(m, d):
    if d == 94:
        m.cut_cyl("Mic sound path",4,20,[0,61,58],axis="Z")
    for i, count in enumerate([19,18,19,18]):
        label = f"Perforation {i}"
        m.cut_cyl(label, 1.75, 28, [0,d-8-3.5*i,-76],axis="Z")
        m.add("solid.pattern.circular", name=f"Acoustic row {i}", features=[label],
              axis="Y", count=count, angle=(count-1)*3.18, alignment="center")


def rounded(m, name, w, h, radius, y, length, target=None):
    m.add("sketch.create", name=name+" outline", plane="XZ", offset=y)
    m.add("sketch.rectangle.rounded", p0=[-w/2,22-h/2], p1=[w/2,22+h/2], radius=radius)
    m.add("sketch.finish")
    opts = dict(operation="cut",targets=[target]) if target else dict(operation="new",body_name=name)
    m.add("solid.extrude", name=name, sketch=name+" outline", distance=length, **opts)
    if not target:
        m.colors[name] = METAL if name=="Nickel" else "#111114"


def cover(m, d, r, socket=True):
    m.cyl("Back plate", 2*r-1.1, 2.5, [0,d-2.9,0])
    m.add("solid.fillet",body="Back plate",edges=[[r-.55,d-.4,0]],radius=.45,name="Cap edge")
    m.add("sketch.create",name="Louvers",plane="XZ",offset=d-4)
    for i in range(6):
        m.add("sketch.slot.overall",p0=[-28,-24+i*5],p1=[28,-24+i*5],width=2.6)
    m.add("sketch.finish")
    m.add("solid.extrude", name="Six slots", sketch="Louvers", distance=6, operation="cut", targets=["Back plate"])
    m.box("Vent mesh", [61,.35,31], [0,d-3.45,11.5],color="#111114")
    rounded(m,"Recess",22,13,5,d-4,6,"Back plate")
    if not socket:
        return
    rounded(m,"Well",23,14,5.5,d-6,3.1)
    rounded(m,"Pocket",22,13,5,d-5,3,"Well")
    rounded(m,"Nickel",9.4,3.8,1.8,d-5,1.15)
    rounded(m,"Mouth",8.7,3.12,1.51,d-5.1,1.4,"Nickel")
    m.box("Tongue",[6.8,.7,.62],[0,d-4.65,-22],color="#25252a")


def study(letter):
    d,r = (112,55) if letter == 'A' else (94,51)
    m = Model()
    sleeve(m,d,r)
    cover(m,d,r)
    display(m)
    feet(m,letter)
    # Follow the tapered underside. The saddle seats are provisional.
    for command in m.commands:
        params = command["params"]
        if params.get("name","").startswith(("Foot 3", "Foot 4")):
            if "center" in params:
                params["center"][1] = 77 if letter == "A" else 58
            if "diameter" in params:
                params["diameter"] = 130 if letter == "A" else 133
    m.finish()
    path = ROOT / ("Round-"+letter)
    path.with_suffix(".json").write_text(json.dumps(dict(commands=m.commands), indent=2)+"\n")
    data = json.loads(subprocess.check_output([CLI,"run",path.with_suffix(".json"),
                                               "--save",path.with_suffix(".sc"),
                                               "--out",path.with_suffix(".step")]))
    assert all(b['closed'] and b['volume_mm3']>0 for b in data['bodies'])
    print(letter, len(data['bodies']), 'closed solids',data['bodies'][2]['bbox'])


if __name__ == '__main__':
    for letter in sys.argv[1:] or ['A','B']:
        study(letter)
