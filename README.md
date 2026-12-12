<p align="center">
  <a href="https://github.com/knowall-ai/nodie"><img src="renders/title.svg" width="740" alt="Nodie Orb"></a>
</p>

# Nodie Clock-Orb

A 3D-printed desk clock for **[Nodie](https://github.com/knowall-ai/nodie)**, KnowAll’s voice assistant. A Raspberry Pi 5 runs the web client on a 4″ round touchscreen. When you call Nodie, the clock gives way to her portrait and orange voice ring.

## Current prototype · Design B

The 140 mm face leans back **5°**. Four [keyed feet](cad/solidcraft/fit/service/README.md#fit-the-four-feet) print in the same PETG-CF as the shell. The front pair sit 72 mm apart. The rear pair sit 64 mm apart, leaving the circular speaker grille clear.

<p align="center">
  <a href="renders/Nodie-access-B-studio.png"><img src="renders/Nodie-access-B-studio.png" width="560" alt="Assembled Nodie with orange voice ring and curved side cover"></a>
</p>

**Use one set of print files for either build.** The curved sleeve is 8 mm deeper to accommodate the optional AI HAT+ 2. Use the matching hatch, speaker chamber, port cover and feet from this revision. The sleeve measures 89.52 mm on the print bed.

[Parts and suppliers](BOM.md) · [Assembly](cad/solidcraft/fit/service/README.md) · [STEP](cad/solidcraft/fit/service/Nodie-B-access.step) · [SolidCraft](cad/solidcraft/fit/service/Nodie-B-access.sc) · [MK3S+ projects and SD files](print/MK3S/README.md)

### Exploded view with the optional AI HAT+ 2

[![Exploded Nodie Orb showing the purple USB-C extension from the Pi to the rear socket, the optional AI HAT+ 2, and the separate microphone, amplifier and speaker leads](renders/Nodie-optional-HAT-exploded.png)](renders/Nodie-optional-HAT-exploded.png)

- **Power** — Follow the purple USB-C extension from the right-angle plug on the Pi 5 to the female socket on the rear hatch. It bypasses the HAT and the audio connector.
- **Audio** — Green runs from the GPIO header to the hatch disconnect. Blue continues to the microphone and yellow to the amplifier. The orange pair connects the amplifier to the speaker.

The USB-C, microphone and amplifier cables pass through the hollow body. The side wall is cut away in the image so you can follow them. The exploded lengths are illustrative. For the installed layout, see the [USB-C cutaway](#how-the-usb-c-power-lead-connects) and [audio harness checks](cad/solidcraft/fit/service/AUDIO.md#connections-and-routing).

**The AI HAT+ 2 is optional.** It sits above the Pi 5 Active Cooler. The rear shell is continuous and the speaker chamber has a flat side facing the GPIO connector. The [mounting and clearance notes](cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2) cover the proposed 16 mm spacers, through-screws and low-profile audio plug. Check the stack on real hardware before printing the sleeve. The illustration omits the PCIe ribbon. [Optional HAT STEP overlay](cad/solidcraft/fit/service/AI-HAT-2-overlay.step) · [Clearance report](cad/solidcraft/fit/service/hat-check.json)

[![Optional AI HAT+ 2 cutaway showing the Pi, Active Cooler, HAT and orange USB-C extension. The one-piece sleeve continues over the optional board.](renders/Nodie-optional-HAT-cutaway.png)](renders/Nodie-optional-HAT-cutaway.png)

[HAT audio detail](renders/Nodie-optional-HAT-audio.png) · [Pin assignments](INSTALLATION.md#3-design-b-audio-bench-test)

### Standard Pi 5 build

The two cutaways below show the Pi 5 alone. The centred USB-C socket and flat-sided speaker chamber stay in the same position with either board stack. The audio plug connects directly to the Pi header. [Standard assembly](renders/Nodie-access-B-studio-exploded.png) · [Pi audio detail](renders/Nodie-audio-exploded.png)

[![Side cutaway of Nodie showing the display, Pi 5, microphone, USB-C extension, speaker and grille](renders/Nodie-B-cutaway.png)](renders/Nodie-B-cutaway.png)

The pale faces show solid plastic exposed by the section cut. Orange marks the proposed right-angle USB-C extension. The amplifier comes away with the cut section of the rear hatch. The Pi’s ports hide most of the cooler from this side. [See the cooler mounted on the Pi](renders/Nodie-Pi5-cooler.png) or [inspect the drawing-based reference model](cad/solidcraft/fit/service/README.md#active-cooler-reference).

[Interactive parts guide](cad/solidcraft/fit/service/exploded.html) · [How the views were made](renders/README.md)

### One enclosure with a removable cover

Undo two M2 × 6 screws and lift the curved panel straight out to use Ethernet or the four USB-A sockets. Leave the panel off while cables are connected. Fit the microSD before closing the case. The power button and both micro-HDMI sockets are internal. The small top hole feeds the microphone.

| Cover fitted | Cover removed | Rear hatch | Grille and feet |
|---|---|---|---|
| [![Side panel](renders/Nodie-access-B.png)](renders/Nodie-access-B.png) | [![Port bank](renders/Nodie-access-B-uncovered.png)](renders/Nodie-access-B-uncovered.png) | [![Rear vents and power entry](renders/Nodie-access-B-rear.png)](renders/Nodie-access-B-rear.png) | [![Four feet around the speaker grille](renders/Nodie-access-B-underside.png)](renders/Nodie-access-B-underside.png) |

### How the USB-C power lead connects

Plug the power supply into the **rear USB-C socket**. A short extension stays connected to the Pi. Shut down before unplugging the supply.

| Socket installed | Socket removed |
|---|---|
| [![Two exposed M3 pan heads beside the USB-C socket](renders/Nodie-USB-C-detail.png)](renders/Nodie-USB-C-detail.png) | [![Two horizontal slots in the flat hatch beside the USB-C opening](renders/Nodie-USB-C-slots.png)](renders/Nodie-USB-C-slots.png) |

The two M3 × 6 mm pan-head screws bear directly on the flat hatch. The slots accommodate **17–19 mm** between screw centres. The four screws around the edge of the hatch stay flush.

The preview assumes the socket projects 2 mm, leaving 0.2 mm between the plug housing and the screw heads. The spacing and projection of the [Pimoroni CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) still need measuring. The [earlier socket sample](https://github.com/knowall-ai/nodie-orb/blob/bfc21a4b6fab3c80a85f06f2865d6b2b0396cbcb/cad/solidcraft/fit/service/print/Power-test.stl) fits the earlier mounting pattern.

The cutaway keeps the rear hatch in place so you can see how the socket mounts. The orange lead loops across the board to a 90° plug on the Pi. The [routing diagram](renders/Nodie-power-route.png) shows the full loop from a second angle. The 250 mm length includes both connector bodies in this illustration. Check the actual plug direction, bend radius and slack before closing the hatch.

[![Cutaway with the internal USB-C extension highlighted in orange](renders/Nodie-USB-C-cutaway.png)](renders/Nodie-USB-C-cutaway.png)

[![Cutaway showing the USB-C plug on the Pi and the extension fitted to the rear socket](renders/Nodie-power-route.png)](renders/Nodie-power-route.png)

### Speaker and microphone

The Adafruit 6049 I²S microphone leaves all four USB-A ports available. A [removable chamber](cad/solidcraft/fit/service/README.md#speaker-and-microphone) holds the speaker and seals its back. One shared passage runs from a Ø32 mm inlet to the 2 mm curved grille. All 61 holes pass through the grille itself. The passage and grille print with the sleeve. A [foam duct seal](BOM.md#speaker-duct-seal) closes the gap between the speaker shelf and the passage to keep sound directed towards the grille. [Foam templates and a three-ring trial](BOM.md#three-ring-trial) · [Four grooved O-ring seats and test plate](cad/solidcraft/fit/service/ring-test/).

[![Speaker section and circular grille](renders/Nodie-B-speaker-section.png)](renders/Nodie-B-speaker-section.png)

## How it works

The Pi runs Chromium in kiosk mode. The microphone and amplifier share the I²S clock lines. The web client connects to the voice services on a separate host for speech recognition and synthesis. The top inlet feeds the microphone. There is no camera.

## Build it

**Digital prototype.** Start with the [fit samples](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first). Verify cable fit, seals, cooling, sound and grip on a physical build. See the [stability estimates and cable pull check](cad/solidcraft/fit/service/STABILITY.md#pulling-the-usb-c-cable).

1. Check the [parts list and sourcing notes](BOM.md). Confirm the display cable bundle and measure the USB-C adapter.
2. [Bench-test the display and audio](INSTALLATION.md) before closing the case.
3. [Print the fit samples](print/MK3S/README.md) and follow the [build sequence](BUILD.md).

## Design files

| Folder | Contents |
|---|---|
| [CAD and assembly](cad/solidcraft/fit/service/README.md) | CadQuery sources, STEP, SolidCraft imports, fit checks and assembly instructions |
| [Print meshes](cad/solidcraft/fit/service/print) | Eleven PETG-CF parts and three test pieces |
| [Prusa MK3S+](print/MK3S/README.md) | Four PrusaSlicer projects and the PETG-CF SD-card bundle |
| [Renders](renders/README.md) | Assembly, cutaways, part details and rendering instructions |
| [Audio check](scripts/audio_check.py) | Playback and microphone test |

## Contributing & security
See **[CONTRIBUTING.md](CONTRIBUTING.md)** and **[SECURITY.md](SECURITY.md)**.

## Licence
**[MIT](LICENSE)** © 2026 Ben Weeks.

## Credits
Part of the KnowAll **Nodie** project. The screen portrait comes from concept artwork. The enclosure views are rendered from CAD. Nodie's likeness © KnowAll AI.
