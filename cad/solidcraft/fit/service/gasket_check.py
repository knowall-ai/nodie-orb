"""Check standard seal support and the three-ring trial against CAD (mm)."""

import cadquery as cq

from acoustic_check import covers
from check import common, overlap
from enclosure import DUCT_Y, FRONT_JOINT, TILT, Y, Z, block, pitch, ring
from gasket_style import GASKETS, srgb
from vendor import bounds, placed


def check_hatch(bodies):
    """Check rigid support and temporary slip film with the front still open."""
    from mems import microphone

    mic = microphone()
    shelf, shell = bodies["Audio hatch"], bodies["Sleeve"]
    # Bond the entire duct gasket to the sleeve. Only the outer 1 mm
    # overlaps the shelf all the way around its non-circular opening.
    covers(shell, ring((0, DUCT_Y, -46.35), Z, 18, 16, 0.1))
    covers(shelf, ring((0, DUCT_Y, -45.5), Z, 18, 17, 0.1))
    # The PCB port is offset 0.5 mm from the sleeve bore. Check a common
    # annular band on both sides, including the top surface of the PCB.
    for support, z in [(mic, 45.898), (shell, 47.8)]:
        covers(support, ring((0, DUCT_Y + 0.5, z), Z, 3.18, 2.91, 0.001))

    # Each strip extends through the empty front. A straight hatch insertion
    # translates along -Y, so the final position covers its full pass over
    # the strips. Foam compression and friction need physical checks.
    films = {
        "Duct": block(-19, -20, -45.55, 38, DUCT_Y + 40, 0.05),
        "Mic": block(-4, -20, 47.75, 8, DUCT_Y + 38, 0.05),
    }
    for label, strip in films.items():
        for name, part in [
            ("Sleeve", shell),
            ("Hatch", shelf),
            ("PCB", mic),
            ("Mic saddle", bodies["MEMS saddle"]),
        ]:
            assert common(strip, part) < 1e-5, (label, name)
        seal = bodies["Duct seal" if label == "Duct" else "MEMS seal"]
        height = bounds(seal)[5] - bounds(seal)[2]
        assert abs(common(strip, seal) / seal.Volume() * height - 0.05) < 1e-5
        print(
            f"{label} seal: {height:.2f} mm installed, {height - 0.05:.2f} mm with film."
        )


def check():
    assembly = cq.Assembly.load("Nodie-B-access.step")
    colors = {
        name.split("/")[-1]: color.toTuple()[:3]
        for _, name, _, color in assembly
        if color
    }
    for name in GASKETS:
        assert all(abs(a - b) < 1e-5 for a, b in zip(colors[name], srgb())), name
    bodies = {
        name.split("/")[-1]: pitch(shape.moved(loc), TILT)
        for shape, name, loc, _ in assembly
    }
    check_hatch(bodies)
    # The four M4 bosses support the display. Check a full
    # 0.7 mm wide band of material on both sides of each mating face.
    screen = placed("screen")
    for x in (-37.5, 37.5):
        for z in (-37.5, 37.5):
            covers(screen, ring((x, 14.2, z), Y, 3.0, 2.3, 0.1))
            covers(bodies["Clamp"], ring((x, 14.3, z), Y, 3.0, 2.3, 0.1))
    assert abs(screen.distance(bodies["Fascia"]) - 0.45) < 1e-4
    assert abs(bounds(screen)[1] - 0.45 - 0.55) < 1e-4
    # A continuous 1 mm annulus outside the four tab channels must bear
    # on the printed rim without changing the position of either part.
    assert set(colors) == set(GASKETS)
    assert not {"Face gasket", "Edge seal"} & bodies.keys()
    covers(bodies["Fascia"], ring((0, FRONT_JOINT - 0.1, 0), Y, 69.85, 68.85, 0.1))
    covers(bodies["Sleeve"], ring((0, FRONT_JOINT, 0), Y, 69.85, 68.85, 0.1))
    assert common(bodies["Fascia"], bodies["Sleeve"]) < 1e-4
    print("Continuous fascia contact at the sleeve rim with no solid overlap.")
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
