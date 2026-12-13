"""Section the proposed mechanical assembly through both acoustic ports."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from design import mic as orient
from shapely.ops import polygonize

from gasket_style import srgb
from mems import microphone

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

parts = json.loads(Path("/tmp/ndfit/option-b/assembly.json").read_text())["objects"]
parts["6049"][1] = [
    (x, 81.5 - (z - 45.85), 42.6 + y - 75.5) for x, y, z in parts["6049"][1]
]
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
mic = panel([0.392, 0.535, 0.567, 0.25], (72, 90), (37.5, 47.7))
duct = panel([0.392, 0.14, 0.567, 0.25], (54, 82), (-53, -41))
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
    solids = orient(microphone()).Solids() if name == "6049" else []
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
    "Nodie Orb    /    OPTION B    /    Axial compression",
    21,
    weight="bold",
)
caption(
    0.04,
    0.88,
    "The hatch pulls straight onto both foam rings. The ducts turn the sound towards the original openings.",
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
    "The mic faces forward into a 90° elbow. The gap is 1.87–1.94 mm.",
    11,
    color=muted,
)
caption(0.393, 0.415, "02     Speaker duct", 13, weight="bold")
caption(
    0.393,
    0.09,
    "The clamp holds the speaker in the hatch. The duct ring closes to 0.75 mm.",
    11,
    color=muted,
)
fig.savefig(Path(__file__).with_name("detail.png"))
