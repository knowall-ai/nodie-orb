"""Show the screw/plug conflict in a section through the mating axis."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from shapely.geometry import box
from shapely.ops import polygonize, unary_union

matplotlib.use("Agg")
import matplotlib.pyplot as plt

parts = json.loads(Path("local/scene.json").read_text())
ink = "#142432"
muted = "#536575"
paper = "#f4f7fa"
red = "#dd2826"
green = "#087c60"
fig = plt.figure(figsize=(14, 7.2), dpi=128, facecolor=paper)


def sections(name):
    mesh = tm.Trimesh(*parts[name])
    cuts = tm.intersections.mesh_plane(mesh, [0, 0, 1], [0, 0, -1.5])
    for poly in polygonize(np.round(cuts[:, :, :2], 5)):
        pt = poly.representative_point()
        if mesh.contains([[pt.x, pt.y, -1.5]])[0]:
            yield poly


def draw(ax, poly, color, edge=ink):
    ax.fill(*poly.exterior.xy, fc=color, ec=edge, lw=0.85)


def label(ax, text, pos, target, color=ink):
    ax.annotate(
        text,
        target,
        pos,
        ha="center",
        va="center",
        fontsize=11,
        color=color,
        weight="bold",
        arrowprops={"arrowstyle": "-", "color": color, "shrinkB": 0, "lw": 1.15},
    )


def caption(x, y, text, c=ink, size=11, align="left", weight="normal"):
    fig.text(x, y, text, fontsize=size, color=c, ha=align, va="center", weight=weight)


palette = {
    "Audio hatch": "#b7c6d2",
    "Socket": "#374a5b",
    "Liner": "#acbccb",
    "Tongue": "#526375",
    "Screw entry -1": "#778998",
    "Screw entry 1": "#778998",
}
slices = {key: list(sections(key)) for key in palette}
caption(0.045, 0.922, "C   /   Flush exterior screws", size=23, weight="bold")
caption(0.955, 0.924, "USB-C     /     TOP SECTION", muted, 12, "right", "bold")
caption(
    0.045,
    0.847,
    "17.1 mm screw centres    •    Ø6 mm heads    •    4 mm hatch    •    Socket flush with its mounting flange",
    muted,
    12,
)
for i in range(2):
    left = 0.032 + i * 0.48
    ax = fig.add_axes([left, 0.215, 0.456, 0.50])
    ax.axis("off")
    ax.set_aspect("equal")
    ax.set_xlim(-40, -8)
    ax.set_ylim(101, 82.5)
    for key, color in palette.items():
        for poly in slices[key]:
            draw(ax, poly, color)
    if i == 0:
        plug = box(-31, 90.5, -17, 102)
    else:
        plug = unary_union([box(-29, 90.5, -19, 95), box(-31, 95, -17, 102)])
    draw(ax, plug, "#ffb173" if not i else "#95dcc4")
    for name, polys in slices.items():
        if name.startswith("Screw"):
            conflicts = [
                poly.intersection(plug) for poly in polys if poly.intersects(plug)
            ]
            assert bool(conflicts) == (i == 0), name
            for p in conflicts:
                draw(ax, p, red, red)
    ax.text(
        -24,
        98.6,
        "14 mm housing",
        fontsize=11,
        weight="bold",
        color=ink,
        ha="center",
        va="center",
    )
    if i == 0:
        caption(
            left + 0.228,
            0.754,
            "Blocked at both screw heads",
            red,
            14,
            "center",
            "bold",
        )
        label(ax, "1.45 mm", (-35.6, 98.5), (-30.5, 94), red)
        label(ax, "1.45 mm", (-12.4, 98.5), (-17.5, 94), red)
    else:
        caption(
            left + 0.228,
            0.754,
            "Hypothetical stepped plug",
            green,
            14,
            "center",
            "bold",
        )
        ax.text(
            -24,
            92.8,
            "10 mm",
            fontsize=11,
            weight="bold",
            color=ink,
            ha="center",
            va="center",
        )
        label(ax, "0.5 mm", (-35.6, 98.5), (-30.1, 94.75), green)
        label(ax, "0.5 mm", (-12.4, 98.5), (-17.9, 94.75), green)
caption(
    0.045,
    0.145,
    "Red shows material that would have to overlap at full insertion. The stepped example has a 10 × 6 mm nose extending 4.5 mm.",
    size=11.5,
)
caption(
    0.045,
    0.08,
    "Estimated geometry only. The mating tip and cable are omitted. Screw retention and real plug engagement remain untested.",
    muted,
    11,
)
fig.savefig("section.png")
