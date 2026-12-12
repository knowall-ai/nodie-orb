#!/usr/bin/env python3
"""Check simultaneous playback and capture using two short tones, without saving mic audio."""

import argparse
from array import array
import math
from concurrent.futures import ThreadPoolExecutor
import subprocess
import sys
import time

RATE = 48000
WINDOW = RATE // 20
TONES = (780, 1340)
DURATION = 3


def stimulus():
    wave = array("i")
    for hz in TONES:
        wave.extend([0] * (6 * WINDOW))
        for i in range(8 * WINDOW):
            fade = min(1, i / 480, (8 * WINDOW - i) / 480)
            value = int(
                0.025 * (2**31 - 1) * math.sin(2 * math.pi * hz * i / RATE) * fade
            )
            wave.extend((value, value))
    wave.extend([0] * (6 * WINDOW))
    return wave.tobytes()


def detect(samples):
    """Match the two tone bursts in order. Require at least 200 ms of each."""
    if len(samples) != RATE * DURATION:
        return False
    masks = []
    for hz in TONES:
        coeff = 2 * math.cos(2 * math.pi * hz / RATE)
        flags = []
        for start in range(0, len(samples), WINDOW):
            a = b = energy = 0.0
            for value in samples[start : start + WINDOW]:
                a, b = value + coeff * a - b, a
                energy += value * value
            power = 2 * (a * a + b * b - coeff * a * b) / WINDOW
            flags.append(power > 0.12 * energy and power > WINDOW * (2**31 * 1e-5) ** 2)
        masks.append(flags)
    return any(
        sum(masks[0][i : i + 8]) >= 4
        and sum(masks[1][i : i + 8]) <= 1
        and sum(masks[1][i + 11 : i + 19]) >= 4
        and sum(masks[0][i + 11 : i + 19]) <= 1
        for i in range(len(masks[0]) - 18)
    )


def check(playback, capture):
    fmt = ["-q", "-t", "raw", "-r", str(RATE), "-c", "2", "-f", "S32_LE"]
    tone = stimulus()
    with ThreadPoolExecutor(max_workers=1) as workers:
        mic = workers.submit(
            subprocess.run,
            ["arecord", "-D", capture, *fmt, "-d", str(DURATION)],
            check=True,
            stdout=subprocess.PIPE,
            timeout=7,
        )
        time.sleep(0.45)
        if mic.done():
            mic.result()
            raise RuntimeError("Capture ended before playback")
        subprocess.run(
            ["aplay", "-D", playback, *fmt], input=tone, check=True, timeout=5
        )
        audio = array("i", mic.result().stdout)
    passed = False
    for i, side in enumerate(("Left", "Right")):
        ok = detect(audio[i::2])
        print(side, "detected both tones" if ok else "no match")
        passed |= ok
    return passed


def self_test():
    stereo = array("i", stimulus())
    signal = array("i", [0]) * (RATE // 2) + stereo[::2]
    signal.extend([0] * (RATE * DURATION - len(signal)))
    assert detect(signal)
    assert not detect(signal[::-1])
    assert not detect(array("i", [0]) * (RATE * DURATION))
    assert not detect(signal[:RATE])
    print("Synthetic audio checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--playback", help="ALSA device, for example plughw:2,0")
    parser.add_argument("--capture", help="ALSA capture device, defaults to playback")
    parser.add_argument("--self-test", action="store_true", help="Synthetic data only")
    args = parser.parse_args()
    if sys.byteorder != "little" or array("i").itemsize != 4:
        parser.error("Requires little-endian 32-bit int samples")
    if args.self_test:
        self_test()
    elif args.playback:
        try:
            if not check(args.playback, args.capture or args.playback):
                sys.exit(
                    "No tone pair detected. Check routing, channel, level and wiring."
                )
        except (subprocess.SubprocessError, OSError, RuntimeError) as exc:
            sys.exit(f"Audio check failed: {exc}")
    else:
        parser.error("Choose --self-test or supply --playback")
