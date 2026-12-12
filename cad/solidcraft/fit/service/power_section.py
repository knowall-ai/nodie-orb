"""Draw the captive USB-C route from the same meshes and jacket samples as clearance.py."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from shapely.ops import polygonize
from matplotlib.patches import Rectangle

matplotlib.use("Agg")
import matplotlib.pyplot as plt

cache = Path("/tmp/ndfit")
data = json.loads((cache / "access/assembly.json").read_text())
pi = json.loads((cache / "pi.json").read_text())
ink, grey, paper = "#152635", "#4f6577", "#f5f7f9"
orange, teal = "#db5408", "#086b64"
fig = plt.figure(figsize=(14, 7.4), dpi=135, facecolor=paper)
ax = fig.add_axes([0.018, 0.105, 0.682, 0.70])
ax.set_aspect("equal")
ax.set_xlim(-7, 121)
ax.set_ylim(-16, 78)
ax.axis("off")


def caption(x, y, s, size=12, c=ink, w="normal"):
    fig.text(x, y, s, fontsize=size, color=c, weight=w, va="center")


def section(name, colour):
    _, vertices, faces = data["objects"][name]
    mesh = tm.Trimesh(vertices, faces)
    seg = tm.intersections.mesh_plane(mesh, [1, 0, 0], [-24, 0, 0])[:, :, [1, 2]]
    for poly in polygonize(np.round(seg, 5)):
        point = poly.representative_point()
        if mesh.contains([[-24, point.x, point.y]])[0]:
            ax.fill(*poly.exterior.xy, facecolor=colour, edgecolor=ink, lw=0.8)


def profile(box, colour):
    _, y, z, _, y1, z1 = box
    ax.add_patch(Rectangle((y, z), y1 - y, z1 - z, fc=colour, ec=ink, lw=0.85))


caption(0.04, 0.92, "Nodie    /    Rear power lead", 22, w="bold")
caption(
    0.04,
    0.858,
    "Side cutaway through the clamp     •     Screen at left     •     Cable route projected onto the section",
    11,
    grey,
)
for name, colour in [
    ("Sleeve", "#abbac7"),
    ("Fascia", "#c7d2dd"),
    ("Audio hatch", "#c1ced9"),
    ("Cable shoe", "#74b4ad"),
    ("Cable jaw", "#74b4ad"),
    ("Jacket liner", "#485966"),
]:
    section(name, colour)
# Identify the Pi substrate and outer USB-C receptacle from the supplier STEP bounds.
(board,) = [b for b in pi if b[3] - b[0] > 84]
(socket,) = [
    b
    for b in pi
    if b[0] < -27.3 < b[3] and abs(b[5] - 26.2) < 0.001 and b[3] - b[0] > 8
]
profile(board, teal)
profile(socket, "#8fa5b7")
plug = np.array(data["objects"]["USB power plug"][1])
assert abs(plug[:, 2].min() - socket[5]) < 1e-4
profile([*plug.min(0), *plug.max(0)], "#303f4b")
wire = np.array(data["wire"])
assert np.allclose(wire[0], [-27.3, 28.84, 43.2])
yy, zz = np.r_[wire[:, 1], 116], np.r_[wire[:, 2], 4]
for width, c in [(5, ink), (4.35, "#ff812e")]:
    # Use data units so the line shows the actual jacket diameter.
    ax.plot(
        yy,
        zz,
        color=c,
        lw=width * fig.get_figheight() * 0.70 * 72 / 94,
        solid_capstyle="butt",
    )
ax.text(6, 8, "Pi 5 board", color=teal, fontsize=11, weight="bold")
ax.plot([6, 25.7], [6, 6], lw=1, color=teal)
for x, y, tx, ty, label in [
    (27, 22, 1, 22, "USB-C socket"),
    (26, 35, 1, 38, "Plug body"),
    (44, 58, 62, 48, "Ø5 mm lead"),
    (80, 10, 72, 28, "Split clamp"),
    (93, 12, 97, 36, "Rear hatch"),
]:
    ax.annotate(
        label,
        (x, y),
        (tx, ty),
        va="center",
        color=ink,
        fontsize=11,
        weight="bold",
        arrowprops=dict(arrowstyle="-", color=grey, shrinkA=3, shrinkB=1),
    )
ax.text(100, -3, "To supply", color=orange, fontsize=11, weight="bold")
for x, y, n in [(106, 4, 1), (28.85, 27, 2), (81, 4, 3)]:
    ax.scatter(x, y, c=ink, s=335, edgecolors="white", linewidths=1.3, zorder=5)
    ax.text(
        x,
        y,
        str(n),
        ha="center",
        va="center",
        weight="bold",
        fontsize=11,
        color="white",
        zorder=6,
    )
for i, (title, body) in enumerate(
    [
        (
            "Feed the unplugged lead",
            "Pass the USB-C plug through the\n18 × 12 mm opening in the loose\nrear hatch.",
        ),
        (
            "Plug directly into the Pi",
            "The plug seats on the top edge of\nthe board. Trial-fit the case and\nmark the jacket at the rear exit.",
        ),
        (
            "Secure the jacket",
            "Unplug from the Pi. Tighten the\nlined clamp off the hatch, attach it\nwith two screws, then reconnect.",
        ),
    ]
):
    y = 0.736 - 0.199 * i
    caption(0.686, y, f"0{i + 1}", 12, orange, "bold")
    caption(0.722, y, title, 12, ink, "bold")
    caption(0.722, y - 0.089, body, 11, grey)
caption(
    0.04,
    0.047,
    "Proposed bend and plug envelope. Check the actual moulding, bend radius and service slack before tightening.",
    10.5,
    grey,
)
fig.savefig(Path(__file__).resolve().parents[4] / "renders/Nodie-power-route.png")
