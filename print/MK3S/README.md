# Nodie B on the Prusa MK3S+

These plates build the [enclosure with removable side cover and Adafruit 6049 microphone](../../cad/solidcraft/fit/service/ACCESS.md). The case uses Prusament PETG Carbon Fiber, matching the FOSSA ATM backbox and door. The two front feet use flexible TPU. The small rear flat prints as part of the sleeve.

**Use the latest plate 04 and `04-SHELL.gcode` for the shared sound passage.** Keep the [local support blocker](../../cad/solidcraft/fit/service/PRINTING.md#part-orientation-and-finish) when re-slicing. Plates 00 and 03 use recessed USB-C screws on fixed 25 mm centres. Test the socket sample before printing the full hatch.

**Check the printer first.** These G-code files assume an Original Prusa i3 MK3S+ with a **0.4 mm hardened nozzle** and 1.75 mm Prusament PETG Carbon Fiber. Check the fitted nozzle and use a textured or satin sheet as described in [Prusa’s material guide](https://www.prusa3d.com/product/prusament-petg-carbon-fiber-filament/). If your setup differs, open the 3MF as a project and slice it with your own settings.

## Start with the fit plate

1. [Download the SD-card ZIP](Nodie-B-MK3S-04-PETG-CF-SD.zip), extract it and copy the five `.gcode` files to the SD card. Preview the files in PrusaSlicer. Print **00-FIT.gcode** first.
2. Test the brass inserts, the [USB-C panel mount](../../BOM.md#rear-usb-c-power) and the speaker on the three samples. The speaker drawing and STEP disagree on depth. Check cone clearance, terminals and pad compression with the real driver. Keep the speaker chamber and microphone saddle for the final assembly.
3. Open [the feet project](05-Feet-FLEX.3mf) and select your TPU profile in place of Generic FLEX. Print one foot first and test its barb in the coupon. Slice the second foot once the fit is good. The ZIP excludes TPU toolpaths because the spool is unspecified.
4. Check the [assembly sequence](../../cad/solidcraft/fit/service/README.md#close-and-service) and [support removal points](../../cad/solidcraft/fit/service/PRINTING.md) before the long body print. Use the low-profile NBK screws from the [parts list](../../BOM.md#fasteners-and-soft-parts) for the socket.

## Plates and estimates

| PrusaSlicer project | SD file | Supports and brim | Normal time | PETG-CF |
|---|---|---|---:|---:|
| [00 · Fit samples and hardware](00-Fit-and-hardware.3mf) | `00-FIT.gcode` | Snug supports | 2 h 09 m | 25.61 g |
| [01 · Fascia](01-Fascia.3mf) | `01-FACE.gcode` | None | 2 h 31 m | 36.78 g |
| [02 · Clamp and port cover](02-Clamp.3mf) | `02-CLAMP.gcode` | None | 2 h 43 m | 37.75 g |
| [03 · Audio hatch](03-Audio-hatch.3mf) | `03-HATCH.gcode` | Snug supports | 3 h 10 m | 38.56 g |
| [04 · Sleeve with shared sound passage](04-Ported-sleeve.3mf) | `04-SHELL.gcode` | Snug supports, duct blocker, 3 mm brim | 11 h 15 m | 155.24 g |
| **Five rigid plates** | | | **21 h 50 m** | **293.94 g** |
| [05 · Two TPU feet](05-Feet-FLEX.3mf) | Slice for your spool | 4 mm brim | — | — |

PrusaSlicer 2.9.4 estimated the totals before rounding individual times. The rigid plates use 0.20 mm layers, three perimeters and 15% grid infill. The nozzle and bed start at 260 °C and 85 °C, then run at 265 °C and 90 °C. The sleeve stands on the rear rim. Keep the saved orientations when re-slicing.

All six projects were sliced and the 12 meshes checked against the [source STLs](../../cad/solidcraft/fit/service/print). These are prototype files. Physical fit, print quality and support removal still need a trial. Re-slice after any geometry or material change.
