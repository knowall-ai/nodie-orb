"""Check the three-ring trial against the assembly and purchased parts (mm)."""

import cadquery as cq

from acoustic_check import covers
from check import common, overlap
from enclosure import DUCT_Y, TILT, Y, Z, pitch, ring
from vendor import bounds, placed


def check():
    assembly = cq.Assembly.load("Nodie-B-access.step")
    bodies = {
        name.split("/")[-1]: pitch(shape.moved(loc), TILT)
        for shape, name, loc, _ in assembly
    }
    # A gasket-free trial relies on the four M4 bosses. Check a full
    # 0.7 mm wide band of material on both sides of each mating face.
    screen = placed("screen")
    for x in (-37.5, 37.5):
        for z in (-37.5, 37.5):
            covers(screen, ring((x, 14.2, z), Y, 3.0, 2.3, 0.1))
            covers(bodies["Clamp"], ring((x, 14.3, z), Y, 3.0, 2.3, 0.1))
    assert abs(screen.distance(bodies["Fascia"]) - 0.45) < 1e-4
    assert abs(bounds(bodies["Face gasket"])[4] - bounds(screen)[1]) < 1e-4
    print("Four display seats present. Nearest screen-to-fascia clearance 0.45 mm.")

    # Amazon 34 mm ID x 1 mm cross-section O-ring. Check the free-state
    # footprint on both opposing faces, not an assumed compressed profile.
    for key, z in [("Audio hatch", -45.5), ("Sleeve", -46.35)]:
        covers(bodies[key], ring((0, DUCT_Y, z), Z, 18, 17, 0.1))
    duct = bounds(bodies["Duct seal"])
    gap = duct[5] - duct[2]
    assert abs(gap - 0.75) < 1e-4
    print("Duct faces cover radii 17–18 mm. No allowance for ring movement.")
    bodies["Purchased speaker"] = placed("speaker")
    # Installed envelope only. The middle strip spans the radial clearance
    # between rim and cup. Real material compression needs a physical trial.
    origin = (0, DUCT_Y, -42)
    washer = (
        ring(origin, Z, 22.2, 17, 0.8).fuse(ring(origin, Z, 19.95, 17, 1.0)).clean()
    )
    assert washer.isValid() and len(washer.Solids()) == 1
    for name in ("Driver gasket", "Chamber gasket"):
        covers(washer, bodies.pop(name))
    covers(bodies["Audio hatch"], ring((0, DUCT_Y, -42.2), Z, 22.19, 17.01, 0.2))
    for name, body in bodies.items():
        if overlap(bounds(washer), bounds(body)):
            clash = common(washer, body)
            assert clash < 1e-4, (name, clash)
    print(
        "Single washer covers both gasket seats without intersecting the mounted parts."
    )
    print(
        "Check compression, rim contact, magnet preload and leakage on the speaker sample."
    )


if __name__ == "__main__":
    check()
