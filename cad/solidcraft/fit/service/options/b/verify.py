"""Checks on round-tripped solids and transformed supplier geometry."""

import json
from itertools import combinations

from design import CUP_OUTER, DUCT_LAND, FRONT, HERE, MIC_LAND, MZ, SZ, mic, speaker

from audio_fit import hat_study
from audio_harness import harness
from check import common, overlap
from enclosure import (
    OUTLET,
    TILT,
    Y,
    Z,
    block,
    cq,
    grille_bore,
    grille_centres,
    pitch,
    ring,
    tube,
)
from mems import microphone
from vendor import bounds, placed


def check():
    p = {
        n.split("/")[-1]: pitch(s.moved(loc), TILT)
        for s, n, loc, c in cq.Assembly.load(str(HERE / "Nodie-B.step"))
    }
    assert all(s.isValid() and len(s.Solids()) == 1 for s in p.values())
    p.update(
        driver=speaker(placed("speaker")), mic=mic(microphone()), amp=placed("amp")
    )
    p.update(hat_study())
    p.update(
        {
            k: v
            for k, v in harness(True).items()
            if k
            in (
                "GPIO socket",
                "GPIO fanout",
                "Disconnect Pi",
                "Pi trunk",
                "Disconnect rear",
            )
        }
    )
    changed = {
        "Sleeve",
        "Speaker chamber",
        "Audio hatch",
        "MEMS seal",
        "Duct seal",
        "driver",
        "mic",
        "Magnet pad",
        "Wire seal",
        "Chamber gasket",
        "Driver gasket",
    }
    changed.update(k for k in p if " mems " in k or " bridge " in k)
    bb = {k: bounds(v) for k, v in p.items()}
    report = {"overlap_pairs_checked": 0, "clashes_mm3": [], "checks_mm": {}}
    for a, b in combinations(p, 2):
        if not ({a, b} & changed) or not overlap(bb[a], bb[b]):
            continue
        v = common(p[a], p[b])
        report["overlap_pairs_checked"] += 1
        if v > 0.0001:
            print(a, b, v, flush=True)
            report["clashes_mm3"].append([a, b, round(v, 6)])
    print("Pair checks", report, flush=True)
    sleeve = p["Sleeve"]
    # Plane separations along the insertion axis in the elbow region.
    report["checks_mm"]["GPIO socket to plenum axial gap"] = round(
        FRONT - bb["GPIO socket"][4], 4
    )
    report["checks_mm"]["clamp to plenum axial gap"] = round(
        bb["Speaker chamber"][1] - DUCT_LAND, 4
    )
    report["checks_mm"]["cup to USB vertical gap"] = round(
        bb["USB socket housing"][2] - SZ - CUP_OUTER, 4
    )
    assert min(report["checks_mm"].values()) > 0

    # Prove the unobstructed withdrawal of the complete new moving features by
    # conservatively extending their outer profiles to the back of the shell.
    swept = {
        "cup": tube((0, 67.5, SZ), 22.25, 40),
        "duct": tube((0, DUCT_LAND, SZ), 18.1, 40),
        "mic board": block(-8.3, 81.43, 37.7, 16.6, 25, 12.75),
        "mic seal": tube((0, MIC_LAND, MZ), 3.2, 27),
    }
    for side in (-1, 1):
        swept["ear" + str(side)] = block(
            19 if side == 1 else -29.5, 67.5, SZ - 3.5, 10.5, 40, 7
        )
        swept["ear screw" + str(side)] = tube((25.9 * side, 65.7, SZ), 2.5, 42)
        swept["mic screw" + str(side)] = tube(
            (5.715 * side, 79.93, MZ - 2.3385), 2.5, 27
        )
    for name, shape in swept.items():
        v = common(sleeve, shape)
        assert v < 0.0001, (name, v)
    report["swept_envelopes_clear"] = list(swept)
    # Each probe overlaps the next and cuts no solid material.
    probes = [
        tube((0, 75, MZ), 1.4, 40, Z),
        tube((0, 75, MZ), 1.4, 6.4),
        tube((0, 59, SZ), 14.5, 11.5),
        block(-14, 58, -57.9, 28, 7.3, 28.9),
        block(-14, 58, -57.9, 28, 26, 3.8),
        tube((0, 83, -60), 3, 5, Z),
    ]
    for i, probe in enumerate(probes):
        assert common(sleeve, probe) < 0.0001, i
    centres = list(grille_centres())
    assert len(centres) == 61
    # The baseline cutter starts in what is now the elbow roof. Start each
    # witness 8.5 mm down the incline, below that roof and still in air.
    bores = cq.Compound.makeCompound(
        [
            grille_bore(x, y).translate((cq.Vector(OUTLET) * 3.5).toTuple())
            for x, y in centres
        ]
    )
    assert common(sleeve, bores) < 0.0001
    assert common(sleeve, tube((0, 80, -55.6), 15.8, 0.4, Z)) < 0.0001
    report["clear_grille_bores"] = len(centres)
    # Verify rigid seats. Check the PCB substrate below the copper and solder mask.
    for name, part, centre, inner, outer, gap in (
        ("Duct seal", "Speaker chamber", SZ, 16, 18, 0.75),
        ("MEMS seal", "mic", MZ, 2.3, 3.2, 1.87),
    ):
        y = bb[name][1]
        assert abs(bb[name][4] - y - gap) < 0.0001
        for key, depth in [("Sleeve", y - 0.02), (part, y + gap)]:
            if key == "mic":
                # The perimeter of the 6049 model has 0.07 mm of surface relief.
                # Check the substrate under the seal, allowing for via edges.
                witness = ring((0, depth + 0.12, centre), Y, outer, inner, 0.02)
                fraction = common(p[key], witness) / witness.Volume()
                report["mic_substrate_support_fraction"] = round(fraction, 6)
                assert 0.999 < fraction <= 1.0001
                continue
            witness = ring((0, depth, centre), Y, outer, inner, 0.02)
            assert common(p[key], witness) > witness.Volume() - 0.0001, key
        report["checks_mm"][name + " gap"] = gap
    assert not report["clashes_mm3"]
    (HERE / "checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)


if __name__ == "__main__":
    check()
