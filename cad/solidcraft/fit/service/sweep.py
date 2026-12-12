"""Conservative axial extraction checks in the screen frame. Remove feet and fasteners first."""

import json
from itertools import combinations
from pathlib import Path

import cadquery as cq
import numpy as np

from check import common
from enclosure import (
    REAR_SHIFT,
    RIM_RADIUS,
    RIM_SLOT,
    SIDE_SEAT,
    TILT,
    block,
    pitch,
    polar,
    rotate,
    tube,
)
from vendor import CACHE, FILES


def sweep(folder=CACHE / "access", output="access-sweep-check.json"):
    objects = json.loads((folder / "assembly.json").read_text())["objects"]
    for k, (v, t) in json.loads((folder / "purchased.json").read_text()).items():
        if k in ("Voice ring", "Active pixels", "Progress arc"):
            continue
        objects[k] = [k if k in ("amp", "speaker") else "front", v, t]
    # Require component pairs to have disjoint supplier bounding boxes.
    boxes = {
        k: np.array(json.loads((CACHE / (k + ".json")).read_text())) for k in FILES
    }
    for a, b in combinations(boxes, 2):
        p, q = boxes[a][:, None, :], boxes[b][None, :, :]
        assert not np.any(
            np.all((p[:, :, :3] < q[:, :, 3:]) & (p[:, :, 3:] > q[:, :, :3]), axis=2)
        ), (a, b)
    # Bound the entire insertion corridor, including the four open grooves.
    # The side lands start at Y19 and extend outwards from their flat faces.
    opening = tube((0, 12.48, 0), 67, 33)
    for a in (0, 90, 180, 270):
        opening = opening.fuse(tube(polar(RIM_RADIUS, 12.48, a), RIM_SLOT, 6.92))
        opening = opening.cut(rotate(block(SIDE_SEAT, 19, -5, 6, 27, 10), 45 + a))
    gate = block(-75, 12.48, -75, 150, 33, 150).cut(opening)
    asm = cq.Assembly.load("Nodie-B-access.step")
    moved = {name.split("/")[-1]: pitch(s.moved(loc), TILT) for s, name, loc, _ in asm}
    issues = []
    checks = {}
    for k, (group, v, t) in objects.items():
        if k.startswith(("Screw hatch", "Screw side")) or group in (
            "case",
            "feet",
            "cover",
        ):
            continue
        v = np.asarray(v)
        p = v[np.asarray(t)]
        r = np.linalg.norm(p[:, :, [0, 2]], axis=2)
        if group in ("rear", "amp", "mic", "cable", "speaker"):
            # Cap flange and external screws stay outside the boss plane.
            moving = p[:, :, 1].min(axis=1) < 90.4999 + REAR_SHIFT
            if not moving.any():
                continue
            f = p[moving]
            radius = r[moving].max()
            if (
                radius > 51.9
                or f[:, :, 2].min() < -46.2501
                or f[:, :, 2].max() > 47.8001
            ):
                issues.append([k, "throat or duct", float(radius)])
            for x in (-37, 37):
                for z in (-24, 24):
                    # A boss starts at |Z|=19. Its radial web extends outwards
                    # from |Z| >19, so triangles wholly inboard cannot hit it.
                    if (f[:, :, 2] * np.sign(z)).max() < abs(z) - 5:
                        continue
                    length = np.hypot(x, z)
                    u = (f[:, :, 0] * x + f[:, :, 2] * z) / length
                    w = (f[:, :, 2] * x - f[:, :, 0] * z) / length
                    hits = (
                        ((f[:, :, 0] * np.sign(x)).max(axis=1) > 32)
                        & (u.max(axis=1) > length - 5)
                        & (w.min(axis=1) < 5)
                        & (w.max(axis=1) > -5)
                    )
                    if hits.any():
                        issues.append([k, "boss", x, z, int(hits.sum())])
            checks[k] = round(float(radius), 3)
        else:
            moving = p[:, :, 1].max(axis=1) > 12.4801
            if not moving.any():
                continue
            radius = r[moving].max()
            # Small items stay within the uninterrupted central cylinder.
            if p[:, :, 1].max() > 45 or (
                radius > SIDE_SEAT and (k not in moved or common(moved[k], gate) > 1e-5)
            ):
                issues.append([k, "front", float(radius)])
            checks[k] = round(float(radius), 3)
    print(issues)
    assert not issues
    Path(output).write_text(
        json.dumps(
            dict(
                projection_conflicts=issues,
                disjoint_supplier_pairs=6,
                limiting_zone_radius_mm=checks,
            ),
            indent=2,
        )
        + "\n"
    )


if __name__ == "__main__":
    sweep()
