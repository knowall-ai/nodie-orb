```
 ███╗   ██╗ ██████╗ ██████╗    ██╗███████╗     ██████╗ ██████╗ ██████╗
 ████╗  ██║██╔═══██╗██╔══██╗   ██║██╔════╝    ██╔═══██╗██╔══██╗██╔══██╗
 ██╔██╗ ██║██║   ██║██║  ██║   ██║█████╗      ██║   ██║██████╔╝██████╔╝
 ██║╚██╗██║██║   ██║██║  ██║   ██║██╔══╝      ██║   ██║██╔══██╗██╔══██╗
 ██║ ╚████║╚██████╔╝██████╔╝██╗██║███████╗    ╚██████╔╝██║  ██║██████╔╝
 ╚═╝  ╚═══╝ ╚═════╝ ╚═════╝ ╚═╝╚═╝╚══════╝     ╚═════╝ ╚═╝  ╚═╝╚═════╝
```

# Nodie Clock-Orb

A round, 3D-printed desktop companion for **[Nodie](https://github.com/knowall-ai/nodie)** —
KnowAll's voice assistant. It sits on your desk as a **clock**, and when you call her it blooms
into **Nodie**: her orange voice-ring, her face, and hands-free conversation. The backend voice
services run elsewhere (on the host *Black Panther*); the orb just runs the Nodie web client
full-screen on a **Raspberry Pi 5** behind a **4″ round touchscreen**.

> **Status:** 🛠️ Concept / work-in-progress. The enclosure CAD is parametric and printable; the
> clock-idle-to-Nodie front-end and exact component dimensions are still being finalised. Renders
> below are design intent, not photos.

<p align="center">
  <img src="renders/render_face_native-2.png" width="420" alt="Nodie's face on the round screen">
</p>

## What it is
- **Idles as a clock** — a clean round clock face, always-on.
- **Wakes to Nodie** — say her name and the clock gives way to her voice-ring / face.
- **Hands-free** — speaker + microphone for natural conversation.
- **Optional camera** — a Pi Camera Module 3 behind a small top aperture so she can *see* and do
  face recognition / presence ("who's here") when enabled. Entirely optional and omittable.
- **Tilts back ~12°** on three soft feet so the face looks up at you, with a down-firing speaker
  through a bottom grille.

## Gallery
| Clock idle | Exploded | Section |
|---|---|---|
| ![clock](renders/render_ai-1.png) | ![exploded](renders/render_exploded_speaker-1.png) | ![section](renders/render_section-2.png) |

## How it works
```
[ You ] --voice--> [ Orb: Pi 5 + mic ] --ws--> [ Black Panther: Unmute / STT / LLM / TTS ]
                        |  ^                                   |
                   Chromium kiosk  <----- Nodie web client ---+
                   (clock / Nodie on the round screen)
```
The Pi runs **only** the Nodie web client in a Chromium kiosk; all heavy voice/AI work stays on
Black Panther. No Alexa, no rooting, no cloud account.

## Build it
| Doc | What's in it |
|---|---|
| **[BOM.md](BOM.md)** | Full bill of materials with UK suppliers, prices and links |
| **[BUILD.md](BUILD.md)** | Physical build: printing, inserts, wiring, assembly |
| **[INSTALLATION.md](INSTALLATION.md)** | Software: OS, display/camera/audio drivers, Nodie client, kiosk |

⚠️ **Before buying:** confirm the 4″ DSI Round display works with the **Pi 5** and get the correct
**Pi 5 DSI cable** — see BOM.md. The camera likewise needs a **Pi 5 camera cable**.

## CAD
Parametric **OpenSCAD** model in [`cad/`](cad/):
- `cad/nodie_orb_v2.scad` — current model (rear-loading; `PART=` selects body / rear_cap / foot /
  speaker_mount / screen_retainer / assembly). Open in OpenSCAD, set `PART`, press **F6**, export STL.
- `cad/nodie_orb.scad` — v1 (superseded).
- `viewer/orb_viewer.html` — a three.js preview (experimental).

Dimensions marked "VERIFY" must be checked against the Pi 5 mechanical drawing and the Waveshare
datasheet before a long print — see BOM.md → *Exact-fit dimensions*.

## Repository layout
```
.
├── README.md  BOM.md  BUILD.md  INSTALLATION.md
├── LICENSE  CONTRIBUTING.md  SECURITY.md
├── cad/        parametric OpenSCAD models + spec
├── renders/    concept renders
├── viewer/     three.js web preview
└── scripts/    image/render helper scripts
```

## Contributing & security
See **[CONTRIBUTING.md](CONTRIBUTING.md)** and **[SECURITY.md](SECURITY.md)**.

## Licence
**[MIT](LICENSE)** © 2026 Ben Weeks.

## Credits
Part of the KnowAll **Nodie** project. Concept renders generated with OpenAI `gpt-image-2.5`;
CAD drafted with the OpenAI Codex CLI and reviewed by hand. Nodie's likeness © KnowAll AI.
