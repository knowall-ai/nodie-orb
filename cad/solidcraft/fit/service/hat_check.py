"""Verify the optional HAT envelope against the same production STEP as the bare Pi."""

import itertools
import json
import math
from pathlib import Path

import cadquery as cq

from audio_fit import assembly, hat_study, near
from check import common, overlap
from vendor import bounds


def check():
    parts, cable = assembly("hat")
    hat = hat_study()
    cases = {k: parts.pop(k) for k in hat}
    boxes = {k: bounds(v) for k, v in parts.items()}
    step = max(math.dist(a, b) for a, b in itertools.pairwise(cable))
    report = {"clashes": [], "interfaces": [], "gaps_under_10_mm": {}}
    for name, solid in cases.items():
        bb = bounds(solid)
        gaps = {}
        for part, other in parts.items():
            if not near(bb, boxes[part], 10):
                continue
            if overlap(bb, boxes[part]):
                vol = common(solid, other)
                if vol > 0.0001:
                    interface = name == "Header base" and part in (
                        "Pi pins",
                        "Pi header",
                    )
                    key = "interfaces" if interface else "clashes"
                    report[key].append([name, part, round(vol, 4)])
            gap = solid.distance(other)
            if gap < 10:
                gaps[part] = round(gap, 3)
        pts = [cq.Vertex.makeVertex(*p) for p in cable if near(bb, p + p, 13)]
        if pts:
            bound = solid.distance(cq.Compound.makeCompound(pts)) - 2.5 - step / 2
            gaps["USB jacket lower bound"] = round(bound, 3)
            if bound <= 0:
                report["clashes"].append([name, "USB jacket"])
        report["gaps_under_10_mm"][name] = gaps
        print(name, gaps, flush=True)
    print(report["clashes"], flush=True)
    Path("hat-check.json").write_text(json.dumps(report, indent=2) + "\n")
    assert not report["clashes"]


if __name__ == "__main__":
    check()
