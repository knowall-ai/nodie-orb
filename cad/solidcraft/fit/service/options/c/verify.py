"""Rigid approach volumes, seal travel and static clearance checks, in mm."""

import json
from functools import lru_cache
from pathlib import Path

import cadquery as cq
from loom import mic_lead

import enclosure as enc
from check import common, overlap
from enclosure import NZ, TILT, Y, Z, block, delta, pitch, ring, tube
from mems import microphone
from vendor import bounds, placed


def verify(parts):
    from design import LAND, MX, MY, MZ, SIDES, SX, SY, SZ

    @lru_cache(None)
    def box(s):
        return bounds(s)

    counts = {}

    def clear(group, name, probe, others):
        for k, other in others.items():
            if k == name or not overlap(box(probe), box(other)):
                continue
            vol = common(probe, other)
            counts[group] = counts.get(group, 0) + 1
            assert vol < 0.001, (group, name, k, vol)

    static = dict(parts, pcb=microphone(), driver=placed("speaker"), amp=placed("amp"))
    wall = {"Sleeve": parts["Sleeve"]}
    accesses = []

    def tool(screw, face, outward, head_radius, assembly):
        # Include insertion to the shoulder. Shaft reaches the socket mouth.
        # A straight approach translates smaller cylinders through larger ones.
        shaft = tube(face, 2, 75, outward)
        grip = tube(delta(face, outward, 75), 14, 90, outward)
        head = tube(face, head_radius, 75, outward)
        assert screw in assembly
        for label, shape in [("head", head), ("shaft", shaft), ("grip", grip)]:
            clear("driver " + label, screw, shape, assembly)
        accesses.append(screw)

    def subset(words):
        return {k: v for k, v in static.items() if any(w in k.lower() for w in words)}

    mic = subset(["mems", "pcb"])
    speaker = subset(["speaker", "bridge", "chamber", "driver", "magnet", "wire seal"])
    joints = []

    def joint(tag, carrier, seat, inward, size, length, outer, cb):
        # Under-head bearing area, pilot, tool and shank all share an axis.
        start = delta(seat, inward, -LAND)
        outward = tuple(-v for v in inward)
        screw = parts[f"Screw {tag} M{size}x{length}"]
        insert = parts["Insert " + tag]
        radius, head = {2: (1.2, 1.9), 3: (1.7, 2.9)}[size]
        for shape, solid in [
            (ring(start, inward, head, radius, LAND), parts["Sleeve"]),
            (ring(seat, inward, outer + 1, outer, length - LAND), parts[carrier]),
            (tube(seat, size / 2 - 0.05, length - LAND, inward), screw),
            (ring(seat, inward, outer - 0.02, size / 2 + 0.04, length - LAND), insert),
        ]:
            assert abs(shape.Volume() - common(shape, solid)) < 0.001, tag
        clear(
            "tip clearance",
            tag,
            tube(delta(seat, inward, length - LAND), size * 0.5, 0.54, inward),
            {carrier: parts[carrier]},
        )
        # Bench fit the brass before attaching the driver or microphone.
        clear(
            "insert approach",
            tag,
            tube(seat, 3.0, 40, outward),
            {carrier: parts[carrier]},
        )
        joints.append(
            {
                "name": tag,
                "seat": seat,
                "tightening_axis": inward,
                "engagement_mm": length - LAND,
                "head_radial_play_mm": round(cb - head, 2),
                "driver_radial_clearance_mm": round(cb - 2, 2),
            }
        )

    for i in SIDES:
        joint(f"shelf {i}", "Speaker shelf", (i * SX, SY, SZ), Z, 3, 10, 2.1, 3.3)
        joint(f"mic {i * MX}", "MEMS saddle", (i * MX, MY, MZ), NZ, 2, 8, 1.6, 2.4)
        tool(f"Screw shelf {i} M3x10", (i * SX, SY, SZ - LAND), NZ, 2.9, static)
        tool(f"Screw mic {i * MX} M2x8", (i * MX, MY, MZ + LAND), Z, 1.9, static)
        tool(f"Screw mems {i * 5.715} M2x6", (i * 5.715, 73.1615, 45.92), Z, 1.9, mic)
        tool(f"Screw bridge {i} M2.5x8", (i * 25.9, 74, -11), Z, 2.4, speaker)
    for i, (x, z) in enumerate(enc.stations):
        tool(f"Screw hatch {i} M3x8", (x, 100.5, z), Y, 2.9, static)

    # Swept conservative boxes during front loading and final normal travel.
    # Rear corners are trimmed to avoid overestimating the outer shelf width.
    envelopes = [
        ("speaker wings", (-29.5, -20, -45.5, 59, 97.25, 37.3)),
        ("speaker base", (-22.6, -20, -45.5, 45.2, 117.5, 37.3)),
        ("duct seal free", (-18, -20, -45.6, 36, 113, 3.6)),
        ("mic arms", (-16.35, -20, 32, 32.7, 99, 12)),
        ("mic centre", (-8.6, -20, 32, 17.2, 104, 15.42)),
        ("mic seal free", (-3.2, -20, 44.93, 6.4, 98.7, 2.87)),
    ]
    for name, xyz in envelopes:
        clear("front loading", name, block(*xyz), wall)
    # Hatch motion to the rear. The disc clears both acoustic carriers by
    # depth. Everything projecting forward on it clears them by height.
    fixed = {**speaker, **mic}
    slots = [(98.5, -52, 52), (77.4, -8.5, 12)]
    for y, lo, hi in slots:
        clear(
            "rear withdrawal",
            "hatch envelope",
            block(-52, y, lo, 104, 80, hi - lo),
            fixed,
        )
    print("Access and insertion checked", flush=True)
    # Check changed parts and fasteners against one another and the purchased
    # audio components. The shell adds material only around the two mount pairs.
    changed = ["Speaker shelf", "MEMS saddle", "Audio hatch"] + list(
        subset(["shelf ", "mic "])
    )
    for name in changed:
        clear("installed", name, parts[name], static)
    for name in (
        "Foot RL",
        "Foot RR",
        "Insert foot RL",
        "Insert foot RR",
        "pcb",
        "driver",
    ):
        clear("installed", name, static[name], wall)
    lead = mic_lead()
    clear("new mic lead", "Mic branch", lead, static)
    for filename in ["AI-HAT-2-overlay.step", "audio-pi.step", "audio-hat.step"]:
        for s, n, loc, c in cq.Assembly.load(filename):
            if n.split("/")[-1] == "Mic branch":
                continue
            probe = pitch(s.moved(loc), TILT)
            clear(
                filename,
                n,
                probe,
                {**{k: parts[k] for k in changed + ["Sleeve"]}, "new mic lead": lead},
            )
    overlay = cq.Assembly(name="HarnessC")
    overlay.add(pitch(lead), name="Mic branch")
    overlay.export("options/c/Mic-C.step", exportType="STEP")
    report = {
        "tool_envelope_mm": {"shaft": [4, 75], "grip": [28, 90]},
        "joints": joints,
        "checked_screws": accesses,
        "booleans": counts,
        "interference_limit_mm3": 0.001,
        "nominal_stroke_mm": 1,
        "front_load_boxes_mm": envelopes,
    }
    Path("options/c/checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print("All C checks passed", counts, flush=True)
