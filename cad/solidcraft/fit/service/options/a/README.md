# Option A · Opposed ramps

The inclined speaker shelf progressively squeezes the duct seal as the hatch closes. At the same time a small wedge above the microphone presses its seal against the roof. The four existing hatch screws hold the rear plate against its stops. **No extra screws are needed.** The final gap sets the squeeze. This design still slides across the foam during the last few millimetres of travel.

[Mechanical STEP](Nodie-A.step) · [SolidCraft](Nodie-A.sc) · [Numerical checks](checks.json) · [Foam cutting template](foam.svg)

Both seats have a **0.40 mm deep recess** formed by a raised outer rim. Allow 0.15 mm nominal radial play. The duct rim runs all the way around. On the mic wedge it stops beside each screw head. The compressed foam stands 0.35 mm above the rims vertically. The rims help locate the rings while the adhesive resists sliding. The four display posts hold the screen without a front gasket.

![Section through the two ramps](cutaway.png)

![Hatch, sleeve and microphone wedge separated for assembly](exploded.png)

![Detail of the inclined sealing surfaces](detail.png)

## Compact GPIO loom

The 104.3 mm enclosure and speaker chamber stay the same size. Choose the [socket orientation](../../AUDIO.md#individual-gpio-wires) before soldering the individual wires. On the optional AI HAT+ 2 the assumed insulated joints clear the chamber by only 0.324 mm. Measure the finished plug and trial-fit the hatch before powering up. The [static check](socket-fit.json) uses reference dimensions. The supplier socket still needs measuring.

![GPIO socket and speaker chamber in both board configurations](socket.png)

## Fit and assembly

| Joint | Ramp | Foam OD / ID projected onto XY | Seated gap normal to face | Squeeze | Last contact travel |
|---|---:|---:|---:|---:|---:|
| Speaker duct | 3.5° | 36 / 32 mm | 0.749 mm | 25.1% | 4.12 mm |
| Mic inlet | 8° | 7.2 / 5 mm | 0.743 mm | 25.7% | 1.85 mm |

1. Use the revised sleeve and audio hatch together. Follow the [rear assembly instructions](../../README.md#assemble-the-rear) for the electronics, speaker, cup and screws. Replace the two sliding seals with the rings above. Cut both from soft, single-sided adhesive foam measuring 1 mm including adhesive. The [A4 template](foam.svg) accounts for the slopes.
2. Centre the duct ring inside the sleeve recess, adhesive down. Keep the full bore open. The shelf overlaps only the outer 1 mm of this ring all the way around.
3. Attach the wedge's flat base to the mic PCB with a continuous ring of thin, electrically insulating transfer adhesive. Allow roughly 0.10 mm for this bond. The wedge centre is **0.5 mm towards the display** from the PCB sound port, aligned with the sleeve bore. Point the thick edge towards the rear plate. Stick the smaller foam ring between the raised edges of the inclined face. Keep adhesive out of the port. Allow both bonds to set.
4. Trial-fit by hand with the front open and power disconnected. Move the hatch straight towards the display. Stop if it catches. Withdraw it to check for wrinkles, lost adhesion, shifted rings and even contact. Once it seats by hand, secure the four original M3 × 8 screws evenly in their brass inserts. Never draw the plate home with the screws.

## What to verify on a print

Start with the sleeve rear annulus down and the hatch flat exterior down, following the [print notes](../../PRINTING.md). Print the wedge flat base down with fine layers. It is only 9 mm across. Check the small lips and both screw reliefs. Check the bore and smooth the ramps before measuring. Slice these parts afresh. The existing printer files are for the original parts.

The [checks](checks.json) cover both bearing bands, the mic board, inlet and duct, and local clearances at 19 hatch offsets from 0 to 50 mm. For withdrawal distance *d*, the nominal normal gap increases by *d* × sin(ramp angle). With 1 mm stock, the last 4.11 mm of tangential movement at the duct and 1.83 mm at the mic can rub. A 0.20 mm gap error changes squeeze by 20 percentage points. Measure actual gaps and adjust foam thickness. Check adhesion to the board, mic pickup, leakage and buzz after repeated removal. These are CAD checks. Foam deformation, cable movement, print quality and sound still need bench tests.

## Reproduce

From the service directory with the [CAD environment and component cache](../../README.md) prepared, run these commands. The generator uses the tracked Nodie-B-access.step as its starting assembly.

```sh
PYTHONPATH=. python options/a/design.py
PYTHONPATH=. python options/a/verify.py
PYTHONPATH=. python options/a/socket_fit.py
PYTHONPATH=. python options/a/socket_view.py
```

## Review files

[STEP assembly](Nodie-A.step) · [SolidCraft import](Nodie-A.sc) · [Changed STLs](parts/) · [Geometry checks](checks.json)

The STEP contains the mechanical parts. The SolidCraft file embeds that STEP with the four foam parts coloured red. The assembled and exploded views use the generated geometry in Blender Cycles with the [component references](../../../../../../renders/README.md). The cutaway highlights the illustrative USB-C path in orange. The exploded view shows the optional AI HAT+ 2 and omits the wiring. The diagram sections use the enclosure axes before applying the 5° tilt.

Each changed STL was checked as a closed volume and sliced individually in PrusaSlicer using the MK3S profile for Prusament PETG Carbon Fiber, a 0.4 mm nozzle and 0.20 mm layers for the sleeve and hatch. The mic wedge used 0.10 mm layers. The sleeve trial used [snug supports](../../supports.ini) and a 3 mm brim, without the original project’s support blockers. The other trial slices used no supports. Check the preview for bridges, trapped support and fine details before printing. The baseline 3MF and printer files remain unchanged.

After generating the assembly above, run the following in the service directory using the project’s CAD environment, SolidCraft CLI and [Blender Python environment](../../../../../../renders/README.md) for their respective steps.

```sh
PYTHONPATH=. python options/a/parts.py
PYTHONPATH=. python options/a/detail.py
python gasket_style.py | solidcraft-cli run - --in options/a/Nodie-A.step --save options/a/Nodie-A.sc --param-check strict
python ../product.py --review --section --width 1600 --samples 7
python ../product.py --review --studio --exploded --hat --width 2200 --samples 7
```
