"""Load the four original STEP references. Keep model downloads outside git."""

from pathlib import Path
from depth import REAR_SHIFT
import zipfile, hashlib, urllib.request, json
import cadquery as cq

CACHE = Path("/tmp/ndfit")
CACHE.mkdir(exist_ok=True)
FILES = {
    "screen": (
        "https://files.waveshare.com/wiki/4-DSI-TOUCH-C/4-DSI-TOUCH-C_3d.zip",
        "8fbd9fc049e70864248af4b87fa3432308a9c953ba23cd5f3444a4c4fbd26b7d",
    ),
    "pi": (
        "https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-010083-CA-1-rpi-5%203D%20STEP%20-%20No%20Graphics%20small%20file.zip",
        "6841637b4cfa97637bf34b529bfe896f24d9634b2c40b57a156781f55d88f06f",
    ),
    "amp": (
        "https://raw.githubusercontent.com/adafruit/Adafruit_CAD_Parts/main/3006%20MAX98357/3006%20MAX98357.step",
        "bdc3c4c3dcbb7402eb73427a87efb1fe99a8b674fa7217ac56fc2315b027ec93",
    ),
    "speaker": (
        "https://raw.githubusercontent.com/adafruit/Adafruit_CAD_Parts/main/3968%20Speaker%2040mm/3968%20Speaker%2040mm.step",
        "171b0f00f335666e2da564579751df88a5433335fbae7fd2364da591588d4370",
    ),
}
MEMS = (
    "https://raw.githubusercontent.com/adafruit/Adafruit_CAD_Parts/main/6049%20I2S%20MEMS%20Microphone/6049%20I2S%20MEMS%20Microphone.step",
    "17d7d91b8570a6b23339977a5fd00869c6564865680c249838bebdea22e6578c",
)


def source(name):
    url, digest = FILES[name]
    raw = CACHE / (name + Path(url).suffix)
    if not raw.exists():
        urllib.request.urlretrieve(url, raw)
    assert hashlib.sha256(raw.read_bytes()).hexdigest() == digest, (
        "Vendor revision changed. Inspect dimensions before accepting."
    )
    cached = CACHE / (name + ".brep")
    if not cached.exists():
        if raw.suffix == ".zip":
            with zipfile.ZipFile(raw) as z:
                (entry,) = [
                    n for n in z.namelist() if n.lower().endswith((".stp", ".step"))
                ]
                raw = CACHE / (name + ".step")
                raw.write_bytes(z.read(entry))
        s = cq.Compound.makeCompound(cq.importers.importStep(str(raw)).vals())
        s.exportBrep(str(cached))
    return cq.Shape.importBrep(str(cached))


def placed(name):
    s = source(name)
    if name == "screen":
        return s.rotate((0, 0, 0), (1, 0, 0), 90).translate((0, 4.83, 0))
    if name == "pi":
        return s.rotate((0, 0, 0), (1, 0, 0), -90).translate((-38.5, 26.37, 25))
    if name == "amp":
        return s.rotate((0, 0, 0), (1, 0, 0), 90).translate((20, 82 + REAR_SHIFT, -8))
    if name == "speaker":
        return s.translate((0, 67 + REAR_SHIFT, -41))


def bounds(s):
    b = s.BoundingBox()
    return [round(n, 5) for n in (b.xmin, b.ymin, b.zmin, b.xmax, b.ymax, b.zmax)]


if __name__ == "__main__":
    for name in FILES:
        s = placed(name)
        solids = s.Solids()
        boxes = [bounds(b) for b in solids]
        print(name, len(solids), bounds(s), flush=True)
        (CACHE / (name + ".json")).write_text(json.dumps(boxes))
