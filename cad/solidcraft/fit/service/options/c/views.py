"""Render the proposed CAD, keeping the baseline gallery intact."""

from pathlib import Path

from ...section_labels import composite_key

HERE = Path(__file__).resolve().parent
OPTION = "c"
TITLE = "Independent mounts"
SECTION = ("Speaker shelf", "MEMS saddle")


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
        if name.endswith((" seal", " gasket")) and name != "Wire seal":
            palette[name] = gasket
    for name in SECTION:
        palette[name] = accent
    for name in data:
        if name.startswith(
            ("Screw shelf", "Insert shelf", "Insert bridge", "Speaker shelf")
        ):
            data[name][0] = "speaker"
        elif name.startswith("Insert mic"):
            data[name][0] = "mic"


def separate(name, x, y, z, layout):
    if name.startswith(
        ("Speaker shelf", "Insert bridge", "Insert shelf", "Screw shelf")
    ):
        z -= 48
    if name.startswith("Screw shelf"):
        z -= 24
    if name == "Duct seal":
        z -= 28
    if name.startswith("Screw mic"):
        z += 16
    return x, y, z


def labels(args, tree, source, width, height):
    if args.exploded:
        items = [
            f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
          viewBox="0 0 1200 558" font-family="Lato, sans-serif" font-weight="bold">
          <text x="42" y="58" font-size="24" fill="#ffffff">Nodie Orb</text>
          <text x="42" y="89" fill="#befc65" font-size="15" letter-spacing="1.6">OPTION {OPTION.upper()}</text>
          <text x="42" y="118" font-size="19" fill="#ffffff">{TITLE}</text>
          <path stroke="#ff354e" d="M44 149 h25" stroke-width="5" stroke-linecap="round"/>
          <text x="82" y="154" font-size="16" fill="#ffffff">Foam gaskets</text>
          <text x="440" y="145" font-size="15" fill="#e8f1ff">Optional AI HAT+ 2</text>
          <path d="M442 157 H580 V255" stroke="#c4fa76" stroke-width="1.65" fill="none"/>
          <circle cx="580" cy="255" r="4" fill="#c4fa76" stroke="#152718"/>
          <text x="1150" y="519" text-anchor="end" font-size="15" fill="#dae7f8">Mechanical assembly   /   Wiring omitted</text></svg>"""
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
            ("Mic mount", 609, 172, 122),
            ("Rear hatch", 687, 201, 198),
            ("Speaker", 580, 436, 394),
            ("Separate shelf", 552, 476, 501),
        ]:
            items.append(f"""<path d="M{x} {y} L706 {ly} h18" fill="none" stroke="#ffffff" stroke-width="3"/>
            <path d="M{x} {y} L706 {ly} h18" fill="none" stroke="#152836" stroke-width="1.25"/>
            <circle cx="{x}" cy="{y}" r="4" fill="#baff61" stroke="#152836" stroke-width="1.4"/>
            <text x="735" y="{ly + 5}" font-size="15" font-weight="bold" fill="#152836">{label}</text>""")
        items.append("</svg>")
    return composite_key(tree, source, items)
