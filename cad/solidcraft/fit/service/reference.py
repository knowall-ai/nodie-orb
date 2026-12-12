"""Generate a local STEP with the manufacturer solids, without vendoring their source files."""

from pathlib import Path
import zipfile
from enclosure import cq, pitch
from vendor import CACHE, FILES, placed

if __name__ == "__main__":
    d = Path("local")
    d.mkdir(exist_ok=True)
    assembly = cq.Assembly(name="B-fit-reference")
    housing = cq.importers.importStep("Nodie-B-service.step")
    assembly.add(cq.Compound.makeCompound(housing.vals()), name="Mechanical")
    for k in FILES:
        ref = placed(k)
        print(k, len(ref.Solids()), flush=True)
        assembly.add(pitch(ref), name=k)
    with zipfile.ZipFile(CACHE / "pi.zip") as z:
        (d / "Raspberry-Pi-license.txt").write_bytes(z.read("LICENSE.txt"))
    assembly.export(str(d / "B-with-references.step"), exportType="STEP")
