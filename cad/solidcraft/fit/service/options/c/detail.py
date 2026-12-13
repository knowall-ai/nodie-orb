"""Section the proposed mechanical assembly through both acoustic ports."""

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

parts = json.loads(Path("/tmp/ndfit/option-c/assembly.json").read_text())["objects"]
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


overview = panel([0.042, 0.105, 0.32, 0.645], (44, 114), (-60, 60))
mic = panel([0.392, 0.535, 0.567, 0.25], (64, 87), (32, 51))
duct = panel([0.392, 0.14, 0.567, 0.25], (48, 102), (-54, -24))
for name, color in [
    ("Sleeve", sleeve),
    ("Audio hatch", hatch),
    ("Speaker chamber", hatch),
    ("MEMS saddle", hatch),
    ("Mic wedge", board),
    ("Speaker shelf", hatch),
    ("6049", board),
    ("MEMS seal", red),
    ("Duct seal", red),
    ("Chamber gasket", red),
    ("Driver gasket", red),
]:
    if name not in parts:
        continue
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

caption(
    0.04,
    0.94,
    "Nodie Orb    /    OPTION C    /    Independent mounts",
    21,
    weight="bold",
)
caption(
    0.04,
    0.88,
    "Both carriers fasten to the sleeve. The rear plate slides out without moving either foam joint.",
    12,
    color=muted,
)
for x, label, color in (
    (0.04, "Sleeve", sleeve),
    (0.13, "Audio parts", hatch),
    (0.25, "Foam", red),
):
    fig.add_artist(
        Line2D([x, x + 0.015], [0.81, 0.81], lw=6, color=color, solid_capstyle="round")
    )
    caption(x + 0.023, 0.81, label, 10)
caption(
    0.04,
    0.06,
    "Side section    /    Screen left    /    Selected parts",
    10,
    color=muted,
)
caption(0.393, 0.81, "01     Microphone", 13, weight="bold")
caption(
    0.393,
    0.49,
    "Two M2 × 8 screws enter from the crown. The carrier lifts towards the inlet.",
    11,
    color=muted,
)
caption(0.393, 0.415, "02     Speaker duct", 13, weight="bold")
caption(
    0.393,
    0.09,
    "Two M3 × 10 screws enter from underneath and pull the shelf onto the duct.",
    11,
    color=muted,
)
fig.savefig(Path(__file__).with_name("detail.png"))
