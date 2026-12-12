"""Render the saved MK3S+ layouts, excluding nonprinting support blockers."""

from xml.etree import ElementTree as ET
from zipfile import ZipFile

import numpy as np


def model_parts(project):
    with ZipFile(project) as archive:
        model = ET.fromstring(archive.read("3D/3dmodel.model"))
        metadata = ET.fromstring(archive.read("Metadata/Slic3r_PE_model.config"))
    assert model.get("unit", "millimeter") == "millimeter"
    for item in model.findall("{*}build/{*}item"):
        if item.get("printable") == "0":
            continue
        key = f"[@id='{item.get('objectid')}']"
        body = model.find("{*}resources/{*}object" + key)
        coords = np.array([
            [float(v.get(axis)) for axis in "xyz"]
            for v in body.find("{*}mesh/{*}vertices")
        ])
        matrix = np.fromstring(item.get("transform"), sep=" ").reshape(4, 3)
        coords = coords @ matrix[:3] + matrix[3]
        triangles = body.find("{*}mesh/{*}triangles")
        for volume in metadata.findall("object" + key + "/volume"):
            kind = volume.find("metadata[@key='volume_type']")
            if kind is not None and kind.get("value") != "ModelPart":
                continue
            start, end = int(volume.get("firstid")), int(volume.get("lastid")) + 1
            faces = np.array([
                [int(t.get(i)) for i in ("v1", "v2", "v3")]
                for t in triangles[start:end]
            ])
            used, indices = np.unique(faces, return_inverse=True)
            points = coords[used]
            assert abs(points[:, 2].min()) < 0.001, body.get("name")
            assert (points[:, :2] >= 0).all() and (points[:, :2] <= [250, 210]).all()
            yield body.get("name"), (points - [125, 105, 0]) / 100, indices.reshape(-1, 3)


def add_plate(project, obj, shell, material, grain):
    for name, points, faces in model_parts(project):
        part = obj(name, points.tolist(), faces.tolist(), shell)
        part.data.shade_smooth()
        part.data.set_sharp_from_angle(angle=np.radians(32))

    # A neutral 250 × 210 mm reference surface with a 10 mm grid.
    sheet = grain(material("Print area", (0.095, 0.12, 0.15), 0.62), 420, 0.28, 0.002)
    corners = [(-1.25, -1.05), (1.25, -1.05), (1.25, 1.05), (-1.25, 1.05)]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7)]
    faces += [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    bed = obj("Print area", [(x, y, z) for z in (-0.021, 0) for x, y in corners], faces, sheet)
    bevel = bed.modifiers.new("Edge", "BEVEL")
    bevel.width, bevel.segments = 0.006, 3
    ink = material("Grid", (0.18, 0.21, 0.24), 0.65)
    for axis, count in enumerate((25, 21)):
        for i in range(1, count):
            centre = (i - count / 2) / 10
            half = 0.0014 if i % 5 == 0 else 0.00065
            strip = []
            for x, y in corners:
                xy = [x * 0.988, y * 0.988]
                xy[axis] = centre + np.sign(xy[axis]) * half
                strip.append((*xy, 0.00003))
            obj("Grid line", strip, [(0, 1, 2, 3)], ink)
