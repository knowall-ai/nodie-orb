import cadquery as cq, trimesh
from pathlib import Path

folder = Path(__file__).resolve().parent
a = cq.Assembly.load(str(folder / "Slotted-hatch.step"))
for s, n, loc, c in a:
    if "Option A hatch" not in n:
        continue
    s = s.moved(loc).rotate((0, 0, 0), (1, 0, 0), -90)
    s = s.translate((0, 0, -s.BoundingBox().zmin))
    file = folder / "Option-A-slotted-hatch.stl"
    s.exportStl(
        str(file),
        tolerance=0.025,
        angularTolerance=0.11,
        relative=False,
        parallel=False,
    )
    m = trimesh.load(file)
    print(n, m.is_volume, m.euler_number, m.volume, s.Volume())
    assert m.is_volume and m.body_count == 1
