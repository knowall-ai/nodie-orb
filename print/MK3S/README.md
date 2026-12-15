# Print Nodie Orb on the Prusa MK3S+

**[Print the 12-part build](../../cad/solidcraft/fit/service/options/a/#print-option-a)** with a 0.4 mm hardened steel nozzle and Prusament PETG Carbon Fiber. Download [Plate A](../../cad/solidcraft/fit/service/options/a/print/Nodie-Orb-Plate-A.3mf) and [Plate B](../../cad/solidcraft/fit/service/options/a/print/Nodie-Orb-Plate-B.3mf). Open both as separate projects and print by layer. Allow 23 h 23 min and 318.10 g for the standard hatch. [See the plate layouts](../../README.md#print-nodie-orb).

For the [ESP32-P4 alternative](../../cad/solidcraft/fit/service/options/a/P4.md), substitute [Plate A with spacers](../../cad/solidcraft/fit/service/options/a/print/Nodie-Orb-Plate-A-ESP32.3mf) and keep Plate B. The 16 parts take an estimated 23 h 31 min and 318.49 g.

## Earlier 11-part build

The SD archive and projects below use the older flat seals. Keep these files separate from the 12-part build.

Print all eleven parts on **two plates** in Prusament PETG Carbon Fiber. The same parts fit the Pi 5 alone and the [optional AI HAT+ 2](../../cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2). The four numbered plates below include three fit samples for a first build.

**Check the printer first.** These files assume an Original Prusa i3 MK3S+ with a **0.4 mm hardened nozzle** and 1.75 mm Prusament PETG Carbon Fiber. Check the fitted nozzle and use a textured or satin sheet as described in [Prusa’s material guide](https://www.prusa3d.com/product/prusament-petg-carbon-fiber-filament/). If your setup differs, open the 3MF as a project and slice it with your own settings.

## Two flat plates

Open each 3MF **as a project** to preserve the positions and individual support settings. Keep the saved arrangement and print by layer. The two large rings lie flat on the bed.

| Plate A · Sleeve and clamp | Plate B · Fascia, hatch and small parts |
|---|---|
| [![Clamp flat beside the sleeve on its rear rim](../../renders/Nodie-plate-A.png)](../../renders/Nodie-plate-A.png) | [![Hatch nested in the flat fascia with the feet and other parts around it](../../renders/Nodie-plate-B.png)](../../renders/Nodie-plate-B.png) |

These renders show the parts in their saved 3MF positions on a 10 mm grid. Use PrusaSlicer’s sliced preview to see the temporary supports, brim and skirt.

| Plate | PrusaSlicer project | Normal time | PETG-CF |
|---|---|---:|---:|
| A | [Sleeve and clamp](compact/Nodie-Two-Plates-A.3mf) | 13 h 59 m | 192.54 g |
| B | [Fascia, hatch, cover, chamber, mic saddle and four feet](compact/Nodie-Two-Plates-B.3mf) | 9 h 14 m | 126.03 g |
| **Total** | **11 parts** | **23 h 13 m** | **318.57 g** |

**Plate A** places the clamp and sleeve diagonally. The sleeve rests on its rear rim with a 3 mm brim. This layout omits the skirt to keep the toolpaths inside the bed. Only the sleeve needs supports. Its eight blockers keep the duct and small holes clear. Inspect the [internal ramps and bores](../../cad/solidcraft/fit/service/PRINTING.md#sleeve-supports) after printing.

<a href="../../renders/Nodie-sleeve-ramps.png"><img src="../../renders/Nodie-sleeve-ramps.png" width="440" alt="Looking through the rear opening at the microphone ramp above and the two port-cover ramps on the left"></a>

Green highlights the three 60° ramps printed as part of the sleeve. Leave them in place when removing supports. The upper ramp carries the mic inlet and the two on the left carry the port-cover inserts.

**Plate B** nests the audio hatch inside the fascia. Both sit directly on the sheet. No supports are needed. If you kept the chamber and mic saddle from plate 00, you can remove those two objects before slicing.

PrusaSlicer 2.9.4 sliced both projects without reporting toolpath conflicts. The estimates are from the slicer. These layouts still need a physical print test. The SD archive below contains the four numbered jobs.

## Start with the fit plate

1. [Download the four SD-card files](Nodie-B-MK3S-PETG-CF-SD.zip). Extract to a fresh folder, preview in PrusaSlicer and copy to the SD card. Use the matching fascia, clamp, sleeve and feet together.
2. Print **00-FIT** first. Check the inserts, [power socket and speaker](../../cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first) on the samples. Fit the socket in the 17–19 mm slots. Check the 90° screw seats and full plug insertion before plate 02. Keep the speaker chamber and mic saddle.
3. Print **01-FEET**. Try the FL foot on the raised end of the pilot coupon with a spare 5 mm long M3 insert and one M3 × 10 screw. Check the keyed pins, head recess and fit. Keep all four feet.
4. Use **02-FACE** for the fascia and hatch. Both print without supports. Check the [11 mm speaker bridge and USB-C slots](../../cad/solidcraft/fit/service/PRINTING.md#rear-hatch-without-supports) on the samples first.
5. Use **03-SHELL** last. Preserve the [eight support blockers](../../cad/solidcraft/fit/service/PRINTING.md#sleeve-supports) when re-slicing. Inspect all four foot pads, the grille and the port window before [assembly](../../cad/solidcraft/fit/service/README.md).

## Plates and estimates

| PrusaSlicer project | SD file | Supports and brim | Normal time | PETG-CF |
|---|---|---|---:|---:|
| [00 · Fit samples and hardware](00-Fit-and-hardware.3mf) | `00-FIT.gcode` | None | 3 h 05 m | 37.84 g |
| [01 · Clamp, cover and four feet](01-Clamp-and-feet.3mf) | `01-FEET.gcode` | None | 3 h 57 m | 52.16 g |
| [02 · Fascia and audio hatch](02-Fascia-and-hatch.3mf) | `02-FACE.gcode` | None | 6 h 07 m | 84.61 g |
| [03 · Sleeve](03-Ported-sleeve.3mf) | `03-SHELL.gcode` | Snug supports, eight blockers, 3 mm brim | 12 h 08 m | 168.85 g |
| **Four plates** | | | **25 h 17 m** | **343.46 g** |

PrusaSlicer 2.9.4 estimated the totals before rounding individual times. The plates use 0.20 mm layers, 15% grid infill and three perimeters, except for plate 02 which uses four to reinforce the insert bosses. Only the sleeve uses supports, about 3.41 g excluding the brim and skirt. The sleeve has 6 mm support spacing and a 35° threshold. The nozzle and bed start at 260 °C and 85 °C, then run at 265 °C and 90 °C. The sleeve stands on the rear rim.

All four projects were sliced and the 14 meshes checked against the [source STLs](../../cad/solidcraft/fit/service/print). Check first-layer adhesion on each plate. Inspect the sleeve after support removal and dry-fit the parts before installing the electronics. Re-slice after any geometry or material change.
