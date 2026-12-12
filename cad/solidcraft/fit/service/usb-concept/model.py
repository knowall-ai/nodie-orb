"""Direct flange attachment study in millimetres. Run from this directory."""

import json
import sys
from itertools import combinations
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import enclosure as e
from check import common, overlap
from enclosure import block, parts, put, tube
from scene import mesh
from vendor import bounds

X0, Z0 = -24, -1.5
SEAT, FACE = 90.5, 94.5
PITCH = 17.1  # Photo estimate, not a measured dimension
HEAD_D = 6.0
BODY_D = 3.0
BORE_D = 3.3
LENGTH = 7.0  # Hypothetical overall length including the head
PITCHES = (17.0, PITCH, 18.0, 19.0)
WIDTH = 14.0


def rounded(x, y, z, w, depth, h, r):
    return (
        cq.Workplane(obj=block(x - w / 2, y, z - h / 2, w, depth, h))
        .edges("|Y")
        .fillet(r)
        .val()
    )


def screw(x):
    # Assume a 90 degree included angle with a simplified cross recess.
    height = (HEAD_D - BODY_D) / 2
    shank = tube((x, FACE - LENGTH, Z0), BODY_D / 2, LENGTH - height)
    head = cq.Solid.makeCone(
        BODY_D / 2, HEAD_D / 2, height, (x, FACE - height, Z0), e.Y
    )
    return shank.fuse(head).cut(
        block(x - 1.6, FACE - 0.75, Z0 - 0.35, 3.2, 0.85, 0.7),
        block(x - 0.35, FACE - 0.75, Z0 - 1.6, 0.7, 0.85, 3.2),
    )


def slot(x):
    # Half a millimetre either side of the nominal 18 mm pattern.
    # The crown of the countersink is tangent to the screw cone.
    bore = BORE_D / 2
    y = FACE - (HEAD_D / 2 - bore)
    lower = (
        cq.Workplane("XZ", origin=(x, y, Z0))
        .slot2D(1 + BORE_D, BORE_D)
        .extrude(y - SEAT + 0.1)
        .val()
    )
    upper = (
        cq.Workplane("XZ", origin=(x, y, Z0))
        .slot2D(1 + BORE_D, BORE_D)
        .workplane(offset=-(FACE + 0.1 - y))
        .slot2D(1 + HEAD_D + 0.2, HEAD_D + 0.2)
        .loft(ruled=True)
        .val()
    )
    return lower.fuse(upper)


def mount(cap):
    # The 16 x 10 straight opening admits the shoulder alone.
    # The overlapping screw slots are an intentional part of this diagnostic.
    cap = cap.cut(rounded(X0, 90, Z0, 16, 6, 10, 2.2))
    housing = (
        rounded(X0, 86.5, Z0, 26, 4, 9.5, 3)
        .fuse(rounded(X0, 73.5, Z0, 13, 13, 8, 2))
        .cut(rounded(X0, 81, Z0, 9.1, 10, 3.7, 1.78))
    )
    for side in (-1, 1):
        x = X0 + side * PITCH / 2
        housing = housing.cut(tube((x, 86, Z0), 1.6, 5))
        put(f"Screw entry {side}", screw(x), "mount")
        cap = cap.cut(slot(X0 + side * 9))
    put("Socket", housing, "cable")
    put(
        "Liner",
        rounded(X0, 81.5, Z0, 9, 9, 3.6, 1.76).cut(
            rounded(X0, 81, Z0, 8.34, 10, 2.56, 1.27)
        ),
        "cable",
    )
    put("Tongue", rounded(X0, 81.6, Z0, 6.5, 8.2, 0.7, 0.32), "cable")
    return cap.clean()


