"""Build and check both Nodie fit studies using SolidCraft 0.61."""
import json
import os
from pathlib import Path
import subprocess
import tempfile

import discrete
import speakerphone

ROOT = Path(__file__).resolve().parent
LOCAL = Path.home() / "opt/solidcraft/solidcraft-cli"
CLI = os.getenv("SOLIDCRAFT_CLI") or (str(LOCAL) if LOCAL.exists() else "solidcraft-cli")
CHARCOAL = "#2b2e34"
BRASS = "#b9955b"
METAL = "#9daab7"
GLASS = "#080a0e"
ORANGE = "#ff7818"


class Model:
    def __init__(self):
        self.commands = []
        self.colors = {}

    def add(self, command, **params):
        self.commands.append(dict(command=command, params=params))

    def feature(self, kind, name, color, target, **kw):
        if target:
            self.add(kind, name=name, operation="cut", targets=[target], **kw)
        else:
            assert name not in self.colors
            self.colors[name] = color
            self.add(kind, name=name, operation="new", body_name=name, **kw)

    def box(self, name, size, center, color=CHARCOAL, target=None):
        self.feature("solid.box", name, color, target, length=size[0],
                     width=size[1], height=size[2], center=center)

    def cyl(self, name, diameter, height, base, axis="Y", color=CHARCOAL, target=None):
        self.feature("solid.cylinder", name, color, target, diameter=diameter,
                     height=height, base=base, axis=axis)

    def cut_box(self, name, size, center, target="Housing"):
        self.box(name, size, center, target=target)

    def cut_cyl(self, name, diameter, height, base, axis="Y", target="Housing"):
        self.cyl(name, diameter, height, base, axis=axis, target=target)

    def finish(self):
        for color in dict.fromkeys(self.colors.values()):
            bodies = [n for n, v in self.colors.items() if v == color]
            self.add("appearance.assign", bodies=bodies, color=color,
                     pbr=dict(metallic=0.4 if color in (METAL, BRASS) else 0,
                              roughness=0.065 if color == GLASS else 0.5, dielectric_ior=1.49))


# Straight insertion spaces start at the projected connector faces, end outside the orb.
ACCESS = [
    ("USB and LAN", [47, 26, 63], [72, 35, -3]),
    ("Power and HDMI", [59, 20, 60], [-13, 31, 56]),
    ("SD and button", [50, 23, 27], [-63.5, 28.5, -3]),
]


def shell(m, depth, radius):
    for name, value in (("depth", depth), ("wall", 3), ("diameter", 140)):
        m.add("parameters.add", name=name, expression=f"{value} mm")
    m.cyl("Housing", "diameter", "depth", [0, 0, 0])
    for y, r in ((depth, radius), (0, 2.5)):
        m.add("solid.fillet", body="Housing", edges=[[70, y, 0]], radius=r,
              name=f"Shoulder R{r}")
    m.add("solid.shell", body="Housing", faces=[[0, 0, 0]], thickness="wall", name="Hollow")
    for label, size, center in ACCESS:
        m.cut_box(label + " window", size, center)
    for i in range(5):
        m.cut_box(f"Exhaust {i}", [22, 18, 2], [0, depth-3, 45 + i*4])


def display(m):
    # Display face at Y1. 8.5 mm stack excludes the two heights of rear posts.
    m.cyl("Waveshare 4 DSI C", 126, 8.5, [0, 1, 0], color=GLASS)
    m.cyl("Bezel", 133.6, 1, [0, 0, 0])
    m.cut_cyl("Glass reveal", 123.5, 3, [0, -1, 0], target="Bezel")
    m.cyl("Active pixels", 101.52, 0.08, [0, 0.92, 0], color=GLASS)
    m.cyl("Voice ring", 98, 0.1, [0, 0.82, 0], color=ORANGE)
    m.cut_cyl("Clear centre", 96.75, 1, [0, 0.4, 0], target="Voice ring")
    # Rounded 40 degree progress indicator in the XZ sketch plane.
    m.add("sketch.create", name="Progress outline", plane="XZ", offset=0.68)
    for start, through, end in [
        ([-16.33146, 44.87032], [0, 47.75], [16.33146, 44.87032]),
        ([16.33146, 44.87032], [16.77972, 43.90904], [15.81843, 43.46078]),
        ([15.81843, 43.46078], [0, 46.25], [-15.81843, 43.46078]),
        ([-15.81843, 43.46078], [-16.77972, 43.90904], [-16.33146, 44.87032]),
    ]:
        m.add("sketch.arc.three_point", start=start, through=through, end=end)
    m.add("sketch.finish")
    m.add("solid.extrude", sketch="Progress outline", distance=0.24,
          operation="new", name="Progress arc", body_name="Progress arc")
    m.colors["Progress arc"] = ORANGE
    m.cyl("Display clamp", 133.6, 2.5, [0, 14.3, 0], color="#515b64")
    m.cut_cyl("Clamp centre", 96, 5, [0, 13, 0], target="Display clamp")
    for i, x in enumerate((-37.5, 37.5)):
        for j, z in enumerate((-37.5, 37.5)):
            name = f"M4 post {i}{j}"
            m.cyl(name, 7, 4.8, [x, 9.5, z], color=BRASS)
            m.cut_cyl(name+" bore", 4, 6, [x, 9, z], target=name)
            m.cut_cyl(name+" clearance", 4.5, 4, [x, 14, z], target="Display clamp")
    m.cut_box("Connector relief", [12, 5, 16], [-39, 15.5, -18], target="Display clamp")
    m.box("FFC and power reserve", [21, 7, 37], [-33, 13, -6], color="#b47739")


