# Security Policy

This repository contains **hardware design files and documentation** (CAD, a bill of materials,
build/installation guides) for a 3D-printed Nodie desk device. It ships no server and stores no
credentials. The current enclosure has a microphone and no camera.

## Reporting a vulnerability
- **This repo (docs/CAD):** if a build step, link, or configuration here could lead someone into an
  unsafe setup (e.g. exposing the device to the internet, electrical/thermal hazard), please open a
  GitHub **Security Advisory** on this repository, or a normal issue if it isn't sensitive.
- **The Nodie software itself** (web client, backend/voice services): report those against the
  main [`nodie`](https://github.com/knowall-ai/nodie) repository, not here.

Please give us a reasonable chance to respond before public disclosure. There is no bounty.

## Deployment guidance (important)
This device runs a kiosk web client that connects to backend voice/AI services on your own host
(*Black Panther*). To keep it safe:
- **Keep it on your trusted LAN.** Do **not** port-forward the Pi, the kiosk, or the backend to the
  public internet. Reach the backend over your LAN or a VPN (e.g. WireGuard), never a raw open port.
- **No secrets in this repo.** Keep `.env`, hostnames, tokens and keys out of commits; use
  `.env.example` with placeholders.
- **Keep the Pi updated** (`apt full-upgrade`) and change default passwords.

## Microphone privacy

Tell people nearby when the microphone is active and where the audio goes. The kiosk can send audio to the configured voice backend. Check the backend’s retention settings and limit access to recordings. Consider a hardware mute if you need a physical way to disconnect the microphone.

The [audio bench check](INSTALLATION.md#3-design-b-audio-bench-test) records locally in memory for three seconds and saves no audio file.
