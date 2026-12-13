"""Check sloped interfaces, translated parts and loss of preload in Nodie-A.step."""

import json
from math import cos, radians, sin

import cadquery as cq
from design import (
    CUP_INSET,
    DUCT_DEG,
    GAP,
    HERE,
    LIP,
    MIC_DEG,
    PLAY,
    D,
    duct,
    mic,
    washer,
)

from acoustic_check import covers
from audio_harness import harness
from check import common
from enclosure import (
    CUP_INNER,
    CUP_OUTER,
    NZ,
    REAR_SHIFT,
    TILT,
    Z,
    block,
    flat_cup,
    pitch,
    ring,
    tube,
)
from mems import microphone
from vendor import placed


def clear(a, b):
    v = common(a, b)
    assert v < 1e-4, v


def bearing(part, face, side, inner, outer):
    # Probe a continuous band in the material immediately behind the face.
    offset = lambda y: face(y) + 0.1 * side
    band = washer(outer, inner, *([offset, face] if side < 0 else [face, offset]))
    missing = sum(abs(s.Volume()) for s in band.cut(part).Solids())
    assert missing < 1e-4, missing


def preload(deg):
    a = radians(deg)
    free = 1.0  # perpendicular to the seal, including adhesive
    gap = GAP * cos(a)
    stroke = (free - gap) / sin(a)
    return {
        "angle_deg": deg,
        "free_mm": free,
        "seated_normal_gap_mm": round(gap, 3),
        "squeeze_pct": round(100 * (1 - gap / free), 2),
        "last_contact_travel_mm": round(stroke, 3),
        "potential_scrub_mm": round(stroke * cos(a), 3),
        "squeeze_pct_for_plus_minus_0.20_mm_gap": [
            round(100 * (1 - (gap + delta) / free), 2) for delta in (0.2, -0.2)
        ],
    }


def check_cup(parts):
    cup = parts["Speaker chamber"]
    # Check the complete wall and roof after sealing the speaker wires.
    shell = tube((0, D - REAR_SHIFT, -11), CUP_OUTER, 30.2, NZ).cut(
        tube((0, D - REAR_SHIFT, -14), CUP_INNER, 28, NZ)
    )
    covers(
        cup.fuse(parts["Wire seal"]),
        flat_cup(shell, CUP_INSET).translate((0, REAR_SHIFT, 0)),
    )
    covers(cup, ring((0, D, -41.2), Z, CUP_OUTER - 0.01, CUP_INNER + 0.01, 0.2))
    covers(cup, block(-8, D - 15.5, -28, 16, 1.6, 12))
    clear(cup, parts["Chamber gasket"])
    clear(cup, parts["Audio hatch"])
    clear(cup, harness(True)["Speaker pair"])
    driver = placed("speaker")
    clear(cup, driver)
    original = next(
        pitch(s.moved(loc), TILT)
        for s, name, loc, _ in cq.Assembly.load(
            str(HERE.parents[1] / "Nodie-B-access.step")
        )
        if name.split("/")[-1] == "Speaker chamber"
    )
    added = cup.cut(original)
    assert added.Volume() > 0
    gap = driver.distance(added)
    assert gap > 1.0, gap
    nearest = driver.distance(cup)
    assert nearest >= driver.distance(original) - 0.001
    return {
        "flat_inset_mm": CUP_INSET,
        "flat_wall_mm": 1.6,
        "driver_to_added_wall_mm": round(gap, 3),
        "driver_to_chamber_minimum_mm": round(nearest, 3),
    }


