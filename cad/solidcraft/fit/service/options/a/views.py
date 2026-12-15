"""Render the proposed CAD, keeping the baseline gallery intact."""

import json
from pathlib import Path

from ...section_labels import composite_key

HERE = Path(__file__).resolve().parent
OPTION = "a"
TITLE = "Angled seats"
SECTION = ("Mic wedge",)


def snapshots():
    # The variant contains its own mechanical meshes. Reuse the verified
    # supplier, cooler and AI HAT meshes and the illustrative power lead.
    directory = Path("/tmp/ndfit") / ("option-" + OPTION)
    return directory


def target(args):
    name = "exploded" if args.exploded else "underside" if args.underside else "cutaway"
    return HERE / (name + ".png")


def configure(data, palette, layout, material, gasket):
    accent = material("Mount detail", (0.08, 0.40, 0.36), 0.48)
    for name in data:
        # The source cache groups screws by the original M2.5 names. Keep
        # the replacement M3 pair above their chamber ears during explosion.
        if name.startswith("Screw bridge "):
            data[name][0] = "speaker"
        if name.endswith((" seal", " gasket")) and name != "Wire seal":
            palette[name] = gasket
    palette["Mic wedge"] = accent
    data["Mic wedge"][0] = "mic"


def separate(name, x, y, z, layout):
    if name == "Mic wedge":
        z += 7
    if name == "MEMS seal":
        z += 3
    if name == "Duct seal":
        x, y, z = layout["case"]
        z += 15
    return x, y, z


# Caption centre, CAD body families, count, thread and length in mm.
INSERT_ROWS = (
    (449, ("rim", "cover", "mic", "mems", "amp"), 12, "M2", 3),
    (810, ("side", "hatch", "foot", "bridge"), 14, "M3", 5),
)


def arrange_inserts(camera):
    """Move the 26 original STEP meshes into a magnified hardware key."""
    import bpy
    import numpy as np
    from mathutils import Matrix, Vector

    bpy.context.view_layer.update()
    inserts = [ob for ob in bpy.context.scene.objects if ob.name.startswith("Insert ")]
    assert len(inserts) == 26
    unit = camera.data.ortho_scale / 1200
    for centre, families, count, _, length in INSERT_ROWS:
        group = [ob for ob in inserts if ob.name.split()[1] in families]
        assert len(group) == count
        for index, ob in enumerate(group):
            points = np.array([tuple(v.co) for v in ob.data.vertices])
            origin = Vector(points.mean(axis=0))
            # The ring axis is normal to the two parallel annular end faces.
            axis = Vector(np.linalg.eigh(np.cov(points.T))[1][:, -1])
            assert abs(np.ptp(points @ np.array(axis)) * 100 - length) < 0.002
            turn = (
                axis.rotation_difference(Vector((0, 0.84, 0.54))).to_matrix().to_4x4()
            )
            x = centre + 24 * (index - (count - 1) / 2)
            position = Vector(((x - 600) * unit, (279 - 475) * unit, -8.6))
            ob.matrix_world = (
                camera.matrix_world
                @ Matrix.Translation(position)
                @ turn
                @ Matrix.Scale(3, 4)
                @ Matrix.Translation(-origin)
            )
    bpy.context.view_layer.update()


def socket_layout():
    return json.loads((HERE / "socket-fit.json").read_text())["hat"]


