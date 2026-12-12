# Nodie Orb audio harness

[Wiring table](../../../../INSTALLATION.md#3-design-b-audio-bench-test) · [Parts list](../../../../BOM.md) · [Pi 5 harness STEP](audio-pi.step) · [AI HAT+ 2 harness study STEP](audio-hat.step)

[![Exploded Pi audio wiring with the removable hatch connector separated](../../../../renders/Nodie-audio-exploded.png)](../../../../renders/Nodie-audio-exploded.png)

The drawing separates the Pi, the GPIO plug and the two halves of the inline connector. Colours identify cable bundles. Each STEP overlay uses assembled coordinates with the same 5° tilt as the mechanical assembly. These parts reserve space for wiring. Leave them out of the print.

## Optional AI HAT+ 2

[![Optional Raspberry Pi AI HAT+ 2 between the Pi cooler and the proposed audio connector](../../../../renders/Nodie-optional-HAT-audio.png)](../../../../renders/Nodie-optional-HAT-audio.png)

The [HAT cutaway](../../../../renders/Nodie-optional-HAT-cutaway.png) shows the 8 mm gap between the two halves of the trial shell and the centred USB-C lead in orange. The [exploded assembly](../../../../renders/Nodie-optional-HAT-exploded.png) shows the board above the Pi 5 Active Cooler, with the HAT heatsink facing the rear. The standard Pi-only build omits the HAT and its mounting hardware. The HAT needs the trial flat-sided speaker cup and more space behind the Pi. The image shows the current shell for orientation. The deeper shell is still a design study.

The HAT uses a PCIe ribbon for data. The drawing omits that ribbon to show the proposed audio plug on the stacking header. [Raspberry Pi's assembly guide](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html) describes the mounting sequence. The board outline and mounting points follow the dimensional drawing. Pin projection, fin detail and connector shapes are illustrative. Check exposed pin length, display power access and ribbon routing with the hardware before relying on this layout.

## Connections and routing

The [Pi 5 assembly](../../../../renders/Nodie-access-B-studio-exploded.png) and [optional HAT assembly](../../../../renders/Nodie-optional-HAT-exploded.png) show the same four bundles as the close-ups. The inline connector separates the audio wiring at the rear hatch. The purple USB-C extension stays attached to the hatch and plugs directly into the Pi. Switch off and unplug power before opening the hatch. Support the hatch, separate the audio connector by its housings and unplug the USB-C extension from the Pi before lifting the hatch away.

The [exploded render script](exploded_audio.py) draws the USB-C, microphone and amplifier cables through the sleeve. Only the rendering removes a section of wall. Each render checks the cable meshes against the uncut sleeve and one another. Those checks cover the illustration. The assembled checks below use separate paths. The orange pair bypasses the lifted chamber in these views. In the assembled device, feed it through the chamber seal. Use the [assembled harness](audio_harness.py) for clearance checks and measure wire lengths on a trial build.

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
| GPIO socket to Pi cooler or trial HAT heatsink | 0.71 mm |
| Mic solder joints to sleeve | 0.75 mm |
| Mic cable to cradle on the audio hatch | 2.46 mm |
| Inline connector to speaker chamber | 4.93 mm |
| [Standard hatch](audio-check-standard.json) mic cable to USB-C jacket | At least 1.36 mm in the sampled route |
| [Centred socket study](audio-check-centred.json) mic cable to USB-C jacket | At least 2.17 mm in the sampled route |
| [AI HAT+ 2 study](audio-check-hat.json) GPIO socket to flat chamber | 2.61 mm |
| AI HAT+ 2 study wires leaving the socket to flat chamber | 1.22 mm |

The standard and centred checks use the current depth and round chamber. The HAT trial uses the centred socket, a flat wall on the sealed cup and the rear assembly moved back 8 mm. [Raspberry Pi's dimensional drawings](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html) inform the simplified HAT, heatsink and mounting volumes. For this check the sleeve is split at 52 mm and its rear section translated. The 8 mm join remains unmodelled. The HAT overlay is for layout review only.

## Before committing to a full print

1. Measure the connector bodies including latches, crimp tails and wire bends. The study allows a 50.8 × 5.08 mm side-exit socket projecting 10 mm from its seat, and a 12 × 9 × 16 mm mated inline pair. No connector part number has been verified. A conventional upright jumper may exceed this space. Confirm pin engagement on the actual HAT stack.
2. Measure the insulated bundles. The assumed outside diameters are 3.7 mm for the trunk, 2.9 mm for the mic and 3.0 mm for the amp. Keep the mic solder row within 1.13 mm above the pads. Use the speaker test piece to check the insulated pair and the wire seal.
3. With power removed, trial fit the complete harness and verify hatch removal, strain relief and service slack. Check the latch, actual crimps, solder joints, bend radii and wire movement. The static check excludes the display leads, fan wires, service loops and actual PCIe ribbon sweep. Ensure the fan spins freely and no lead is trapped. Test capture and playback together.

## Rebuild

Run the [service export steps](README.md#rebuild-and-inspect) first. From this directory with the CAD environment active, run the following.

```sh
python audio_harness.py --step
python hat_visual.py
python audio_fit.py standard centred hat
python reference.py --audio
```

The exploded assemblies also require the right-angle plug snapshot generated by `power_section.py` during the service export. The last command writes the current-depth assembly with purchased components and colour-coded audio envelopes to `local/B-access-with-audio.step`. The USB-C jacket is a separate clearance check. Use the [render environment](../../../../renders/README.md#rendering-workflow) with bpy 4.5, Lato and rsvg-convert to generate the labelled diagram.

```sh
python audio_view.py ../../../../renders/Nodie-audio-exploded 1840 12
python audio_view.py ../../../../renders/Nodie-optional-HAT-audio 1840 12 --hat
python ../product.py --studio --exploded --width 2350 --samples 8
python ../product.py --studio --exploded --hat --width 2200 --samples 8
python ../product.py --cutaway --hat --width 1440 --samples 9
```
