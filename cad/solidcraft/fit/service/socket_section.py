"""Generate the rear USB-C fastener diagram from the same meshes as the renders."""

import json
from pathlib import Path

import numpy as np
import trimesh as tm
from shapely.geometry import box
from shapely.ops import polygonize, unary_union

from enclosure import HATCH_FACE, REAR_SHIFT, USB_PITCH, USB_X

objects = json.loads(Path("/tmp/ndfit/access/assembly.json").read_text())["objects"]
x0 = USB_X + USB_PITCH / 2
y0 = HATCH_FACE + REAR_SHIFT
svg = [
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" role="img">
  <title>USB-C socket mounting screw in section</title>
  <rect width="960" height="540" fill="#f4f7fa"/>
  <g font-family="DejaVu Sans, sans-serif" fill="#172638">
    <text x="36" y="45" font-size="25" font-weight="bold">Nodie Orb   /   Rear USB-C mount</text>
    <text x="36" y="76" font-size="16">Section across one tapered slot at 18 mm screw spacing. Dimensions in mm.</text>
    <path d="M38 126H530" stroke="#243447" stroke-width="1.3" stroke-dasharray="4 4"/>
    <text x="38" y="111" font-size="15">Outside</text>"""
]


def section(name, colour):
    _, vertices, faces = objects[name]
    mesh = tm.Trimesh(vertices, faces)
    mesh.apply_translation([-x0, -y0, 0])
    segments = tm.intersections.mesh_plane(mesh, [1, 0, 0], [0.01, 0, 0])
    cells = list(polygonize(segments[:, :, [2, 1]].round(5)))
    probes = [
        [0.01, p.representative_point().y, p.representative_point().x] for p in cells
    ]
    shape = unary_union([p for p, keep in zip(cells, mesh.contains(probes)) if keep])
    shape = shape.intersection(box(-5.6, -7.5, 5.6, 0.1)).simplify(0.012)
    assert not shape.is_empty, name
    paths = []
    for p in getattr(shape, "geoms", [shape]):
        for line in [p.exterior, *p.interiors]:
            paths.append(
                "M"
                + " ".join(
                    f"{286 + 42 * x:.2f},{126 - 42 * z:.2f}" for x, z in line.coords
                )
                + "Z"
            )
    svg.append(
        f'    <path fill="{colour}" fill-rule="evenodd" stroke="#243447" d="{" ".join(paths)}"/>'
    )


section("Audio hatch", "#afc3d3")
section("USB socket housing", "#417d81")
section("Thread 1 M3", "#efb042")
section("Screw entry 1 M3x6", "#384656")
for x, y, target, title, note in [
    (378, 130, 122, "M3 × 6 countersunk screw", "Head sits 0.1 mm below the surface."),
    (385, 162, 192, "45° taper on each side", "90° included angle, Ø5.6 mm head."),
    (473, 213, 262, "Rear hatch", "2.4 mm of plastic above the flange."),
    (366, 304, 332, "Socket thread", "Nominal screw reach is 3.7 mm."),
    (482, 398, 402, "USB-C socket flange", "Seats in a 1.6 mm deep pocket."),
]:
    svg.append(f'''    <path d="M{x} {y} L536 {target} H572" stroke="#da5319" stroke-width="2" fill="none"/>
    <circle cx="{x}" cy="{y}" r="4" fill="#da5319"/>
    <text x="585" y="{target + 6}" font-size="19" font-weight="bold">{title}</text>
    <text x="585" y="{target + 32}" font-size="16">{note}</text>''')
svg.append('''    <text x="38" y="495" font-size="16" font-weight="bold">Check the supplied screws on the fit sample.</text>
    <text x="38" y="518" font-size="15">Head size, taper and usable thread depth are estimates. Threads are shown as smooth surfaces.</text>
  </g>
</svg>''')
Path("../../../../renders/Nodie-USB-C-joint.svg").write_text("\n".join(svg) + "\n")
