"""Build the Pi and P4 prints from the saved two-plate MK3S+ layouts."""

from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[5] / "print/MK3S/compact"
MODEL = "3D/3dmodel.model"
META = "Metadata/Slic3r_PE_model.config"
NS = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
ET.register_namespace("", NS[1:-1])
ET.register_namespace("slic3rpe", "http://schemas.slic3r.org/3mf/2017/06")


def install(obj, config, name, lift):
    # Keep the template transform, including the original bed rotation.
    stl = trimesh.load_mesh(HERE / "parts" / (name + ".stl"))
    assert stl.is_volume and stl.body_count == 1 and abs(stl.bounds[0, 2]) < 0.001
    model = obj.find(NS + "mesh")
    vertices = model.find(NS + "vertices")
    triangles = model.find(NS + "triangles")
    first = config.find("volume")
    n = int(first.get("lastid")) + 1
    # The sleeve's nonprinting blockers follow the main mesh. Preserve both
    # their geometry and their coordinate frame when changing triangle counts.
    extra = list(triangles)[n:]
    start = min(
        (int(t.get(k)) for t in extra for k in ("v1", "v2", "v3")),
        default=len(vertices),
    )
    blockers = list(vertices)[start:]
    if start:
        old = np.array([[float(v.get(k)) for k in "xyz"] for v in vertices[:start]])
        assert np.allclose(np.ptp(old, axis=0), stl.extents, atol=0.02), name
        shift = old.min(axis=0) - stl.bounds[0]
    else:
        shift = np.array([0, 0, -lift])
    assert abs(shift[2] + lift) < 0.001
    vertices.clear()
    triangles.clear()
    for v in stl.vertices + shift:
        ET.SubElement(
            vertices, NS + "vertex", dict(zip("xyz", (f"{x:.9g}" for x in v)))
        )
    for f in stl.faces:
        ET.SubElement(
            triangles, NS + "triangle", dict(zip(("v1", "v2", "v3"), map(str, f)))
        )
    vertices.extend(blockers)
    for t in extra:
        for k in ("v1", "v2", "v3"):
            i = int(t.get(k))
            assert i >= start
            t.set(k, str(i - start + len(stl.vertices)))
        triangles.append(t)
    first.set("lastid", str(len(stl.faces) - 1))
    for volume in config.findall("volume")[1:]:
        for key in ("firstid", "lastid"):
            volume.set(key, str(int(volume.get(key)) + len(stl.faces) - n))
    for e in config.iter("metadata"):
        if e.get("value") == "Sleeve-access.stl":
            e.set("value", "Sleeve.stl")
    obj.set("name", name)


def build(plate, p4=False):
    assert not p4 or plate == "A"
    with ZipFile(SOURCE / f"Nodie-Two-Plates-{plate}.3mf") as template:
        files = {k: template.read(k) for k in template.namelist()}
    model = ET.fromstring(files[MODEL])
    model.set("xmlns:slic3rpe", "http://schemas.slic3r.org/3mf/2017/06")
    model.find(NS + "metadata[@name='Title']").text = f"Nodie Option A plate {plate}"
    meta = ET.fromstring(files[META])
    resources = model.find(NS + "resources")
    layout = model.find(NS + "build")
    if p4:
        model.find(NS + "metadata[@name='Title']").text += " + P4 spacers"
        # Four individual spacers inside the open centre of the clamp.
        # 0.20 first layer + 31 x 0.10 gives an exact 3.30 mm nominal height.
        for i, (x, y) in enumerate(((53, 136), (67, 136), (53, 150), (67, 150)), 3):
            obj = ET.SubElement(
                resources, NS + "object", id=str(i), type="model", name="P4-spacer"
            )
            mesh = ET.SubElement(obj, NS + "mesh")
            ET.SubElement(mesh, NS + "vertices")
            ET.SubElement(mesh, NS + "triangles")
            ET.SubElement(
                layout,
                NS + "item",
                objectid=str(i),
                printable="1",
                transform=f"1 0 0 0 1 0 0 0 1 {x} {y} 1.65",
            )
            config = ET.SubElement(meta, "object", id=str(i), instances_count="1")
            for key, value in [
                ("perimeters", "3"),
                ("support_material", "0"),
                ("layer_height", "0.1"),
                ("brim_width", "0"),
                ("name", f"P4 spacer {i - 2}"),
            ]:
                ET.SubElement(config, "metadata", type="object", key=key, value=value)
            volume = ET.SubElement(config, "volume", firstid="0", lastid="-1")
            ET.SubElement(
                volume, "metadata", type="volume", key="volume_type", value="ModelPart"
            )
            ET.SubElement(
                volume, "metadata", type="volume", key="name", value="P4-spacer.stl"
            )
    if plate == "B":
        # Blank area between the saddle and the front right foot.
        wedge = ET.SubElement(
            resources, NS + "object", id="10", type="model", name="Mic-wedge"
        )
        mesh = ET.SubElement(wedge, NS + "mesh")
        ET.SubElement(mesh, NS + "vertices")
        ET.SubElement(mesh, NS + "triangles")
        ET.SubElement(
            layout,
            NS + "item",
            objectid="10",
            transform="1 0 0 0 1 0 0 0 1 221 98 1.34118",
            printable="1",
        )
        config = ET.SubElement(meta, "object", id="10", instances_count="1")
        for key, value in (
            ("perimeters", "3"),
            ("layer_height", "0.1"),
            ("support_material", "0"),
            ("brim_width", "0"),
            ("name", "Mic-wedge.stl"),
        ):
            ET.SubElement(config, "metadata", type="object", key=key, value=value)
        volume = ET.SubElement(config, "volume", firstid="0", lastid="-1")
        ET.SubElement(
            volume, "metadata", type="volume", key="name", value="Mic-wedge.stl"
        )
        ET.SubElement(
            volume, "metadata", type="volume", key="volume_type", value="ModelPart"
        )
    for obj in resources:
        name = obj.get("name")
        if name not in (
            "Clamp",
            "P4-spacer",
            "Sleeve-access",
            "Audio-hatch",
            "Speaker-chamber",
            "Mic-wedge",
        ):
            continue
        key = obj.get("id")
        item = layout.find(NS + f"item[@objectid='{key}']")
        install(
            obj,
            meta.find(f"object[@id='{key}']"),
            name.removesuffix("-access"),
            float(item.get("transform").split()[-1]),
        )
    assert len(layout) == (6 if p4 else 2 if plate == "A" else 10)
    files[MODEL] = ET.tostring(model, encoding="utf-8", xml_declaration=True)
    files[META] = ET.tostring(meta, encoding="utf-8", xml_declaration=True)
    out = HERE / "print" / f"Nodie-A-plate-{plate}{'-P4' if p4 else ''}.3mf"
    out.parent.mkdir(exist_ok=True)
    with ZipFile(out, "w", compression=ZIP_DEFLATED) as z:
        for key, content in files.items():
            z.writestr(key, content)
    print(out, flush=True)


if __name__ == "__main__":
    for letter in "AB":
        build(letter)
    build("A", p4=True)
