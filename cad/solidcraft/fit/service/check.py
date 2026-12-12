"""Interference and installation checks for manufactured parts and bought components."""

import json, math
from itertools import combinations
from pathlib import Path
import cadquery as cq
from OCP.BRepAlgoAPI import BRepAlgoAPI_Common
from enclosure import *
from vendor import CACHE, FILES, placed, bounds
from OCP.TopTools import TopTools_ListOfShape


def overlap(a, b, eps=1e-5):
    return all(min(a[i + 3], b[i + 3]) - max(a[i], b[i]) > eps for i in range(3))


def common(a, b):
    op = BRepAlgoAPI_Common()
    la, lb = TopTools_ListOfShape(), TopTools_ListOfShape()
    la.Append(a.wrapped)
    lb.Append(b.wrapped)
    op.SetArguments(la)
    op.SetTools(lb)
    op.SetRunParallel(False)
    op.Build()
    assert op.IsDone()
    c = cq.Shape.cast(op.Shape())
    return sum(abs(s.Volume()) for s in c.Solids())


def reserves():
    put("Cooler space", block(-37.75, 30.6, -24.25, 63.5, 13.7, 42.5), "cooler")
    put("Amp terminal", block(24.9, 69.4, 4, 8, 10, 7), "amp")
    put("USB power plug", block(-33.3, 25.34, 26.2, 12, 7, 18), "lead")


def cable():
    # Arc tangent to a 5 mm lead. Sample every <0.25 mm.
    x, y, z = -27.3, 28.84, 44.2
    r = math.hypot(3.3, 30) / 2
    for i in range(201):
        t = i * math.pi / 200
        f = (1 - math.cos(t)) / 2
        yield (x + 3.3 * f, y + 30 * f, z + r * math.sin(t))
    bend = 14
    tangent = USB_Z + bend
    for i in range(1, 161):
        yield (USB_X, 58.84, z + (tangent - z) * i / 160)
    for i in range(1, 101):
        t = i * math.pi / 200
        yield (USB_X, 58.84 + bend * (1 - math.cos(t)), tangent - bend * math.sin(t))
    for i in range(1, 6):
        yield (USB_X, 58.84 + bend + (USB_END - 58.84 - bend) * i / 5, USB_Z)


def check():
    build()
    reserves()
    from mems import microphone

    parts["6049"] = microphone()
    groups["6049"] = "mic"
    boxes = {k: bounds(v) for k, v in parts.items()}
    report = {"conflicts": [], "thread_contacts": [], "tested": 0, "bought": {}}

    def probe(k, a, n, b):
        v = common(a, b)
        report["tested"] += 1
        if v > 1e-4:
            row = [k, n, round(v, 4)]
            thread = n == "screen" and k.startswith(("Screw board", "Screw display"))
            report["thread_contacts" if thread else "conflicts"].append(row)
            if not thread:
                print(row, flush=True)

    for a, b in combinations(parts, 2):
        if overlap(boxes[a], boxes[b]):
            probe(a, parts[a], b, parts[b])
    print("hardware checked", report["tested"], flush=True)
    for n in FILES:
        bbs = json.load(open(CACHE / (n + ".json")))
        # Box-level elimination first, retaining all board components.
        pairs = [
            (k, j)
            for k, b in boxes.items()
            for j, bb in enumerate(bbs)
            if overlap(b, bb) and not (k == "Cooler space" and n == "pi")
        ]
        if n == "pi":
            # The Pi and its metal casings remain within R59. Clamp ears start
            # outside Z +/-37 in this interval and the ring ends at Y17.3.
            assert all(
                24 < b[1]
                and b[4] < 44
                and max(abs(b[2]), abs(b[5])) < 32
                and math.hypot(max(abs(b[0]), abs(b[3])), max(abs(b[2]), abs(b[5])))
                < 59
                for b in bbs
            )
            # The cover ledges start at X49.2 above Z26 or below Z-32.
            # Check every protruding port through the full insertion sweep.
            assert all(b[3] < 49.2 or (-32 < b[2] and b[5] < 26) for b in bbs)
            pairs = [(k, j) for k, j in pairs if k not in ("Clamp", "Sleeve")]
        print("testing", n, len(pairs), flush=True)
        sv = placed(n).Solids()
        assert len(sv) == len(bbs)
        report["bought"][n] = {
            "solids": len(sv),
            "candidate_pairs": len(pairs),
            "sha256": FILES[n][1],
        }
        for k, j in pairs:
            assert all(abs(u - v) < 0.001 for u, v in zip(bbs[j], bounds(sv[j])))
            probe(k, parts[k], n, sv[j])
        print(n, len(pairs), flush=True)
    # Swept clearance for the rigid parts moving through the rear shell.
    # All points at y below 90.5 must fit through R51 and miss the four bosses.
    maxr = 0
    for k, v in parts.items():
        if groups[k] not in ("rear", "amp", "speaker", "cable", "mic"):
            continue
        mesh, _ = v.tessellate(0.05, 0.15)
        for x, y, z in mesh:
            if y >= 90.5 - 1e-4:
                continue
            maxr = max(maxr, math.hypot(x, z))
    report["max_rear_radius"] = round(maxr, 3)
    report["hatch_throat_radial_gap"] = round(51.9 - maxr, 3)
    report["rear_landing_desk_gap_mm"] = round(
        min(v.z for v in pitch(parts["Sleeve"]).tessellate(0.025, 0.1)[0]) - DESK_Z, 3
    )
    print("rear radius", maxr, flush=True)
    Path("validation.json").write_text(json.dumps(report, indent=2) + "\n")
    assert not report["conflicts"] and maxr < 51.2


if __name__ == "__main__":
    check()
