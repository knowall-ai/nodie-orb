"""Estimate support volume in PrusaSlicer text G-code, excluding brim and travel."""

import argparse
from math import pi
from pathlib import Path


def volume(path):
    # One extruder with 1.75 mm filament. MK3S projects use relative E.
    extrusion = total = 0.0
    support = False
    relative = False
    with path.open() as source:
        for line in source:
            if line.startswith(";TYPE:"):
                support = line.startswith(";TYPE:Support material")
            if line.startswith(("M82", "M83")):
                relative = line.startswith("M83")
            if line.startswith(("G1 ", "G92 ")) and " E" in line:
                end = float(line.split(" E", 1)[1].split()[0])
                amount = end if relative else end - extrusion
                if (
                    support
                    and amount > 0
                    and line.startswith("G1 ")
                    and (" X" in line or " Y" in line)
                ):
                    total += amount
                extrusion = (
                    extrusion + amount if relative and line.startswith("G1 ") else end
                )
    return total * pi * 0.875**2 / 1000


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    for item in parser.parse_args().paths:
        print(item.name, round(volume(item), 3), "cm³")
