"""Package the three bench samples and standard speaker cup for the MK3S+."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import trimesh

OUT = Path("ring-test")
BASE = Path(__file__).resolve().parents[4] / "print/MK3S/00-Fit-and-hardware.3mf"


def make():
    with ZipFile(BASE) as base:
        data = {name: base.read(name) for name in base.namelist()}
    model = "3D/3dmodel.model"
    header = data[model].decode().split("<resources>")[0]
    resources, build, config = [], [], []
    for i, (path, x, y) in enumerate(
        [
            (OUT / "Speaker-seat.stl", 76, 105),
            (Path("print/Speaker-chamber.stl"), 150, 105),
            (OUT / "Duct-seat.stl", 207, 105),
            (OUT / "Mic-seat.stl", 207, 135),
        ],
        1,
    ):
        mesh = trimesh.load_mesh(path)
        assert mesh.is_volume and mesh.body_count == 1
        vertices = mesh.vertices - mesh.bounds.mean(axis=0)
        vv = "".join(
            '<vertex x="{:.9g}" y="{:.9g}" z="{:.9g}"/>\n'.format(*v) for v in vertices
        )
        ff = "".join(
            '<triangle v1="{}" v2="{}" v3="{}"/>\n'.format(*f) for f in mesh.faces
        )
        resources.append(
            f'<object id="{i}" type="model" name="{path.stem}"><mesh>'
            f"<vertices>{vv}</vertices><triangles>{ff}</triangles></mesh></object>"
        )
        build.append(
            f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {x} {y} {mesh.extents[2] / 2:.9g}" printable="1"/>'
        )
        config.append(
            f'<object id="{i}" instances_count="1">\n'
            f'<metadata type="object" key="name" value="{path.name}"/>\n'
            f'<volume firstid="0" lastid="{len(mesh.faces) - 1}">\n'
            f'<metadata type="volume" key="name" value="{path.name}"/>\n'
            '<metadata type="volume" key="volume_type" value="ModelPart"/>\n'
            '<metadata type="volume" key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
            "</volume></object>"
        )
    data[model] = "\n".join(
        [
            header.replace("00-Fit-and-hardware", "Ring seat trial"),
            "<resources>",
            *resources,
            "</resources><build>",
            *build,
            "</build></model>",
        ]
    )
    data["Metadata/Slic3r_PE_model.config"] = "\n".join(
        ['<?xml version="1.0" encoding="UTF-8"?>', "<config>", *config, "</config>"]
    )
    with ZipFile(OUT / "Seal-test.3mf", "w", compression=ZIP_DEFLATED) as out:
        for name, content in data.items():
            out.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    make()
