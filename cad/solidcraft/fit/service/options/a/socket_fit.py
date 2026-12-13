"""Static space for a soldered 90° GPIO loom, in the untilted enclosure frame (mm)."""

import json
from pathlib import Path

import cadquery as cq

from audio_fit import assembly, contacts, near
from audio_harness import harness
from enclosure import TILT, block, pitch
from vendor import bounds

HERE = Path(__file__).resolve().parent


def zones(hat):
    # Cover both orientations of the Würth 613040243121 reference. Rows are
    # 9.86 and 12.40 mm from the mouth. No supplier equivalence assumed.
    base = 45.276 if hat else 30.246
    boxes = {}

    def reserve(name, x, y, z, xmax, ymax, zmax):
        boxes[name] = block(x, y, z, xmax - x, ymax - y, zmax - z)

    reserve("GPIO socket", -31.7, base, -30, 19.7, base + 12.6, -25)
    # 1.8 mm finished joints, centred 0.4 mm towards the board on the HAT.
    # Allow for the full bank of tails even at unused positions.
    offset = 0.4 if hat else 0
    lo, hi = base + 9.86 - offset - 0.9, base + 12.4 - offset + 0.9
    if hat:
        reserve("tails and insulation", -31.1, lo, -25, 19.1, hi, -20)
        reserve("wire exit", -31.1, 53, -20, 19.5, hi, -8)
        # Cross above the heatsink clip before turning down in front of the disconnect.
        reserve("port side", 19.5, 53, -17.5, 38, 57.4, -8)
        reserve("return", 30, 52, -37, 40, 57.4, -8)
        reserve("disconnect approach", 30, 52, -37, 40, 65, -24)
    else:
        reserve("tails and insulation", -31.1, lo, -35, 19.1, hi, -30)
        reserve("wire exit", -31.1, lo, -47, 19.5, hi, -35)
        reserve("port side", 19.5, lo, -47, 37, hi, -38)
        # Stay below the Ethernet jack until the wires are past its metal case.
        reserve("below ports", 29, lo, -47, 40, 65, -33)
        reserve("disconnect approach", 29, 49, -33, 40, 65, -24)
    return boxes


def check():
    parts = {
        n.split("/")[-1]: pitch(s.moved(loc), TILT)
        for s, n, loc, _ in cq.Assembly.load(str(HERE / "Nodie-A.step"))
    }
    result = {}
    for hat, layout in [(False, "standard"), (True, "hat")]:
        env, usb = assembly(layout)
        # Remove the superseded screws too. Their thread is part of the STEP
        # name, so updating by name alone would leave both pairs in the check.
        for side in (-1, 1):
            del env[f"Screw bridge {side} M2.5x8"]
            assert f"Screw bridge {side} M3x8" in parts
        env.update(
            {
                k: v
                for k, v in parts.items()
                if not (hat and k.startswith("Screw board"))
            }
        )
        env.update(
            {
                k: v
                for k, v in harness(hat).items()
                if k not in ("GPIO socket", "GPIO fanout", "Pi trunk")
            }
        )
        bounds_by_part = {k: bounds(s) for k, s in env.items()}
        result[layout] = {}
        for name, s in zones(hat).items():
            bb = bounds(s)
            gaps = {}
            for k, t in env.items():
                if (name, k) in contacts:
                    continue
                if name == "disconnect approach" and k == "Disconnect Pi":
                    assert abs(bb[5] - bounds_by_part[k][2]) < 1.0e-5
                    continue
                if k != "Speaker chamber" and not near(bb, bounds_by_part[k], 1.5):
                    continue
                gap = s.distance(t)
                if gap < 1.5 or k == "Speaker chamber":
                    gaps[k] = round(gap, 3)
            # USB centreline stays above all reserves. Use its lowest Z,
            # including the radius, as a conservative separating plane.
            gaps["USB jacket lower bound"] = round(
                min(p[2] for p in usb) - 2.5 - bb[5], 3
            )
            result[layout][name] = {"xyz_min_max_mm": bb, "gaps_mm": gaps}
            print(layout, name, gaps, flush=True)
    assert all(
        min(row["gaps_mm"].values()) > 0
        for layout in result.values()
        for row in layout.values()
    )
    (HERE / "socket-fit.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    check()
