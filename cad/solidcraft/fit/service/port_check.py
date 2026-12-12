"""Test straight approach corridors and make inexpensive samples of the actual seats."""

from itertools import combinations
import json, math
from pathlib import Path
from OCP.BRepAdaptor import BRepAdaptor_Surface
from enclosure import REAR_SHIFT, parts, groups, build, X, OR, block, tube
from check import common, overlap, reserves, cable
from vendor import CACHE, bounds, placed
from panel import window, GAP, SCREW_Y, SCREW_Z, SEAT
from export import write_stl
from mems import microphone


def jigs():
    hatch = parts["Audio hatch"]
    # Leave the top of the port sample below the first vent.
    power = hatch.intersect(block(-22, 90.5 + REAR_SHIFT, -10, 44, 4, 20))
    speaker = hatch.intersect(block(-31, 44 + REAR_SHIFT, -46, 62, 51, 33))
    shapes = {
        "Power test": power.rotate(OR, X, -90),
        "Speaker test": speaker.rotate(OR, X, -90),
    }
    tests = {k: write_stl(k, v.clean()) for k, v in shapes.items()}
    assert all(t["closed"] and t["solids"] == 1 for t in tests.values())
    return tests


def verify():
    build()
    board = microphone()
    # Conservative envelope for sliding the cap straight out, screws removed.
    cover = parts["Port cover"]
    travel = window(GAP)
    assert cover.cut(travel).Volume() < 1e-4
    assert cover.intersect(parts["Sleeve"]).Volume() < 1e-4
    # Check the insert iron has a straight approach with electronics out.
    for z in SCREW_Z:
        assert (
            common(tube((SEAT + 0.01, SCREW_Y, z), 3.5, 30, X), parts["Sleeve"]) < 1e-4
        )
    tests = jigs()
    reserves()
    for k in list(parts):
        if groups[k] == "cover":
            del parts[k]
    paths = {
        "Ethernet": block(49.6, 24, 5.75, 36, 21, 18),
        "USB 3 pair": block(49.6, 24, -12.5, 36, 22, 17),
        "USB 2 pair": block(49.6, 24, -30.5, 36, 22, 17),
    }
    # Anchor corridors to the purchased component revisions.
    pi = placed("pi")
    solids = pi.Solids()
    assert len(solids) == 2689
    for idx, key in [(1601, "Ethernet"), (1339, "USB 3 pair"), (1340, "USB 2 pair")]:
        b = bounds(solids[idx])
        d = bounds(paths[key])
        assert (
            0 < d[0] - b[3] < 0.5
            and d[1] < b[1] < b[4] < d[4]
            and d[2] < b[2] < b[5] < d[5]
        )
    holes = set()
    for f in solids[2688].Faces():
        if f.geomType() == "CYLINDER":
            surface = BRepAdaptor_Surface(f.wrapped).Cylinder()
            if abs(surface.Radius() - 1.55) < 0.001:
                x, y, z = surface.Location().Coord()
                holes.add((round(x, 3), round(z, 3)))
    assert holes == {(-35.0, 15.5), (23.0, -21.5)}
    # 3 mm is a nominal post size from the Pi drawing. The exact plastic
    # barbs and underside profile are not provided in the cooler drawing.
    clips = {f"clip axis {x}": tube((x, 22, z), 1.5, 9) for x, z in holes}
    parts["6049"] = board
    parts.update({k: placed(k) for k in ["screen", "speaker", "amp"]})
    static = {k: bounds(v) for k, v in parts.items()}
    assert max(b[3] for b in json.loads((CACHE / "pi.json").read_text())) < SEAT
    for key, obj in parts.items():
        if overlap(bounds(travel), static[key]):
            assert common(travel, obj) < 1e-4, key
    tests_run = 0
    clashes = []
    for k, s in {**paths, **clips}.items():
        b = bounds(s)
        for key, box in static.items():
            if key == "Cooler space" and k in clips:
                continue
            if overlap(b, box):
                tests_run += 1
                vol = common(s, parts[key])
                if vol > 1e-4:
                    clashes.append([k, key, vol])
    for a, b in combinations(paths, 2):
        assert not overlap(bounds(paths[a]), bounds(paths[b]))
    pi_boxes = json.loads((CACHE / "pi.json").read_text())
    for port in paths.values():
        b = bounds(port)
        assert all(not overlap(b, p) for p in pi_boxes)
    # Disjoint bounding boxes for the extra MEMS board and other vendor parts.
    for k in [
        "screen",
        "amp",
        "speaker",
        "Cooler space",
        "USB power plug",
        "Amp terminal",
    ]:
        assert not overlap(static["6049"], static[k])
    assert all(not overlap(static["6049"], p) for p in pi_boxes)

    def gap(box):
        return (
            min(
                math.sqrt(
                    sum(max(box[i] - p[i], 0, p[i] - box[i + 3]) ** 2 for i in range(3))
                )
                for p in cable()
            )
            - 2.5
        )

    gaps = {k: round(gap(bounds(v)), 3) for k, v in paths.items()}
    assert min(gaps.values()) > 0.25
    print("clashes", clashes, flush=True)
    assert not clashes
    checks = dict(
        cover_removed=True,
        cover_perimeter_gap_mm=GAP,
        withdrawal_conflicts=[],
        insert_tool_diameter_mm=7,
        approach_bounds_xyz_mm={k: bounds(s) for k, s in paths.items()},
        cooler_hole_centres_xz_mm=sorted(holes),
        cooler_bore_measured_mm=3.1,
        solid_tests=tests_run,
        intersections=clashes,
        proposed_lead_gaps_mm=gaps,
        trial_parts=tests,
    )
    Path("port-check.json").write_text(json.dumps(checks, indent=2) + "\n")


if __name__ == "__main__":
    verify()
