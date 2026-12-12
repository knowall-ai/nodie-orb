"""Generate a local STEP with the manufacturer solids, without vendoring their source files."""

import argparse
import zipfile
from pathlib import Path

from enclosure import REAR_SHIFT, cq, pitch
from vendor import CACHE, FILES, placed

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--audio", action="store_true", help="Include estimated audio wiring volumes"
    )
    args = parser.parse_args()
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
    if args.audio:
        from audio_harness import harness
        from enclosure import block

        name = "B-access-with-audio.step"
        assembly.add(
            pitch(block(24.9, 69.4 + REAR_SHIFT, 4, 8, 10, 7)), name="Amp terminal estimate"
        )
        colors = {
            "Mic": (0.06, 0.61, 1.0),
            "Amplifier": (1.0, 0.57, 0.01),
            "Amp": (1.0, 0.57, 0.01),
            "Speaker": (1.0, 0.19, 0.05),
            "Pi": (0.4, 0.81, 0.01),
            "GPIO": (0.4, 0.81, 0.01),
        }
        for label, volume in harness().items():
            color = cq.Color(*colors.get(label.split()[0], (0.28, 0.34, 0.41)))
            assembly.add(pitch(volume), name="Audio " + label, color=color)
    assembly.export(str(d / name), exportType="STEP")
