"""Section through actual fasteners and overlay the nominal shaft clearance."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from shapely.ops import polygonize

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from design import LAND, MX, MY, MZ, SX, SY, SZ
from matplotlib.patches import Rectangle

parts = json.loads(Path("/tmp/ndfit/option-c/assembly.json").read_text())["objects"]
ink = "#10263f"
fig = plt.figure(figsize=(12, 7), dpi=145, facecolor="#f3f7fa")
fig.text(
    0.045,
    0.91,
    "Option C    /    Screwdriver access",
    size=21,
    weight="bold",
    color=ink,
)
fig.text(
    0.045,
    0.855,
    "Section through the right-hand screws. The left pair mirrors these positions. Dimensions in mm.",
    size=12,
    color=ink,
)

for left, tag, x, y, h, direction, head, title, detail in [
    (
        0.045,
        "shelf 1",
        SX,
        SY,
        SZ - LAND,
        1,
        1.9,
        "Speaker shelf   /   M3 × 10",
        "From below   •   Ø6.6 well   •   1.3 shaft clearance per side",
    ),
    (
        0.525,
        "mic 12.85",
        MX,
        MY,
        MZ + LAND,
        -1,
        1.5,
        "Mic saddle   /   M2 × 8",
        "From above   •   Ø4.8 well   •   0.4 shaft clearance per side",
    ),
]:
    ax = fig.add_axes([left, 0.185, 0.425, 0.515])
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(-26, 26)
    ax.set_ylim(sorted([-23 * direction, 13 * direction]))
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_color("#dae1e8")
    for name, (_, v, f) in parts.items():
        if name in ("Speaker shelf", "MEMS saddle"):
            color = "#55b4aa"
        elif tag in name:
            color = "#eda930" if "Insert" in name else "#4c6081"
        elif name == "Sleeve":
            color = "#b9c7d5"
        else:
            continue
        mesh = tm.Trimesh(v, f)
        plane = x + 0.012
        lines = tm.intersections.mesh_plane(mesh, [1, 0, 0], [plane, 0, 0])[:, :, 1:]
        for poly in polygonize(np.round(lines, 5)):
            pt = poly.representative_point()
            if mesh.contains([[plane, pt.x, pt.y]])[0]:
                u, w = poly.exterior.xy
                ax.fill(
                    np.array(u) - y,
                    np.array(w) - h,
                    facecolor=color,
                    edgecolor=ink,
                    linewidth=0.6,
                )
                for ring in poly.interiors:
                    u, w = ring.xy
                    ax.fill(
                        np.array(u) - y,
                        np.array(w) - h,
                        facecolor="white",
                        edgecolor=ink,
                        linewidth=0.6,
                    )
    ax.add_patch(
        Rectangle(
            (-2, -23 * direction), 4, (23 - head) * direction, fc="#388be5", alpha=0.62
        )
    )
    ax.annotate(
        "",
        (0, -4 * direction),
        (0, -20 * direction),
        arrowprops={"arrowstyle": "-|>", "color": ink, "lw": 2},
    )
    fig.text(left, 0.78, title, weight="bold", size=14, color=ink)
    fig.text(left, 0.736, detail, size=10.5, color=ink)
for i, (name, color) in enumerate(
    [
        ("Sleeve", "#b9c7d5"),
        ("Carrier", "#55b4aa"),
        ("Brass insert", "#eda930"),
        ("Screw", "#4c6081"),
        ("Ø4 shaft", "#388be5"),
    ]
):
    x = 0.05 + i * 0.189
    fig.add_artist(
        Rectangle((x, 0.114), 0.02, 0.022, transform=fig.transFigure, fc=color)
    )
    fig.text(x + 0.028, 0.114, name, size=11, color=ink)
fig.text(
    0.045,
    0.052,
    "Tool clearance checked with a 75 mm shaft and a Ø28 × 90 mm grip. Align parallel to the display face.",
    size=11,
    color=ink,
)
fig.savefig(Path(__file__).with_name("access.png"))
