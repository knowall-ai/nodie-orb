# Nodie B on the Prusa MK3S+

These plates build the [ported enclosure with the Adafruit 6049 microphone](../../cad/solidcraft/fit/service/ACCESS.md). The case uses Prusament PETG Carbon Fiber, matching the FOSSA ATM backbox and door. The three detachable feet use flexible TPU.

**Check the printer first.** These G-code files assume an Original Prusa i3 MK3S+ with a **0.4 mm hardened nozzle** and 1.75 mm Prusament PETG Carbon Fiber. Check the fitted nozzle and use a textured or satin sheet as described in [Prusa’s material guide](https://www.prusa3d.com/product/prusament-petg-carbon-fiber-filament/). If your setup differs, open the 3MF as a project and slice it with your own settings.

## Start with the fit plate

1. [Download the SD-card ZIP](Nodie-B-MK3S-04-PETG-CF-SD.zip), extract it and copy the five `.gcode` files to the SD card. Preview the files in PrusaSlicer. Print **00-FIT.gcode** first.
2. Test the brass inserts, the unplugged power lead and the speaker on the three samples. The speaker drawing and STEP disagree on depth. Check cone clearance, terminals and pad compression with the real driver. Keep the speaker chamber, cable shoe, cable jaw and microphone saddle for the final assembly.
3. Open [the feet project](05-Feet-FLEX.3mf) and select your TPU profile in place of Generic FLEX. Print one foot first and test its barb in the coupon. Slice the remaining two once the fit is good. The ZIP excludes TPU toolpaths because the spool is unspecified.
4. Check the [assembly sequence](../../cad/solidcraft/fit/service/README.md#close-and-service) and [support removal points](../../cad/solidcraft/fit/service/PRINTING.md) before the long body print. Tighten the split cable clamp before fastening it to the hatch.

## Plates and estimates

| PrusaSlicer project | SD file | Supports and brim | Normal time | PETG-CF |
|---|---|---|---:|---:|
| [00 · Fit samples and hardware](00-Fit-and-hardware.3mf) | `00-FIT.gcode` | Snug supports | 2 h 31 m | 28.82 g |
| [01 · Fascia](01-Fascia.3mf) | `01-FACE.gcode` | None | 2 h 31 m | 36.78 g |
| [02 · Clamp](02-Clamp.3mf) | `02-CLAMP.gcode` | None | 1 h 50 m | 24.01 g |
| [03 · Audio hatch](03-Audio-hatch.3mf) | `03-HATCH.gcode` | Snug supports | 3 h 07 m | 38.16 g |
| [04 · Ported sleeve](04-Ported-sleeve.3mf) | `04-BODY.gcode` | Snug supports, 3 mm brim | 9 h 51 m | 142.49 g |
| **Five rigid plates** | | | **19 h 51 m** | **270.26 g** |
| [05 · Three TPU feet](05-Feet-FLEX.3mf) | Slice for your spool | 4 mm brim | — | — |

PrusaSlicer 2.9.4 estimated the totals before rounding individual times. The rigid plates use 0.20 mm layers, three perimeters and 15% grid infill. The nozzle and bed start at 260 °C and 85 °C, then run at 265 °C and 90 °C. The sleeve stands on the rear rim. Keep the saved orientations when re-slicing.

All six projects were sliced and the 14 meshes checked against the [source STLs](../../cad/solidcraft/fit/service/print). These are prototype files. Physical fit, print quality and support removal still need a trial. Re-slice after any geometry or material change.
