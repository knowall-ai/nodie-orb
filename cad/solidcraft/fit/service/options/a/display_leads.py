"""Display cable envelopes for the Pi build, in unpitched service coordinates (mm)."""

import json
from pathlib import Path

import cadquery as cq
from cadquery.occ_impl.shapes import loft
from socket_fit import zones

from enclosure import pitch
from scene import mesh
from vendor import CACHE

HERE = Path(__file__).resolve().parent
V = cq.Vector
RIBBON = "22-pin DSI"
POWER = "Display 5 V"
GROUND = "Display GND"


def path(points):
    return cq.Edge.makeSpline([V(*p) for p in points])


def ribbon():
    # Socket centres from the Waveshare and Pi STEP. Return the excess
    # behind the screen before going around the SD side of the Pi.
    def loop(x):
        return path(
            [
                (-28.01, 7.15, -1.685),
                (-32, 7.5, -1.685),
                (-39, 10.8, -1.685),
                (-43.5, 11, -1.685),
                (-46.5, 14, -1.685),
                (-43.5, 17, -1.685),
                (-35, 17, -1),
                (x, 17, 1),
                (x + 3, 20, 2),
                (x, 23, 3),
                (-35, 23, 6),
                (-44, 23, 8),
                (-49, 25, 9),
                (-51, 30, 8),
                (-51, 43, 6),
                (-49, 50, 5.5),
                (-44, 52.5, 5.5),
                (-35, 52.5, 5.5),
                (-29, 52.5, 6.4),
                (-12, 52.5, 14),
                (4.5, 52.5, 16.5),
                (9, 51, 16.5),
                (10.5, 46.5, 16.5),
                (10.5, 39, 16.5),
                (10.5, 31.656, 16.5),
            ]
        )

    x = -17
    for _ in range(6):
        route = loop(x)
        x += (200 - route.Length()) / 2
    print("FFC centreline", route.Length(), x, flush=True)
    assert abs(route.Length() - 200) < 0.02
    # Loft cross-sections at equal arc length. This reserves space for
    # a ribbon and does not solve flex deformation or contact insertion.
    sections = []
    for i in range(161):
        p = route.positionAt(i / 160)
        normal = route.tangentAt(i / 160).cross(V(0, 0, 1)).normalized()
        sections.append(
            cq.Wire.makePolygon(
                [
                    p + V(0, 0, z) + normal * y
                    for z, y in [
                        (-5.75, -0.15),
                        (5.75, -0.15),
                        (5.75, 0.15),
                        (-5.75, 0.15),
                    ]
                ],
                close=True,
            )
        )
    return loft(sections, cap=True, compat=False)


def wire(hat, ground):
    # GPIO physical pins 2 and 6. Opposite tail orientations on the two builds.
    x = -25.05 if ground else -30.13
    offset = 1 if ground else -1
    z = -18 + offset * 0.85
    edge = -43 + offset * 1.4
    pts = [
        (-28.1, 7.6, z),
        (-32, 8, z),
        (-39, 11, z),
        (-43.5, 12.5, z),
        (-45, 16, z),
        (edge, 23, z),
    ]
    if hat:
        pts.extend(
            [
                (edge, 33, z),
                (edge, 47, z),
                (edge + 3, 53, z + 3),
                (x - 5, 55.1, z + 4),
                (x, 55.1, z + 2),
                (x, 55.1, -20),
            ]
        )
    else:
        pts.extend(
            [
                (edge, 31, z - 5),
                (edge, 36 - offset, -33 + offset),
                (edge + 3, 40 - offset, -39 + offset),
                (x - 5, 41 - offset * 1.6, -40),
                (x, 42 - offset, -38),
                (x, 42.65, -35),
            ]
        )
    route = path(pts)
    ring = cq.Wire.makeCircle(0.65, route.startPoint(), route.tangentAt(0))
    print("Lead", x, route.Length(), flush=True)
    return cq.Solid.sweep(ring, [], cq.Wire.assembleEdges([route]), True, True)


def main():
    strip = ribbon()
    for hat, key in [(False, "pi"), (True, "hat")]:
        bodies = {RIBBON: strip, POWER: wire(hat, False), GROUND: wire(hat, True)}
        assembly = cq.Assembly(name="Display " + key)
        for name, solid in bodies.items():
            print(name, solid.isValid(), solid.Volume(), flush=True)
            assert solid.isValid() and solid.Volume() > 0
            assembly.add(
                pitch(solid),
                name=name,
                color=cq.Color({RIBBON: "cyan", POWER: "red", GROUND: "white"}[name]),
            )
        filename = "display-" + key
        step = HERE / (filename + ".step")
        assembly.export(str(step))
        step.write_text(
            "".join(line.rstrip() + "\n" for line in step.read_text().splitlines())
        )
        loaded = cq.Assembly.load(str(step)).toCompound()
        assert loaded.isValid() and len(loaded.Solids()) == 3
        bodies.update(
            {
                k: v
                for k, v in zones(hat).items()
                if k in ("GPIO socket", "tails and insulation")
            }
        )
        (CACHE / "option-a" / (filename + ".json")).write_text(
            json.dumps({n: mesh(s) for n, s in bodies.items()})
        )


if __name__ == "__main__":
    main()
