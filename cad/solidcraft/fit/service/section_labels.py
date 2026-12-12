"""Planar callouts for the fixed side-section camera. Composite as a Cycles layer."""

import subprocess
import tempfile
from pathlib import Path

import bpy

# Layout coordinates use a 940 x 630 reference frame. Each leader ends in
# the projection of the named component. Review if the camera or parts move.
LEFT = (
    ("4″ touchscreen", 175, 306, 158),
    ("Front bezel", 397, 253, 381),
    ("Keyed foot", 534, 441, 554),
)
RIGHT = (
    ("MEMS microphone", 112, 579, 156),
    ("Raspberry Pi 5", 220, 475, 239),
    ("USB-C extension", 315, 579, 335),
    ("40 mm speaker", 420, 580, 437),
    ("Speaker grille", 531, 568, 531),
)


def layer(tree, source, width, height):
    items = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 940 630" preserveAspectRatio="none">'
    ]
    for right, callouts in enumerate([LEFT, RIGHT]):
        anchor = "start" if right else "end"
        start, elbow, label = (723, 700, 735) if right else (210, 225, 198)
        for name, y, x1, y1 in callouts:
            path = f"M{start} {y} H{elbow} L{x1} {y1}"
            items.extend(
                [
                    f'<path d="{path}" fill="none" stroke="white" stroke-opacity=".85" stroke-width="2.4"/>',
                    f'<path d="{path}" fill="none" stroke="#263446" stroke-width="1"/>',
                    f'<circle cx="{x1}" cy="{y1}" r="3.45" fill="#ed601d" stroke="white" stroke-width="1.35"/>',
                    f'<text x="{label}" y="{y + 5}" fill="#142130" font-family="Lato, sans-serif" font-weight="bold" font-size="15" text-anchor="{anchor}">{name}</text>',
                ]
            )
    items.append("</svg>")
    with tempfile.TemporaryDirectory() as tmp:
        target = Path(tmp) / "section-key.png"
        subprocess.run(
            ["rsvg-convert", "-o", str(target)],
            input="".join(items).encode(),
            check=True,
        )
        labels = bpy.data.images.load(str(target))
        labels.pack()
    overlay = tree.nodes.new("CompositorNodeImage")
    overlay.image = labels
    blend = tree.nodes.new("CompositorNodeAlphaOver")
    tree.links.new(source, blend.inputs[1])
    tree.links.new(overlay.outputs[0], blend.inputs[2])
    return blend.outputs[0]