def labels(args, tree, source, width, height, join):
    if args.exploded:
        jx, jy = join
        key = ""
        for i, (label, colour) in enumerate(
            [
                ("USB-C power", "#c29aff"),
                ("GPIO loom", "#b9fa56"),
                ("Microphone", "#48cdff"),
                ("Amplifier input", "#ffce52"),
                ("Speaker pair", "#ff7543"),
                ("Foam gaskets", "#ff354e"),
            ]
        ):
            y = 133 + 22 * i
            key += f'<path stroke="{colour}" d="M44 {y} h24" stroke-width="5" stroke-linecap="round"/><text x="82" y="{y + 5}" font-size="16" fill="#fff">{label}</text>'
        sizes = "".join(
            f'<text x="{x}" y="518" text-anchor="middle" font-size="16" fill="#ffffff">{count} × {thread} · {length} mm</text>'
            for x, _, count, thread, length in INSERT_ROWS
        )
        items = [
            f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
          viewBox="0 0 1200 558" font-family="Lato, sans-serif" font-weight="bold">
          <text x="42" y="58" font-size="24" fill="#ffffff">Nodie Orb</text>
          <text x="42" y="89" fill="#befc65" font-size="15" letter-spacing="1.6">OPTION {OPTION.upper()}</text>
          <text x="42" y="110" font-size="16" fill="#ffffff">{TITLE}</text>
          {key}
          <path stroke="#38ede2" d="M229 133 h24" stroke-width="9"/>
          <path stroke="#ff6385" d="M229 152 h24" stroke-width="3"/>
          <path stroke="#ecf3ff" d="M229 158 h24" stroke-width="3"/>
          <text x="265" y="138" font-size="16" fill="#fff">DSI ribbon</text>
          <text x="265" y="160" font-size="16" fill="#fff">Display power</text>
          <path d="M{jx - 10} {jy} h20" stroke="#f5f9ff" stroke-width="1.6" stroke-dasharray="4 4"/>
          <path d="M{jx} {jy + 6} v16" stroke="#f5f9ff" stroke-width="1.3"/>
          <text x="{jx}" y="{jy + 40}" text-anchor="middle" font-size="15" fill="#fff">Audio disconnect</text>
          <text x="420" y="117" font-size="16" fill="#e8f1ff">Optional AI HAT+ 2</text>
          <path d="M422 129 H580 V187 M580 208 V255" stroke="#c4fa76" stroke-width="1.65" fill="none"/>
          <circle cx="580" cy="255" r="4" fill="#c4fa76" stroke="#152718"/>
          <path d="M328 442 H1158" stroke="#d9e7f6" stroke-opacity=".45"/>
          <text x="180" y="480" font-size="19" fill="#ffffff">Brass inserts</text>
          <text x="180" y="508" font-size="14" fill="#ffffff">Shown at 3× size</text>
          {sizes}
          <text x="1150" y="480" text-anchor="end" font-size="15" fill="#ffffff">Thread · insert length</text>
          <text x="1150" y="508" text-anchor="end" font-size="14" fill="#f1f5ff">Cable paths illustrative</text></svg>"""
        ]
    elif args.underside:
        items = [
            f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
          viewBox="0 0 1000 910" font-family="Lato, sans-serif" font-weight="bold">
          <text x="34" y="54" font-size="22" fill="#132437">OPTION {OPTION.upper()}   /   Underside</text></svg>"""
        ]
    else:
        items = [
            f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
          viewBox="0 0 940 630" font-family="Lato, sans-serif">
          <rect x="24" y="24" width="126" height="34" rx="5" fill="#14263a"/>
          <text x="87" y="46" text-anchor="middle" font-size="15" font-weight="bold" fill="#bdff64" letter-spacing="1.6">OPTION {OPTION.upper()}</text>
          <text x="25" y="89" font-size="21" font-weight="bold" fill="#102238">{TITLE}</text>
          <text x="25" y="112" font-size="14" fill="#27384d">Pi 5   /   Rear hatch fitted</text>"""
        ]
        for label, x, y, ly in [
            ("Mic wedge", 608, 152, 119),
            ("Rear hatch", 661, 197, 198),
            ("Speaker", 580, 436, 394),
            ("Angled seat", 564, 484, 501),
        ]:
            items.append(f"""<path d="M{x} {y} L706 {ly} h18" fill="none" stroke="#ffffff" stroke-width="3"/>
            <path d="M{x} {y} L706 {ly} h18" fill="none" stroke="#152836" stroke-width="1.25"/>
            <circle cx="{x}" cy="{y}" r="4" fill="#baff61" stroke="#152836" stroke-width="1.4"/>
            <text x="735" y="{ly + 5}" font-size="15" font-weight="bold" fill="#152836">{label}</text>""")
        items.append("</svg>")
    return composite_key(tree, source, items)
