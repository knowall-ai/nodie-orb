"""Static cable and plug clearance checks against the Nodie design and purchased STEP references."""

import itertools
import json
import math
from pathlib import Path

import cadquery as cq

import enclosure as e
from audio_harness import harness
from check import common
from cooler import components
from enclosure import TILT, Y, block, pitch, ring, tube
from mems import microphone
from preview_lead import route
from vendor import bounds, placed

HERE = Path(__file__).resolve().parent


def hat_study():
    top = 27.676
    base = top + 16
    edge = base + 1.6

    # RP-009655-MM-6 page 4. +X along long edges, GPIO at negative Z.
    def slab(points, y, h):
        return (
            cq.Workplane("XZ", origin=(0, y, 0))
            .polyline(points)
            .close()
            .extrude(-h)
            .val()
        )

    pcb = slab(
        [
            (-38.5, -31.5),
            (26.5, -31.5),
            (26.5, 25),
            (19, 25),
            (19, 9),
            (9, 9),
            (9, 25),
            (-38.5, 25),
            (-38.5, 4),
            (-33.5, 4),
            (-33.5, -14),
            (-38.5, -14),
        ],
        base,
        1.6,
    )
    h = {"PCB": pcb}
    for x in [-35, 23]:
        for z in [-27.5, 21.5]:
            h["PCB"] = h["PCB"].cut(tube((x, base - 1, z), 1.4, 4))
            h[f"Pillar {x} {z}"] = ring((x, top, z), Y, 2.5, 1.35, 16)
            h[f"Head {x} {z}"] = tube((x, edge, z), 2.5, 2)
    # approximate heatsink footprint and component stack. Use inside envelope for TDP study later.
    h["Sink"] = slab(
        [(-38, -24.25), (26, -24.25), (26, 8), (9, 8), (9, 18.25), (-38, 18.25)],
        edge,
        5.2,
    )
    for x, z in [(-35, 15.5), (23, -21.5)]:
        h[f"Clip {x}"] = tube((x, base - 2.5, z), 2.8, 14)
    # Fold region, not an FFC sweep. Nominal Pi PCIe socket centre z=-5.
    h["PCIe reserve"] = block(-46, 31.7, -12, 11.5, 16, 14)
    h["Header base"] = block(-31.4, 30.25, -30.04, 50.8, base - 30.25, 5.08)
    return h


def flat_cup(original):
    # Replace part of the wall. Keep the gasket and full bottom rim.
    def trim(flat, offset):
        return (
            cq.Workplane("YZ", origin=(-32, 0, 0))
            .polyline(
                [
                    (33, -45),
                    (offset - 45, -45),
                    (flat, flat - offset),
                    (flat, 0),
                    (33, 0),
                ]
            )
            .close()
            .extrude(64)
            .val()
        )

    inside = tube((0, 67, -41.2), 20.6, 27.2, e.Z)
    return original.fuse(inside.intersect(trim(52.1, 83.3))).cut(trim(50.5, 81)).clean()


def centre_route(extra):
    depth = 28.84 + math.sqrt(30**2 - 8.2**2)
    turn = (209.7 - math.pi * 36 - (73.5 - depth - 14) - 56 - extra) / 2
    for i in range(301):
        yield (-10 + (turn + 10) * i / 300, 28.84, 36.2)
    for i in range(1, 251):
        a = math.pi * i / 250
        f = (1 - math.cos(a)) / 2
        yield (turn + 15 * math.sin(a), 28.84 + (depth - 28.84) * f, 36.2 - 8.2 * f)
    for i in range(1, 401):
        yield (turn - (turn + 30) * i / 400, depth, 28)
    for i in range(1, 251):
        a = math.pi * i / 250
        yield (-30 - 14 * math.sin(a), depth, 14 * (1 + math.cos(a)))
    for i in range(1, 181):
        yield (-30 + 16 * i / 180, depth, 0)
    for i in range(1, 121):
        a = math.pi * i / 240
        yield (-14 + 14 * math.sin(a), depth + 14 * (1 - math.cos(a)), 0)
    for i in range(1, 101):
        yield (0, depth + 14 + (73.5 + extra - depth - 14) * i / 100, 0)


