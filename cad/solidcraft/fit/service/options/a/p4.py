"""Check both stacks against the shared clamp and export the P4 cable study.
Run from service with PYTHONPATH=. as described in P4.md. Prepare the supplier cache first.
"""

import hashlib
import json
import sys
from math import hypot, pi, sqrt
from pathlib import Path

import cadquery as cq
from shared_mount import POST, POSTS, SEAT, SHIM

from audio_harness import harness
from check import common, overlap
from enclosure import OR, TILT, X, Y, block, pitch, ring
from vendor import CACHE, bounds, placed

HERE = Path(__file__).resolve().parent
DIGEST = "98a3fd7a717a7105867043e5bb60191e647332f0dd4f1e7c332dcbfef2b2cfc9"


def load(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST, (
        "Review new Waveshare STEP first"
    )
    brep = CACHE / (DIGEST + ".brep")
    if not brep.exists():
        cq.importers.importStep(str(path)).val().exportBrep(str(brep))
    # STEP local Z = +3.63 at glass. USB-C ports at the top.
    return cq.Shape.importBrep(str(brep)).rotate(OR, X, 90).translate((0, 4.63, 0))


def parts(name):
    model = cq.Assembly.load(str(HERE / name))
    return {n.split("/")[-1]: pitch(s.moved(loc), TILT) for s, n, loc, _ in model}


def power():
    # Same estimated moulding as preview_lead.py, USB (inner) opening.
    body = (
        cq.Workplane("XZ", origin=(0, 3.5, 0))
        .polyline([(-6, 0), (6, 0), (6, 6), (12.3, 6), (12.3, 14), (-6, 14)])
        .close()
        .extrude(7)
        .edges()
        .fillet(0.8)
    )
    relief = cq.Workplane("YZ", origin=(11.3, 0, 10)).circle(3).extrude(6)
    plug = body.union(relief).val().translate((-12.41, 11.77, 29.2))
    # Fold the lead into the space vacated by the Pi. Two half circles
    # and a quarter turn, all tangential. Route excludes the moulded ends.
    start, depth, end = 4.89, 41.77, 81.5
    r, r2, r3, left = 15, 19.6, 14, 28.5
    turn = (
        209.7 + start - pi * (r + r2 + r3 / 2) - 2 * left + 2 * r3 - end + depth
    ) / 2
    edge = cq.Edge
    spine = cq.Wire.assembleEdges(
        [
            edge.makeLine((start, 11.77, 39.2), (turn, 11.77, 39.2)),
            edge.makeThreePointArc(
                (turn, 11.77, 39.2), (turn + r, 26.77, 39.2), (turn, depth, 39.2)
            ),
            edge.makeLine((turn, depth, 39.2), (-left, depth, 39.2)),
            edge.makeThreePointArc(
                (-left, depth, 39.2), (-left - r2, depth, r2), (-left, depth, 0)
            ),
            edge.makeLine((-left, depth, 0), (-r3, depth, 0)),
            edge.makeThreePointArc(
                (-r3, depth, 0),
                (-r3 + r3 / sqrt(2), depth + r3 - r3 / sqrt(2), 0),
                (0, depth + r3, 0),
            ),
            edge.makeLine((0, depth + r3, 0), (0, end, 0)),
        ]
    )
    assert abs(spine.Length() - 209.7) < 0.001
    profile = cq.Wire.makeCircle(2.5, (start, 11.77, 39.2), X)
    # The full sweep bounds enclose almost the entire PCB. A sphere of
    # radius 2.5+1 around each sample covers the jacket between samples
    # spaced at most 2 mm apart, by arc length.
    samples = spine.positions([i / 106 for i in range(107)])
    boxes = [[c + d for d in (-3.5, 3.5) for c in p.toTuple()] for p in samples]
    return plug, cq.Solid.sweep(profile, [], spine, True, False), boxes


def audio():
    # Straight male pins in J8, with an allowance for the soldered fanout.
    # Keep the rear connector halves and everything after them unchanged.
    rear = harness()
    for k in ("GPIO socket", "GPIO fanout", "Pi trunk"):
        del rear[k]
    rear["Disconnect front"] = rear.pop("Disconnect Pi")
    rear["J8 breakout"] = block(-35.66, 15.3, -27.05, 50.8, 12, 5.1)
    rear["J8 fanout"] = block(-35.66, 27.3, -27.05, 50.8, 5.1, 5.1)
    # End at the same disconnect, near the side cover.
    pts = [
        (15.14, 29.85, -24.5),
        (26, 29.85, -24.5),
        (36.5, 40, -32),
        (36.5, 52, -33),
        (36.5, 57, -32),
        (36.5, 62.5, -27.5),
        (36.5, 62.5, -24),
    ]
    spine = cq.Wire.assembleEdges(
        [
            cq.Edge.makeSpline(
                [cq.Vector(*p) for p in pts],
                tangents=(cq.Vector(1, 0, 0), cq.Vector(0, 0, 1)),
            )
        ]
    )
    profile = cq.Wire.makeCircle(1.85, pts[0], X)
    rear["P4 audio loom"] = cq.Solid.sweep(profile, [], spine, True, False)
    return rear


def clear(name, obj, obstacles):
    assert obj.isValid(), name
    b = bounds(obj)
    for other, part in obstacles.items():
        if overlap(b, bounds(part)):
            volume = common(obj, part)
            assert volume < 0.001, (name, other, volume)


def main(path):
    pi_parts = parts("Nodie-A.step")
    stack = parts("Nodie-A-P4.step")
    assert len(pi_parts) == 89 and len(stack) == 85
    same = set(stack) & set(pi_parts)
    assert len(same) == 77
    for n in same:
        assert abs(pi_parts[n].Volume() - stack[n].Volume()) < 0.001, n
    clamp = stack["Clamp"]
    old = parts("../../Nodie-B-access.step")["Clamp"]
    # No added material can intrude on either Pi variant or the DSI ribbon.
    assert clamp.cut(old).Volume() < 0.001
    screen = placed("screen")
    assert abs(bounds(screen)[1] - 1) < 0.001
    clear("Pi DSI", screen, {"clamp": clamp, "fascia": stack["Fascia"]})
    p4 = load(path)
    solids = p4.Solids()
    assert len(solids) == 1165
    display, board, guard = solids[0], solids[1], solids[1160]
    assert (
        abs(bounds(display)[1] - 1) < 0.001 and abs(bounds(display)[4] - POST) < 0.001
    )
    previous = common(guard, old)
    assert 143 < previous < 145
    assert guard.distance(clamp) > 0.599
    print("Front stack", previous, guard.distance(clamp), flush=True)
    for i, (x, z) in enumerate(POSTS):
        # Whole bearing annulus on the clamp and on the metal boss.
        for name, front, part in (("Pi", SEAT, screen), ("P4", POST, display)):
            for y, s in ((front - 0.05, part), (SEAT, clamp)):
                pad = ring((x, y, z), Y, 3.0, 2.3, 0.05)
                assert abs(common(s, pad) - pad.Volume()) < 0.001, (name, i, y)
        spacer = stack[f"P4 spacer {i}"]
        assert abs(spacer.BoundingBox().ylen - SHIM) < 0.001
        assert spacer.distance(guard) > 1.49
        for model, bodies, length, seat in (
            ("Pi", pi_parts, 6, SEAT),
            ("P4", stack, 10, POST),
        ):
            bolt = bodies[f"Screw display {i} M4x{length}"]
            assert abs(bounds(bolt)[1] - (SEAT + 3 - length)) < 0.001
            assert abs(seat - bounds(bolt)[1] - (3 if model == "Pi" else 3.7)) < 0.001
            clear(
                model,
                bolt,
                {"clamp": clamp, "guard": guard} if model == "P4" else {"clamp": clamp},
            )
    print("All four mounting lands checked", flush=True)
    # Only a few accessory solids reach the ring beyond R47 and y=14.3.
    boxes = [bounds(s) for s in solids]
    for i, s in enumerate(solids):
        x, y, z, u, v, w = boxes[i]
        r = hypot(max(abs(x), abs(u)), max(abs(z), abs(w)))
        if i and (v <= SEAT or r < 47):
            continue
        clear(
            str(i),
            s,
            {"clamp": clamp, "fascia": stack["Fascia"], "sleeve": stack["Sleeve"]},
        )
    plug, jacket, jacket_boxes = power()
    wires = audio()
    # The header shoulder may enter the acrylic window before reaching J8.
    # Measure this separately from the much larger clamp-to-cover gap.
    j8_recess = bounds(guard)[4] - bounds(solids[2])[4]
    j8_clearance = wires["J8 breakout"].distance(guard)
    assert abs(j8_recess - 0.80) < 0.001
    assert j8_clearance > 0.049
    for name, obj in {
        "Plug": plug,
        "Jacket": jacket,
        **{k: v for k, v in wires.items() if k.startswith(("J8", "P4"))},
    }.items():
        print("Checking", name, flush=True)
        obstacles = {**stack, "screen": display, "PCB": board, "guard": guard}
        clear(name, obj, obstacles)
        box = bounds(obj)
        for k, s in enumerate(solids[2:]):
            if overlap(box, boxes[k + 2]) and (
                name != "Jacket" or any(overlap(b, boxes[k + 2]) for b in jacket_boxes)
            ):
                clear(name, obj, {str(k + 2): s})
    clear("jacket", jacket, wires)
    clear("jacket", jacket, {"speaker": placed("speaker"), "amp": placed("amp")})
    assert plug.distance(clamp) > 1.79
    assert jacket.distance(clamp) > 0.66
    print("Cable study passed", flush=True)
    routes = {"USB plug": plug, "USB cable": jacket, **wires}
    out = cq.Assembly(name="P4 cable space")
    for k, v in routes.items():
        out.add(pitch(v), name=k)
    out.export(str(HERE / "P4-routes.step"))
    report = {
        "screen_mm": 126,
        "pi_display_fasteners": "4 x M4x6",
        "p4_display_fasteners": "4 x M4x10",
        "p4_spacer_mm": round(SHIM, 2),
        "shared_bodies": len(same),
        "p4_step_sha256": DIGEST,
        "previous_overlap_mm3": round(previous, 2),
        "p4_guard_clearance_mm": round(guard.distance(clamp), 3),
        "j8_recess_mm": round(j8_recess, 3),
        "estimated_j8_body_to_guard_gap_mm": round(j8_clearance, 3),
        "estimated_plug_clearance_mm": round(plug.distance(clamp), 3),
        "estimated_jacket_clamp_gap_mm": round(jacket.distance(clamp), 3),
        "lead_assumptions_mm": {"diameter": 5, "free_length": 209.7, "min_radius": 14},
        "unverified": [
            "connector moulding and bends",
            "J8 pin depth and termination",
            "actual post threads",
            "electrical, firmware and acoustic operation",
        ],
    }
    (HERE / "p4-checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
