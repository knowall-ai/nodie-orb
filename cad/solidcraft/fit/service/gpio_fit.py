"""Check the straight Adafruit housing against the chamber. Optional Würth STEP comparison."""

import argparse
from pathlib import Path

import cadquery as cq

from check import common
from enclosure import OR, TILT, Z, block, pitch

HERE = Path(__file__).resolve().parent


def check(assembly, step=None):
    chamber = next(
        pitch(shape.moved(loc), TILT)
        for shape, name, loc, _ in cq.Assembly.load(str(assembly))
        if name.split("/")[-1] == "Speaker chamber"
    )
    # Centre on the 2 x 20 grid. Y starts at the nominal socket mating plane.
    plugs = {"Adafruit 3144 envelope": block(-31.3, 0, -30.1, 50.6, 14.1, 5.2)}
    if step:
        # Pin column 1 to x=-30.13, mouth to y=0 and solder tails towards -Z.
        model = cq.importers.importStep(str(step)).val()
        plugs["Würth 613040243121"] = model.rotate(OR, Z, 90).translate(
            (-30.13, 9.86, -30)
        )
    for name, plug in plugs.items():
        for layout, y in [("Pi", 30.246), ("HAT", 45.276)]:
            placed = plug.translate((0, y, 0))
            overlap = common(chamber, placed)
            if overlap > 1e-4:
                result = f"interference {overlap:.3f} mm³"
            else:
                result = f"clearance {chamber.distance(placed):.3f} mm"
            print(name, layout, result, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assembly", type=Path, default=HERE / "Nodie-B-access.step")
    parser.add_argument("--wurth", type=Path, help="Unmodified manufacturer STEP")
    args = parser.parse_args()
    check(args.assembly, args.wurth)
