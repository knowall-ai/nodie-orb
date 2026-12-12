"""Estimate support volume in PrusaSlicer text G-code, excluding brim and travel."""
import argparse
from math import pi
from pathlib import Path


def volume(path):
    # The comparison uses one extruder, absolute E in mm and 1.75 mm filament.
    extrusion = total = 0.0
    support = False
    with path.open() as source:
        for line in source:
            if line.startswith(";TYPE:"):
                support = line.startswith(";TYPE:Support material")
            if line.startswith("M83"):
                raise ValueError("Expected absolute extrusion")
            if line.startswith(("G1 ", "G92 ")) and " E" in line:
                end = float(line.split(" E", 1)[1].split()[0])
                if support and end > extrusion and (" X" in line or " Y" in line):
                    total += end - extrusion
                extrusion = end
    return total * pi * 0.875**2 / 1000


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    for item in parser.parse_args().paths:
        print(item.name, round(volume(item), 3), "cm³")
