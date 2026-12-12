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

The 140 mm front face leans back **5°** on three removable feet with **72 mm** between the front centres. The rounded back houses a removable audio module. A split clamp holds the power lead, which plugs directly into the Pi inside.

**Digital prototype.** Start with the [print and support guide](cad/solidcraft/fit/service/PRINTING.md) and [assembly order](cad/solidcraft/fit/service/README.md#close-and-service). Tighten the cable clamp before attaching it to the hatch. Physical fit, cooling, sound and stability still need testing.

**Prusa MK3S+** · [PrusaSlicer projects and SD-card files](print/MK3S/README.md) for the ported case with a 0.4 mm hardened nozzle. Start with the fit plate before printing the case. The three flexible feet have their own project.

### Port access with the case closed

Both studio views show the **same ported enclosure**. The camera looks almost straight at the assembled screen, so the rear foot and top openings are hidden. The exploded view looks down from the side and lays the parts out along the screen axis.

<p align="center">
  <a href="renders/Nodie-access-B-studio.png"><img src="renders/Nodie-access-B-studio.png" width="560" alt="Assembled Nodie Design B with the orange voice ring, angled touchscreen and side port opening"></a>
</p>

[![Exploded view of the same ported Nodie showing the display, Pi 5, three feet, microphone, speaker chamber and rear hatch](renders/Nodie-access-B-studio-exploded.png)](renders/Nodie-access-B-studio-exploded.png)

The small blue board above the speaker chamber is the Adafruit 6049 I²S microphone. The grey block beside the Pi marks the space reserved for the cooler. Wiring is omitted. Open the [interactive parts guide](cad/solidcraft/fit/service/exploded.html) locally and choose **Show ported version** to inspect the parts.

The [access version](cad/solidcraft/fit/service/ACCESS.md) exposes Ethernet, USB-A, micro-HDMI, microSD and the power button. The I²S mic leaves all four USB-A ports available. Try the [speaker and cable samples](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first) before a full print.

[Parts and UK suppliers](BOM.md) · [Access STEP](cad/solidcraft/fit/service/Nodie-B-access.step) · [Access SolidCraft](cad/solidcraft/fit/service/Nodie-B-access.sc) · [Wiring and audio test](INSTALLATION.md#3-design-b-audio-bench-test)

| USB and Ethernet | Card slot and rear hatch | Grille and three feet |
|---|---|---|
| [![Right side with exposed ports](renders/Nodie-access-B.png)](renders/Nodie-access-B.png) | [![Left side with card slot](renders/Nodie-access-B-rear.png)](renders/Nodie-access-B-rear.png) | [![Underside grille around the rear foot](renders/Nodie-access-B-underside.png)](renders/Nodie-access-B-underside.png) |

[How the CAD views were made](renders/README.md) · [Exploded view on a light background](renders/Nodie-access-B-exploded.png)

<details>
<summary><strong>Alternative build · Closed sleeve with USB microphone</strong></summary>

This version omits the external Pi port openings and uses a USB microphone in a different holder.

[Parts and UK suppliers](BOM.md) · [Assembly and checks](cad/solidcraft/fit/service/README.md) · [SolidCraft](cad/solidcraft/fit/service/Nodie-B-service.sc) · [Mechanical STEP](cad/solidcraft/fit/service/Nodie-B-service.step) · [Print files](cad/solidcraft/fit/service/print)

| Assembled | Rear and underside | Audio module |
|---|---|---|
| [![Front](renders/Nodie-service-B.png)](renders/Nodie-service-B.png) | [![Underside](renders/Nodie-service-B-underside.png)](renders/Nodie-service-B-underside.png) | [![Audio module](renders/Nodie-service-B-carrier.png)](renders/Nodie-service-B-carrier.png) |

[![Exploded view of Design B](renders/Nodie-service-B-exploded.png)](renders/Nodie-service-B-exploded.png)

Open the [interactive parts guide](cad/solidcraft/fit/service/exploded.html) locally after cloning. The renders use supplier geometry for the Waveshare display, Pi 5, speaker and amp. The cooler and USB mic show space allowances. There is also a [STEP-checked I²S mic mount](cad/solidcraft/fit/service/MEMS-saddle.step). Check actual connectors, speaker depth, fixings and cable bends before a full print. This prototype has yet to be built and tested.

</details>

### Speaker and microphone

The microphone sits under the small inlet at the top. The closed version uses a USB microphone and the port-access version uses an Adafruit 6049 I²S mic. A [removable speaker chamber](cad/solidcraft/fit/service/README.md#speaker-and-microphone) encloses the back of the driver. The cone faces a sealed duct leading to 24 grille holes around the rear foot. Test the seals and mic pickup on the physical build.

[![Speaker section and grille clearance](renders/Nodie-B-speaker-section.png)](renders/Nodie-B-speaker-section.png)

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
| **[BUILD.md](BUILD.md)** | Earlier OpenSCAD build guide |
| **[INSTALLATION.md](INSTALLATION.md)** | Software: OS, display/camera/audio drivers, Nodie client, kiosk |

**Before buying**, confirm the Pi 5 ribbon and power harness in the [display bundle](BOM.md). The top inlet in Design B serves the microphone.

## CAD
For the current design, see the [ported enclosure](cad/solidcraft/fit/service/ACCESS.md) or [closed enclosure](cad/solidcraft/fit/service/README.md). Both have STEP and SolidCraft files. The dimensions are editable in [CadQuery](cad/solidcraft/fit/service/enclosure.py), with [additional port cuts](cad/solidcraft/fit/service/access.py) for the ported version.

Earlier **OpenSCAD** designs in [`cad/`](cad/):
- `cad/nodie_orb_v2.scad` — v2 (rear-loading; `PART=` selects body / rear_cap / foot /
  speaker_mount / screen_retainer / assembly). Open in OpenSCAD, set `PART`, press **F6**, export STL.
- `cad/nodie_orb.scad` — v1 (superseded).
- `viewer/orb_viewer.html` — a three.js preview (experimental).

Dimensions marked "VERIFY" must be checked against the Pi 5 mechanical drawing and the Waveshare
datasheet before a long print — see [the BOM](BOM.md).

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
