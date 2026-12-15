# Build Nodie Orb

[Wired exploded view](cad/solidcraft/fit/service/options/a/exploded.png) · [Print projects](cad/solidcraft/fit/service/options/a/#print-option-a) · [Wiring guide](cad/solidcraft/fit/service/AUDIO.md) · [Mechanical STEP](cad/solidcraft/fit/service/options/a/Nodie-A.step)

Print Plates A and B for either processor. The Pi 5 uses 12 of the 16 printed pieces. Save the four 3.30 mm spacers inside the clamp opening for an ESP32-P4 build. For the integrated display, follow the [ESP32-P4 build guide](cad/solidcraft/fit/service/options/a/P4.md) instead.

Both Pi configurations use four separate 14 mm spacers between the display and the Pi 5. The clamp seats directly on the Pi display posts.

| Configuration | Board mounting hardware |
|---|---|
| Raspberry Pi 5 | Four M2.5 × 18 mm screws |
| Pi 5 with [AI HAT+ 2](cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2) | Four M2.5 × 35 mm screws and four additional 16 mm plain spacers between the boards |

The [Pi display](BOM.md#electronics) connects to CAM/DISP 1 with a 22-pin opposite-contact ribbon. The rear USB-C input powers the Pi. A short internal lead carries 5 V and ground from the Pi to the display. The ESP32-P4 module powers its own panel. Both builds take one external power cable. Follow the [display setup guide](INSTALLATION.md#2-waveshare-4-dsi-touch-c-on-pi-5) with the Pi unplugged. See the [assembled display leads](cad/solidcraft/fit/service/options/a/display.png) and [cable overlays](cad/solidcraft/fit/service/options/a/#pi-display-leads). Fit the screen ends before mounting the Pi. Dry-fit the ribbon through the clamp relief and check the fold, socket latches and fan clearance before closing the case. The [exploded drawing](cad/solidcraft/fit/service/options/a/exploded.png) stretches the leads to separate the parts.

## Tools

Have callipers, an insert tip, a soldering iron, wire strippers, drivers to match your screws and a sharp foam cutter to hand. Use the matching crimp tool if you assemble your own harness.

## Assembly order

1. Check the [parts list](BOM.md) and [bench-test the display and audio](INSTALLATION.md).
2. Test the [insert pilots](cad/solidcraft/fit/service/print/Pilot-coupon.stl) at Ø3.2 and Ø4.2 mm. Leave the Ø3.8 mm pilot empty. Try the [M3 speaker sample](cad/solidcraft/fit/service/options/a/parts/Speaker-test.stl) with the [matching chamber](cad/solidcraft/fit/service/options/a/parts/Speaker-chamber.stl) and the real driver. Check the [standard power sample](cad/solidcraft/fit/service/print/Power-test.stl) or the [optional Amazon socket and clamp sample](cad/solidcraft/fit/service/options/a/slotted/#fit-test).
3. Open [Plate A](cad/solidcraft/fit/service/options/a/print/Nodie-Orb-Plate-A.3mf) and [Plate B](cad/solidcraft/fit/service/options/a/print/Nodie-Orb-Plate-B.3mf) separately in PrusaSlicer. Follow the [print settings](cad/solidcraft/fit/service/options/a/#print-option-a). Plate B includes the chamber and the standard Pimoroni hatch. If using the Amazon extension, replace the hatch with the [slotted part](cad/solidcraft/fit/service/options/a/slotted/Option-A-slotted-hatch.stl), reslice and keep both sample clamps.
4. Check [iron access and insert locations](cad/solidcraft/fit/service/options/a/#heat-set-insert-access) on the loose parts. Install the brass inserts before the electronics. Install the microSD card and [assemble the display and Pi](cad/solidcraft/fit/service/README.md#assemble-the-front).
5. Fit the driver and chamber rings and secure the speaker chamber with [two low-profile M3 × 8 mm screws](cad/solidcraft/fit/service/options/a/#speaker-hardware) before mounting the socket, microphone or amplifier. Follow the [power connection guide](README.md#how-the-usb-c-power-lead-connects) and [audio wiring instructions](cad/solidcraft/fit/service/AUDIO.md#connections-and-routing). Check the actual cable bends and GPIO clearance.
6. Follow the [angled seal instructions](cad/solidcraft/fit/service/options/a/#fit-and-assembly) for the duct ring and microphone wedge. With the front open, feed the internal lead through the sleeve, plug it into the Pi and connect the audio harness. Check that the wires clear the fan. Test the hatch by hand. Inspect the foam for movement before tightening the four hatch screws. Stop if the hatch binds.
7. Slide the front assembly in without pinching any wires. When the rims meet evenly, fit the four side M3 × 10 mm screws. Attach the [four keyed feet](cad/solidcraft/fit/service/README.md#fit-the-four-feet) and fit the side panel. Check stability, cooling and audio.
