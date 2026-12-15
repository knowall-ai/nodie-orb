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
    ("MEMS microphone", 112, 610, 160),
    ("Raspberry Pi 5", 220, 475, 239),
    ("USB-C extension", 315, 583, 322),
    ("40 mm speaker", 420, 580, 437),
    ("Speaker grille", 531, 584, 551),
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
    return composite_key(tree, source, items)


def exploded_layer(tree, source, width, height, hat, join):
    x, y = join
    variant = "OPTIONAL AI HAT+ 2" if hat else "STANDARD PI 5"
    items = [
        f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 1200 558" font-family="Lato, sans-serif">
        <g font-weight="bold" fill="#f5f9ff">
        <text x="48" y="58" font-size="24">Nodie Orb</text>
        <text x="48" y="83" fill="#c5d2e3" font-size="13" letter-spacing="1.6">{variant}</text>
        <text x="48" y="113" font-size="14" letter-spacing="1.3">POWER, AUDIO &amp; SEALS</text>
        <path d="M{x - 10} {y} h20" stroke="#f5f9ff" stroke-width="1.6" stroke-dasharray="4 4"/>
        <path d="M{x} {y + 6} v22" stroke="#f5f9ff" stroke-width="1.3"/>
        <text x="{x}" y="{y + 46}" font-size="15" text-anchor="middle">Hatch disconnect</text>"""
    ]
    for i, (label, colour) in enumerate(
        [
            ("USB-C power", "#c29aff"),
            ("GPIO header", "#b9fa56"),
            ("Microphone", "#48cdff"),
            ("Amplifier input", "#ffce52"),
            ("Speaker pair", "#ff7543"),
            ("Foam gaskets", "#ff354e"),
        ]
    ):
        yy = 134 + 23 * i
        items.append(
            f'<path stroke="{colour}" d="M50 {yy} h25" stroke-width="5" stroke-linecap="round"/><text x="88" y="{yy + 5}" font-size="16">{label}</text>'
        )
    if hat:
        items.append("""
        <text x="420" y="115" font-size="16">Raspberry Pi AI HAT+ 2</text>
        <rect x="420" y="72" width="86" height="24" rx="5" fill="#c4fa76"/>
        <text x="463" y="89" text-anchor="middle" fill="#19320e" font-size="13">OPTIONAL</text>
        <path d="M422 129 H580 V188 M580 207 V277" stroke="#c4fa76" stroke-width="1.65" fill="none"/>
        <circle cx="580" cy="277" r="4" fill="#c4fa76" stroke="#152718"/>
        <rect x="650" y="490" width="510" height="40" rx="6" fill="#162436" fill-opacity=".85"/>
        <text x="905" y="515" text-anchor="middle" font-size="15" font-weight="normal" fill="#eff5ff">Both configurations use the same sleeve and speaker chamber.</text>""")
    items.append("</g></svg>")
    return composite_key(tree, source, items)


def composite_key(tree, source, items):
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


def cutaway_key(tree, source, width, height, hat, section):
    """Identify the configuration even when the image is opened on its own."""
    canvas = "940 630" if section else "840 764"
    label = "OPTIONAL AI HAT+ 2" if hat else "STANDARD PI 5  ·  NO HAT"
    colour = "#c4fa76" if hat else "#f4f8ff"
    items = [
        f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
                viewBox="0 0 {canvas}" font-family="Lato, sans-serif" font-weight="bold">
        <rect x="22" y="22" width="221" height="34" rx="6" fill="#152336" fill-opacity=".93"/>
        <text x="132.5" y="44.5" font-size="14" text-anchor="middle" fill="{colour}" letter-spacing=".8">{label}</text>"""
    ]
    if hat:
        # Endpoints on the 840 px reference projection, from rear to front.
        for name, x, y, right, label_y, ink in (
            ("USB-C power", 361, 281, False, 308, "#ff782d"),
            ("AI HAT+ 2", 440, 311, True, 213, "#b6fa51"),
            ("Raspberry Pi 5", 506, 322, True, 278, "#b6fa51"),
            ("DSI ribbon", 490, 362, True, 353, "#38ede2"),
            ("Display power", 515, 451, True, 514, "#ff6385"),
            ("Active Cooler", 476, 428, True, 438, "#f4f8ff"),
        ):
            elbow, end, tx = (647, 666, 676) if right else (161, 145, 135)
            anchor = "start" if right else "end"
            d = f"M{x} {y} L{elbow} {label_y} H{end}"
            items.append(f"""
            <path d="{d}" fill="none" stroke="#172536" stroke-width="3"/>
            <path d="{d}" fill="none" stroke="#eef5ff" stroke-width="1.3"/>
            <circle cx="{x}" cy="{y}" r="4.6" fill="{ink}" stroke="#132135" stroke-width="1.5"/>
            <text x="{tx}" y="{label_y + 6}" text-anchor="{anchor}" font-size="17" fill="#132135">{name}</text>""")
        items.append(
            """<text x="420" y="726" text-anchor="middle" font-size="16" fill="#172536">One enclosure accepts the Pi 5 with or without the optional board.</text>"""
        )
    items.append("</svg>")
    return composite_key(tree, source, items)
