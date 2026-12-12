# Design B · Serviceable prototype

> **Need access with the case closed?** Use [B with external port openings and the 6049 microphone](ACCESS.md). Both variants share the [small power and speaker test prints](ACCESS.md#print-small-parts-first).

[Parts and suppliers](../../../../BOM.md) · [Mechanical STEP](Nodie-B-service.step) · [SolidCraft](Nodie-B-service.sc) · [Individual STLs](print) · [Gasket patterns](gaskets.svg) · [Interactive parts guide](exploded.html)

[![Exploded enclosure with front assembly, Pi, shell and removable audio module](../../../../renders/Nodie-service-B-exploded.png)](../../../../renders/Nodie-service-B-exploded.png)

The 140 mm fascia holds the display. Four side screws join its clamp to the curved sleeve. Four more screws release the rear audio module. The case measures 96.3 mm front to back along its axis, including the lip and hatch. The screen leans back 5°. The three separate feet sit at (−36, 20), (36, 20) and (0, 56) mm on the desk plane.

**Prototype status.** This is a digital fit check. No physical print, wiring test, cooling test or load test has been performed. Full access to the Pi ports requires opening the enclosure. Only the captive power lead exits the closed case. The hole at the top feeds the microphone. No camera is fitted.

## Before printing the shell

1. Check the display post depths and the Pi 5 ribbon and power bundle against the [BOM](../../../../BOM.md). Measure the speaker, microphone, cable jacket and moulded connectors. Keep the display film on during dry fitting.
2. Print the [pilot coupon](print/Pilot-coupon.stl) in the intended rigid material. The three small bores are Ø3.2, 3.8 and 4.2 for the insert trials. The thin end has a Ø6.5 hole for a flexible foot stem. Test the actual inserts, pull resistance and fastener head sizes. Revise the CAD for the chosen printer and hardware.
3. Print one each of Fascia, Clamp, Sleeve, Audio hatch, Driver bridge, Cable shoe and Cable jaw in PETG. Add Mic keeper for USB **or** MEMS saddle for I²S. Print Foot 1, 2 and 3 in flexible TPU. Dimensions are mm. Inspect the slicer preview for supports under the bosses, ducts, snap features and shelf. Clear supports from all pilot holes and acoustic passages.
4. Print the [cutting sheet](gaskets.svg) on A4 at actual size. Verify the 100 mm scale. Ring thicknesses indicate the compressed gap. Select compliant material from the measured fit. Dry-fit the unpopulated clamp and sleeve before installing electronics. The front screw envelopes extend to radius 67 at the mouth. Use reduced Ø3.4 mm heads there to gain 0.2 mm radial clearance.
5. With the electronics removed, fit the inserts flush. M3 goes in the four clamp ears and four rear sleeve bosses. M2.5 goes in the two bridge posts. M2 goes in the fascia (4), microphone cradle (2), amplifier posts (2) and cable shoe (4). Add two M2 inserts to the optional MEMS saddle.

## Fastening and feel

Use knurled brass heat-set inserts at every threaded joint in printed material. A machine screw should slide freely through the mating printed part before reaching its insert or the display's metal post. If it cuts into plastic, stop and check alignment, hole size and insert seating.

- Fit the front locating lip and rear hatch dry. Both should seat without rocking. Tighten opposite screws in stages. Check the seam stays even and the case does not click or flex when gently handled.
- Check the screw tips clear the bottoms of the holes. The cable shoe and jaw have only about 0.1 mm nominal spare depth. Verify the actual screw lengths and printed depths before tightening. A screw can feel tight while the joint is still loose.
- Check all three feet sit flat. Check for free play at the display, speaker and cable clamp. Keep pressure on the supporting rim and magnet pad, clear of the active glass and speaker cone.

After exporting both STEP assemblies, run `python fasteners.py` in the CAD environment. The [report](fasteners.json) pairs each shank with a coaxial insert or display post of the matching thread size. It measures axial overlap of the simplified solids. Check actual insert grip, usable thread depth and joint stiffness on the print.

## Assemble the front

1. Place the thin face gasket against the underside of the fascia lip. Seat the Ø126 display with the glass towards the front. Align the clamp notch with the connector area. Fit four M4 × 6 screws into the display posts on the 75 mm square and four small-head M2 × 8 into the fascia. Tighten evenly, stopping if the glass or board flexes.
2. Attach the FFC and power harness while their latches are accessible. Follow [Waveshare’s Pi 5 instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C). Fit the microSD, Active Cooler and fan lead. Position the Pi component side towards the rear, USB-C edge up, USB-A and Ethernet towards the right when viewed from the front.
3. Use four 14 mm plain spacers on the 58 × 49 mm posts and four M2.5 × 18 screws through the Pi. The model gives about 2.7 mm thread engagement with little spare depth. Check each post with the actual spacer and screw before applying load. Keep the ribbon clear of the fan and screw bosses.

## Assemble the rear

[![Audio hatch with cable shoe, microphone holder, amplifier and speaker](../../../../renders/Nodie-service-B-carrier.png)](../../../../renders/Nodie-service-B-carrier.png)

1. Fit the amplifier to the two M2 posts with M2 × 6 screws. Confirm the terminal block, header and wires clear the bridge. Connect both speaker leads to the amplifier outputs. Route the amp power, ground, clock, word-select and data leads to the Pi using the [Adafruit guide](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp). Leave enough wire to open the unit.
2. Seat the driver face down on the Ø34 opening with the 1 mm gasket on its rim. Keep the cone free. The distance from the seated rim to the bridge is 27 mm. Use the measured magnet height to choose the pad, about 2 mm installed for a 25 mm driver or 6 mm for a 21 mm driver. Retain the bridge with two M2.5 × 8 screws. Centre the duct seal on the underside of the shelf.
3. With the supply unplugged, pass the intact USB-C plug from outside through the loose 18 × 12 rear opening. Mount the shoe inside using two M2 × 8 screws from outside. Fit a split compliant liner around the jacket and close the jaw with two M2 × 10 screws. Leave it adjustable for initial routing. Test driver access with the microphone holder removed. Never force the moulding through the opening.
4. **USB option.** Seat the microphone in the top cradle with its port facing the inlet. Fit the shim, keeper and two M2 × 8 screws. Position the annular pad above the port. Connect the USB-A extension and check it does not lever the microphone out of alignment.
5. **I²S option.** Omit the USB mic, extension, shim, pad and keeper. Use the [6049 saddle](MEMS-saddle.step) with the same two keeper screws. Mount the board with two M2 × 6 screws, align the acoustic port under the inlet and use the MEMS seal. Confirm the pinout, channel selection, clock sharing and Linux capture/playback configuration on the bench before enclosure assembly.

## Close and service

1. Trial-fit the loose rear assembly with the power lead and harness fed through to the front. Plug the USB-C lead directly into the Pi while the front assembly remains accessible. Leave the jacket free to slide until the front can seat without pulling the connector. The [sample route](lead-check.json) takes about 116 mm inside the case after the plug moulding, with bends of about 15 mm radius. Check the real lead's permissible bend and spring-back.
2. Mark the cable at the shoe, withdraw the loose module as needed and tighten the jaw with the liner gripping only the jacket. Check the cable stays put under a gentle pull without jacket damage or movement at the Pi. Resize the liner if it slips. The nominal liner represents installed dimensions and does not predict grip.
3. Connect the audio harness and feed the front module straight into the sleeve with the edge seal in place. Seat the hatch with the mic pad and duct seal aligned. Watch the harness through the open end as each module goes in. Stop if either seal rolls, the cable pinches or the module binds. Fasten the four side M3 × 10 screws and the four rear M3 × 8 screws.
4. Fit the feet last. Push each tapered TPU stem radially into its matching hole. Foot 1 sits on the left as viewed from the front, Foot 2 on the right and Foot 3 at the rear. Check barb retention, grip, loaded tip resistance, sound leakage and unobstructed airflow. Test power under load, temperatures, playback and recording before continuous use.
5. For service, unplug power, remove the feet and side screws, then release the hatch fasteners. Support both halves. Release the cable shoe and disconnect the harness as needed before withdrawing either half fully. Avoid pulling on the ribbon, speaker leads or Pi socket.

## What was checked

| Check | Result and limits |
|---|---|
| [STEP interference report](validation.json) | 294 candidate solid intersections tested. Eight nominal screw contacts in threaded display posts, zero other detected overlaps. The Pi to cooler interface is excluded. The display, Pi 5, 3968 speaker and 3006 amp use supplier STEP geometry. |
| [Extraction check](sweep-check.json) | Six supplier pairs have disjoint solid bounding boxes. Projected triangles were tested along the insertion axis against the bore, pads, rear boss regions and duct limits with feet and closure screws removed. The internal carrier reaches radius 50.934 in the 51.9 throat. The hatch flange itself has 0.5 radial gap. This tests the USB version without loose wiring, tool paths, deformation or print tolerances. |
| [Cable check](lead-check.json) | 501 centreline samples for a hypothetical Ø5 lead. Smallest nominal gap to the hard jaw is 0.648 before fitting the liner. USB mouldings, mic, terminal block and cooler use allowance boxes. FFC, fan and audio wiring still need routing trials. |
| [Optional mic](mems-check.json) | The 83-solid Adafruit 6049 STEP and its mount were checked separately against the mechanical parts. No interference found. Pins, solder joints and wires require inspection. |
| [Print checks](print-checks.json) | Eleven closed, single-volume parts in the USB set. The alternate saddle and test coupon have separate mesh checks in their generators. The STEP round trip and SolidCraft import yielded 75 mechanical bodies. The assembly includes fasteners and seals. Print individual STLs only. |

## Rebuild and inspect

The editable dimensions live in [enclosure.py](enclosure.py) and [pose.py](../pose.py). The SolidCraft file contains imported solids. The mechanical STEP omits purchased electronics. [vendor.py](vendor.py) records source URLs, SHA-256 values and placements. The supplier files remain under their own terms. Run these commands here with Python 3.12 and SolidCraft CLI 0.61 on the path.

```sh
python -m pip install cadquery==2.8.0 trimesh==5.2.4
python vendor.py
python export.py
python check.py
python mems.py
python templates.py
python scene.py
python sweep.py
python reference.py
solidcraft-cli run --in Nodie-B-service.step --save Nodie-B-service.sc
```

The scripts use a temporary cache at `/tmp/ndfit`. Start with a fresh cache after changing a supplier revision. The optional last Python step writes a local assembly with the four manufacturer references to `local/B-with-references.step` and extracts the Raspberry Pi licence alongside it. This large reference file is excluded from Git.

For Blender Cycles use a separate Python 3.11 environment after generating the meshes. The portrait comes from the project concept art. The orange ring is screen content. The silver block in the exploded view marks the cooler allowance. The rendered Pi omits small details under 1 mm. The CAD interference checks use the full supplier model.

```sh
python -m pip install bpy==4.5.3 'numpy<2'
python clearance.py
python ../product.py B --service --width 1240
python ../product.py B --service --underside --width 1150
python ../product.py B --service --carrier --width 1080
python ../product.py B --service --exploded --width 2260 --samples 9
```
