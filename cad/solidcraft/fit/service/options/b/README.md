# Option B · Rear-facing acoustic seals

[Cutaway](cutaway.png) · [Exploded view](exploded.png) · [Seal detail](detail.png) · [STEP](Nodie-B.step) · [Checks](checks.json)

Both transducers face the screen. Two elbows in the sleeve feed the existing top microphone inlet and bottom speaker grille. The four rear M3 screws pull the hatch straight onto its four original stops. Each sound seal sees compression only in the final part of that motion. The hatch can be removed without disturbing the speaker clamp.

![Hatch and acoustic elbows](cutaway.png)

![Exploded mechanical assembly](exploded.png)

![Section of the two joints](detail.png)

## Assembly

1. Fit the existing two M2.5 bridge inserts and two M2 microphone board inserts in the new hatch posts. Omit the separate MEMS saddle, its two M2×8 screws and their inserts. Fit the USB socket and amplifier. Fit the microphone directly to the upper posts with the M2×6 screws, port facing out of the hatch assembly towards the screen.
2. Place the magnet pad in the cup. Feed the speaker pair through the angled Ø4.2 mm hole on the amplifier side and seal around the leads. Fit the driver, driver gasket and outer chamber gasket. Seat the annular clamp (STEP name `Speaker chamber`) on its two post ends with the M2.5×8 screws. Its shallow groove faces the display. All these fasteners are accessible with the hatch on the bench.
3. Use single-sided adhesive foam, with adhesive only on the recessed side. Centre the duct ring in the clamp groove and the mic ring in the fixed sleeve socket. Keep adhesive and wires clear of the sound paths. The pockets locate the foam. The backing keeps it in place with the hatch open.
4. Connect the leads and align the hatch with the rear rim. Tighten the four M3×8 screws diagonally in small steps until all four stops touch. If the plate rocks or bows, stop and check the harness and foam thickness. Further tightening cannot adjust the gap.

| Seal | OD × ID | Pocket depth | Closed gap |
| --- | --- | --- | --- |
| Duct | 36 × 32 mm | 0.30 mm | 0.75 mm |
| MEMS | 6.4 × 4.6 mm | 0.40 mm | 1.87–1.94 mm |

The STEP shows the mic seal to the highest board surface. The supplier model has 0.07 mm of surface relief. For example, 1.0 and 2.2 mm total free thickness including backing give nominal squeezes of 25% and 12–15%. Measure the actual foam and check for an even witness mark over both full rings. The 0.30 mm duct groove needs fine layers.

## Trade-offs and print trial

The body size, external openings and hatch fastening pattern stay unchanged. The 31 mm inlet turns through a 30 × 7.8 mm throat. The added bend and smaller section may change the sound. Check the speaker response, microphone pickup and leakage before selecting this design. The 2 mm installed magnet pad allowance depends on the actual driver depth. Allow for print shrinkage and alignment at the mic seat.

Print the hatch exterior down, the annular clamp flat with the groove up and the sleeve rear rim down after removing desk tilt. Inspect the elbow roofs and bridge spans carefully in the slicer. Try a section coupon before printing the full sleeve. Trapped support material could obstruct the acoustic paths. The original print plates and G-code do not include this alternative. Check the narrow wall at the lower bend (0.75 mm locally) for continuous extrusion and air leaks.

## Reproduce

Run from `cad/solidcraft/fit/service` with the project CadQuery environment and baseline mesh and component caches available.

```sh
PYTHONPATH=. python options/b/design.py
PYTHONPATH=. python options/b/verify.py
```

The generator starts with `Nodie-B-access.step` at `4be9ce1`. It exports the mechanical assembly and checks the STEP round trip. The second script checks interference involving changed parts against the assembly, supplier speaker, mic and amp geometry, HAT envelope and selected harness envelopes. It also checks axial withdrawal, rigid sealing lands, PCB support beneath the seal and acoustic openings. These checks do not predict airtightness. The changed speaker and mic tails still require a routing trial. This study has no physical assembly, print or acoustic test yet.

## Review files

[STEP assembly](Nodie-B.step) · [SolidCraft import](Nodie-B.sc) · [Changed STLs](parts/) · [Geometry checks](checks.json)

The STEP contains the mechanical parts. The SolidCraft file embeds that STEP with the four foam parts coloured red. The assembled and exploded views use the generated geometry in Blender Cycles with the [component references](../../../../../../renders/README.md). The cutaway highlights the illustrative USB-C path in orange. The exploded view shows the optional AI HAT+ 2 and omits the wiring. The diagram sections use the enclosure axes before applying the 5° tilt.

Each changed STL was checked as a closed volume and sliced individually in PrusaSlicer using the MK3S profile for Prusament PETG Carbon Fiber, a 0.4 mm nozzle and 0.20 mm layers. The sleeve trial used [snug supports](../../supports.ini) and a 3 mm brim, without the original project’s support blockers. The other trial slices used no supports. Check the preview for bridges, trapped support and fine details before printing. The baseline 3MF and printer files remain unchanged.

After generating the assembly above, run the following in the service directory using the project’s CAD environment, SolidCraft CLI and [Blender Python environment](../../../../../../renders/README.md) for their respective steps.

```sh
PYTHONPATH=. python options/b/parts.py
PYTHONPATH=. python options/b/detail.py
python gasket_style.py | solidcraft-cli run - --in options/b/Nodie-B.step --save options/b/Nodie-B.sc --param-check strict
python ../product.py --review --section --width 1600 --samples 7
python ../product.py --review --studio --exploded --hat --width 2200 --samples 7
```
