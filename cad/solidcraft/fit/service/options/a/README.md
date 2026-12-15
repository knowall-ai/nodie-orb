# Option A · Opposed ramps

The inclined speaker shelf progressively squeezes the duct seal as the hatch closes. At the same time a small wedge above the microphone presses its seal against the roof. The four existing hatch screws hold the rear plate against its stops. **No extra screws are needed.** The final gap sets the squeeze. This design still slides across the foam during the last few millimetres of travel.

[Mechanical STEP](Nodie-A.step) · [SolidCraft](Nodie-A.sc) · [Numerical checks](checks.json) · [Foam cutting template](foam.svg) · [ESP32-P4 mount](P4.md)

Both seats have a **0.40 mm deep recess** formed by a raised outer rim. Allow 0.15 mm nominal radial play. The duct rim runs all the way around. On the mic wedge it stops beside each screw head. The compressed foam stands 0.35 mm above the rims vertically. The rims help locate the rings while the adhesive resists sliding. The four display posts hold the screen without a front gasket.

![Section through the two ramps](cutaway.png)

[![Exploded assembly with the optional AI HAT+ 2, right-angle socket and wiring through the sleeve](exploded.png)](exploded.png)

**Purple** connects the rear USB-C port to the Pi. **Green** runs from the GPIO socket to the inline audio connector. **Blue** goes to the microphone and **yellow** to the amplifier. Feed the **orange** speaker pair through the Ø4.2 mm chamber hole before sealing it. See the [wiring and bundle limits](../../AUDIO.md#connections-and-routing).

![Detail of the inclined sealing surfaces](detail.png)

## Pi display leads

[Open front assembly](display.png) · [Pi 5 cable STEP](display-pi.step) · [Pi 5 with AI HAT+ 2 cable STEP](display-hat.step)

Import one cable overlay at the origin alongside [Nodie-A.step](Nodie-A.step). Each contains three non-printing solids at the same 5° desk angle. The mechanical STEP and SolidCraft enclosure stay independent of the electronics.

- **Turquoise** shows the [Waveshare 22-pin, opposite-contact ribbon](https://www.waveshare.com/wiki/4-DSI-TOUCH-C). The drawing reserves an 11.5 × 0.30 mm strip with a nominal 200 mm centreline. The return loop sits between the display and Pi. It passes around the microSD edge of the board and over the cooler or optional HAT to the Pi.
- **Red and white** show two Ø1.3 mm wire envelopes from the display power socket to the [right-angle GPIO breakout](../../AUDIO.md#connections-and-routing). Physical pins 2 and 6 carry 5 V and ground. The solder tails point down on the Pi and up on the HAT. Check continuity with power disconnected. Never infer polarity from wire colours.

The [surface check](display_check.py) found no crossings between the three leads or against the uncut mechanical and component meshes in either layout. It also checks the sampled path of the standard USB-C extension. The ribbon and wire sizes are estimates. The models stop at the socket mouths and insulated tails. They omit plug bodies on the display lead, insertion depth, the PCIe ribbon, the fan lead and the individual audio wires. They do not establish a safe bend radius or prove that a flat ribbon can take the illustrated turns. Test with the actual leads before fastening the boards. Keep the fan intake clear and check for pinching when closing the shell.

## Heat-set insert access

Use **12 M2 × 3 mm** and **14 M3 × 5 mm** knurled brass inserts. The second number is the insert length. The exploded view groups the 26 simplified inserts at 3× scale. Fit them flush in the five loose printed parts before adding the electronics, seals or feet.

| Part | M2 | M3 | Where to press |
|---|---:|---:|---|
| Fascia | 4 | | From the rear, through the Ø4.5 mm reliefs |
| Display clamp | | 4 | Inwards from the outer face of each ear |
| Sleeve | 2 | 8 | M2 through the uncovered side opening, M3 from the rear for the hatch and from underneath for the feet |
| Audio hatch | 4 | 2 | M2 at the mic cradle and amplifier, M3 straight down the two speaker posts |
| MEMS saddle | 2 | | From the mic board side before mounting the saddle |

**Check the iron cold.** Measure from the tip’s pressing face to the start of the wide grip. The [CAD check](insert-access.json) cleared all 26 seats with a Ø4 mm M2 tip or Ø5 mm M3 tip for the first 5 mm, Ø7 mm to 15 mm, Ø16 mm to 65 mm and a Ø32 mm grip beyond. A shorter profile with a Ø28 mm grip starting at 55 mm hit the mic cradle at both speaker posts. These are example tool dimensions. Check the actual tip, blind hole depth and straight approach on the loose parts.

![Two iron profiles compared at the speaker posts](insert-access.png)

### Speaker hardware

The hatch and chamber share **M3 × 8 mm** low-profile screws. Use six in total, four on the hatch and two on the chamber. Head limit Ø5.8 × 1.9 mm. The Ø6.8 mm posts on 51.8 mm centres have Ø4.2 mm pilots and a 1.3 mm wall. The ear holes are Ø3.4 mm. The CAD gives 5 mm of thread engagement through each 3 mm ear. Fit the chamber before the USB socket, microphone or amplifier. The Pi still uses M2.5 screws in the display's metal posts.

Test the Ø3.2 mm and Ø4.2 mm pilots on the [coupon](../../print/Pilot-coupon.stl) with the chosen inserts. Leave the Ø3.8 mm hole empty. Use the [M3 speaker sample](parts/Speaker-test.stl) and [matching chamber](parts/Speaker-chamber.stl) to check the real insert, screw length, driver and gaskets first. The sample is a separate test print. Allow four spare M3 inserts for the pilot, foot and two sample posts, plus one spare M2.

## Compact GPIO loom

The flat wall of the [speaker chamber](parts/Speaker-chamber.stl) moves 1 mm towards the magnet. The wall stays 1.6 mm thick. The circular rim, mounting centres, grille, speaker position and 104.3 mm case depth stay fixed. The [driver check](checks.json) gives 1.31 mm to the added material. The minimum clearance at the driver flange remains 0.60 mm.

Choose the [socket orientation](../../AUDIO.md#individual-gpio-wires) before soldering. With the AI HAT+ 2, the [static check](socket-fit.json) gives 1.32 mm from the insulated joints to the flat wall and 0.795 mm from the socket body to the sloped transition. The model uses a reference socket. Check the finished plug, lead bends and hatch travel with the actual parts.

![GPIO socket and speaker chamber in both board configurations](socket.png)

## Fit and assembly

| Joint | Ramp | Foam OD / ID projected onto XY | Seated gap normal to face | Squeeze | Last contact travel |
|---|---:|---:|---:|---:|---:|
| Speaker duct | 3.5° | 36 / 32 mm | 0.749 mm | 25.1% | 4.12 mm |
| Mic inlet | 8° | 7.2 / 5 mm | 0.743 mm | 25.7% | 1.85 mm |

1. Use the revised sleeve, audio hatch, speaker chamber and mic wedge together. Follow the [rear assembly sequence](../../README.md#assemble-the-rear) with the [M3 speaker hardware](#speaker-hardware) above. Replace the two sliding seals with the rings above. Cut both from soft, single-sided adhesive foam measuring 1 mm including adhesive. The [A4 template](foam.svg) accounts for the slopes.
2. Centre the duct ring inside the sleeve recess, adhesive down. Keep the full bore open. The shelf overlaps only the outer 1 mm of this ring all the way around.
3. Attach the wedge's flat base to the mic PCB with a continuous ring of thin, electrically insulating transfer adhesive. Allow roughly 0.10 mm for this bond. The wedge centre is **0.5 mm towards the display** from the PCB sound port, aligned with the sleeve bore. Point the thick edge towards the rear plate. Stick the smaller foam ring between the raised edges of the inclined face. Keep adhesive out of the port. Allow both bonds to set.
4. Trial-fit by hand with the front open and power disconnected. Move the hatch straight towards the display. Stop if it catches. Withdraw it to check for wrinkles, lost adhesion, shifted rings and even contact. Once it seats by hand, secure the four original M3 × 8 screws evenly in their brass inserts. Never draw the plate home with the screws.

## Print Option A

For the 30 cm YINGAYOU extension, see the [separate slotted hatch and test print](slotted/). The projects below retain the Pimoroni mount.

Open each 3MF as a project in PrusaSlicer. Use the saved positions and print by layer on the MK3S+ with a 0.4 mm hardened nozzle and Prusament PETG Carbon Fiber. The same two plates make all 12 shared parts plus four 3.30 mm spacers for the [ESP32-P4](P4.md). Set those four spacers aside when assembling the Pi 5. The SD archive under the repository’s main print directory is for the baseline enclosure.

| Project | Contents | Sliced time | Material |
|---|---|---:|---:|
| [Plate A](print/Nodie-Orb-Plate-A.3mf) | Sleeve, clamp and four P4 spacers | 14 h 10 min | 192.78 g |
| [Plate B](print/Nodie-Orb-Plate-B.3mf) | Fascia, hatch, revised chamber, port cover, mic saddle, mic wedge and four feet | 9 h 20 min | 125.71 g |

Only the sleeve uses supports. Keep the 3 mm brim and eight support blockers on Plate A. The sleeve widens above the clamp, so keep sequential printing off. Plate B prints without supports. The chamber rests on its flat roof. The 9 mm mic wedge sits between the saddle and the right front foot. It uses 0.10 mm layers after the 0.20 mm first layer. Check the wedge lips and screw reliefs, clear the acoustic passages and smooth any roughness on the ramps before fitting foam.

If you already printed the earlier M2.5 angled-seat design, replace the [hatch](parts/Audio-hatch.stl) and [speaker chamber](parts/Speaker-chamber.stl) together. Keep Plate A for the Pi. For a P4 conversion, replace any earlier clamp with the [shared clamp](parts/Clamp.stl) and print four [spacers](parts/P4-spacer.stl). When upgrading from the baseline, use the matching sleeve, hatch, chamber, mic wedge and [two inclined foam rings](foam.svg) with the standard driver and chamber rings. If your earlier build used six gaskets, print the matching fascia from Plate B as well. Its 12.48 mm lip closes the 0.48 mm gap left by the old 12 mm lip after removal of the front seals.

The [checks](checks.json) cover both bearing bands, the mic board, inlet and duct, and local clearances at 19 hatch offsets from 0 to 50 mm. For withdrawal distance *d*, the nominal normal gap increases by *d* × sin(ramp angle). With 1 mm stock, the last 4.11 mm of tangential movement at the duct and 1.83 mm at the mic can rub. A 0.20 mm gap error changes squeeze by 20 percentage points. Measure actual gaps and adjust foam thickness. Check adhesion to the board, mic pickup, leakage and buzz after repeated removal. These are CAD checks. Foam deformation, cable movement, print quality and sound still need bench tests.

## Reproduce

From the service directory with the [CAD environment and component cache](../../README.md) prepared, run these commands. The generator uses the tracked Nodie-B-access.step as its starting assembly.

```sh
PYTHONPATH=. python audio_harness.py
PYTHONPATH=. python options/a/design.py
PYTHONPATH=. python options/a/verify.py
PYTHONPATH=. python options/a/insert_access.py
PYTHONPATH=. python options/a/insert_view.py
PYTHONPATH=. python options/a/socket_fit.py
PYTHONPATH=. python options/a/socket_view.py
PYTHONPATH=. python options/a/display_leads.py
```

## Review files

[STEP assembly](Nodie-A.step) · [SolidCraft import](Nodie-A.sc) · [Changed STLs](parts/) · [Geometry checks](checks.json)

The STEP contains the mechanical parts. The SolidCraft file embeds that STEP with the four foam parts coloured red. The assembled and exploded views use the generated geometry in Blender Cycles with the [component references](../../../../../../renders/README.md). The cutaway highlights the illustrative USB-C path in orange. The exploded view shows the optional AI HAT+ 2 and illustrates the power and audio routes with enlarged bundles. Measure cut lengths on the assembled parts. The fan lead and PCIe ribbon are omitted. The diagram sections use the enclosure axes before applying the 5° tilt.

The changed STLs and optional speaker sample were checked as closed volumes against the STEP. Both projects were sliced with their embedded settings. Inspect the preview for bridges and trapped supports before printing. Check the USB extension, driver depth and plug projection with real hardware.

After generating the assembly above, run the following in the service directory using the project’s CAD environment, SolidCraft CLI and [Blender Python environment](../../../../../../renders/README.md) for their respective steps.

```sh
PYTHONPATH=. python options/a/parts.py
PYTHONPATH=. python options/a/plates.py
PYTHONPATH=. python options/a/detail.py
python gasket_style.py | solidcraft-cli run - --in options/a/Nodie-A.step --save options/a/Nodie-A.sc --param-check strict
python options/a/display_check.py
python ../product.py --display --width 1100 --samples 7
python ../product.py --review --section --width 1600 --samples 7
python ../product.py --review --studio --exploded --hat --width 2600 --samples 9
```
