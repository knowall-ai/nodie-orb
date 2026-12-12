# Build Nodie Orb

[Illustrated assembly guide](cad/solidcraft/fit/service/README.md) · [Print files](print/MK3S/README.md) · [Wiring diagram](cad/solidcraft/fit/service/AUDIO.md)

Print the same eleven parts for either configuration. Both use four 14 mm spacers between the display and the Pi 5.

| Configuration | Board mounting hardware |
|---|---|
| Raspberry Pi 5 | Four M2.5 × 18 mm screws |
| Pi 5 with [AI HAT+ 2](cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2) | Four M2.5 × 35 mm screws and four additional 16 mm plain spacers between the boards |

## Assembly order

1. Check the [parts list](BOM.md) and [bench-test the display and audio](INSTALLATION.md).
2. Print [plate 00](print/MK3S/README.md) and [test the inserts, cable and speaker](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first).
3. Print [one set of parts](cad/solidcraft/fit/service/ACCESS.md#build-one-complete-set). Verify the [support locations](cad/solidcraft/fit/service/PRINTING.md).
4. Fit the inserts, install the card and [assemble the display and Pi](cad/solidcraft/fit/service/README.md#assemble-the-front).
5. [Assemble the audio hatch](cad/solidcraft/fit/service/README.md#assemble-the-rear). Check the [power lead route](renders/Nodie-power-route.png) and test the [pan heads and socket](BOM.md#rear-usb-c-power) on the sample before fitting the hatch.
6. [Close the enclosure](cad/solidcraft/fit/service/README.md#close-and-service), attach the [four keyed feet](cad/solidcraft/fit/service/README.md#fit-the-four-feet) and fit the side panel. Check stability, cooling and audio.

[Pi 5 exploded view](renders/Nodie-access-B-studio-exploded.png) · [AI HAT+ 2 exploded view](renders/Nodie-optional-HAT-exploded.png) · [Interactive guide](cad/solidcraft/fit/service/exploded.html) · [Mechanical STEP](cad/solidcraft/fit/service/Nodie-B-access.step)
