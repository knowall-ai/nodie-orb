"""Draw both iron gauges at the speaker posts on a section through the hatch."""

import json
from itertools import pairwise
from pathlib import Path

import matplotlib
import numpy as np
import trimesh
from insert_access import HERE, PROFILES
from shapely.geometry import box
from shapely.ops import polygonize, unary_union

from enclosure import POST_X, POST_Y, REAR_SHIFT

matplotlib.use("Agg")
import matplotlib.pyplot as plt

objects = json.loads(Path("/tmp/ndfit/option-a/assembly.json").read_text())["objects"]
ink, muted, green, red = "#11283f", "#52687a", "#0d746c", "#ba3c30"
fig = plt.figure(figsize=(12.6, 7.3), dpi=135, facecolor="#f5f8fb")
ax = fig.add_axes([0.025, 0.105, 0.95, 0.74])
ax.set_xlim(-115, 115)
ax.set_ylim(-51, 67)
ax.set_aspect("equal")
ax.axis("off")


def label(x, y, s, size=12, colour=ink, weight="normal", align="left"):
    ax.text(x, y, s, va="center", ha=align, fontsize=size, color=colour, weight=weight)


def section(name):
    mesh = trimesh.Trimesh(*objects[name][1:])
    plane = POST_Y + REAR_SHIFT + 0.01
    lines = trimesh.intersections.mesh_plane(mesh, [0, 1, 0], [0, plane, 0])[
        :, :, [0, 2]
    ]
    pieces = []
    for poly in polygonize(np.round(lines, 5)):
        p = poly.representative_point()
        if mesh.contains([[p.x, plane, p.y]])[0]:
            pieces.append(poly)
    assert pieces, name
    return pieces


hatch = section("Audio hatch")
for part in hatch:
    ax.fill(*part.exterior.xy, fc="#93a8bb", ec=ink, lw=1)
    for hole in part.interiors:
        ax.fill(*hole.xy, fc="#f5f8fb", ec=ink, lw=0.8)
for side, key, colour in [(-1, "short", red), (1, "long", green)]:
    x = side * POST_X
    insert = section("Insert bridge " + str(side))
    for part in insert:
        ax.fill(*part.exterior.xy, fc="#efb340", ec="#835c14", lw=0.8)
    start = max(p.bounds[3] for p in insert)
    profile = [(0, 5), *PROFILES[key], (90, 0)]
    for i, ((z, d), (end, _)) in enumerate(pairwise(profile)):
        tool = box(x - d / 2, start + z, x + d / 2, start + end)
        ax.fill(
            *tool.exterior.xy, fc=colour if i == 3 else "#dfebe9", ec=colour, lw=1.5
        )
        if i == 3:
            clash = tool.intersection(unary_union(hatch))
            assert (clash.area > 0) == (key == "short")
            if clash.area > 0:
                ax.fill(*clash.exterior.xy, fc="#ffde56", ec=red, lw=1.1)
    edge = start + profile[-2][0]
    bx = side * 50
    for v in (start, edge):
        ax.plot([x + side * 3, bx + side * 2], [v, v], color=muted, ls=":", lw=1)
    ax.annotate(
        "",
        xy=(bx, edge),
        xytext=(bx, start),
        arrowprops={"arrowstyle": "<->", "color": ink},
    )
    label(
        side * 51,
        (edge + start) / 2,
        f"{profile[-2][0]} mm",
        12,
        ink,
        "bold",
        "left" if side > 0 else "right",
    )
label(0, 55, "Mic cradle", 10, ink, "bold", "center")
ax.annotate(
    "", xy=(0, 42), xytext=(0, 52), arrowprops={"arrowstyle": "->", "color": ink}
)
label(-108, 54, "Grip hits cradle", 15, red, "bold")
label(-108, 44, "Ø28 mm grip", 12)
label(-108, 37, "Ø12 mm barrel", 12)
label(65, 54, "Grip clears", 15, green, "bold")
label(65, 44, "Ø32 mm grip", 12)
label(65, 37, "Ø16 mm barrel", 12)
label(0, -26, "Speaker", 11, ink, "bold", "center")
label(0, -32, "posts", 11, ink, "bold", "center")
label(-107, -20, "M3 brass insert", 12, ink, "bold")
ax.annotate(
    "", xy=(-28, -16), xytext=(-62, -20), arrowprops={"arrowstyle": "->", "color": ink}
)
label(63, -20, "Ø5 mm tip", 12, ink, "bold")
ax.annotate(
    "", xy=(29, -12), xytext=(61, -20), arrowprops={"arrowstyle": "->", "color": ink}
)
fig.text(
    0.045,
    0.91,
    "Nodie Orb    /    Speaker insert access",
    fontsize=22,
    color=ink,
    weight="bold",
)
fig.text(
    0.045,
    0.855,
    "Section through the loose rear hatch. The two posts are identical. Each side shows a different tool profile.",
    fontsize=12,
    color=muted,
)
fig.text(
    0.045,
    0.055,
    "Measure from the tip’s pressing face to the start of the grip. Check with the iron cold before fitting any electronics.",
    fontsize=11,
    color=muted,
)
fig.savefig(HERE / "insert-access.png")
