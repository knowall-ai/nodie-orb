"""Removable Adafruit 6049 carrier, same mounting interface."""

import json
from itertools import combinations
from pathlib import Path
from depth import REAR_SHIFT
import vendor
from vendor import bounds
from enclosure import OR, X, Y, Z, NZ, block, bolt, build, parts, put, ring, socket, tube


def microphone():
    vendor.FILES["mems"] = vendor.MEMS
    try:
        return (
            vendor.source("mems").rotate(OR, X, 180).translate((-8.255, 75.3215 + REAR_SHIFT, 45.85))
        )
    finally:
        del vendor.FILES["mems"]


def saddle():
    adapter = block(-16, 59.8, 33, 32, 3, 10).fuse(block(-8.6, 62, 34, 17.2, 5.6, 7.6))
    for x in (-12.85, 12.85):
        adapter = adapter.cut(tube((x, 59, 38), 1.18, 5))
    for x in (-5.715, 5.715):
        adapter = adapter.fuse(tube((x, 65.1615, 40), 2.46, 4.28, Z))
        adapter = socket(
            adapter, "mems " + str(x), (x, 65.1615, 44.28), NZ, 2, "mic", 5
        )
        bolt("mems " + str(x), (x, 65.1615, 45.92), NZ, 2, 6, "mic")
    put("MEMS saddle", adapter, "mic")
    put("MEMS seal", ring((0, 67.5, 45.93), Z, 3.2, 2.3, 1.87), "mic")


def verify():
    from check import common, overlap
    from export import write_stl

    build()
    adapter, board = parts["MEMS saddle"], microphone()
    addon = [k for k in parts if "mems" in k.lower()]
    subjects = {**parts, "6049": board}
    conflicts = []
    for a, b in combinations(subjects, 2):
        if not any(k in addon + ["6049"] for k in (a, b)):
            continue
        sa, sb = subjects[a], subjects[b]
        if overlap(bounds(sa), bounds(sb)):
            v = common(sa, sb)
            if v > 1e-4:
                conflicts.append((a, b, round(v, 4)))
    print(conflicts, flush=True)
    assert not conflicts
    result = write_stl("MEMS saddle", adapter)
    assert result["closed"] and result["solids"] == 1
    adapter.exportStep("MEMS-saddle.step")
    Path("mems-check.json").write_text(
        json.dumps(
            dict(
                source=vendor.MEMS,
                solid_count=len(board.Solids()),
                bounds=bounds(board),
                interference=conflicts,
                adapter=result,
                port_xyz=[0, 67.5 + REAR_SHIFT, 45.85],
            ),
            indent=2,
        )
        + "\n"
    )


if __name__ == "__main__":
    verify()