def verify():
    cap = parts["Audio hatch"]
    plug = rounded(X0, SEAT, Z0, WIDTH, 18, 8, 1.8)
    assert common(plug, cap) < 1e-5
    trials = []
    for pitch in PITCHES:
        # Each sample represents a socket with that pitch. Only the
        # illustrated pitch is exported to the assembly.
        screws = [screw(X0 + s * pitch / 2) for s in (-1, 1)]
        assert all(common(s, cap) < 1e-5 for s in screws)
        vols = [common(s, plug) for s in screws]
        assert min(vols) > 0
        assert abs(vols[0] - vols[1]) < 1e-4
        trials.append(
            {
                "pitch_mm": pitch,
                "head_gap_mm": round(pitch - HEAD_D, 2),
                "shroud_overlap_per_side_mm": round((WIDTH + HEAD_D - pitch) / 2, 2),
                "shroud_overlap_total_mm3": round(sum(vols), 3),
                "screw_to_hatch_overlap_mm3": 0,
            }
        )
    # A narrower cylindrical/rectangular nose with a step back to the
    # normal shoulder above the screw heads is a theoretical alternative.
    nose = rounded(X0, SEAT, Z0, 10, 4.5, 6, 1.6)
    shoulder = rounded(X0, SEAT + 4.5, Z0, WIDTH, 13.5, 8, 1.8)
    stepped = nose.fuse(shoulder)
    assert common(cap, stepped) < 1e-5
    gaps = [stepped.distance(screw(X0 + s * p / 2)) for p in PITCHES for s in (-1, 1)]
    assert min(gaps) > 0.49
    return {
        "selected_pitch_mm": PITCH,
        "shroud_mm": [WIDTH, 8],
        "head_diameter_mm": HEAD_D,
        "head_included_angle_deg": 90,
        "access_depth_mm": FACE - SEAT,
        "nominal_shank_reach_in_flange_mm": LENGTH - (FACE - SEAT),
        "opening_mm": [16, 10],
        "trials": trials,
        "hypothetical_stepped_plug": {
            "nose_mm": [10, 6, 4.5],
            "minimum_gap_to_screws_mm": round(min(gaps), 3),
        },
        "verdict": "Blocked with a 14 x 8 mm shoulder. The assumed narrow nose clears the screws. Seat strength not verified.",
    }


def main():
    e.shell()
    original = e.power
    try:
        e.power = mount
        e.rear()
    finally:
        e.power = original
    summary = verify()
    local = [k for k in parts if e.groups[k] in ("mount", "cable")]
    tests = 0
    for a, b in combinations(parts, 2):
        if a not in local and b not in local and "Audio hatch" not in (a, b):
            continue
        if not overlap(bounds(parts[a]), bounds(parts[b])):
            continue
        tests += 1
        v = common(parts[a], parts[b])
        assert v < 1e-4, (a, b, v)
    summary.update(
        checked_pairs_without_external_plug=tests,
        socket_to_chamber_mm=round(
            parts["Socket"].distance(parts["Speaker chamber"]), 3
        ),
    )
    assembly = cq.Assembly(name="Nodie_C_direct_mount_study")
    for name in [*local, "Audio hatch"]:
        color = (0.22, 0.27, 0.32)
        if name.startswith("Screw"):
            color = (0.13, 0.14, 0.16)
        if name == "Liner":
            color = (0.76, 0.8, 0.85)
        if name == "Socket":
            color = (0.09, 0.1, 0.12)
        assembly.add(parts[name], name=name, color=cq.Color(*color))
    assembly.export("hatch.step")
    path = Path("hatch.step")
    path.write_text(
        "".join(line.rstrip() + "\n" for line in path.read_text().splitlines())
    )
    checked = cq.Assembly.load("hatch.step")
    assert all(obj.isValid() for obj, _, _, _ in checked)
    summary["step_solids"] = sum(len(obj.Solids()) for obj, _, _, _ in checked)
    Path("check.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(summary, flush=True)
    Path("local").mkdir(exist_ok=True)
    Path("local/scene.json").write_text(
        json.dumps(
            {
                name: mesh(obj)
                for name, obj in parts.items()
                if e.groups[name] in ("cable", "mount", "rear", "speaker", "mic", "amp")
            }
        )
    )


if __name__ == "__main__":
    main()
