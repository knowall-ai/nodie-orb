"""Draw the detachable USB-C route using the same lead as the Blender sections."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from matplotlib.patches import Rectangle
from shapely.ops import polygonize

from preview_lead import build

matplotlib.use("Agg")
import matplotlib.pyplot as plt

cache = Path("/tmp/ndfit")
data = json.loads((cache / "access/assembly.json").read_text())
preview = "Screw entry 1 M3x6" in data["objects"]
if preview:
    lead = build()
    data["objects"]["USB power plug"] = ["lead", *lead["plug"]]
    data["wire"] = lead["wire"]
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


caption(0.04, 0.92, "Nodie    /    Removable USB-C power", 22, w="bold")
caption(
    0.04,
    0.858,
    "Side cutaway through the socket     •     Screen at left     •     Cable route projected onto the section",
    11,
    grey,
)
for name, colour in [
    ("Sleeve", "#abbac7"),
    ("Fascia", "#c7d2dd"),
    ("Audio hatch", "#c1ced9"),
    ("USB socket housing", "#74b4ad"),
    ("USB socket rim", "#becbd6"),
    ("USB socket tongue", "#485966"),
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
assert np.allclose(wire[0], [-10, 28.84, 36.2] if preview else [-27.3, 28.84, 44.2])
assert np.allclose(wire[-1], [-24, 73.5, -4])
yy, zz = wire[:, 1], wire[:, 2]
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
    (26, 35, -3, 43, "90° plug" if preview else "Plug body"),
    (44, 30 if preview else 58, 54, 49, "Ø5 mm lead"),
    (80, 0, 68, 21, "Panel socket"),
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
        arrowprops={"arrowstyle": "-", "color": grey, "shrinkA": 3, "shrinkB": 1},
    )
# Disconnected supply, shown clear of the mating face.
ax.add_patch(Rectangle((99, -5.4), 6.8, 2.8, fc="#a8b7c0", ec=ink))
ax.add_patch(Rectangle((105.8, -7.7), 12, 7.4, fc="#303f4b"))
ax.plot([118, 121], [-4, -4], lw=9, color=ink)
ax.text(107, 3.5, "27 W PSU", color=orange, fontsize=10, ha="center", weight="bold")
ax.annotate(
    "",
    (96.6 if preview else 95, -4),
    (99, -4),
    arrowprops={"arrowstyle": "-|>", "color": orange, "shrinkA": 0, "shrinkB": 0},
)
for x, y, n in [(81, -4, 1), (28.85, 27, 2), (112, -4, 3)]:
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
if preview:
    # The side view foreshortens the bends. Project the same geometry obliquely
    # to show where the cable doubles back across the board.
    detail = fig.add_axes([0.67, 0.575, 0.30, 0.25])
    detail.axis("off")
    detail.set_aspect("equal")

    def project(points):
        x, y, z = np.array(points).T
        return x + 0.35 * y, z - 0.42 * y

    for width, c in [(9, ink), (7.6, "#ff812e")]:
        detail.plot(*project(wire), lw=width, color=c, solid_capstyle="round")
    for name, color in [
        ("USB socket housing", teal),
        ("USB power plug", "#303f4b"),
        ("USB socket rim", "#8fa5b7"),
    ]:
        _, verts, faces = data["objects"][name]
        detail.tripcolor(
            *project(verts),
            np.array(faces),
            np.zeros(len(verts)),
            cmap=matplotlib.colors.ListedColormap([color]),
            zorder=3,
        )
    caption(0.691, 0.836, "Proposed 250 mm extension", 12, ink, "bold")
for i, (title, body) in enumerate(
    [
        (
            "Mount the female socket",
            "Fit the socket inside the hatch.\nSeat two M3 × 6 pan heads outside."
            if preview
            else "Seat the socket inside the hatch.\nFit two low-profile #4-40 screws\nfrom outside into the metal threads.",
        ),
        (
            "Plug the male end into the Pi",
            "Loop the lead clear of the fan.\nCheck the bends with the hatch shut."
            if preview
            else "Route the short extension over the\nboard. Check the bend clears the\nshell and leaves slack for servicing.",
        ),
        (
            "Connect power at the back",
            "Plug the supply into the rear socket.\nShut down before unplugging."
            if preview
            else "Plug the supply into the rear socket.\nShut down before unplugging. The\ninternal lead stays in place.",
        ),
    ]
):
    y = 0.515 - 0.142 * i if preview else 0.736 - 0.199 * i
    caption(0.686, y, f"0{i + 1}", 12, orange, "bold")
    caption(0.722, y, title, 12, ink, "bold")
    caption(0.722, y - (0.062 if preview else 0.089), body, 11, grey)
caption(
    0.04,
    0.047,
    "Illustrative route   •   Connector sizes and bends are estimates. Check physical fit, slack and 5 V / 5 A negotiation under load."
    if preview
    else "DataPro 1678-0006C candidate   •   Assumed connector sizes and bends   •   Test fit and 5 V / 5 A negotiation under load.",
    10.5,
    grey,
)
fig.savefig(Path(__file__).resolve().parents[4] / "renders/Nodie-power-route.png")
