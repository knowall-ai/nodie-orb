"""Small preflight print and a 1:1 sheet-cutting template, all mm."""

import csv

from enclosure import FEET, Path, Z, block, keys, tube
from export import write_stl

if __name__ == "__main__":
    # The circular end reproduces the FL seat. Drive an M3 x 10 through
    # the actual printed foot after testing insertion on the strip.
    block1 = block(0, 0, 0, 29, 14, 7).fuse(
        block(28, 2, 0, 15, 10, 2), tube((45, 7, 0), 8.4, 14, Z)
    )
    for x, d in ((6, 3.2), (15, 3.8), (24, 4.2)):
        block1 = block1.cut(tube((x, 7, -1), d / 2, 10, Z))
    block1 = block1.cut(tube((45, 7, 9), 2.1, 6, Z), tube((45, 7, 8.45), 1.65, 6, Z))
    for dx, dy, r in keys(FEET["FL"][2]):
        block1 = block1.cut(tube((45 + dx, 7 - dy, 11.2), r + 0.25, 3, Z))
    q = write_stl("Pilot coupon", block1)
    assert q["closed"] and q["solids"] == 1
    # Separate flexible sheet stock by thickness when cutting.
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">',
        '<g fill="none" stroke="black" stroke-width=".12">',
    ]
    labels = []
    sizes = [
        ["Part", "Qty", "OD mm", "ID mm", "Installed gap mm", "Notes"],
    ]
    trial = [sizes[0]]
    for x, y, od, id_, t, title in (
        (78, 78, 139.5, 135.6, 0.48, "Seam"),
        (78, 78, 124.8, 120.4, 0.55, "Display"),
        (38, 182, 39.9, 34, 1, "Speaker"),
        (104, 182, 36, 32, 0.75, "Duct"),
        (169, 182, 44.4, 41.2, 0.8, "Chamber"),
        (104, 229, 6.4, 4.6, 1.87, "MEMS"),
    ):
        row = [title, 1, od, id_, t, "Confirm uncompressed foam thickness"]
        sizes.append(row)
        if title in ("Duct", "MEMS"):
            trial.append(row)
        for dia in (od, id_):
            svg.append(f'<circle cx="{x}" cy="{y}" r="{dia / 2}"/>')
        labels.append(
            (
                151 if y == 78 else x - 17,
                52 if title == "Seam" else 67 if y == 78 else y + od / 2 + 5,
                f"{title} {t} mm",
            )
        )
    trial.append(
        [
            "Driver and chamber",
            1,
            44.4,
            34,
            "1.0 at driver / 0.8 at cup",
            "Single flat foam washer for compression trial only",
        ]
    )
    for name, rows in (("gasket-sizes", sizes), ("gasket-trial", trial)):
        rows.append(
            [
                "Magnet pad",
                1,
                "",
                "",
                "Measure",
                "14 x 6 mm rectangle. Confirm driver depth and light preload",
            ]
        )
        with Path(name + ".csv").open("w", newline="") as output:
            csv.writer(output, lineterminator="\n").writerows(rows)
    svg.extend(
        [
            '<rect x="20" y="226" width="14" height="6"/>',
            '<path d="M20 255v5m0 -2.5h100m0 -2.5v5"/></g>',
            '<g font-family="sans-serif" font-size="3.4">',
        ]
    )
    labels.extend(
        [
            (18, 239, "Magnet pad 2 mm nominal"),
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
    # Trial pattern derived from the same dimensions as the trial CSV.
    # Keep the 100 mm calibration line and use independent centres for each
    # seal since the required stock thickness varies.
    trial_svg = [svg[0], '<rect width="210" height="297" fill="white"/>', svg[1]]
    trial_labels = [
        (20, 22, "Nodie Orb   /   Three-ring trial"),
        (20, 32, "Print A4 at 100%. Check 100 mm between ticks."),
        (
            20,
            40,
            "Use flat foam. Values are installed gaps. Select stock by compression.",
        ),
    ]
    for row, (x, y) in zip(trial[1:-1], [(104, 86), (169, 86), (38, 86)], strict=True):
        title, _, od, inner, gap, _ = row
        for dia in (od, inner):
            trial_svg.append(f'<circle cx="{x}" cy="{y}" r="{dia / 2}"/>')
        tx, ty = x - 18, 118
        trial_labels.append((tx, ty, title))
        if title == "Driver and chamber":
            trial_labels.extend(
                [(tx, ty + 6, "Driver 1.0 mm"), (tx, ty + 12, "Cup 0.8 mm")]
            )
        else:
            trial_labels.append((tx, ty + 6, f"{gap} mm installed"))
    trial_svg.extend(
        [
            '<rect x="20" y="150" width="14" height="6"/>',
            '<path d="M20 186v5m0 -2.5h100m0 -2.5v5"/></g>',
            '<g font-family="sans-serif" font-size="3.4">',
        ]
    )
    trial_labels.extend(
        [
            (
                39,
                154,
                "Magnet pad 14 x 6 mm. Measure the gap before choosing pad stock.",
            ),
            (
                20,
                168,
                "Use the standard display ring if the screen moves, flexes or touches the fascia.",
            ),
            (
                20,
                175,
                "Check the case seam for rattles and both speaker rims for even contact.",
            ),
            (20, 197, "100 mm"),
        ]
    )
    trial_svg.extend(f'<text x="{x}" y="{y}">{s}</text>' for x, y, s in trial_labels)
    Path("gaskets-trial.svg").write_text("\n".join(trial_svg + ["</g></svg>"]) + "\n")
