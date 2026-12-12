"""Generate a local STEP with the manufacturer solids, without vendoring their source files."""

from pathlib import Path
import zipfile
from enclosure import cq, pitch
from vendor import CACHE, FILES, placed

if __name__ == "__main__":
    d = Path("local")
    d.mkdir(exist_ok=True)
    assembly = cq.Assembly(name="B-fit-reference")
    housing = cq.importers.importStep("Nodie-B-access.step")
    assembly.add(cq.Compound.makeCompound(housing.vals()), name="Mechanical")
    for k in FILES:
        ref = placed(k)
        print(k, len(ref.Solids()), flush=True)
        assembly.add(pitch(ref), name=k)
    from mems import microphone

    board = microphone()
    print("6049", len(board.Solids()), flush=True)
    assembly.add(pitch(board), name="6049")
    from cooler import load

    for name, shape in load().items():
        assembly.add(pitch(shape), name=f"SC1148 reference {name}")
    with zipfile.ZipFile(CACHE / "pi.zip") as z:
        (d / "Raspberry-Pi-license.txt").write_bytes(z.read("LICENSE.txt"))
    name = "B-access-with-references.step"
    assembly.export(str(d / name), exportType="STEP")
