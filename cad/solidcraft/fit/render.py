"""Matched SolidCraft views. Run after build.py."""
import json
import subprocess
import sys
import time
from build import ROOT, CLI


def render_phase(status):
    if isinstance(status, dict):
        if "phase" in status:
            return status["phase"]
        for value in status.values():
            phase = render_phase(value)
            if phase:
                return phase
    return None


def hero(letter):
    p = subprocess.Popen([CLI, "mcp", "--headless", "--render-gpu", "--compact",
                          "--in", letter+".sc", "--allow-path", "."], cwd=ROOT,
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def execute(command, **params):
        args = dict(command="render."+command, params=params)
        packet = dict(jsonrpc="2.0", id=1, method="tools/call",
                      params=dict(name="execute", arguments=args))
        print(json.dumps(packet), file=p.stdin, flush=True)
        response = json.loads(p.stdout.readline())
        if "error" in response or response["result"].get("isError"):
            raise RuntimeError(response)
        return json.loads(response["result"]["content"][0]["text"])

    try:
        job = execute("start", **json.loads((ROOT/"studio.json").read_text()))["job"]
        while True:
            status = execute("status", job=job)
            phase = render_phase(status)
            if phase == "completed":
                break
            if not phase or phase in ("failed", "cancelled"):
                raise RuntimeError(status)
            time.sleep(2)
        print(execute("export", job=job, path=letter+"-hero.png", overwrite=True))
    finally:
        p.stdin.close()
        p.wait()


def views(letter):
    for name, yaw, pitch in (("layout", -1.98, 0.32), ("rear", -2.64, 0.24)):
        camera = dict(target=[0, 50, -3], yaw=yaw, pitch=pitch, distance=256, fov=0)
        args = [CLI, "snapshot", letter+".sc", "--width", "960", "--height", "840",
                "--no-grid", "--no-axes", "--camera", json.dumps(camera),
                "--out", f"{letter}-{name}.png"]
        if name == "layout":
            args += ["--body", "Housing:opacity=0.10"]
        subprocess.run(args, cwd=ROOT, check=True)


if __name__ == "__main__":
    for letter in sys.argv[1:] or ["A", "B"]:
        views(letter)
        hero(letter)
