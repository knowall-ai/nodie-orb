"""Generate the front-left screw joint diagram from the same meshes as the renders."""

import json
from pathlib import Path

import numpy as np
import trimesh as tm
from shapely.geometry import box
from shapely.ops import polygonize, unary_union

from enclosure import DESK_Z, FEET
from pose import desk

objects = json.loads(Path("/tmp/ndfit/access/assembly.json").read_text())["objects"]
x0, y0, _ = FEET["FL"]
svg = [
    """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" role="img">
  <title>Front-left foot and M3 screw in section</title>
  <rect width="960" height="540" fill="#f4f7fa"/>
  <g font-family="DejaVu Sans, sans-serif" fill="#172638">
    <text x="36" y="45" font-size="25" font-weight="bold">Nodie Orb   /   Front-left foot</text>
    <text x="36" y="76" font-size="16">Section through the screw and large locating pin. The second pin lies outside this plane.</text>
    <path d="M36 462H535" stroke="#243447" stroke-width="2"/>
    <text x="38" y="489" font-size="16">Desk</text>"""
]


def section(name, colour):
    _, vertices, faces = objects[name]
    mesh = tm.Trimesh([desk(p) for p in vertices], faces)
    mesh.apply_translation([-x0, -y0, -DESK_Z])
    segments = tm.intersections.mesh_plane(mesh, [0, 1, 0], [0, 0.01, 0])
    cells = list(polygonize(segments[:, :, [0, 2]].round(5)))
    probes = [
        [p.representative_point().x, 0.01, p.representative_point().y] for p in cells
    ]
    shape = unary_union([p for p, keep in zip(cells, mesh.contains(probes)) if keep])
    shape = shape.intersection(box(-13, 0, 13, 20)).simplify(0.012)
    assert not shape.is_empty, name
    paths = []
    for p in getattr(shape, "geoms", [shape]):
        for line in [p.exterior, *p.interiors]:
            paths.append(
                "M"
                + " ".join(
                    f"{286 + 18 * x:.2f},{462 - 18 * z:.2f}" for x, z in line.coords
                )
                + "Z"
            )
    svg.append(
        f'    <path fill="{colour}" fill-rule="evenodd" stroke="#243447" d="{" ".join(paths)}"/>'
    )


section("Sleeve", "#afc3d3")
section("Foot FL", "#4c5e70")
section("Insert foot FL", "#efb042")
section("Screw foot FL M3x10", "#c8e4ee")
for x, y, target, title, note in [
    (382, 194, 137, "PETG-CF shell", "Set the insert flush with the pad."),
    (256, 253, 215, "M3 knurled brass insert", "5 mm long  ·  Ø4.2 mm pilot"),
    (382, 301, 293, "Locating pin", "Seat both pins before tightening."),
    (286, 365, 371, "M3 × 10 mm screw", "4.6 mm of engagement in brass"),
    (324, 437, 449, "Recessed head", "0.7 mm above the desk"),
]:
    svg.append(f'''    <path d="M{x} {y} L536 {target} H572" stroke="#da5319" stroke-width="2" fill="none"/>
    <circle cx="{x}" cy="{y}" r="4" fill="#da5319"/>
    <text x="585" y="{target + 6}" font-size="19" font-weight="bold">{title}</text>
    <text x="585" y="{target + 32}" font-size="16">{note}</text>''')
svg.append("  </g>\n</svg>")
Path("../../../../renders/Nodie-foot-joint.svg").write_text("\n".join(svg) + "\n")
