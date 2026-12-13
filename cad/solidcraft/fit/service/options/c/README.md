# C · Independent audio mounts

The speaker and microphone stay with the shell when the rear hatch comes off. Two screws from underneath pull the speaker shelf down onto the duct. Two from the crown pull the microphone up against its inlet. Each pair seats against printed stops with a fixed gap for the foam. The rear plate carries only the USB-C socket and amplifier.

[Mechanical STEP](Nodie-C.step) · [SolidCraft](Nodie-C.sc) · [Mic lead STEP](Mic-C.step) · [CAD checks](checks.json)

![C section showing independent speaker shelf and microphone](cutaway.png)
![C exploded assembly](exploded.png)
![Acoustic sections through the mic and speaker duct](detail.png)

## Parts and access

![Section through screwdriver wells, screws and brass inserts](access.png)
![Underside with the two shelf screw wells beside the grille](underside.png)

Use the [standard parts list](../../../../../../BOM.md) with **two extra M3 × 10 screws and two extra 5 mm M3 brass inserts**. Reuse the two M2 × 8 mic screws and two 3 mm M2 inserts in the saddle. Omit the sliding film strips. The loose shelf brings the printed part count to 12. All four clamp screws thread into metal.

| Joint | Outside access | Max. head Ø × height | Recess Ø | Through Ø | Nominal thread engagement |
|---|---|---|---|---|---|
| Shelf | Between front and rear feet, outside grille | 5.8 × 1.9 | 6.6 | 3.4 | 5 in M3 |
| Saddle | Either side of the top inlet | 3.8 × 1.5 | 4.8 | 2.4 | 3 in M2 |

All dimensions in mm. Use a slim straight driver parallel to the display face, 5° from desk vertical. The CAD checks sweep the head, a Ø4 × 75 shaft and Ø28 × 90 grip along the screw axis. The tightest new drive passage is at the crown with 0.4 mm radial clearance to the shaft. The feet can stay fitted. Check bit length, head style and actual insert size on the bench. A wide bit holder will not reach into the deep wells.

## Assembly order

1. Work unpowered. Keep the front and back open. Heat-set inserts flush on the bench, with shelf pilots Ø4.2 from below and saddle pilots Ø3.2 from above. Check actual screw reach and insertion depth. Both pairs have a 5 mm grip and 0.55 mm nominal clearance past the tip.
2. Assemble both modules outside the case. Attach the 6049 board with two M2 × 6 screws. Fit the speaker, driver and chamber foam, measured magnet pad and sealed wire exit. Secure the chamber from above with two M2.5 × 8 screws. The driver approaches these four screws before either module enters the shell.
3. Stick Ø36/32 × 1.0 closed-cell foam to the duct floor and Ø6.4/4.6 × 2.2 foam over the PCB port. Include adhesive in those thicknesses. Use the [standard template](../../gaskets.svg). Keep the opposite contact faces dry.
4. Load the shelf straight in from the open front 1 mm above the stops. Align the holes before lowering it. Hold it against the pads and start both underside screws. Alternate gently to seat both wings. The duct gap is 0.75 mm. Feed the mic through the same opening 1 mm below its stops. Lift it straight up and tighten both crown screws evenly. The mic gap is about 1.9 mm.
5. Check contact all around each ring with a removable transfer mark. Only the outer 1 mm of the duct ring overlaps the shelf continuously. The mic inlet is 0.5 mm off the PCB port centre. Check particularly for leakage at the rear of the shelf because the screw line is 10 mm ahead of the duct centre. Correct any bow or uneven contact before proceeding.
6. Fit the front stack. Route the mic wires under the right saddle support, then turn up at the rear solder row. Replace only **Mic branch** in either [audio overlay](../../AUDIO.md) with [Mic-C.step](Mic-C.step) at the same origin. The original route runs through the new support. Leave enough slack to reach the amplifier terminal and USB-C plug. Fit those components to the hatch on the bench and close it with four M3 × 8 screws.
7. For service, unplug power and support the rear hatch while disconnecting USB-C, the audio harness and the two speaker wires at the amp terminal. Label polarity before releasing the wires. The two acoustic seals stay compressed. To remove either module, open the front first and support it before backing out its clamp screws. Reverse the 1 mm lift or drop before moving it forward.

## Print and verify

Print the sleeve rear rim down, hatch outside face down, shelf duct face down and saddle flat base down. Inspect the horizontal screw passages and short internal bridges in the slicer. Clear any sag or support material before checking tool access. The four changed parts require a new slice. Existing production G-code belongs to Design B.

From the [service directory](../../README.md) with the baseline dependencies and reference cache ready, run `PYTHONPATH=.:$PYTHONPATH python options/c/design.py`. The generator rebuilds the carriers, reuses the baseline component datums and exports a separate assembly. Checks include conservative front-loading volumes, hatch clearance to the carriers, screw and insert geometry, tool approach, audio parts and static wiring and optional HAT overlays. Purchased parts and wiring overlays are separate from the mechanical STEP.

This is a CAD review. A print and dry fit still need to establish foam force, sealing, insert grip, screw-hole finish, flexible wire bend and service slack, acoustic performance and repeatability.

## Review files

[STEP assembly](Nodie-C.step) · [SolidCraft import](Nodie-C.sc) · [Changed STLs](parts/) · [Geometry checks](checks.json)

The STEP contains the mechanical parts. The SolidCraft file embeds that STEP with the four foam parts coloured red. The assembled and exploded views use the generated geometry in Blender Cycles with the [component references](../../../../../../renders/README.md). The cutaway highlights the illustrative USB-C path in orange. The exploded view shows the optional AI HAT+ 2 and omits the wiring. The diagram sections use the enclosure axes before applying the 5° tilt.

Each changed STL was checked as a closed volume and sliced individually in PrusaSlicer using the MK3S profile for Prusament PETG Carbon Fiber, a 0.4 mm nozzle and 0.20 mm layers. The sleeve trial used [snug supports](../../supports.ini) and a 3 mm brim, without the original project’s support blockers. The other trial slices used no supports. Check the preview for bridges, trapped support and fine details before printing. The baseline 3MF and printer files remain unchanged.

After generating the assembly above, run the following in the service directory using the project’s CAD environment, SolidCraft CLI and [Blender Python environment](../../../../../../renders/README.md) for their respective steps.

```sh
PYTHONPATH=. python options/c/parts.py
PYTHONPATH=. python options/c/detail.py
python gasket_style.py | solidcraft-cli run - --in options/c/Nodie-C.step --save options/c/Nodie-C.sc --param-check strict
python ../product.py --review --section --width 1600 --samples 7
python ../product.py --review --studio --exploded --hat --width 2200 --samples 7
PYTHONPATH=. python options/c/access.py
python ../product.py --review --underside --width 1360 --samples 7
```
