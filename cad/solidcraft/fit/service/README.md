# Nodie Orb assembly and service

**[Option A print projects](options/a/#print-option-a)** include 12 shared parts and four ESP32-P4 spacers. Use the revised sleeve, hatch and speaker chamber plus the mic wedge. Fit the [1 mm duct and mic rings](options/a/foam.svg) with the mic ring on the wedge. Keep the standard driver and chamber rings. Follow the [Option A insert guide](options/a/#heat-set-insert-access) and use the [M3 speaker sample](options/a/parts/Speaker-test.stl). The 11-part print set, SD archive and flat seals below belong to the baseline design.

[Port cover and fit samples](ACCESS.md) · [MK3S+ PrusaSlicer files](../../../../print/MK3S/README.md)

[Parts and suppliers](../../../../BOM.md) · [Mechanical STEP](Nodie-B-access.step) · [SolidCraft](Nodie-B-access.sc) · [Individual STLs](print) · [Gasket patterns](gaskets.svg) · [Interactive parts guide](exploded.html)

[![Exploded enclosure with front assembly, Pi, shell and removable audio module](../../../../renders/Nodie-access-B-studio-exploded.png)](../../../../renders/Nodie-access-B-studio-exploded.png)

The [labelled cutaway](../../../../renders/Nodie-B-cutaway.png) shows the speaker and power route. The cooler sits on the component side of the Pi. See the [mounted view](../../../../renders/Nodie-Pi5-cooler.png) and [cooler model limits](#active-cooler-reference).

The 140 mm fascia holds the display. The curved sleeve encloses the Pi 5 and the [optional AI HAT+ 2](AUDIO.md#optional-ai-hat-2). Four side screws join its clamp to the curved sleeve. Four more release the rear audio module. Depth along the screen axis is 104.3 mm including lip and hatch, or 105.3 mm including the modelled USB-C socket. The screen leans back 5°. The four feet sit at (±36, 20) and (±32, 78) mm in desk coordinates. The lowest point of the rounded shell clears the desk by 1.5 mm.

**Port access.** Remove the side panel for USB-A and Ethernet. The microSD, power button and micro-HDMI sockets are internal. The rear socket accepts a removable USB-C supply. The hole at the top feeds the microphone. No camera is fitted.

## Before printing the shell

Read the [print orientation and support guide](PRINTING.md) before slicing. The sleeve needs local supports. The 140 mm measurement is the fascia diameter. Allow about 146 mm for the widest part of the sleeve, plus brim and printer clearance.

1. Check the display post depths and the Pi 5 ribbon and power bundle against the [BOM](../../../../BOM.md). Measure the speaker, microphone, cable jacket and moulded connectors. Keep the display film on during dry fitting.
2. Print the [pilot coupon](print/Pilot-coupon.stl) in the intended rigid material. The three small bores are Ø3.2, 3.8 and 4.2 for the insert trials. The raised round end duplicates the front-left mount. Fit a spare M3 insert there and trial-fit the FL foot. Test the actual inserts, pull resistance and fastener head sizes. Adjust the pilot diameters if the inserts do not fit.
3. Print one each of Fascia, Clamp, Sleeve-access, Port cover, Audio hatch, Speaker chamber and MEMS saddle in PETG-CF. Use the same spool for FL, FR, RL and RR. Dimensions are mm. Inspect the slicer preview for supports under the bosses, ducts, foot mounts and shelf. Clear supports from all pilot holes and acoustic passages.
4. Print the [standard four-ring pattern](gaskets.svg) or [three-ring pattern](gaskets-trial.svg) on A4 at actual size. Read the [trial checks](../../../../BOM.md#three-ring-trial) before combining the speaker and chamber rings. Verify the 100 mm scale. Ring thicknesses indicate the compressed gap. Select compliant material from the measured fit. Dry-fit the unpopulated clamp and sleeve before installing electronics. The fascia seats directly on the sleeve. Clean both rims and check for even contact. The four M2 fascia pilots sit on a Ø132.8 mm circle. Use heads up to Ø3.4 × 1.5 mm. The four clamp tabs have 0.35 mm nominal radial clearance in their individual sleeve channels.
5. With the electronics removed, fit the inserts flush. M3 goes in the four clamp ears, four rear sleeve bosses and four foot seats. The two chamber posts take M3 × 5 inserts on Option A and M2.5 × 4 on the baseline. M2 goes in the fascia (4), microphone cradle (2), and amplifier posts (2). Fit two more M2 inserts in the MEMS saddle and two in the sleeve ledges for the cover. Test the cover with two M2 × 6 screws before inserting the Pi.

## Fastening and feel

Use knurled brass heat-set inserts at every threaded joint in printed material. A machine screw should slide freely through the mating printed part before reaching its insert or the display's metal post. If it cuts into plastic, stop and check alignment, hole size and insert seating.

- Fit the front locating lip and rear hatch dry. Align the four tabs with their slots and slide the clamp ears onto the matching flat sleeve pads. The ears have zero nominal gap at the screw axes. Remove any support residue or high spots before tightening. Never pull the parts together with the screws. Both should seat without rocking. Tighten opposite screws in stages. Check the seam stays even and the case does not click or flex when gently handled.
- Check the screw tips clear the bottoms of the holes. Verify the actual screw lengths and printed depths before tightening. A screw can feel tight while the joint is still loose.
- Check that all four soles touch the desk together. Check for free play at the display, speaker and USB-C socket. Keep pressure on the supporting rim and magnet pad, clear of the active glass and speaker cone.

After exporting the STEP assembly, run `python fasteners.py` in the CAD environment. The [report](fasteners.json) pairs each shank with a coaxial insert, socket nut or display post of the matching thread size. It measures axial overlap of the simplified solids. Check actual insert grip, usable thread depth and joint stiffness on the print.

## Assemble the front

1. The four posts carry the display. Leave the lip and case joint bare. Seat the Ø126 display with the glass towards the front. Align the clamp notch with the connector area. Fit four M4 × 6 screws into the display posts on the 75 mm square and four small-head M2 × 8 into the fascia. Tighten evenly, stopping if the glass or board flexes. The glass has 0.55 mm clearance under the lip and at least 0.45 mm to the fascia. Check clearance all round during a gentle touch test.
2. Attach the FFC and power harness while their latches are accessible. Follow [Waveshare’s Pi 5 instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C). Fit the microSD, Active Cooler and fan lead. Position the Pi component side towards the rear, USB-C edge up, USB-A and Ethernet towards the right when viewed from the front.
3. For the optional AI HAT+ 2 follow the [shared mounting stack](AUDIO.md#optional-ai-hat-2). For the Pi alone, use four 14 mm plain spacers on the 58 × 49 mm posts and four M2.5 × 18 screws through the Pi. The model gives about 2.7 mm thread engagement with little spare depth. Check each post with the actual spacer and screw before applying load. Keep the ribbon clear of the fan and screw bosses.

## Assemble the rear

[![Audio hatch with USB-C socket, microphone holder, amplifier and speaker](../../../../renders/Nodie-access-B-carrier.png)](../../../../renders/Nodie-access-B-carrier.png)

### Speaker and microphone

[![Section through the 40 mm driver, sealing cup and grille](../../../../renders/Nodie-B-speaker-section.png)](../../../../renders/Nodie-B-speaker-section.png)

The driver faces down. Its rim gasket (39.9 mm outside, 34 mm inside, 1 mm installed) surrounds a short arch with at least Ø32 mm clear through the hatch. A second gasket seals the hatch to the Ø32 mm sleeve inlet. One passage angles back to a curved grille, which prints as part of the sleeve. All 61 holes are Ø2.2 mm. The grille is 2 mm thick measured radially. The [checked hole lengths](acoustic-check.json) range from 2.00 to 2.10 mm along their axes.

With the electronics installed, check all grille exits stay open on a hard desk. Test speech playback and microphone pickup on the intended surface. A soft mat may block the lowest holes. The removable cup encloses the back of the driver and separates it from the microphone inlet at the top of the sleeve. Physical leakage, playback response and mic pickup remain unmeasured.

The cup bolts to two ribbed posts on the hatch, 51.8 mm apart. Pair the [M3 cup](options/a/parts/Speaker-chamber.stl) with the [M3 hatch](options/a/parts/Audio-hatch.stl), or the [baseline cup](print/Speaker-chamber.stl) with its [M2.5 hatch](print/Audio-hatch.stl). Check the 11 mm bridge and both insert pilots on the [Option A M3 sample](options/a/parts/Speaker-test.stl) or [baseline M2.5 sample](print/Speaker-test.stl) first. Check both ears of the cup sit flat on the posts.

1. Print the cup with the flat roof on the bed and the opening up. Use continuous solid perimeters across the 1.6 mm wall. Dry-fit the assembly on the sample first. Fit two M3 × 5 brass inserts on Option A or two M2.5 × 4 on the baseline. Measure the driver including its solder tabs and check that the insulated leads and joints fit within the Ø41.2 cup. The nominal Ø40 flange has only 0.6 mm radial clearance. Do not trap a wire under either gasket.
2. Stick the rim and chamber gaskets concentrically to the top of the hatch shelf. Seat the driver face down on the inner ring (1 mm installed), clear of the cone. The cup lip rests on the outer ring (Ø44.4 outside, Ø41.2 inside, 0.8 mm installed). Use the [cutting sheet](gaskets.svg). The cup roof sits 27 mm above the seated driver rim. Choose a foam pad that applies light pressure to the magnet with both ears seated. Allow about 2 mm installed for the 25 mm driver or 6 mm for the 21 mm version. Verify the actual gap.
3. Secure the pad to the inside of the cup roof, centred over the magnet. Feed the two speaker leads through the Ø4.2 opening in the roof. Lower the cup before installing the microphone, USB-C socket or amplifier. Use two M3 × 8 screws for Option A or two M2.5 × 8 for the baseline. Tighten them evenly into their inserts using a shaft up to Ø5. The ears must seat on both posts with the foam compressed evenly. Check the leads clear the cone, the cup sits flat and the driver cannot rattle.
4. Seal around and between the insulated leads at the roof with removable, electronics-compatible neutral-cure silicone. Follow the manufacturer's curing instructions. The CAD shows the filled opening as a solid seal. Leave a service loop outside the cup so the chamber can be removed with the leads attached. Fit the duct ring to the sleeve as shown [below](#sliding-seals). Keep the grille and microphone port clear.
5. Fit the amplifier with two M2 × 6 screws. Check terminal and header clearance. Connect the speaker pair to the amplifier outputs. Route the amp power, ground, clock, word-select and data leads following the [wiring guide](../../../../INSTALLATION.md#3-audio-bench-test).

See the [audio wiring guide](AUDIO.md) for the exploded view, harness STEP overlays and checks against the USB-C lead, cooler, speaker cup and shell. Check the low-profile socket and inline connector against the available space before crimping the wires.

### Power and mic holder

[![Cross-section through a countersunk USB-C screw, the rear hatch and the socket flange](../../../../renders/Nodie-USB-C-joint.svg)](../../../../renders/Nodie-USB-C-joint.svg)

1. Check the [socket and screw dimensions](../../../../BOM.md#rear-usb-c-power) with the extension unplugged. Fit the socket from inside the [sample](print/Power-test.stl). Centre the port and start both M3 × 6 countersunk screws from outside. Tighten evenly by hand. Check that the heads sit flush or just below the surface and the screws clamp without bottoming out. The model allows 3.7 mm of thread reach. Confirm full plug insertion in both orientations and check for rocking. Transfer the socket and screws to the hatch and repeat the checks. Stop if the port sits too deep, the screws bind or the plastic distorts.
2. Attach the microphone board to the loose [6049 saddle](MEMS-saddle.step) with two M2 × 6 screws. Secure the saddle to the cradle with two M2 × 8 screws. Centre the MEMS seal on the board’s acoustic port. Keep the opening clear. Test shared I²S playback and recording on the bench.

## Fit the four feet

[![Section through front left foot and screw](../../../../renders/Nodie-foot-joint.svg)](../../../../renders/Nodie-foot-joint.svg)

[![Four feet, recessed screws and circular grille](../../../../renders/Nodie-access-B-underside.png)](../../../../renders/Nodie-access-B-underside.png)

1. Identify left and right while facing the screen. **FL** and **FR** sit near the screen. **RL** and **RR** sit either side of the speaker grille. Match the recessed letters on the sole and the shell pad. The underside view reverses left and right.
2. With the shell empty, heat-set a **5 mm long M3 brass insert** flush in each centre hole. Check the pilot on the test coupon first. The two smaller holes take the locating pins. Remove loose support material from all three holes.
3. After the side screws are fitted, align the large and small pin and press the foot straight onto its pad. The pins have 0.25 mm nominal radial clearance. The spacing differs at each corner. If it rocks or leaves a gap, stop and check the letters and holes. Never pull a misaligned foot home with the screw.
4. Pass one **M3 × 10 mm** low-profile machine screw through each sole into the insert. A Ø5.8 × 1.9 mm head sits 0.7 mm clear of the desk. Nominal engagement in brass is 4.6 mm. Tighten by hand until seated. Remove the screw and lift the foot straight off for service.
5. On a level desk, try sliding paper under each foot. Check for rocking, a proud screw head or printing debris. Rigid feet have limited compliance. If the desk marks easily, use four matching thin protective dots and recheck stability.

## Sliding seals

[![Hatch insertion and vertical compression of the mic and duct seals](../../../../renders/Nodie-hatch-seals.png)](../../../../renders/Nodie-hatch-seals.png)

Four M3 × 8 screws secure the hatch to the sleeve. The [fastener check](fasteners.json) shows 5 mm of nominal engagement in each brass insert. The speaker screws engage 5 mm on [Option A](options/a/insert-access.json) and 4 mm on the baseline. The duct and mic seals work across the direction of hatch travel. **Their squeeze comes from the gap between the parts.** Tightening the hatch harder cannot correct a loose seal.

Use soft closed-cell foam with adhesive on one side. Include the adhesive when measuring thickness. The red rings in the views identify the standard flat seals. Keep the [grooved O-ring trial](ring-test/) separate.

| Seal | Stick to | Free thickness to try | Installed gap | Nominal squeeze |
|---|---|---|---|---|
| Duct, Ø36/32 mm | Sleeve floor around the Ø32 inlet | 1.0 mm | 0.75 mm | 25% |
| Mic, Ø6.4/4.6 mm | Mic PCB around its sound port | 2.2 mm | About 1.9 mm | About 14% |

The [CAD check](gasket_check.py) finds full support under the duct ring on the sleeve. Only its outer 1 mm overlaps the shelf all the way round. The mic port is offset 0.5 mm from the sleeve bore. Centre the mic ring on the PCB port and check that the narrow contact band reaches the sleeve on every side.

1. Trial-fit with the **front open** and power disconnected. Clean the mating surfaces, centre the rings and let the adhesive set. Leave the sliding faces dry and free of glue.
2. Cut two smooth, clean 0.05 mm film strips, 38 mm wide for the duct and 8 mm for the mic. Round the corners. Lay one over the duct ring and hold the other against the inside of the mic inlet. Leave long tabs extending out through the open front.
3. Guide the hatch straight in by hand, keeping the shelf and mic on the strips. Hold the hatch seated and pull both strips gently out through the front. Check both come out intact. Stop if either drags, folds or catches. Never draw the hatch in with screws.
4. On the first fit, withdraw the hatch and inspect for shifted edges, tears and even contact. Replace damaged rings. Repeat with the strips for final assembly and remove both before closing. Check again after service. If contact is uneven, measure the real gap and adjust the foam. Check for buzz, leaks and weak mic pickup.

The film temporarily adds 0.05 mm of compression. The CAD check covers the sleeve, hatch, mic board and saddle along the strip paths. Verify foam stiffness, adhesion, wire clearance and sliding friction on a print.

## Close and service

[![Power cable through the hatch and into the Pi](../../../../renders/Nodie-power-route.png)](../../../../renders/Nodie-power-route.png)

1. With the rear module loose, bring the male plug through the sleeve and seat it in the Pi 5 USB-C port while the front is accessible. Keep the projection of the plug and strain relief clear of the sleeve. See the [rendered cutaway](../../../../renders/Nodie-USB-C-cutaway.png).
2. Work the front and rear assemblies towards each other while forming the [internal loop](access-lead-check.json). The right-angle extension model allows 209.7 mm of Ø5 flexible lead with 14–15 mm bends. Verify the elbow points inboard and check the entire route. Trial-fit with the side cover off. Stop if the cable pulls taut, kinks or touches the fan. Check that you can release the plug again before fastening.
3. Connect the audio harness. With the front module still outside, [guide the hatch over the seals](#sliding-seals) and remove both strips. Check the harness through the front, then tighten the four rear M3 × 8 screws in opposite pairs. Slide the front assembly straight in until the rims meet evenly. Stop if a cable pinches or the module binds. Fit the four side M3 × 10 screws.
4. Fit the [side cover](ACCESS.md#side-cover) unless you are using USB-A or Ethernet. [Install the feet](#fit-the-four-feet). Leave slack in the power lead. Check for rocking, cable pull and unobstructed grille holes on a hard level surface. See the [stability estimates and bench check](STABILITY.md). Test power, temperature, playback and recording with the cover fitted.
5. Shut down and unplug external power before disconnecting other cables. For service, remove the cover, feet and side screws. Support both halves. Ease the front module out only as far as slack permits and unplug the extension at the Pi by its housing. Release the rear screws and disconnect the harness. Leave the socket on the hatch.

## What was checked

These results come from CAD and slicer checks. Physical assembly, wiring, cooling and load tests remain unverified. The [HAT mounting check](hat_mount.py) confirms a continuous 3.25 mm band of material around the shell at the board stack.

| Check | Result and limits |
|---|---|
| [STEP and hardware](validation.json) | The mechanical STEP re-imported as 90 valid solids, including assumed socket components. The check uses supplier references. A clearance block protects space for the cooler. The [separate cooler check](cooler-check.json) tests the shaped reference against the board and enclosure. |
| [Screw access](assembly-check.json) and [metal threads](fasteners.json) | 36 screw approaches, including two recessed cover screws and two M3 × 6 countersunk socket screws. Both socket heads sit 0.1 mm below the hatch. The assumed socket mouth clears them by 1.1 mm. The four M3 hatch heads have 0.10 mm nominal recess. The STEP checks include the rim insert walls and side joint contact. |
| [Speaker and desk](acoustic-check.json) | Checked the shared passage for obstructions and a continuous band of material around it. The 61 open holes point 31° back from vertical. Minimum sampled desk gap 3.16 mm. All four Ø15 mm soles are coplanar. The [pin check](foot-check.json) uses dimensions from the STEP. Physical stability and sound need testing. |
| [Withdrawal](access-sweep-check.json) and [ports](port-check.json) | Check the real USB plug housings and Ethernet latch. Route the audio harness away from the opening and fan. |
| [Cable route](access-lead-check.json) | Sampled Ø5 mm lead with assumed bends. Check real strain relief and slack. |
| [Print meshes](print-checks.json) | Eleven PETG-CF parts, each one closed solid. Use [these STLs](print) for printing. |

## Active Cooler reference

[![SC1148 reference mounted on the supplier Pi 5 board](../../../../renders/Nodie-Pi5-cooler.png)](../../../../renders/Nodie-Pi5-cooler.png)

[Cooler detail](../../../../renders/SC1148-reference.png) · [STEP](SC1148-reference.step) · [SolidCraft import](SC1148-reference.sc) · [CadQuery source](cooler.py) · [Fit report](cooler-check.json)

Buy the [SC1148](https://thepihut.com/products/active-cooler-for-raspberry-pi-5). This reference models a purchased part and stays out of the print files. Raspberry Pi’s [mechanical drawing RP-008187-DS-1](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008187-DS-1-raspberry-pi-active-cooler-mechanical-drawing.pdf) gives approximate reference dimensions. We built the model from that drawing and checked the orientation against the [installed cooler photo](https://www.raspberrypi.com/news/heating-and-cooling-raspberry-pi-5/). Raspberry Pi did not supply this cooler STEP.

- The 63.5 × 42.5 × 13.7 mm envelope and 30 mm blower follow the drawing. The base height, fin and blade geometry, screws, springs and guide pins are approximations.
- Both guide pins align with Ø3.1 mm holes measured in the Raspberry Pi 5 STEP, at X/Z (−35, 15.5) and (23, −21.5) mm in the screen frame. The reference STEP uses this frame. The local assembly applies the same 5° tilt as the board.
- The static check found no overlapping volume with the Pi, enclosure or other modelled components. The installed height, clip barbs, pad compression and fan harness need a physical check. Check space for the display ribbon, airflow and service access on the bench.
- The mechanical enclosure STEP and its SolidCraft import exclude purchased electronics. Run the commands below for a local combined assembly. The general clearance tests retain the rectangular allowance above the PCB. The visible cooler in the interior renders comes from the separate STEP.

## Rebuild and inspect

Set the rear shell depth allowance in [depth.py](depth.py). The remaining dimensions are in [enclosure.py](enclosure.py), [panel.py](panel.py) and [pose.py](../pose.py). SolidCraft imports the mechanical STEP. The supplier STEP files remain under their own terms. [vendor.py](vendor.py) records the sources and hashes. Use Python 3.12 and SolidCraft CLI 0.61 from this directory. Keep the temporary cache at /tmp/ndfit local and refresh it when changing supplier revisions.

```sh
python -m pip install cadquery==2.8.0 trimesh==5.2.4 matplotlib shapely rtree
python vendor.py
python scene.py
python export.py
python cooler.py
solidcraft-cli run --in SC1148-reference.step --save SC1148-reference.sc
python gasket_style.py | solidcraft-cli run - --in Nodie-B-access.step --save Nodie-B-access.sc
python check.py
python port_check.py
python mems.py
python templates.py
python gasket_check.py
python hat_mount.py
python hat_check.py
python fasteners.py
python assembly_check.py
python acoustic_check.py
python foot_check.py
python foot_section.py
python socket_section.py
python sweep.py
python print_check.py
# Optional comparison with the excluded Neutrik part
python usb_candidate.py
python speaker_section.py
python seal_section.py
python power_section.py
python reference.py
```

The last command writes a local STEP assembly with the supplier references under `local/`. See the [render instructions](../../../../renders/README.md) for Blender and the sampled lead check.
