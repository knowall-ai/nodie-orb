"""Generate a section and projected foot clearance from the access build meshes."""

import json
from pathlib import Path

import matplotlib
import numpy as np
import trimesh as tm
from shapely.geometry import MultiPoint, Point, box
from shapely.ops import polygonize, unary_union

from enclosure import GRILLE_RADIUS, grille_centres

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, PathPatch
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


text(0.04, 0.925, "Nodie B    /    Speaker mount and sound path", 22, "bold")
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
text(0.606, 0.782, "02    Grille viewed along the duct", 13, "bold")
ax = axes([0.02, 0.162, 0.555, 0.564], (-35, 65), (-60, -6))
ax.add_patch(
    FancyBboxPatch(
        (-15.97, -57.9),
        31.94,
        16.9,
        boxstyle="round,pad=0",
        facecolor="#daecf2",
        edgecolor="none",
    )
)


def section(k, color):
    m = mesh(k)
    seg = tm.intersections.mesh_plane(m, [0, 1, 0], [0, 66.02, 0])[:, :, [0, 2]]
    polys = list(polygonize(np.round(seg, 5)))
    if not polys:
        return
    xyz = np.array(
        [[p.representative_point().x, 66.02, p.representative_point().y] for p in polys]
    )
    shape = unary_union([p for p, t in zip(polys, m.contains(xyz)) if t])
    print(k, shape.area)
    if k == "Sleeve":
        shape = shape.intersection(box(-25, -60, 25, -42))
    patch(ax, shape, color, ink)


for k, c in [
    ("Sleeve", "#9caebe"),
    ("Audio hatch", "#bdcbd6"),
    ("3968", "#404e5d"),
    ("Driver gasket", "#fa9c47"),
    ("Duct seal", "#fa9c47"),
    ("Magnet pad", "#fa9c47"),
    ("Speaker chamber", blue),
    ("Chamber gasket", "#fa9c47"),
    ("Foot 3", "#465765"),
]:
    section(k, c)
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
label(14.8, -51, -52.3, "Ø32 mm duct")
for x in [-10, 0, 10]:
    ax.annotate(
        "",
        xy=(x, -53),
        xytext=(x, -43),
        arrowprops={"arrowstyle": "->", "color": blue, "lw": 1.9},
    )
ax.text(
    0, -30, "3968", ha="center", va="center", color="white", weight="bold", fontsize=11
)
ax2 = axes([0.60, 0.16, 0.357, 0.56], (-22, 22), (-23, 18))
ax2.add_patch(Circle((0, 0), 16, ec=blue, fc="#dfebf0", lw=1.2))
foot = mesh("Foot 3")
outline = MultiPoint(foot.vertices[:, :2] - [0, 67]).convex_hull
patch(ax2, outline, "#ccd1d6", "#81909d", 0.85)
g = [(x, y - 67) for x, y in grille_centres()]
for x, y in g:
    p = Point(x, y).buffer(GRILLE_RADIUS, quad_segs=60)
    patch(ax2, p, green)
    assert not p.intersects(outline)
    patch(ax2, p, "none", ink, 0.6)
ax2.text(0, -8.6, "Rear foot", ha="center", color=ink, fontsize=11, weight="bold")
ax2.text(0, -11.1, "projected outline", ha="center", color=muted, fontsize=10)
text(0.04, 0.115, "The rim rests on foam around a 34 mm opening.", 11, "bold")
text(
    0.04,
    0.069,
    "The new cup clamps the magnet and seals against the shelf.",
    10.5,
    c=muted,
)
text(0.606, 0.115, "All 24 outlets clear the rear foot.", 11, "bold", green)
text(0.606, 0.069, "Two arcs of Ø2.5 holes inside the Ø32 duct.", 10.5, c=muted)
fig.savefig(
    Path(__file__).resolve().parents[4] / "renders" / "Nodie-B-speaker-section.png"
)
