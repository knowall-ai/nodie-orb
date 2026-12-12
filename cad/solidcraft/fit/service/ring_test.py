"""Four stock O-rings. Make a reversible fit study, leaving production files alone."""

from pathlib import Path

import cadquery as cq
import trimesh

from acoustic_check import covers
from check import common, overlap
from enclosure import DUCT_Y, OR, REAR_SHIFT, TILT, X, Z, block, pitch, ring, tube
from mems import microphone
from vendor import bounds, placed

OUT = Path("ring-test")


def annulus(y, z, inner, outer, height):
    return ring((0, y, z), Z, outer, inner, height)


def speaker_seats(hatch):
    # Separate tracks with a 0.55 mm web. The chamber ring stretches
    # slightly onto the 41.2 mm guide. Preserve the cup mounting stops.
    land = annulus(DUCT_Y, -43.9, 21.8, 23.8, 1.9)
    return (
        hatch.fuse(land)
        .cut(
            annulus(DUCT_Y, -42.8, 17.65, 20.05, 1),
            annulus(DUCT_Y, -43, 20.6, 22.95, 1.2),
        )
        .clean()
    )


def duct_seat():
    # Leave 0.20 mm rigid clearance under the hatch. The extension at the
    # front of the existing flat supports the full outside of the groove.
    return (
        annulus(DUCT_Y, -47.5, 16, 19, 1.8)
        .cut(annulus(DUCT_Y, -46.3, 16.8, 18.2, 0.7))
        .clean()
    )


def mic_seat():
    # Centre the short throat over the actual MEMS port, 0.5 mm off the
    # sleeve bore axis. Preserve the original external opening.
    return (
        annulus(DUCT_Y + 0.5, 46.1, 1.25, 3.75, 1.7)
        .intersect(block(-3.65, 63 + REAR_SHIFT, 46, 7.3, 9, 2))
        .cut(annulus(DUCT_Y + 0.5, 46, 1.8, 3.2, 0.8))
        .clean()
    )


def revised_parts(parts):
    hatch = speaker_seats(parts["Audio hatch"])
    # Remove the underlying material below the new groove floor as well.
    sleeve = (
        parts["Sleeve"]
        .fuse(duct_seat(), mic_seat())
        .cut(annulus(DUCT_Y, -46.3, 16.8, 18.2, 0.7))
        .clean()
    )
    return hatch, sleeve


def check(parts, hatch, sleeve):
    speaker, mic = placed("speaker"), microphone()
    # Check continuous opposed bearing bands. These are ideal contact lines
    # with a small width, not assumptions about elastomer deformation.
    for shape, y, z, radius in [
        (hatch, DUCT_Y, -42.9, 19),
        (speaker, DUCT_Y, -41, 19),
        (hatch, DUCT_Y, -43.1, 21.5),
        (parts["Speaker chamber"], DUCT_Y, -41.2, 21.5),
        (hatch, DUCT_Y, -45.5, 17.5),
        (sleeve, DUCT_Y, -46.4, 17.5),
        (sleeve, DUCT_Y + 0.5, 46.8, 2.5),
        (mic, DUCT_Y + 0.5, 45.74, 2.5),
    ]:
        covers(shape, annulus(y, z, radius - 0.1, radius + 0.1, 0.1))
    # Continuous divider and outer and inner shoulders. Test the full sweep
    # of each groove for obstructions in the nominal seating depth.
    covers(hatch, annulus(DUCT_Y, -42.75, 20.06, 20.59, 0.74))
    for part, y, z, ri, ro, depth in [
        (hatch, DUCT_Y, -42.8, 17.65, 20.05, 0.8),
        (hatch, DUCT_Y, -43, 20.6, 22.95, 1.0),
        (sleeve, DUCT_Y, -46.3, 16.8, 18.2, 0.6),
        (sleeve, DUCT_Y + 0.5, 46.1, 1.8, 3.2, 0.7),
    ]:
        assert common(part, annulus(y, z, ri, ro, depth)) < 1e-4
        for r in [ri - 0.2, ro + 0.2]:
            covers(part, annulus(y, z, r - 0.1, r + 0.1, depth))
    assert common(sleeve, tube((0, DUCT_Y + 0.5, 46), 1.25, 2, Z)) < 1e-4
    # The existing rings are replaced and the standard display and seam rings
    # omitted. Test the modified solids in their installed positions.
    removed = {
        "Driver gasket",
        "Duct seal",
        "MEMS seal",
        "Chamber gasket",
        "Face gasket",
        "Edge seal",
        "Sleeve",
        "Audio hatch",
    }
    others = {k: v for k, v in parts.items() if k not in removed}
    others.update(speaker=speaker, microphone=mic, amp=placed("amp"))
    for name, solid in [("Trial hatch", hatch), ("Trial sleeve", sleeve)]:
        assert solid.isValid() and len(solid.Solids()) == 1
        for other, body in others.items():
            if overlap(bounds(solid), bounds(body)):
                volume = common(solid, body)
                assert volume < 1e-4, (name, other, volume)
        others[name] = solid
    for name, a, b in [
        ("Duct to shelf", duct_seat(), hatch),
        ("Mic seat to PCB", mic_seat(), mic),
        ("Driver floor", hatch, speaker),
    ]:
        print(name, round(a.distance(b), 3), flush=True)


def save_sample(name, part):
    part = part.clean()
    assert part.isValid() and len(part.Solids()) == 1, name
    part = part.translate((0, 0, -part.BoundingBox().zmin))
    path = OUT / f"{name}.stl"
    part.exportStl(str(path), tolerance=0.015, angularTolerance=0.09, relative=False)
    mesh = trimesh.load_mesh(path)
    assert mesh.is_volume and mesh.body_count == 1, name
    print(name, mesh.extents.round(3), flush=True)


def make():
    OUT.mkdir(exist_ok=True)
    asm = cq.Assembly.load("Nodie-B-access.step")
    parts = {
        n.split("/")[-1]: pitch(shape.moved(loc), TILT) for shape, n, loc, _ in asm
    }
    hatch, sleeve = revised_parts(parts)
    check(parts, hatch, sleeve)
    # Same cut as the standard speaker sample, hatch exterior on the bed.
    sample = hatch.intersect(block(-31, 43 + REAR_SHIFT, -46, 62, 52, 33)).clean()
    save_sample("Speaker-seat", sample.rotate(OR, X, -90))
    save_sample("Duct-seat", duct_seat())
    save_sample("Mic-seat", mic_seat().rotate(OR, X, 180))
    # Full modified parts for local inspection. Exclude all vendor geometry.
    review = cq.Assembly(name="Ring_seats_review")
    for name, shape in (
        ("Hatch", hatch),
        ("Sleeve", sleeve),
        ("Cup", parts["Speaker chamber"]),
    ):
        review.add(pitch(shape), name=name)
    path = OUT / "Ring-seats.step"
    path.parent.mkdir(exist_ok=True)
    review.export(str(path))
    # Use the parent assembly revision timestamp for the derived STEP.
    parent = Path("Nodie-B-access.step").read_bytes().split(b"FILE_NAME(", 1)[1]
    stamp = parent.split(b"'")[3]
    generated = path.read_bytes()
    current = generated.split(b"FILE_NAME(", 1)[1].split(b"'")[3]
    path.write_bytes(generated.replace(current, stamp, 1))
    assert len(cq.importers.importStep(str(path)).val().Solids()) == 3


if __name__ == "__main__":
    make()
