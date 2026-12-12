"""Generate a local STEP with the manufacturer solids, without vendoring their source files."""

from pathlib import Path
import zipfile
import argparse
from enclosure import cq, pitch
from vendor import CACHE, FILES, placed

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--access", action="store_true")
    access = parser.parse_args().access
    edition = "access" if access else "service"
    d = Path("local")
    d.mkdir(exist_ok=True)
    assembly = cq.Assembly(name="B-fit-reference")
    housing = cq.importers.importStep(f"Nodie-B-{edition}.step")
    assembly.add(cq.Compound.makeCompound(housing.vals()), name="Mechanical")
    for k in FILES:
        ref = placed(k)
        print(k, len(ref.Solids()), flush=True)
        assembly.add(pitch(ref), name=k)
    if access:
        from mems import microphone

        board = microphone()
        print("6049", len(board.Solids()), flush=True)
        assembly.add(pitch(board), name="6049")
    with zipfile.ZipFile(CACHE / "pi.zip") as z:
        (d / "Raspberry-Pi-license.txt").write_bytes(z.read("LICENSE.txt"))
    name = "B-access-with-references.step" if access else "B-with-references.step"
    assembly.export(str(d / name), exportType="STEP")
