"""Section along the mating axis from the same CAD meshes as the renders."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from matplotlib.patches import Rectangle
from shapely.ops import polygonize

matplotlib.use("Agg")
import matplotlib.pyplot as plt

parts = json.loads(Path("local/scene.json").read_text())
slide = "Sliding carrier" in parts
ink = "#142432"
muted = "#506676"
paper = "#f3f6f8"
fig = plt.figure(figsize=(12, 7), dpi=130, facecolor=paper)
ax = fig.add_axes([0.015, 0.096, 0.97, 0.76])
ax.set_aspect("equal")
ax.set_xlim(-56, 8)
ax.set_ylim(103, 69)
ax.axis("off")


def draw(name, colour):
    mesh = tm.Trimesh(*parts[name])
    cuts = tm.intersections.mesh_plane(mesh, [0, 0, 1], [0, 0, -1.5])
    for poly in polygonize(np.round(cuts[:, :, :2], 5)):
        pt = poly.representative_point()
        if mesh.contains([[pt.x, pt.y, -1.5]])[0]:
            ax.fill(*poly.exterior.xy, fc=colour, ec=ink, lw=0.9)


# The production sleeve is stored in desk coordinates in the assembly STEP.
from model import cq, e
from model import mesh as tessellate

assembly = cq.Assembly.load("../Nodie-B-access.step")
(sleeve,) = [
    obj.moved(loc) for obj, name, loc, _ in assembly if name.endswith("/Sleeve")
]
parts["Sleeve"] = tessellate(e.pitch(sleeve, e.TILT))
draw("Sleeve", "#8297ae")
draw("Audio hatch", "#b8c6d1")
draw("Socket", "#35495b")
draw("Liner", "#a4b7c8")
draw("Tongue", "#526375")
draw("Sliding carrier" if slide else "Clamp bridge", "#9ee62c")
for part in parts:
    if part.startswith("Pad"):
        draw(part, "#e5a240")
    if part.startswith("Insert clamp"):
        draw(part, "#f3b43d")
    if part.startswith("Screw clamp"):
        draw(part, "#869bad")

# Straight shoulder envelope. This does not model electrical contacts.
ax.add_patch(Rectangle((-31, 90.5), 14, 12.5, fc="#ff975b", ec=ink, lw=1))
ax.text(
    -24,
    97,
    "External plug\n14 mm wide",
    ha="center",
    weight="bold",
    fontsize=12,
    va="center",
    color=ink,
)
ax.text(
    -24,
    76,
    "Socket",
    ha="center",
    weight="bold",
    fontsize=11,
    va="center",
    color="white",
)


def leader(name, at, xy, align="left"):
    ax.annotate(
        name,
        at,
        xy,
        ha=align,
        va="center",
        fontsize=11,
        color=ink,
        weight="bold",
        arrowprops={"arrowstyle": "-", "color": muted, "shrinkB": 1, "lw": 1.1},
    )
    ax.scatter(*at, s=25, c=ink, ec="white", lw=1, zorder=6)


if slide:
    leader("Stop tab", (-48, 86), (-48, 76))
    leader("Shell", (-53, 91), (-55, 82))
    leader("Slide-in carrier", (-13, 84.5), (-10, 75))
    leader("End stop", (-7.4, 85), (-1, 80))
else:
    leader("M2.5 × 8 screw", (-41, 81.6), (-54, 74))
    leader("Brass insert", (-42.6, 88), (-54, 79))
    leader("Clamp", (-14, 84), (-14, 74))
    leader("Screw boss", (-4, 88), (-3, 79))
leader("4 mm hatch", (-42, 92.5), (-52, 99))
leader("1 mm gap", (-16.5, 92), (-12, 98))
fig.text(
    0.053,
    0.905,
    ("B   /   Sliding carrier" if slide else "A   /   Screw clamp"),
    fontsize=22,
    weight="bold",
    color=ink,
)
fig.text(
    0.948,
    0.913,
    "USB-C     /     TOP SECTION",
    ha="right",
    fontsize=12,
    weight="bold",
    color=muted,
)
fig.text(
    0.053,
    0.046,
    "Centred plug housing shown at full depth. Dimensions are provisional. The mating tip and cable are omitted.",
    fontsize=11,
    color=muted,
)
fig.savefig("section.png")
