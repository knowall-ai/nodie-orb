# Security Policy

This repository contains **hardware design files and documentation** (CAD, a bill of materials,
build/installation guides) for Nodie Orb. It ships no server and stores no
credentials. The enclosure has a microphone and no camera.

## Reporting a vulnerability
For sensitive issues in the Nodie Orb design or instructions, open a private GitHub Security Advisory in this repository. Use a public issue for non-sensitive reports.

Report issues with the web client or voice services in the main [Nodie repository](https://github.com/knowall-ai/nodie).

Please give us a reasonable chance to respond before public disclosure. There is no bounty.

## Deployment guidance
This device runs a kiosk web client that connects to backend voice/AI services on your own host.

- **Keep it on your trusted LAN.** Do **not** port-forward the Pi, the kiosk, or the backend to the
  public internet. Reach the backend over your LAN or a VPN (e.g. WireGuard), never a raw open port.
- **No secrets in this repo.** Keep `.env`, hostnames, tokens and keys out of commits. Use
  `.env.example` with placeholders.
- **Keep the Pi updated** (`apt full-upgrade`) and change default passwords.

## Microphone privacy

Tell people nearby when the microphone is active and where the audio goes. The kiosk can send audio to the configured voice backend. Check the backend’s retention settings and limit access to recordings. Consider a hardware mute if you need a physical way to disconnect the microphone.

The [audio bench check](INSTALLATION.md#3-audio-bench-test) records locally in memory for three seconds and saves no audio file.
