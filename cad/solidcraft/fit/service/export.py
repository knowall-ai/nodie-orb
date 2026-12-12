"""Generate the mechanical STEP assembly, single-part STLs and rendering data."""

import json
from collections import Counter
from pathlib import Path
import cadquery as cq
import trimesh
from check import build, reserves, parts, groups, pitch, cable
from scene import mesh
from vendor import CACHE, bounds

rigid = [
    "Fascia",
    "Clamp",
    "Sleeve",
    "Audio hatch",
    "MEMS saddle",
    "Port cover",
    "Speaker chamber",
    "Cable shoe",
    "Cable jaw",
]
flex = ["Foot 1", "Foot 2"]
soft = [
    "Edge seal",
    "Face gasket",
    "Driver gasket",
    "Chamber gasket",
    "Wire seal",
    "Duct seal",
    "Magnet pad",
    "MEMS seal",
    "Jacket liner",
]


def write_stl(name, s):
    path = Path("print") / (name.replace(" ", "-") + ".stl")
    # Keep these rotations confined to the print exports. The assembly and
    # rendered meshes stay in the screen frame.
    degrees = {
        "Speaker chamber": 180,
        "Cable jaw": 180,
        "Cable shoe": -90,
        "MEMS saddle": 90,
        "Fascia": 90,
        "Clamp": 90,
        "Sleeve access": -90,
        "Audio hatch": -90,
    }.get(name)
    if name == "Port cover":
        s = s.rotate((0, 0, 0), (0, 1, 0), -90)
    if degrees:
        s = s.rotate((0, 0, 0), (1, 0, 0), degrees)
    # The rear annulus is exactly at Y94. A spline bounding box can overshoot it.
    lift = 94 if name == "Sleeve access" else -s.BoundingBox().zmin
    s = s.translate((0, 0, lift))
    s.exportStl(
        str(path),
        tolerance=0.025,
        angularTolerance=0.11,
        relative=False,
        parallel=False,
    )
    t = trimesh.load_mesh(path)
    if name == "Sleeve access":
        assert abs(t.bounds[0, 2]) < 0.001 and abs(t.extents[2] - 81.52) < 0.001
    print(path, t.is_volume, len(t.faces), flush=True)
    return dict(
        closed=bool(t.is_volume),
        solids=int(t.body_count),
        volume_mm3=round(t.volume, 2),
    )


def make():
    build()
    from mems import microphone
    import shutil

    folder = CACHE / "access"
    folder.mkdir(exist_ok=True)
    shutil.copyfile(CACHE / "purchased.json", folder / "purchased.json")
    assembly = cq.Assembly(name="Nodie_B_removable_cover")
    models = {}
    checks = {}
    Path("print").mkdir(exist_ok=True)
    for k, s in parts.items():
        part = pitch(s)
        assembly.add(part, name=k)
        if k in flex:
            checks[k] = write_stl(k, part)
        if k in rigid:
            checks[k] = write_stl("Sleeve access" if k == "Sleeve" else k, s)
    assembly.export("Nodie-B-access.step", exportType="STEP")
    print("STEP exported", len(parts), flush=True)
    solids = cq.importers.importStep("Nodie-B-access.step").val().Solids()
    print("round trip", len(solids), flush=True)
    assert len(solids) == len(parts) and all(
        s.isValid() and s.Volume() > 0 for s in solids
    )
    Path("print-checks.json").write_text(json.dumps(checks, indent=2) + "\n")
    Path("hardware.json").write_text(
        json.dumps(
            dict(
                quantities=Counter(
                    k.split(" ")[-1]
                    if k.startswith("Screw")
                    else k.split(" ")[0]
                    if k.startswith(("Insert", "Riser"))
                    else k
                    for k in parts
                ),
                nominal_bounds_mm={k: bounds(s) for k, s in parts.items()},
            ),
            indent=2,
        )
        + "\n"
    )
    reserves()
    for k, s in parts.items():
        models[k] = [groups[k], *mesh(s)]
    models["6049"] = ["mic", *mesh(microphone())]
    (folder / "assembly.json").write_text(
        json.dumps({"objects": models, "wire": list(cable())}, separators=(",", ":"))
    )
    assert all(item["closed"] and item["solids"] == 1 for item in checks.values())


if __name__ == "__main__":
    make()
