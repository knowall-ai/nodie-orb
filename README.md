<p align="center">
  <a href="https://github.com/knowall-ai/nodie"><img src="renders/title.svg" width="740" alt="Nodie Orb"></a>
</p>

# Nodie Orb

## Angled audio seals · Option A

**[Opposed ramps](cad/solidcraft/fit/service/options/a/)** · [Cutaway](cad/solidcraft/fit/service/options/a/cutaway.png) · [Exploded view](cad/solidcraft/fit/service/options/a/exploded.png) · [Seal detail](cad/solidcraft/fit/service/options/a/detail.png)

**[Print Option A on two plates](cad/solidcraft/fit/service/options/a/#print-option-a)** · [GPIO clearance diagram](cad/solidcraft/fit/service/options/a/socket.png)

The revised speaker chamber adds 1 mm of space for the right-angle GPIO wiring inside the same shell. The hatch and chamber share M3 × 8 screws. [Two brass insert sizes](cad/solidcraft/fit/service/options/a/#heat-set-insert-access) cover all printed mounts. Use the 12-part Option A projects above. The gallery and printer files below describe the 11-part baseline.

**[Optional USB-C fit test](cad/solidcraft/fit/service/options/a/slotted/)** · Try the slotted back plate with the 30 cm Amazon extension. The [29-minute sample](cad/solidcraft/fit/service/options/a/slotted/Nodie-USB-fit.3mf) includes both sliding clamps. The two standard print plates still use the Pimoroni mount.

[![Slotted USB-C mount with two flush screws and an illustrative socket](cad/solidcraft/fit/service/options/a/slotted/Close.png)](cad/solidcraft/fit/service/options/a/slotted/)

[![Option A cutaway](cad/solidcraft/fit/service/options/a/cutaway.png)](cad/solidcraft/fit/service/options/a/)

[![Exploded Option A with the optional AI HAT+ 2, USB-C lead, microphone, amplifier and speaker wiring](cad/solidcraft/fit/service/options/a/exploded.png)](cad/solidcraft/fit/service/options/a/exploded.png)

The **purple** USB-C lead runs from the rear socket to the Pi. Follow **green** from the right-angle GPIO socket to the disconnect, **blue** to the microphone, **yellow** to the amplifier and **orange** to the speaker. The cables run through the sleeve. See the [wiring notes](cad/solidcraft/fit/service/AUDIO.md#connections-and-routing) and [supplier comparison](BOM.md#electronics).

## Baseline enclosure

Nodie Orb is a 3D-printed desk clock that doubles as a voice assistant. The **[Nodie](https://github.com/knowall-ai/nodie)** web client brings her portrait and orange voice ring to the desk. The idle display and voice controls depend on your client version. The 4″ round touchscreen tilts back 5° so you can read it from your seat.

<p align="center">
  <a href="renders/Nodie-access-B-studio.png"><img src="renders/Nodie-access-B-studio.png" width="560" alt="Assembled Nodie with orange voice ring and curved side cover"></a>
</p>

[Parts and suppliers](BOM.md) · [Print files](print/MK3S/README.md) · [Build guide](BUILD.md) · [Software setup](INSTALLATION.md) · [CAD](cad/README.md)

## Inside Nodie Orb

A Raspberry Pi 5 sits behind the display. It runs the Nodie web client in kiosk mode and connects to a separate host for speech recognition and synthesis. A small opening at the top feeds the microphone. The speaker fires down through the circular grille between the rear feet. There’s no camera.

**One enclosure, with or without the AI HAT+ 2.** Both configurations use the same eleven printed parts. The optional HAT mounts above the Active Cooler on 16 mm spacers. The [mounting guide](cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2) covers the longer screws, PCIe ribbon and low-profile audio connector.

### Exploded view

[![Exploded Nodie Orb showing the purple USB-C extension from the Pi to the rear socket, the optional AI HAT+ 2, four red foam gaskets and the separate microphone, amplifier and speaker leads](renders/Nodie-optional-HAT-exploded.png)](renders/Nodie-optional-HAT-exploded.png)

The **purple USB-C lead** connects the rear socket directly to the Pi. The **green cable** connects the GPIO header to the removable rear hatch. From there, blue leads to the microphone and yellow to the amplifier. The orange pair connects the amplifier to the speaker.

The **four red gaskets** seal the microphone, speaker rim, chamber and duct. The speaker rim and chamber rings sit side by side on the same shelf. [How to fit the seals as the hatch slides in](cad/solidcraft/fit/service/README.md#sliding-seals)

The cables run inside the shell. The exploded view opens the side wall and stretches the cables so you can trace their paths. The [audio guide](cad/solidcraft/fit/service/AUDIO.md#connections-and-routing) shows how to route them during assembly.

### Optional AI HAT+ 2

The flat side of the speaker chamber leaves room for the audio plug on the HAT’s stacking header. The PCIe ribbon connects the HAT to the Pi and is hidden in this view. [HAT mounting hardware](BOM.md#fasteners-and-soft-parts) · [STEP overlay](cad/solidcraft/fit/service/AI-HAT-2-overlay.step) · [Clearance report](cad/solidcraft/fit/service/hat-check.json)

[![Optional AI HAT+ 2 cutaway showing the Pi, Active Cooler, HAT and orange USB-C extension. The one-piece sleeve continues over the optional board.](renders/Nodie-optional-HAT-cutaway.png)](renders/Nodie-optional-HAT-cutaway.png)

[HAT audio detail](renders/Nodie-optional-HAT-audio.png) · [Pin assignments](INSTALLATION.md#3-audio-bench-test)

### Standard Pi 5 build

Without the HAT, the audio plug fits directly onto the Pi’s GPIO header. The USB-C socket, speaker chamber and cable routes stay inside the same rounded shell. [Standard assembly](renders/Nodie-access-B-studio-exploded.png) · [Pi audio detail](renders/Nodie-audio-exploded.png)

[![Side cutaway of Nodie showing the display, Pi 5, microphone, USB-C extension, speaker and grille](renders/Nodie-B-cutaway.png)](renders/Nodie-B-cutaway.png)

The pale edges show where the cut passes through solid plastic. Orange marks the internal USB-C lead. The amplifier mounts on the part of the hatch removed in this view. [See the cooler on the Pi](renders/Nodie-Pi5-cooler.png) · [Interactive parts guide](cad/solidcraft/fit/service/exploded.html) · [How the views were made](renders/README.md)

## Ports and power

A curved panel on the right hides four USB-A sockets and an Ethernet port. Undo two M2 × 6 screws and lift the panel straight out. The screws thread into brass inserts on [two sloping mounts inside the sleeve](renders/Nodie-sleeve-ramps.png). Leave the panel off while cables are connected. Install the microSD card before closing the case. The power button and both micro-HDMI sockets are inside.

| Cover fitted | Cover removed | Rear hatch | Grille and feet |
|---|---|---|---|
| [![Side panel](renders/Nodie-access-B.png)](renders/Nodie-access-B.png) | [![Port bank](renders/Nodie-access-B-uncovered.png)](renders/Nodie-access-B-uncovered.png) | [![Rear vents and power entry](renders/Nodie-access-B-rear.png)](renders/Nodie-access-B-rear.png) | [![Four feet around the speaker grille](renders/Nodie-access-B-underside.png)](renders/Nodie-access-B-underside.png) |

### How the USB-C power lead connects

Plug the power supply into the **rear USB-C socket**. A short extension stays connected to the Pi. Shut down before unplugging the supply.

| Socket installed | Socket removed |
|---|---|
| [![Two black countersunk M3 screws beside the USB-C socket](renders/Nodie-USB-C-detail.png)](renders/Nodie-USB-C-detail.png) | [![Two tapered slots in the hatch beside the USB-C opening](renders/Nodie-USB-C-slots.png)](renders/Nodie-USB-C-slots.png) |

The socket flange sits in a pocket on the **inside** of the rear hatch. Two black countersunk M3 screws secure it from outside. The tapered slots allow **17–19 mm screw centres** and seat the modelled heads 0.1 mm below the surface. The four screws around the edge of the hatch sit just below the surface.

The [screw cross-section](renders/Nodie-USB-C-joint.svg) shows how the tapered heads seat in the hatch. The orange lead loops over the Pi to a right-angle plug. Check the [Pimoroni CAB0909 on the socket sample](BOM.md#rear-usb-c-power) before printing the hatch. Confirm that the supplied screws match the 90° seats, the plug seats fully and the lead clears the fan.

[![Cutaway with the internal USB-C extension highlighted in orange](renders/Nodie-USB-C-cutaway.png)](renders/Nodie-USB-C-cutaway.png)

[![Cutaway showing the USB-C plug on the Pi and the extension fitted to the rear socket](renders/Nodie-power-route.png)](renders/Nodie-power-route.png)

## Speaker and microphone

The 40 mm speaker sits in a removable chamber on the rear hatch. A foam ring seals the speaker shelf to a single 32 mm sound passage. Sound leaves through 61 holes in the curved grille. The [four keyed feet](cad/solidcraft/fit/service/README.md#fit-the-four-feet) keep the grille clear of the desk.

The Adafruit 6049 microphone and the amplifier share the Pi’s I²S clock lines, leaving all four USB-A ports free. [Audio assembly](cad/solidcraft/fit/service/README.md#speaker-and-microphone) · [Wiring](INSTALLATION.md#3-audio-bench-test) · [Foam seals](cad/solidcraft/fit/service/gaskets.svg) · [Optional O-ring test plate](cad/solidcraft/fit/service/ring-test/)

[![Speaker section and circular grille](renders/Nodie-B-speaker-section.png)](renders/Nodie-B-speaker-section.png)

## Build your own

| Specification | Nodie Orb |
|---|---|
| Display | 4″ round touchscreen, 720 × 720 pixels |
| Enclosure | 140 mm face, about 146 mm at the widest point, 104.3 mm deep excluding the USB-C socket |
| Stance | 5° tilt, four keyed feet spaced 72 mm apart at the front and 64 mm at the rear |
| Construction | PETG with carbon fibre, machine screws and brass heat-set inserts |
| Printing | [Two flat MK3S+ plates](print/MK3S/README.md#two-flat-plates) use an estimated 319 g and 23 h 13 min. The four-job set with fit samples uses 343 g and 25 h 17 min. Only the sleeve needs supports. |

1. Choose your [parts and mounting hardware](BOM.md). Check the display cable pack and measure the speaker depth.
2. [Set up the Pi](INSTALLATION.md) and test the display, microphone and speaker while the boards are accessible.
3. Start with the [fit samples](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first). Check the USB-C socket, speaker and inserts before printing [plate A](renders/Nodie-plate-A.png) and [plate B](renders/Nodie-plate-B.png).
4. Follow the [assembly guide](BUILD.md). Check cable slack, cooling, audio and [desk stability](cad/solidcraft/fit/service/STABILITY.md#pulling-the-usb-c-cable) with the case closed.

[Design checks](cad/solidcraft/fit/service/README.md#what-was-checked) cover CAD clearances and sliced print files. Physical assembly and performance remain unverified.

## Design files

| Folder | Contents |
|---|---|
| [CAD and assembly](cad/solidcraft/fit/service/README.md) | CadQuery sources, STEP, SolidCraft imports, fit checks and assembly instructions |
| [Print meshes](cad/solidcraft/fit/service/print) | Eleven PETG-CF parts and three test pieces |
| [Prusa MK3S+](print/MK3S/README.md) | Four PrusaSlicer projects and the PETG-CF SD-card bundle |
| [Renders](renders/README.md) | Assembly, cutaways, part details and rendering instructions |
| [Audio check](scripts/audio_check.py) | Playback and microphone test |

## Contributing and security

[Contribution guide](CONTRIBUTING.md) · [Security and microphone privacy](SECURITY.md)

## Licence

**[MIT](LICENSE)** © 2026 Ben Weeks.

## Credits

Part of the KnowAll **Nodie** project. The screen portrait comes from concept artwork. The enclosure views are rendered from CAD. Nodie's likeness © KnowAll AI.
