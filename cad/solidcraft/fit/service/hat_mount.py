"""Build a removable AI HAT+ 2 overlay for the single Nodie enclosure."""

from pathlib import Path

import cadquery as cq

from acoustic_check import covers
from audio_fit import hat_study
from check import common
from enclosure import REAR_SHIFT, TILT, Y, pitch, ring, tube
from fasteners import cylinders
from vendor import placed


def make():
    ref = hat_study()
    stack = cq.Assembly.load("Nodie-B-access.step")
    bare = {n.split("/")[-1]: pitch(s.moved(loc), TILT) for s, n, loc, _ in stack}
    # The original diagram cut out the entire band from Y52 to Y60.
    # Prove the finished STEP surrounds that interval in a single solid.
    sleeve = bare["Sleeve"]
    assert sleeve.isValid() and len(sleeve.Solids()) == 1
    covers(sleeve, ring((0, 52, 0), Y, 71.75, 68.5, REAR_SHIFT))
    print("Continuous 3.25 mm annular band across the full extension")
    holes = [
        (a, b)
        for r, a, b in cylinders(placed("screen"))
        if r == 1.05 and (a - b).Length > 2
    ]
    pcb = ref["PCB"]
    top = pcb.BoundingBox().ymax
    mounted = cq.Assembly(name="Optional_AI_HAT_2")
    for name, solid in ref.items():
        if name != "PCIe reserve":
            mounted.add(pitch(solid), name=name)
    for i, (x, z) in enumerate((x, z) for x in (-35, 23) for z in (-27.5, 21.5)):
        pillar = ref[f"Pillar {x} {z}"]
        head = ref[f"Head {x} {z}"]
        lower = bare[f"Riser {i}"]
        old = bare[f"Screw board {i} M2.5x18"]
        shaft = tube((x, top - 35, z), 1.21, 35, Y)
        # The portion through the Pi and into the display is wholly inside
        # the same diameter shank tested on the Pi-only assembly.
        below = tube((x, top - 35, z), 1.21, 27.676 - (top - 35), Y)
        assert below.cut(old).Volume() < 1e-5
        for body in (pcb, lower, pillar):
            assert common(shaft, body) < 1e-5
        assert head.distance(shaft) < 1e-5
        assert abs(pillar.BoundingBox().ymin - 27.676) < 1e-5
        assert abs(pillar.BoundingBox().ymax - pcb.BoundingBox().ymin) < 1e-5
        for body in (ref["Sink"], ref["Header base"]):
            assert common(head, body) + common(pillar, body) < 1e-5
        posts = {
            tuple(sorted((round(a.y, 4), round(b.y, 4))))
            for a, b in holes
            if abs(a.x - x) < 0.001 and abs(a.z - z) < 0.001
        }
        [(bottom, entry)] = posts
        depth = entry - (top - 35)
        assert bottom < top - 35 < entry
        print(
            i,
            "engagement",
            round(depth, 3),
            "end clearance",
            round(top - 35 - bottom, 3),
        )
        mounted.add(pitch(shaft), name=f"M2.5x35 shank {i}")
    target = Path("AI-HAT-2-overlay.step")
    mounted.export(str(target))
    imported = cq.importers.importStep(str(target)).val().Solids()
    assert len(imported) == len(ref) - 1 + 4 and all(s.isValid() for s in imported)


if __name__ == "__main__":
    make()
