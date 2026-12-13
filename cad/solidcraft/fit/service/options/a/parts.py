"""Extract just the changed polymer parts from the review STEP in bed orientation."""

from pathlib import Path

import cadquery as cq
import trimesh

from enclosure import TILT, pitch

folder = Path(__file__).resolve().parent
rotations = {"Sleeve": -90, "Audio hatch": -90, "Mic wedge": 0, "Speaker chamber": 180}
path = folder / "parts"
path.mkdir(exist_ok=True)
model = cq.Assembly.load(str(folder / "Nodie-A.step"))
solids = {n.split("/")[-1]: pitch(s.moved(loc), TILT) for s, n, loc, c in model}
for name, angle in rotations.items():
    shape = solids[name]
    if angle:
        shape = shape.rotate((0, 0, 0), (1, 0, 0), angle)
    bounds = shape.BoundingBox()
    shape = shape.translate((-bounds.center.x, -bounds.center.y, -bounds.zmin))
    dest = path / (name.replace(" ", "-") + ".stl")
    shape.exportStl(
        str(dest),
        tolerance=0.025,
        angularTolerance=0.11,
        relative=False,
        parallel=False,
    )
    mesh = trimesh.load_mesh(dest)
    assert mesh.is_volume and abs(mesh.volume / shape.Volume() - 1) < 0.003, name
    assert abs(mesh.bounds[0, 2]) < 0.001, name
    print(dest.name, mesh.extents.round(2), round(mesh.volume, 1))
