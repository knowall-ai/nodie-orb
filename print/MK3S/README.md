# Print Nodie Orb on the Prusa MK3S+

The same plates serve the Pi 5 alone and the [optional AI HAT+ 2](../../cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2). Print all eleven parts and three fit samples in **Prusament PETG Carbon Fiber** on four plates. The [four keyed feet](../../cad/solidcraft/fit/service/README.md#fit-the-four-feet) print alongside the clamp and port cover. The rear hatch nests inside the fascia. These positions keep the visible faces flat and the speaker duct clear.

**Check the printer first.** These files assume an Original Prusa i3 MK3S+ with a **0.4 mm hardened nozzle** and 1.75 mm Prusament PETG Carbon Fiber. Check the fitted nozzle and use a textured or satin sheet as described in [Prusa’s material guide](https://www.prusa3d.com/product/prusament-petg-carbon-fiber-filament/). If your setup differs, open the 3MF as a project and slice it with your own settings.

## Start with the fit plate

1. [Download the four SD-card files](Nodie-B-MK3S-PETG-CF-SD.zip). Extract to a fresh folder, preview in PrusaSlicer and copy to the SD card. Use the matching fascia, clamp, sleeve, feet and [seam gasket](../../cad/solidcraft/fit/service/gaskets.svg) together.
2. Print **00-FIT** first. Check the inserts, [power socket and speaker](../../cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first) on the samples. Fit the socket in the 17–19 mm slots. Check that the plug clears both exposed M3 × 6 pan heads before plate 02. Keep the speaker chamber and mic saddle.
3. Print **01-FEET**. Try the FL foot on the raised end of the pilot coupon with a spare 5 mm long M3 insert and one M3 × 10 screw. Check the keyed pins, head recess and fit. Keep all four feet.
4. Use **02-FACE** for the fascia and hatch. Both print without supports. Check the [11 mm speaker bridge and USB-C slots](../../cad/solidcraft/fit/service/PRINTING.md#rear-hatch-without-supports) on the samples first.
5. Use **03-SHELL** last. Preserve the [five support blockers](../../cad/solidcraft/fit/service/PRINTING.md#sleeve-supports) when re-slicing. Inspect all four foot pads, the grille and the port window before [assembly](../../cad/solidcraft/fit/service/README.md).

## Plates and estimates

| PrusaSlicer project | SD file | Supports and brim | Normal time | PETG-CF |
|---|---|---|---:|---:|
| [00 · Fit samples and hardware](00-Fit-and-hardware.3mf) | `00-FIT.gcode` | None | 3 h 03 m | 37.52 g |
| [01 · Clamp, cover and four feet](01-Clamp-and-feet.3mf) | `01-FEET.gcode` | None | 3 h 57 m | 52.16 g |
| [02 · Fascia and audio hatch](02-Fascia-and-hatch.3mf) | `02-FACE.gcode` | None | 6 h 03 m | 84.06 g |
| [03 · Sleeve](03-Ported-sleeve.3mf) | `03-SHELL.gcode` | Snug supports, five blockers, 3 mm brim | 12 h 23 m | 170.25 g |
| **Four plates** | | | **25 h 26 m** | **343.99 g** |

PrusaSlicer 2.9.4 estimated the totals before rounding individual times. The plates use 0.20 mm layers, 15% grid infill and three perimeters, except for plate 02 which uses four to reinforce the insert bosses. Only the sleeve uses supports, about 4.68 g excluding the brim and skirt. The sleeve has 6 mm support spacing and a 35° threshold. The nozzle and bed start at 260 °C and 85 °C, then run at 265 °C and 90 °C. The sleeve stands on the rear rim.

All four projects were sliced and the 14 meshes checked against the [source STLs](../../cad/solidcraft/fit/service/print). Check first-layer adhesion on each plate. Inspect the sleeve after support removal and dry-fit the parts before installing the electronics. Re-slice after any geometry or material change.
