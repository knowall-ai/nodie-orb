"""Show both sliding joints in the installed CAD frame, with the front open."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from shapely.ops import polygonize

from gasket_style import srgb
from mems import microphone

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

parts = json.loads(Path("/tmp/ndfit/access/assembly.json").read_text())["objects"]
ink, muted, paper = "#152635", "#4f6577", "#f5f7f9"
sleeve, hatch, board = "#abbac7", "#55b4aa", "#26847d"
red = srgb()
fig = plt.figure(figsize=(14, 7.4), dpi=135, facecolor=paper)


def caption(x, y, label, size=11, color=ink, weight="normal"):
    fig.text(x, y, label, fontsize=size, color=color, weight=weight, va="center")


def panel(rect, xlim, ylim):
    ax = fig.add_axes(rect, facecolor="white")
    ax.set_aspect("equal")
    ax.set_xlim(xlim)
    ax.set_ylim(ylim)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_color("#d4dee7")
    return ax


overview = panel([0.033, 0.095, 0.31, 0.69], (41, 124), (-56, 56))
mic = panel([0.393, 0.55, 0.567, 0.206], (64, 87), (42.05, 50.55))
duct = panel([0.393, 0.186, 0.567, 0.206], (48, 102), (-53.8, -43))
for name, color in [
    ("Sleeve", sleeve),
    ("Audio hatch", hatch),
    ("Speaker chamber", hatch),
    ("MEMS saddle", hatch),
    ("6049", board),
    ("MEMS seal", red),
    ("Duct seal", red),
    ("Chamber gasket", red),
    ("Driver gasket", red),
]:
    mesh = tm.Trimesh(*parts[name][1:])
    # Avoid coincident triangle edges at the exact symmetry plane.
    # The supplier PCB, pads and copper are coincident nested bodies.
    # A containment test on the combined mesh can erase half the board.
    solids = microphone().Solids() if name == "6049" else []
    segments = tm.intersections.mesh_plane(mesh, [1, 0, 0], [0.04, 0, 0])[:, :, 1:]
    for poly in polygonize(np.round(segments, 5)):
        point = poly.representative_point()
        test = (0.04, point.x, point.y)
        inside = (
            any(s.isInside(test) for s in solids)
            if solids
            else mesh.contains([test])[0]
        )
        if inside:
            for ax in (overview, mic, duct):
                ax.fill(*poly.exterior.xy, facecolor=color, edgecolor=ink, lw=0.5)

caption(0.04, 0.931, "Nodie Orb    /    How the rear seals close", 22, weight="bold")
caption(
    0.04,
    0.866,
    "Side section    •    Front at left    •    Selected parts shown    •    Dimensions in mm",
    color=muted,
)
for x, label, color in (
    (0.04, "Sleeve", sleeve),
    (0.127, "Hatch assembly", hatch),
    (0.269, "Foam", red),
):
    fig.add_artist(
        Line2D(
            [x, x + 0.015], [0.814, 0.814], lw=6, color=color, solid_capstyle="round"
        )
    )
    caption(x + 0.023, 0.814, label, 10)

overview.annotate(
    "",
    (78, 0),
    (119, 0),
    arrowprops={"arrowstyle": "-|>", "color": ink, "lw": 2.3, "mutation_scale": 20},
)
overview.text(82, 4, "Slide in", color=ink, fontsize=11, weight="bold")
for ax, x, y, tag in [(overview, 73, 47, "A"), (overview, 58, -46, "B")]:
    ax.annotate(
        tag,
        (x, y),
        (50, y),
        fontsize=11,
        color="white",
        weight="bold",
        ha="center",
        va="center",
        bbox={"boxstyle": "circle", "fc": ink, "ec": "none"},
        arrowprops={"arrowstyle": "-", "color": ink, "lw": 1.2},
    )

caption(0.39, 0.803, "A    Microphone    /    ~1.9 mm gap", 14, weight="bold")
caption(0.39, 0.491, "Stick the ring to the mic board. Keep its sound port clear.", 11)
caption(0.39, 0.424, "B    Speaker duct    /    0.75 mm gap", 14, weight="bold")
caption(
    0.39,
    0.131,
    "Stick the ring to the sleeve. Its upper face slides under the shelf.",
    11,
)
for ax, x, y, h in ((mic, 78.25, 46.865, 0.94), (duct, 92.5, -45.875, 0.375)):
    for sign in (-1, 1):
        ax.annotate(
            "",
            (x, y + sign * h),
            (x, y + sign * 2.95),
            arrowprops={
                "arrowstyle": "-|>",
                "lw": 1.6,
                "color": ink,
                "mutation_scale": 11,
            },
        )
caption(
    0.04,
    0.045,
    "Rear screws hold the hatch against its stops. Foam slightly thicker than each gap gives the vertical squeeze shown by the arrows.",
    11,
    muted,
)
fig.savefig(Path(__file__).resolve().parents[4] / "renders" / "Nodie-hatch-seals.png")
