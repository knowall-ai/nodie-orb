"""Generate a section and circular grille from the access build meshes."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from shapely.geometry import box
from shapely.ops import polygonize, unary_union

from enclosure import GRILLE_ANGLE, THROAT_Z
from gasket_style import srgb

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path as MPath
from shapely.geometry.polygon import orient

cache = Path("/tmp/ndfit/access")
o = json.loads((cache / "assembly.json").read_text())["objects"]
o["3968"] = ["", *json.loads((cache / "purchased.json").read_text())["speaker"]]


def mesh(k):
    return tm.Trimesh(*o[k][1:])


fig = plt.figure(figsize=(13.8, 7.25), dpi=128, facecolor="#f6f7f8")
ink = "#182838"
muted = "#506377"
orange = "#dd531b"
blue = "#1b7088"
green = "#118579"


def text(x, y, t, size=11, w="regular", c=ink):
    fig.text(x, y, t, fontsize=size, color=c, weight=w, va="center")


text(0.04, 0.925, "Nodie Orb    /    Speaker mount and sound path", 22, "bold")
text(
    0.04,
    0.865,
    "CAD sections in the enclosure frame    •    Dimensions in mm    •    No acoustic measurements",
    11,
    c=muted,
)


def axes(rect, limx, limy):
    ax = fig.add_axes(rect)
    ax.set_aspect("equal")
    ax.set_xlim(*limx)
    ax.set_ylim(*limy)
    ax.axis("off")
    return ax


def patch(ax, p, c, edge="none", lw=0.65):
    if p.is_empty:
        return
    if p.geom_type != "Polygon":
        for piece in p.geoms:
            patch(ax, piece, c, edge, lw)
        return
    p = orient(p, sign=1)
    ax.add_patch(
        PathPatch(
            MPath.make_compound_path(
                *[MPath(np.array(q.coords)) for q in [p.exterior, *p.interiors]]
            ),
            facecolor=c,
            edgecolor=edge,
            lw=lw,
        )
    )


text(0.04, 0.782, "01    Front section through the clamp", 13, "bold")
text(0.606, 0.782, "02    Side section through the grille", 13, "bold")
ax = axes([0.02, 0.162, 0.555, 0.564], (-35, 65), (-60, -6))
ax2 = axes([0.576, 0.162, 0.389, 0.564], (46, 106), (-77, -27))
for panel in (ax, ax2):
    panel.set_facecolor("#f6f7f8")


def section(k, color, side=False):
    m = mesh(k)
    normal, origin, axes2d = (
        ([1, 0, 0], [0.04, 0, 0], [1, 2])
        if side
        else ([0, 1, 0], [0, 74.02, 0], [0, 2])
    )
    seg = tm.intersections.mesh_plane(m, normal, origin)[:, :, axes2d]
    polys = list(polygonize(np.round(seg, 5)))
    if not polys:
        return
    xyz = np.tile(origin, (len(polys), 1))
    xyz[:, axes2d] = [p.representative_point().coords[0] for p in polys]
    shape = unary_union([p for p, t in zip(polys, m.contains(xyz)) if t])
    if k == "Sleeve" and not side:
        shape = shape.intersection(box(-25, -60, 25, -42))
    patch(ax2 if side else ax, shape, color, ink)


red = srgb()
for k, c in [
    ("Sleeve", "#9caebe"),
    ("Audio hatch", "#bdcbd6"),
    ("3968", "#404e5d"),
    ("Driver gasket", red),
    ("Duct seal", red),
    ("Magnet pad", "#fa9c47"),
    ("Speaker chamber", blue),
    ("Chamber gasket", red),
]:
    section(k, c)
    section(k, c, side=True)
for k in o:
    if k.startswith(("Screw bridge", "Insert bridge")):
        section(k, "#f7c569" if k.startswith("Insert") else "#e6edf4")


def label(x, y, end, t):
    ax.plot([x, 30, 33], [y, end, end], lw=0.8, color=muted)
    ax.scatter([x], [y], s=14, color=orange, zorder=4)
    ax.text(34, end, t, fontsize=10.3, va="center", color=ink)


label(25.9, -11, -8.4, "Two M2.5 × 8 screws")
label(18, -12.5, -14.1, "Chamber roof")
label(6, -15, -19.8, "Foam on magnet")
label(21.3, -23, -25, "Chamber wall")
label(9, -29, -30.4, "40 mm speaker")
label(21.45, -41.5, -36, "Chamber gasket")
label(18.4, -41.5, -41.3, "Rim gasket")
label(17.5, -45.88, -46.7, "Duct seal")
label(14.8, -47.8, -52.3, "Ø32 mm duct")
for x in [-10, 0, 10]:
    ax.annotate(
        "",
        xy=(x, -49),
        xytext=(x, -43),
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.9},
    )
ax.text(
    0, -30, "3968", ha="center", va="center", color="white", weight="bold", fontsize=11
)
# Follow the centreline and two parallel paths inside the common cavity.
for y in (66, 75, 84):
    end = THROAT_Z - (14 if y == 66 else 11 if y == 75 else 8)
    ax2.plot([y, y], [-43, THROAT_Z], color=blue, lw=1.8)
    ax2.annotate(
        "",
        xy=(y + (THROAT_Z - end) * np.tan(GRILLE_ANGLE), end),
        xytext=(y, THROAT_Z),
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.8, "shrinkA": 0},
    )
ax2.annotate(
    "2 mm grille",
    xy=(83.9, -65),
    xytext=(96, -73),
    ha="center",
    fontsize=10.5,
    color=ink,
    arrowprops={"arrowstyle": "-", "color": muted, "lw": 0.9},
)
text(0.04, 0.115, "The foam ring has a 34 mm inside diameter.", 11, "bold")
text(
    0.04,
    0.069,
    "The cup holds the driver against the gasket and seals the back.",
    10.5,
    c=muted,
)
text(0.606, 0.115, "One passage feeds all 61 outlets.", 11, "bold", green)
text(0.606, 0.069, "Ø2.2 mm holes pass through the curved grille only.", 10.5, c=muted)
fig.savefig(
    Path(__file__).resolve().parents[4] / "renders" / "Nodie-B-speaker-section.png"
)