def assembly(mode):
    # Import the print design in its assembled orientation, then undo the desk tilt.
    parts = {
        n.split("/")[-1]: pitch(s.moved(loc), TILT)
        for s, n, loc, _ in cq.Assembly.load(str(HERE / "Nodie-B-access.step"))
    }
    extra = 8 if mode == "hat" else 0
    if mode != "standard":
        old = e.USB_X, e.USB_Z
        e.USB_X = e.USB_Z = 0
        e.parts.clear()
        e.groups.clear()
        e.rear()
        parts.update(e.parts)
        e.USB_X, e.USB_Z = old
    parts.update(
        mic=microphone(),
        amp=placed("amp"),
        speaker=placed("speaker"),
        screen=placed("screen"),
    )
    parts["Amp terminal"] = block(24.9, 69.4, 4, 8, 10, 7)
    if extra:
        parts["Speaker chamber"] = flat_cup(parts["Speaker chamber"])
        for k in set(e.parts) | {"mic", "speaker", "amp", "Amp terminal"}:
            parts[k] = parts[k].translate((0, extra, 0))
        # Rear part of the sleeve is a proxy. No claim of a new printable sleeve.
        original = parts.pop("Sleeve")
        parts["Front sleeve"] = original.intersect(block(-90, 0, -90, 180, 52, 180))
        parts["Rear sleeve"] = original.intersect(
            block(-90, 52, -90, 180, 70, 180)
        ).translate((0, extra, 0))
        parts = {k: v for k, v in parts.items() if not k.startswith("Screw board")}
        parts.update(hat_study())
    parts.update(dict(components()))
    pi = placed("pi").Solids()
    assert bounds(pi[1341])[:3] == [-31.4, 27.706, -30.04]
    parts["Pi pins"] = cq.Compound.makeCompound(pi[1342:1382])
    parts["Pi header"] = pi[1341]
    # All other Pi solids, including the ethernet jack
    parts.update({f"Pi {i}": s for i, s in enumerate(pi) if not 1341 <= i < 1382})
    # Bounding boxes of the illustrative USB moulding and its strain relief
    parts["USB male"] = block(-33.3, 25.34, 26.2, 18.3, 7, 14)
    parts["USB relief"] = tube((-16, 28.84, 36.2), 3, 6, e.X)
    cable = list(route() if mode == "standard" else centre_route(extra))
    assert (
        abs(sum(math.dist(p, q) for p, q in itertools.pairwise(cable)) - 209.7) < 0.02
    )
    return parts, cable


# Only named interface pairs may meet. The wire seal is filled around the pair.
contacts = [
    ("GPIO socket", "Pi header"),
    ("GPIO socket", "Pi pins"),
    ("GPIO socket", "PCB"),
    ("Mic solder row", "mic"),
    ("Amp solder row", "amp"),
    ("Speaker pair", "Wire seal"),
    ("Speaker pair", "Amp terminal"),
    ("GPIO socket", "GPIO fanout"),
    ("GPIO fanout", "Pi trunk"),
    ("Pi trunk", "Disconnect Pi"),
    ("Disconnect Pi", "Disconnect rear"),
    ("Disconnect rear", "Amplifier input"),
    ("Disconnect rear", "Mic branch"),
    ("Mic branch", "Mic solder row"),
    ("Amplifier input", "Amp solder row"),
]


def near(a, b, gap):
    return all(a[i] < b[i + 3] + gap and a[i + 3] > b[i] - gap for i in range(3))


def check(mode):
    parts, usb = assembly(mode)
    audio = harness(mode == "hat")
    report = {"layout": mode, "unexpected_intersections": [], "gaps_mm_within_5": {}}
    print(mode, len(parts), flush=True)
    boxes = {k: bounds(v) for k, v in parts.items()}
    for n, s in audio.items():
        gaps = {}
        bb = bounds(s)
        for k, t in parts.items():
            if (n, k) in contacts or (k, n) in contacts:
                continue
            if not near(bb, boxes[k], 5):
                continue
            distance = s.distance(t)
            if distance < 5:
                gaps[k] = round(distance, 3)
            if distance < 0.0001 and common(s, t) > 1e-6:
                report["unexpected_intersections"].append([n, k])
        # Conservative jacket bound for sampled centres within 8 mm of this envelope.
        step = max(math.dist(a, b) for a, b in itertools.pairwise(usb))
        close = [cq.Vertex.makeVertex(*p) for p in usb if near(bb, p + p, 8)]
        if close:
            lower = s.distance(cq.Compound.makeCompound(close)) - 2.5 - step / 2
            if lower < 5:
                gaps["USB jacket lower bound"] = round(lower, 3)
            if lower <= 0:
                report["unexpected_intersections"].append([n, "USB jacket"])
        parts[n] = s
        boxes[n] = bb
        print(n, gaps, flush=True)
        report["gaps_mm_within_5"][n] = gaps
    return report


if __name__ == "__main__":
    import sys

    for mode in sys.argv[1:] or ["standard", "centred", "hat"]:
        result = check(mode)
        Path("audio-check-" + mode + ".json").write_text(
            json.dumps(result, indent=2) + "\n"
        )
        assert not result["unexpected_intersections"], result
