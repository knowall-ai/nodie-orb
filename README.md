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

## Current prototype · Design B

The 140 mm face leans back **5°**. Two removable TPU feet sit 72 mm apart at the front. A small flat area on the rounded underside supports the rear, just ahead of the circular speaker grille. The Ø16 mm circle is cut into the curved shell.

[Parts and suppliers](BOM.md) · [Assembly](cad/solidcraft/fit/service/README.md) · [STEP](cad/solidcraft/fit/service/Nodie-B-access.step) · [SolidCraft](cad/solidcraft/fit/service/Nodie-B-access.sc) · [MK3S+ projects and SD files](print/MK3S/README.md)

**Digital prototype.** Start with the [fit samples](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first). Check the real cable, inserts, speaker and seals. Verify cooling, sound, stability and grip on a physical build.

<p align="center">
  <a href="renders/Nodie-access-B-studio.png"><img src="renders/Nodie-access-B-studio.png" width="560" alt="Assembled Nodie with orange voice ring and curved side cover"></a>
</p>

[![Exploded view with two front feet, separate port cover, I²S mic, amplifier, speaker and hatch](renders/Nodie-access-B-studio-exploded.png)](renders/Nodie-access-B-studio-exploded.png)

The grey block beside the green Pi board marks the space for the [Raspberry Pi 5 Active Cooler](https://www.raspberrypi.com/products/active-cooler/). Fit the cooler to the Pi. The block is excluded from the print files.

[Interactive parts guide](cad/solidcraft/fit/service/exploded.html) · [How the views were made](renders/README.md)

### One enclosure with a removable cover

Undo two M2 × 6 screws and lift the curved panel straight out to use Ethernet or the four USB-A sockets. Leave the panel off while cables are connected. Fit the microSD before closing the case. The power button and both micro-HDMI sockets are internal. The small top hole feeds the microphone.

| Cover fitted | Cover removed | Rear hatch | Circular grille and rear flat |
|---|---|---|---|
| [![Side panel](renders/Nodie-access-B.png)](renders/Nodie-access-B.png) | [![Port bank](renders/Nodie-access-B-uncovered.png)](renders/Nodie-access-B-uncovered.png) | [![Rear vents and power entry](renders/Nodie-access-B-rear.png)](renders/Nodie-access-B-rear.png) | [![Flat area ahead of the speaker grille](renders/Nodie-access-B-underside.png)](renders/Nodie-access-B-underside.png) |

### How the USB-C power lead connects

Plug the power supply into the **rear USB-C socket**. Two screws from the outside hold the socket against the inside of the hatch. A short extension stays connected to the Pi. Shut down before removing power. See the [adapter and fit checks](BOM.md#rear-usb-c-power) before ordering. The connector shapes and internal cable path are provisional.

[![Cutaway with the internal USB-C extension highlighted in orange](renders/Nodie-USB-C-cutaway.png)](renders/Nodie-USB-C-cutaway.png)

[![Cutaway showing the USB-C plug on the Pi and the extension fitted to the rear socket](renders/Nodie-power-route.png)](renders/Nodie-power-route.png)

### Speaker and microphone

The Adafruit 6049 I²S microphone leaves all four USB-A ports available. A [removable chamber](cad/solidcraft/fit/service/README.md#speaker-and-microphone) holds the speaker and seals its back. The cone faces a Ø32 mm duct with 61 downward-facing openings.

[![Speaker section and circular grille](renders/Nodie-B-speaker-section.png)](renders/Nodie-B-speaker-section.png)

## What it is
- **Idles as a clock** — a clean round clock face, always-on.
- **Wakes to Nodie** — say her name and the clock gives way to her voice-ring / face.
- **Hands-free** — speaker + microphone for natural conversation.
- **Camera** — the earlier camera concept would require a different case. Design B uses the top inlet for audio.

<details>
<summary><strong>Archive · AI concept art</strong></summary>

These early illustrations predate the mechanical design. Use the CAD views above for part shapes, port locations and assembly.

| Clock idle | Exploded | Section |
|---|---|---|
| ![clock](renders/render_ai-1.png) | ![exploded](renders/render_exploded_speaker-1.png) | ![section](renders/render_section-2.png) |

</details>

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
| **[BOM.md](BOM.md)** | Design B quantities, supplier links and STEP evidence |
| **[BUILD.md](BUILD.md)** | Assembly and print sequence |
| **[INSTALLATION.md](INSTALLATION.md)** | Software: OS, display and audio drivers, Nodie client, kiosk |

**Before buying**, confirm the Pi 5 ribbon and power harness in the [display bundle](BOM.md). The top inlet in Design B serves the microphone.

## CAD
Use the [assembly and print files](cad/solidcraft/fit/service/ACCESS.md). Dimensions are editable in [CadQuery](cad/solidcraft/fit/service/enclosure.py) with the [cover and insert seats](cad/solidcraft/fit/service/panel.py) defined separately. The SolidCraft file imports the same STEP assembly.

## Repository layout
```
.
├── README.md  BOM.md  BUILD.md  INSTALLATION.md
├── LICENSE  CONTRIBUTING.md  SECURITY.md
├── cad/        SolidCraft assemblies and OpenSCAD studies
├── renders/    CAD renders and earlier concepts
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
