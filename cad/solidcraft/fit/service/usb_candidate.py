"""Check Neutrik's unbent end fittings against the current port and sleeve."""

import json
from hashlib import sha256
from pathlib import Path
from urllib.request import urlretrieve

import cadquery as cq

from check import common
from enclosure import REAR_SHIFT, TILT, USB_X, USB_Z, block, pitch
from vendor import CACHE, bounds

URL = "https://www.neutrik.com/media/20243/download/3D%20STP%20NAUSBC-5G-FL15.stp?v=1"
DIGEST = "e3b26716eadf0c7c0b50b40f9217f890ed459c53ac64709d368e5298e3933f3d"


def check():
    path = CACHE / "NAUSBC-5G-FL15.stp"
    if not path.exists():
        urlretrieve(URL, path)
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    cable = cq.importers.importStep(str(path)).val()
    assert cable.isValid() and len(cable.Solids()) == 1
    asm = cq.Assembly.load("Nodie-B-access.step")
    parts = {name.split("/")[-1]: pitch(s.moved(loc), TILT) for s, name, loc, _ in asm}
    # Neutrik's model has a straight jacket between Z -143.8 and -50.3.
    # Check the ends independently. Do not force the straight CAD wire through the Pi.
    pi = cable.intersect(block(-20, -20, -190, 40, 40, 46.2))
    panel = cable.intersect(block(-20, -20, -50.3, 40, 40, 51))
    # Shoulder of the plug against Pi receptacle mouth. Outer end of the
    # female connector flush at the existing hatch opening, for comparison.
    plug = pi.translate((-27.3, 28.836, 26.2 + 179.8))
    socket = panel.rotate((0, 0, 0), (1, 0, 0), -90).translate((USB_X, 94.5 + REAR_SHIFT, USB_Z))
    result = {
        "source": URL,
        "sha256": DIGEST,
        "straight_model_bounds_mm": bounds(cable),
        "panel_end_bounds_mm": bounds(socket),
        "pi_end_bounds_mm": bounds(plug),
        "panel_overlap_mm3": {
            name: round(common(socket, parts[name]), 3)
            for name in (
                "Audio hatch",
                "Speaker chamber",
                "Sleeve",
                "Clamp",
                "MEMS saddle",
            )
        },
        "plug_sleeve_overlap_mm3": round(common(plug, parts["Sleeve"]), 3),
        "plug_sleeve_distance_mm": round(plug.distance(parts["Sleeve"]), 3),
        "scope": "Current socket centre and flush front only. No jacket bend, alternate routing or power test.",
    }
    print(result, flush=True)
    Path("usb-candidate.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    check()
