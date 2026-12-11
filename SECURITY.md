# Security Policy

This repository contains **hardware design files and documentation** (CAD, a bill of materials,
build/installation guides) for a 3D-printed Nodie desk device. It ships no server and stores no
credentials. Most "security" here is really **build and deployment hygiene** — plus a note on the
camera, since this device can see and hear a room.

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

## 👁️ Camera & microphone (privacy)
The optional camera and the microphone make this an always-present sensor on your desk:
- The camera is **optional** — omit it entirely if you don't want it.
- Prefer **on-device** face recognition / wake handling over sending raw audio/video off your
  network. Be clear with anyone in the room that the device can see and hear.
- Consider a **physical shutter/blanking** over the camera aperture and a hardware mic mute when the
  device is idle. Don't point it where people have an expectation of privacy.
- Follow local law on recording people (e.g. consent, GDPR) before enabling recognition features.
