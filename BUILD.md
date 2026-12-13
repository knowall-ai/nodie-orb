# Build Nodie Orb

**[Option A build and two-plate projects](cad/solidcraft/fit/service/options/a/#print-option-a)** use 12 printed parts. Use the revised sleeve, hatch and speaker chamber plus the mic wedge. Fit the [1 mm duct and mic rings](cad/solidcraft/fit/service/options/a/foam.svg) with the mic ring on the wedge. Keep the standard driver and chamber rings. Use [M2 and M3 inserts](cad/solidcraft/fit/service/options/a/#heat-set-insert-access) and the matching M3 speaker sample. The 11-part print set, SD archive and flat seals below belong to the baseline design.

[Illustrated assembly guide](cad/solidcraft/fit/service/README.md) · [Print files](print/MK3S/README.md) · [Wiring diagram](cad/solidcraft/fit/service/AUDIO.md)

Print the same eleven parts for either configuration. Both use four 14 mm spacers between the display and the Pi 5.

| Configuration | Board mounting hardware |
|---|---|
| Raspberry Pi 5 | Four M2.5 × 18 mm screws |
| Pi 5 with [AI HAT+ 2](cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2) | Four M2.5 × 35 mm screws and four additional 16 mm plain spacers between the boards |

## Tools

Have callipers, an insert tip, a soldering iron, wire strippers, drivers to match your screws and a sharp foam cutter to hand. Use the matching crimp tool if you assemble your own harness.

## Assembly order

1. Check the [parts list](BOM.md) and [bench-test the display and audio](INSTALLATION.md).
2. Print [plate 00](print/MK3S/README.md) and [test the inserts, cable and speaker](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first).
3. Keep the speaker chamber and microphone saddle from plate 00. Print plates 01–03 to complete [the set](cad/solidcraft/fit/service/ACCESS.md#build-one-complete-set). Verify the [support locations](cad/solidcraft/fit/service/PRINTING.md).
4. Fit the inserts, install the card and [assemble the display and Pi](cad/solidcraft/fit/service/README.md#assemble-the-front).
5. [Assemble the audio hatch](cad/solidcraft/fit/service/README.md#assemble-the-rear). Check the [power lead route](renders/Nodie-power-route.png) and transfer the [socket and countersunk screws](BOM.md#rear-usb-c-power) from the sample to the hatch. Repeat the plug fit check.
6. [Fit the sliding seals](cad/solidcraft/fit/service/README.md#sliding-seals) while the front is open. Remove both guide strips. [Close the enclosure](cad/solidcraft/fit/service/README.md#close-and-service), attach the [four keyed feet](cad/solidcraft/fit/service/README.md#fit-the-four-feet) and fit the side panel. Check stability, cooling and audio.

[Pi 5 exploded view](renders/Nodie-access-B-studio-exploded.png) · [AI HAT+ 2 exploded view](renders/Nodie-optional-HAT-exploded.png) · [Interactive guide](cad/solidcraft/fit/service/exploded.html) · [Mechanical STEP](cad/solidcraft/fit/service/Nodie-B-access.step)