def main():
    p = {
        n.split("/")[-1]: pitch(s.moved(loc), TILT)
        for s, n, loc, _ in cq.Assembly.load(str(HERE / "Nodie-A.step"))
    }
    aperture = p["Sleeve"]
    floor = aperture.intersect(block(-24, 49, -51, 48, 56, 11))
    ceiling = aperture.intersect(block(-10, 65, 43, 20, 40, 9))
    shelf = p["Audio hatch"].intersect(block(-23, 49, -48, 46, 49.5, 6.1))
    board, wedge = microphone(), p["Mic wedge"]
    screws = [shape for name, shape in p.items() if name.startswith("Screw mems")]
    assert len(screws) == 2

    bearing(floor, duct, -1, 17.01, 17.99)
    bearing(shelf, lambda y: duct(y) + GAP, 1, 17.01, 17.99)
    bearing(ceiling, mic, 1, 2.51, 3.59)
    bearing(wedge, lambda y: mic(y) - GAP, -1, 2.51, 3.59)
    print("Continuous bearing bands passed", flush=True)
    clear(floor, p["Duct seal"])
    clear(wedge, p["MEMS seal"])
    bearing(floor, lambda y: duct(y) + LIP, -1, 18.16, 18.99)
    for sign in (-1, 1):
        for part, r, z in [(wedge, 4.1, lambda y: mic(y) - GAP), (floor, 18.55, duct)]:
            y = D + sign * r
            witness = tube((0, y, z(y) + 0.02), 0.08, LIP - 0.04, Z)
            assert abs(common(part, witness) - witness.Volume()) < 1e-6
    clear(wedge, board)
    # Thin witness band just below the solder mask, between the two vias.
    band = ring((0, D, 45.900), Z, 3.3, 2.65, 0.001)
    assert abs(common(board, band) - band.Volume()) < 1e-7
    for screw in screws:
        clear(wedge, screw)
    air = tube((0, D, -48.49), 15.99, 6.6, Z)
    for shape in (floor, shelf, p["Duct seal"]):
        clear(shape, air)
    inlet = tube((0, D, 46), 2.29, 23, Z)
    for shape in (wedge, p["MEMS seal"], aperture):
        clear(shape, inlet)
    print("Ports clear", flush=True)
    # The external foam faces travel *with* the foam. Use the free (1 mm)
    # envelope once beyond predicted contact, installed shape inside that stroke.
    tests = [
        (floor, shelf, p["Duct seal"], DUCT_DEG),
        (ceiling, wedge, p["MEMS seal"], MIC_DEG),
    ]
    distances = [
        0,
        0.25,
        0.5,
        1,
        1.5,
        2,
        3,
        4,
        4.25,
        5,
        6,
        8,
        10,
        15,
        20,
        25,
        30,
        40,
        50,
    ]
    for d in distances:
        print("Rearwards offset", d, flush=True)
        shift = (0, d, 0)
        for fixed, moving, seal, angle in tests:
            clear(fixed, moving.translate(shift))
            if d >= preload(angle)["last_contact_travel_mm"]:
                seal = seal.translate((0, 0, 1 / cos(radians(angle)) - GAP))
            if fixed is floor:
                clear(seal, moving.translate(shift))
            else:
                clear(fixed, seal.translate(shift))
        for screw in screws:
            clear(ceiling, screw.translate(shift))

    report = {
        "source": "Nodie-A.step",
        "speaker_chamber": check_cup(p),
        "loaded_solids": len(p),
        "pocket_vertical_depth_mm": LIP,
        "pocket_radial_play_mm": PLAY,
        "vertical_clearance_above_rim_mm": round(GAP - LIP, 3),
        "bearing_radial_bands_mm": {
            "duct": [17.01, 17.99],
            "mic": [2.51, 3.59],
            "pcb": [2.65, 3.3],
        },
        "air_probe_diameters_mm": {"duct": 31.98, "mic": 4.58},
        "withdrawal_stations_mm": distances,
        "local_intersections_above_0.0001_mm3": [],
        "duct": preload(DUCT_DEG),
        "mic": preload(MIC_DEG),
    }
    (HERE / "checks.json").write_text(json.dumps(report, indent=2) + "\n")
    print(report)


if __name__ == "__main__":
    main()
