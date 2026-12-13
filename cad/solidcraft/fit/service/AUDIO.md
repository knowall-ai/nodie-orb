# Nodie Orb audio harness

[Wiring table](../../../../INSTALLATION.md#3-audio-bench-test) · [Parts list](../../../../BOM.md) · [Pi 5 harness STEP](audio-pi.step) · [AI HAT+ 2 harness STEP](audio-hat.step)

[![Exploded Pi audio wiring with the removable hatch connector separated](../../../../renders/Nodie-audio-exploded.png)](../../../../renders/Nodie-audio-exploded.png)

The drawing separates the Pi, the GPIO plug and the two halves of the inline connector. Colours identify cable bundles. Each STEP overlay uses assembled coordinates with the same 5° tilt as the mechanical assembly. These parts reserve space for wiring. Leave them out of the print.

## Optional AI HAT+ 2

[![Optional Raspberry Pi AI HAT+ 2 between the Pi cooler and the low-profile audio connector](../../../../renders/Nodie-optional-HAT-audio.png)](../../../../renders/Nodie-optional-HAT-audio.png)

The [HAT cutaway](../../../../renders/Nodie-optional-HAT-cutaway.png) and [exploded assembly](../../../../renders/Nodie-optional-HAT-exploded.png) use the same one-piece sleeve as the Pi-only build. Both builds have a centred USB-C socket, a 5° tilt and a speaker chamber with a flat side. The complete circular seal stays at its base.

**Mount both boards on the display posts.** The Pi and HAT share four mounting holes. Power off and disconnect the supply. Keep the four 14 mm plain spacers between the display posts and the Pi. For the HAT build replace the four M2.5 × 18 screws with M2.5 × 35 screws and place four plain 16 mm spacers between the Pi and HAT. Retain both the Active Cooler and HAT heatsink. Fit the stacking header and route the PCIe ribbon before closing up. The through-screws run from the HAT through both boards and both plain spacers into the metal display posts. Omit the kit’s threaded spacers for this through-mount.

Measure the assembled stack and blind threads first. Nominal grip is 14 + 1.276 + 16 + 1.6 = 32.876 mm. The [mounting check](hat_mount.py) found 2.124 mm of engagement and 0.776 mm to the modelled bottom of each post before any washers. Check for bottoming, secure engagement, screw head clearance, electrical isolation and board flex. Stop if any board bows, the fan rubs or the header does not seat. Dry-fit the stacking hardware and display power connection before tightening the screws.

The HAT uses a PCIe ribbon for data. The drawing omits that ribbon to show the audio plug on the stacking header. [Raspberry Pi's assembly guide](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html) describes the mounting sequence. The board outline and mounting points follow the dimensional drawing. Pin projection, fin detail and connector shapes are illustrative. Check exposed pin length, display power access and ribbon routing with the hardware before relying on this layout.

**Inspect the stack.** Import the [optional STEP overlay](AI-HAT-2-overlay.step) at the origin of the [main assembly](Nodie-B-access.step). Hide the four `Screw board` M2.5 × 18 parts. The overlay includes the drawing-based HAT, heatsink envelope, header, spacers and screws. These are purchased parts. The cutaway and exploded view show the heads and spacers, with long shanks omitted for clarity.

The [clearance check](hat-check.json) found 8.87 mm from the HAT board to the chamber, 1.16 mm between opposing cooler pin envelopes and 0.71 mm between the header body and Pi cooler. The PCIe allowance starts just 0.044 mm above the connector geometry on the Pi. This represents the cable connection and gives no useful tolerance for a real bend. Verify the ribbon fold and both heatsinks on the bench.

## Individual GPIO wires

For a **Pi 5 without the HAT**, try [pre-crimped female leads](https://thepihut.com/products/premium-female-female-raw-custom-jumper-wires-40-x-6-150mm) and the 2 × 20 shell from [Adafruit 3144](https://thepihut.com/products/large-dual-row-wire-housing-pack-for-diy-jumper-cables). The leads peel apart. For wires supplied loose, [Pololu 1810](https://www.pololu.com/product/1810) and [Pololu 1992](https://www.pololu.com/product/1992) form another system. Check its dimensions separately.

1. With power disconnected, identify pin 1 on the board and mark the matching corner of the housing. Map the [physical pin numbers](../../../../INSTALLATION.md#3-audio-bench-test) from the mating face. The wire-entry view is mirrored.
2. Push each female terminal into the back of its own cavity until its catch engages. Tug each wire gently to check retention. Populate 1, 4, 9, 12, 14, 35, 38 and 40 for audio. Reserve 2 and 6 for the display if its power lead needs them. Leave unused cavities empty.
3. Dry-fit before cutting. Keep enough slack to open the hatch. Label the far ends, trim and strip them, then solder to the matching board pads or use the detachable eight-way joint. Split the clock lines at the hatch. Secure the insulated bundle to a fixed support clear of the fan. Check continuity and shorts with power off. Grip the housing when unplugging. The terminal catches hold the wires in the shell, while friction holds the shell on the Pi.

**Clearance limits.** The [published Adafruit dimensions](https://www.adafruit.com/product/3144) give a 50.6 × 5.2 × 14.1 mm box. It clears the speaker chamber by 10.43 mm on the Pi alone. On the **AI HAT+ 2** the available projection at the flat is 13.224 mm. The housing overlaps the chamber by 0.876 mm before the wires turn. Do not use it in that layout. The green route in the illustrations assumes a shorter side exit. Verify pin engagement, electrical ratings, cooler clearance and wire bends before committing to a harness.

The [Würth 613040243121](https://uk.rs-online.com/web/p/pcb-sockets/2339490) right-angle PCB socket has a [manufacturer STEP](https://github.com/WurthElektronik/KiCad-Library/blob/ea8de7369d85ea1246c6ec5c44a7288314493d86/3dmodels/Connector_THT_Wurth.3dshapes/J_Wurth_WR-PHD_613040243121.step). With the solder tails towards the grille it also intersects the chamber on the HAT. The [Pi Hut 102876](https://thepihut.com/products/0-1-2x20-pin-strip-right-angle-female-header) has no confirmed matching STEP. Neither PCB socket accepts snap-in wire terminals.

Run [gpio_fit.py](gpio_fit.py) with the service CAD environment. Supply the downloaded Würth file via `--wurth path/to/file.step` for the second comparison. These tests cover the chamber only. They exclude a breakout PCB, solder, cable bends and manufacturing tolerances.

## Connections and routing

The [Pi 5 assembly](../../../../renders/Nodie-access-B-studio-exploded.png) and [optional HAT assembly](../../../../renders/Nodie-optional-HAT-exploded.png) show the same four bundles as the close-ups. The inline connector separates the audio wiring at the rear hatch. The purple USB-C extension stays attached to the hatch and plugs directly into the Pi. Switch off and unplug power before opening the hatch. Support the hatch, separate the audio connector by its housings and unplug the USB-C extension from the Pi before lifting the hatch away.

The [exploded render script](exploded_audio.py) draws the USB-C, microphone and amplifier cables through the sleeve. Only the rendering removes a section of wall. Each render checks the cable meshes against the uncut sleeve and one another. Those checks cover the illustration. The assembled checks below use separate paths. The orange pair bypasses the lifted chamber in these views. In the assembled device, feed it through the chamber seal. Use the [assembled harness](audio_harness.py) for clearance checks and measure wire lengths during dry fitting.

- **Green** carries eight conductors from the GPIO header to the disconnect. Reserve separate take-offs for the display on pins 2 and 6. The inline join is on the port-cover side. Check that the latch is reachable through the opening before final assembly.
- **Blue** routes the mic bundle around the outside of the cradle. Lay the individual wires flat at the rear edge of the mic PCB. Leave the acoustic port, seal and screw heads clear.
- **Yellow** connects to the amplifier input row. Split BCLK and LRCLK on the hatch side of the disconnect. Keep the two data lines separate.
- **Orange** represents the two insulated speaker leads. Route them through the Ø4.2 mm opening, then seal around them. The driver STEP omits solder tabs. The model ends in the space beside the driver where the tabs are expected. Verify tab angle, joint depth and insulation on the actual speaker.

## What the fit check covers

The [CadQuery check](audio_fit.py) compares each harness solid with the surrounding parts and the other harness solids. It allows intended contacts at the joints, pins, seal and board terminations. For the curved USB-C lead it subtracts the jacket radius and half the maximum sample spacing from the sampled distance. Reports show gaps below 5 mm. No unexpected intersections were found for these assumptions.

| Comparison | Nominal gap |
|---|---:|
| Cable bundle to its own GPIO socket edge | 0.46 mm |
| Ø2.8 mm speaker pair through the chamber hole | 0.70 mm radial |
| GPIO socket to Pi cooler or optional HAT heatsink | 0.71 mm |
| Mic solder joints to sleeve | 0.75 mm |
| Mic cable to cradle on the audio hatch | 2.46 mm |
| Inline connector to speaker chamber | 4.93 mm |
| [Pi-only harness](audio-check-standard.json) and [HAT harness](audio-check-hat.json) to USB-C jacket | No proximity below the 5 mm reporting threshold in the estimated route |
| [AI HAT+ 2](audio-check-hat.json) GPIO socket to flat chamber | 2.61 mm |
| AI HAT+ 2 wires leaving the socket to flat chamber | 1.22 mm |

Both harness checks load the same complete [enclosure STEP](Nodie-B-access.step). The [HAT check](hat-check.json) compares the drawing-based board, clips, pillars, GPIO header, heatsink and PCIe fold allowance with the enclosure, the board stack and the estimated USB-C lead. The ribbon is represented by reserved space. The [manufacturer’s dimensions](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html) are approximate. Check the actual connector bodies, screw lengths and thermal performance in the assembled case.

## Before committing to a full print

1. Measure the connector bodies including latches, crimp tails and wire bends. The illustrated harness assumes a 50.8 × 5.08 mm side-exit socket projecting 10 mm from its seat, and a 12 × 9 × 16 mm mated inline pair. No connector part number has been verified. A conventional upright jumper may exceed this space. Confirm pin engagement on the actual HAT stack.
2. Measure the insulated bundles. The assumed outside diameters are 3.7 mm for the trunk, 2.9 mm for the mic and 3.0 mm for the amp. Keep the mic solder row within 1.13 mm above the pads. Use the speaker test piece to check the insulated pair and the wire seal.
3. With power removed, trial fit the complete harness and verify hatch removal, strain relief and service slack. Check the latch, actual crimps, solder joints, bend radii and wire movement. The static check excludes the display leads, fan wires, service loops and actual PCIe ribbon sweep. Ensure the fan spins freely and no lead is trapped. Test capture and playback together.

## Rebuild

Run the [service export steps](README.md#rebuild-and-inspect) first. From this directory with the CAD environment active, run the following.

```sh
python audio_harness.py --step
python hat_visual.py
python hat_mount.py
python hat_check.py
python audio_fit.py standard hat
python reference.py --audio
```

The exploded assemblies also require the right-angle plug snapshot generated by `power_section.py` during the service export. The last command writes the assembly with purchased components and colour-coded audio envelopes to `local/B-access-with-audio.step`. The USB-C jacket is a separate clearance check. Use the [render environment](../../../../renders/README.md#rendering-workflow) with bpy 4.5, Lato and rsvg-convert to generate the labelled diagram.

```sh
python audio_view.py ../../../../renders/Nodie-audio-exploded 1840 12
python audio_view.py ../../../../renders/Nodie-optional-HAT-audio 1840 12 --hat
python ../product.py --studio --exploded --width 2350 --samples 8
python ../product.py --studio --exploded --hat --width 2200 --samples 8
python ../product.py --cutaway --hat --width 1440 --samples 9
```
