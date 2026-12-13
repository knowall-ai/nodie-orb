"""Draw the common clamp and two actual post sections from the STEP files."""

import sys
from pathlib import Path

import cadquery as cq
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, PathPatch, Rectangle
from matplotlib.path import Path as Curve
from p4 import HERE, load, parts, placed
from shared_mount import POSTS

ink, muted, sky, accent, gold = "#112b41", "#486479", "#8dcede", "#14826c", "#ffbe51"
metal = "#8295ae"
paper = "#f5f8fc"


def section(a, shape, color, side=False):
    p = cq.Face.makePlane(
        180,
        180,
        (-37.5, 0, 0) if side else (0, 15.2, 0),
        (1, 0, 0) if side else (0, 1, 0),
    )
    for face in shape.intersect(p).Faces():
        paths = []
        for i, wire in enumerate([face.outerWire(), *face.innerWires()]):
            pts = [(v.y, v.z) if side else (v.x, v.z) for v in wire.sample(0.007)[0]]
            if len(pts) > 2:
                # Compound paths need opposite winding for the holes.
                area = sum(
                    x * v - y * u for (x, y), (u, v) in zip(pts, pts[1:] + pts[:1])
                )
                if (area > 0) == bool(i):
                    pts.reverse()
                paths.append(Curve(pts + [pts[0]], closed=True))
        if paths:
            a.add_patch(
                PathPatch(
                    Curve.make_compound_path(*paths), facecolor=color, linewidth=0
                )
            )


def draw(path):
    pi, p4 = parts("Nodie-A.step"), parts("Nodie-A-P4.step")
    solids = load(path).Solids()
    fig = plt.figure(figsize=(13, 7.6), facecolor=paper)

    def label(x, y, s, size=11, c=ink, w="normal"):
        fig.text(x, y, s, fontsize=size, color=c, weight=w)

    label(
        0.05,
        0.93,
        "NODIE ORB     /     DISPLAY MOUNT                                           01     •     MECHANICAL ASSEMBLY",
        10,
        accent,
        "bold",
    )
    label(0.05, 0.853, "One clamp for both displays", 26, ink, "bold")
    label(
        0.05,
        0.792,
        "Position the glass at the same depth in the fascia. Fit the four screws from the rear.",
        13,
        muted,
    )
    a = fig.add_axes([0.048, 0.178, 0.35, 0.545])
    a.set(aspect="equal", xlim=(-71, 71), ylim=(-71, 71))
    a.axis("off")
    section(a, p4["Clamp"], ink)
    section(a, solids[1160], sky)
    for x, z in POSTS:
        a.add_patch(Circle((x, z), 3.55, fill=False, ec=gold, lw=1.6))
    a.annotate(
        "USB-C",
        (-13, 43.7),
        (-9, 53),
        fontsize=9,
        weight="bold",
        color="white",
        arrowprops={"arrowstyle": "->", "color": "white"},
    )
    a.text(
        0, -4, "P4 acrylic cover", ha="center", fontsize=11, color=ink, weight="bold"
    )
    label(0.067, 0.141, "Section through the P4 cover and clamp", 11, ink, "bold")
    label(0.067, 0.106, "Four M4 posts on a 75 × 75 mm square", 10, muted)
    for i, (model, screen, title, info, length) in enumerate(
        [
            (
                pi,
                placed("screen"),
                "Raspberry Pi 5   /   M4 × 6 mm",
                "Clamp directly against each display post",
                6,
            ),
            (
                p4,
                solids[0],
                "ESP32-P4   /   M4 × 10 mm",
                "Fit one 3.30 mm spacer on each display post",
                10,
            ),
        ]
    ):
        y = 0.47 - i * 0.314
        label(0.495, y + 0.243, title, 14, ink, "bold")
        label(0.495, y + 0.197, info, 11, muted)
        ax = fig.add_axes([0.495, y, 0.41, 0.171])
        ax.set(aspect="equal", xlim=(0, 21), ylim=(-42.3, -32.7))
        ax.axis("off")
        section(ax, screen, sky, True)
        section(ax, model["Clamp"], ink, True)
        if i:
            section(ax, model["P4 spacer 0"], gold, True)
        section(ax, model[f"Screw display 0 M4x{length}"], metal, True)
    for x, color, s in zip(
        [0.05, 0.32, 0.50, 0.69],
        [sky, gold, ink, metal],
        ["Display and post", "P4 spacer", "Clamp", "Button-head screw"],
    ):
        fig.add_artist(
            Rectangle(
                (x, 0.041), 0.013, 0.022, transform=fig.transFigure, facecolor=color
            )
        )
        label(x + 0.02, 0.046, s, 10, muted)
    fig.savefig(HERE / "mount.png", dpi=140)


if __name__ == "__main__":
    draw(Path(sys.argv[1]))