def computer(m):
    # Rear elevation has its page right at -X. Rotate Pi 180 degrees in that view.
    m.box("Pi 5", [85, 1.6, 56], [4, 26.8, -3], color="#198066")
    for i, x in enumerate((-35, 23)):
        for j, z in enumerate((-27.5, 21.5)):
            name = f"M2.5 post {i}{j}"
            m.cyl(name, 5, 2.9, [x, 9.5, z], color=BRASS)
            m.cut_cyl(name+" thread", 2.5, 4, [x, 9, z], target=name)
            m.cyl(name+" riser", 5, 13.6, [x, 12.4, z], color=METAL)
            m.cut_cyl(name+" riser bore", 2.7, 15, [x, 12, z], target=name+" riser")
            m.cut_cyl(name+" PCB hole", 2.7, 3, [x, 25.5, z], target="Pi 5")
    m.box("Active Cooler", [63.5, 13.7, 42.5], [-6, 37.45, -3], color=METAL)
    m.box("USB and LAN bank", [21.5, 16, 55], [37.75, 35.6, -3], color=METAL)
    for label, offset, width in (("USB C", 11.2, 10), ("HDMI 0", 25.8, 8), ("HDMI 1", 39.2, 8)):
        m.box(label, [width, 5, 6], [offset-38.5, 30.1, 23], color=METAL)
    m.box("GPIO", [51, 9, 5], [-6, 32.1, -27.5], color="#35393d")


def feet(m, variant):
    rear = [(0, 91)] if variant == "A" else [(-26, 67), (34, 67)]
    for i, (x, y) in enumerate(((-31, 10), (31, 10), *rear)):
        name = f"Foot {i+1}"
        m.feature("solid.sphere", name, "#15171a", None, center=[x, y, -66], radius=12.5)
        m.cut_box(name+" flat", [28, 28, 10], [x, y, -81], target=name)
        m.cut_cyl(name+" saddle", 140, 150, [0, -20, 0], target=name)


def run(*args):
    return json.loads(subprocess.check_output([CLI, *args], text=True))


def build(variant):
    m = Model()
    depth, radius, module = (112, 14, speakerphone) if variant == "A" else (94, 25, discrete)
    shell(m, depth, radius)
    display(m)
    computer(m)
    feet(m, variant)
    module.audio(m)
    m.finish()
    stem = ROOT / variant
    sc, step = stem.with_suffix(".sc"), stem.with_suffix(".step")
    script = stem.with_suffix(".json")
    script.write_text(json.dumps(dict(commands=m.commands), indent=2)+"\n")
    result = run("run", script, "--save", sc, "--out", step)
    exchange = run("eval", step)
    for r in (result, exchange):
        assert len(r["bodies"]) == len(m.colors)
        assert all(b["closed"] and b["volume_mm3"] > 0 for b in r["bodies"])
    bounds = result["bodies"][0]["bbox"]
    assert all(abs(hi-lo-d) < 0.01 for lo,hi,d in zip(bounds["min"],bounds["max"],[140,depth,140]))
    with tempfile.TemporaryDirectory() as tmp:
        probes = Model()
        for name, size, center in ACCESS:
            probes.box(name+" probe", size, center)
        probe_script = Path(tmp)/"insert.json"
        probe_script.write_text(json.dumps(dict(commands=probes.commands)))
        check = Path(tmp)/"check.sc"
        run("run", probe_script, "--in", sc, "--save", check)
        checks = {}
        for label, selections in (
            ("assembly", dict(bodies=list(m.colors))),
            ("access", dict(bodies=list(probes.colors), against=list(m.colors))),
        ):
            test = run("exec", "--in", check, "inspect.interference",
                       json.dumps(dict(**selections, budget_s=60)))
            print(variant, label, test["count"], test["interferences"], test["unchecked"])
            checks[label] = test
        checks["housing_mm"] = bounds
        checks["closed_bodies_sc_step"] = [len(r["bodies"]) for r in [result, exchange]]
        stem.with_suffix(".checks.json").write_text(json.dumps(checks, indent=2)+"\n")
        for key in ("assembly", "access"):
            t = checks[key]
            assert not (t["count"] or t["unchecked"] or t["budget_exceeded"] or t["pairs_not_checked"])


if __name__ == "__main__":
    import sys
    for variant in sys.argv[1:] or ["A", "B"]:
        build(variant)
