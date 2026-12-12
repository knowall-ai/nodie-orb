"""Port-access version of B with the I2S saddle. Run after vendor.py and scene.py."""

import json
import shutil
import cadquery as cq
from enclosure import X, OR, block, tube, build, groups, parts, pitch
from vendor import CACHE
from export import write_stl
from scene import mesh
from check import cable, reserves
from mems import populate


def rounded(box, axis, r):
    return cq.Workplane().newObject([block(*box)]).edges("|" + axis).fillet(r).val()


def ported(sleeve):
    # Cut from outside. These tunnels stop well short of the opposite wall.
    bank = rounded((52, 21, -33, 25, 28, 60), "X", 3)
    video = rounded((-20.6, 22, 52, 29.2, 14, 25), "Z", 2.25)
    sd = rounded((-76, 19.8, -12, 25, 6.95, 16.4), "X", 1.8)
    switch = tube((-76, 29.406, 6.6), 2.05, 25, X)
    result = sleeve.cut(bank, video, sd, switch).clean()
    assert (
        result.isValid()
        and len(result.Solids()) == 1
        and result.Volume() < sleeve.Volume()
    )
    return result.Solids()[0]


def make():
    build()
    _, mic = populate()
    parts["Sleeve"] = ported(parts["Sleeve"])
    checks = write_stl("Sleeve access", parts["Sleeve"].rotate(OR, X, 90))
    assert checks["closed"] and checks["solids"] == 1
    asm = cq.Assembly(name="B_open_ports_MEMS")
    for name, s in parts.items():
        asm.add(pitch(s), name=name)
    asm.export("Nodie-B-access.step", exportType="STEP")
    solids = cq.importers.importStep("Nodie-B-access.step").val().Solids()
    assert len(solids) == len(parts) and all(
        s.isValid() and s.Volume() > 0 for s in solids
    )
    print("STEP reimported", len(solids), flush=True)
    dest = CACHE / "access"
    dest.mkdir(exist_ok=True)
    reserves()
    for k in ("USB microphone", "Mic receptacle", "USB mic elbow"):
        del parts[k]
    objects = {k: [groups[k], *mesh(s)] for k, s in parts.items()}
    objects["6049"] = ["mic", *mesh(mic)]
    (dest / "assembly.json").write_text(
        json.dumps(dict(objects=objects, wire=list(cable())), separators=(",", ":"))
    )
    shutil.copyfile(CACHE / "purchased.json", dest / "purchased.json")
    (dest / "export.json").write_text(
        json.dumps(dict(mechanical_solids=len(solids), access_sleeve=checks))
    )
    print("render meshes ready", flush=True)


if __name__ == "__main__":
    make()
