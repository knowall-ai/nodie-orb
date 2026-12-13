"""Side sections of the chamber and soldered socket space in the Option A frame."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from shapely.ops import polygonize

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "socket-fit.json").read_text())
parts = json.loads(Path("/tmp/ndfit/option-a/assembly.json").read_text())["objects"]
cup = tm.Trimesh(*parts["Speaker chamber"][1:])
lines = tm.intersections.mesh_plane(cup, [1, 0, 0], [0.04, 0, 0])[:, :, 1:]
section = [
    p
    for p in polygonize(np.round(lines, 5))
    if cup.contains([[0.04, *p.representative_point().coords[0]]])[0]
]
assert section
ink = "#122a41"
grey = "#536b7d"
fig = plt.figure(figsize=(13, 7), dpi=135, facecolor="#f4f7fa")


def label(x, y, s, size=12, bold=False, color=ink):
    fig.text(x, y, s, fontsize=size, weight="bold" if bold else "normal", color=color)


label(0.04, 0.922, "Nodie Orb    /    90° GPIO socket", 22, True)
label(
    0.04,
    0.87,
    "Side sections through the speaker chamber     •     Display to the left, hatch to the right",
    13,
    color=grey,
)
for i, (key, title, x0, z0, span) in enumerate(
    [
        ("standard", "Pi 5    /    tails down", 24, -49, 42),
        ("hat", "Pi 5 + AI HAT+ 2    /    tails up", 37, -32, 33),
    ]
):
    x = 0.04 + i * 0.48
    label(x, 0.788, title, 16, True)
    ax = fig.add_axes([x, 0.228, 0.439, 0.524])
    ax.set_aspect("equal")
    ax.set_xlim(x0, x0 + span)
    ax.set_ylim(z0, z0 + span * 0.63)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#d6e1e9")
    for p in section:
        ax.fill(*p.exterior.xy, color=ink)
    b = data[key]["GPIO socket"]["xyz_min_max_mm"][1]
    if i:
        ax.add_patch(Rectangle((b - 1.6, -31.5), 1.6, 29, color="#26847d"))
    else:
        ax.add_patch(Rectangle((26.4, -31), 1.276, 29, color="#26847d"))
        ax.add_patch(Rectangle((27.706, -30.04), 2.54, 5.08, color=ink))
    ax.add_patch(Rectangle((b, -24.25), 5.2 if i else 9, 21, color="#a5b5c1"))
    for part, c in [
        ("wire exit", "#ceeeaa"),
        ("GPIO socket", "#395475"),
        ("tails and insulation", "#ff9654"),
    ]:
        _, y, z, _, yy, zz = data[key][part]["xyz_min_max_mm"]
        ax.add_patch(Rectangle((y, z), yy - y, zz - z, fc=c))
    ax.text(
        b + 5.8,
        -27.5,
        "Socket",
        color="white",
        ha="center",
        va="center",
        weight="bold",
        fontsize=11,
    )
    for d in (9.86, 12.4):
        ax.plot(
            [b + d, b + d], [-25, -21.7] if i else [-30, -33.3], color="#913900", lw=2
        )
    ax.text(63, -26, "Cup", ha="center", fontsize=11, color=ink)
    ax.annotate(
        "",
        (b + 10.7, -13 if i else -44),
        (b + 10.7, -19 if i else -36),
        arrowprops={"arrowstyle": "-|>", "color": "#296742", "lw": 2},
    )
    gap = data[key]["tails and insulation"]["gaps_mm"]["Speaker chamber"]
    label(x, 0.166, f"{gap:.2f} mm   joint to chamber", 14, True)
    label(
        x,
        0.118,
        "Keep the leads below the ports."
        if not i
        else "Keep the solder on the board side of each tail.",
        11,
        color=grey,
    )
label(
    0.04,
    0.046,
    "Orange shows insulated joints. Green reserves wire space. Dimensions use the Würth reference and exclude tolerances.",
    11,
    color=grey,
)
fig.savefig(HERE / "socket.png")
