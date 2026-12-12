"""Small preflight print and a 1:1 sheet-cutting template, all mm."""

from enclosure import block, tube, Z, Path
from export import write_stl

if __name__ == "__main__":
    block1 = block(0, 0, 0, 44, 14, 7)
    for x, d in ((6, 3.2), (15, 3.8), (24, 4.2), (36, 6.5)):
        if x == 36:
            block1 = block1.cut(block(30, -1, 3, 16, 16, 5))
        block1 = block1.cut(tube((x, 7, -1), d / 2, 10, Z))
    q = write_stl("Pilot coupon", block1)
    assert q["closed"] and q["solids"] == 1
    # Separate flexible sheet stock by thickness when cutting.
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">',
        '<g fill="none" stroke="black" stroke-width=".12">',
    ]
    labels = []
    for x, y, od, id_, t, title in (
        (78, 78, 139.5, 134.3, 0.48, "Seam"),
        (78, 78, 124.8, 120.4, 0.55, "Display"),
        (38, 182, 39.9, 34, 1, "Speaker"),
        (104, 182, 36, 32, 0.75, "Duct"),
        (169, 182, 44.4, 41.2, 0.8, "Chamber"),
        (158, 227, 6.7, 4.8, 1.3, "USB mic"),
        (158, 247, 6.4, 4.6, 1.87, "MEMS"),
    ):
        for dia in (od, id_):
            svg.append(f'<circle cx="{x}" cy="{y}" r="{dia / 2}"/>')
        labels.append(
            (
                145 if y == 78 else x - 17,
                52 if title == "Seam" else 67 if y == 78 else y + od / 2 + 5,
                f"{title} {t} mm",
            )
        )
    svg.extend(
        [
            '<rect x="20" y="226" width="14" height="6"/>',
            '<rect x="85" y="226" width="16" height="8"/>',
            '<path d="M20 255v5m0 -2.5h100m0 -2.5v5"/></g>',
            '<g font-family="sans-serif" font-size="3.4">',
        ]
    )
    labels.extend(
        [
            (18, 239, "Magnet pad 2 mm nominal"),
            (83, 239, "USB mic shim 1.2 mm"),
            (20, 266, "Check 100 mm between ticks. Print A4 at 100%."),
            (
                20,
                274,
                "Labels give installed thickness. Select compliant stock to suit the measured gap.",
            ),
        ]
    )
    svg.extend(f'<text x="{x}" y="{y}">{s}</text>' for x, y, s in labels)
    Path("gaskets.svg").write_text("\n".join(svg + ["</g></svg>"]) + "\n")
