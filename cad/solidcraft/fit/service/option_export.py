"""Export one review assembly. Run design.py in the service directory."""

import json
from pathlib import Path

import cadquery as cq

from enclosure import pitch
from gasket_style import GASKETS, srgb
from scene import mesh
from vendor import CACHE


def is_seal(name):
    return (
        name in GASKETS
        or name.lower().endswith((" seal", " gasket"))
        and name != "Wire seal"
    )


def mechanical(parts, path, title):
    """Input solids use the untilted mechanical frame, in millimetres."""
    path.parent.mkdir(parents=True, exist_ok=True)
    assembly = cq.Assembly(name=title)
    red = cq.Color(*srgb())
    for name, shape in parts.items():
        assert shape.isValid() and len(shape.Solids()) == 1 and shape.Volume() > 0, name
        assembly.add(pitch(shape), name=name, color=red if is_seal(name) else None)

    assembly.export(str(path), exportType="STEP")
    print(f"{path} exported with {len(parts)} parts", flush=True)
    loaded = cq.Assembly.load(str(path))
    check = {n.split("/")[-1]: s for s, n, loc, c in loaded}
    assert set(check) == set(parts)
    for name, shape in check.items():
        assert shape.isValid() and len(shape.Solids()) == 1, name
        assert abs(parts[name].Volume() - shape.Volume()) < max(
            0.02, 1e-5 * shape.Volume()
        ), name
    print(f"{len(parts)} named solids re-imported, volumes checked.", flush=True)


def save(parts, option):
    out = Path("options") / option
    mechanical(
        parts, out / f"Nodie-{option.upper()}.step", "Nodie_option_" + option.upper()
    )
    snapshots(parts, option)


def snapshots(parts, option):
    # Use just the catalogue of names from the baseline mesh cache for grouping.
    # Every mechanical mesh below is tessellated from the proposed geometry.
    base = json.loads((CACHE / "access/assembly.json").read_text())["objects"]
    scene = {
        k: base[k] for k in ("Amp terminal", "6049", "Cooler space", "USB power plug")
    }
    for name, shape in parts.items():
        scene[name] = [base[name][0] if name in base else "rear", *mesh(shape)]
    cache = CACHE / ("option-" + option)
    cache.mkdir(exist_ok=True)
    for filename in (
        "purchased.json",
        "cooler.json",
        "hat-visual.json",
        "preview-lead.json",
    ):
        link = cache / filename
        if not link.is_symlink():
            link.symlink_to(CACHE / "access" / filename)
    (cache / "assembly.json").write_text(
        json.dumps({"objects": scene}, separators=(",", ":"))
    )
