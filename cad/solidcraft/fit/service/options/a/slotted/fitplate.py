from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED
import trimesh

root = Path(__file__).resolve().parent
model = "3D/3dmodel.model"
meta = "Metadata/Slic3r_PE_model.config"
ns = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
ET.register_namespace("", ns[1:-1])
with ZipFile("options/a/print/Nodie-Orb-Plate-B.3mf") as z:
    files = {k: z.read(k) for k in z.namelist()}
xml = ET.fromstring(files[model])
xml.set("xmlns:slic3rpe", "http://schemas.slic3r.org/3mf/2017/06")
xml.find(ns + "metadata[@name='Title']").text = "Nodie USB clamp test"
cfg = ET.Element("config")
r = xml.find(ns + "resources")
r.clear()
b = xml.find(ns + "build")
b.clear()
for i, (x, y, name) in enumerate(
    [
        (125, 99, "Socket-test"),
        (113, 120, "Sliding-clamp-print-two"),
        (137, 120, "Sliding-clamp-print-two"),
    ],
    1,
):
    m = trimesh.load(root / (name + ".stl"))
    assert m.is_volume and m.body_count == 1
    obj = ET.SubElement(r, ns + "object", id=str(i), type="model", name=name)
    mesh = ET.SubElement(obj, ns + "mesh")
    vs = ET.SubElement(mesh, ns + "vertices")
    ts = ET.SubElement(mesh, ns + "triangles")
    for v in m.vertices - m.bounds.mean(0):
        ET.SubElement(vs, ns + "vertex", dict(zip("xyz", map(str, v))))
    for f in m.faces:
        ET.SubElement(ts, ns + "triangle", dict(zip(["v1", "v2", "v3"], map(str, f))))
    ET.SubElement(
        b,
        ns + "item",
        objectid=str(i),
        transform=f"1 0 0 0 1 0 0 0 1 {x} {y} {m.extents[2] / 2}",
        printable="1",
    )
    c = ET.SubElement(cfg, "object", id=str(i), instances_count="1")
    for k, v in [
        ("name", name),
        ("perimeters", "3"),
        ("support_material", "0"),
        ("brim_width", "0"),
    ]:
        ET.SubElement(c, "metadata", type="object", key=k, value=v)
    vol = ET.SubElement(c, "volume", firstid="0", lastid=str(len(m.faces) - 1))
    ET.SubElement(vol, "metadata", type="volume", key="name", value=name + ".stl")
    ET.SubElement(vol, "metadata", type="volume", key="volume_type", value="ModelPart")
for k, v in [(model, xml), (meta, cfg)]:
    files[k] = ET.tostring(v, encoding="utf-8", xml_declaration=True)
with ZipFile(root / "Nodie-USB-fit.3mf", "w", compression=ZIP_DEFLATED) as z:
    for k, v in files.items():
        z.writestr(k, v)
