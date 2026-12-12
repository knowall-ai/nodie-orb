# Design B · Serviceable prototype

[Port cover and fit samples](ACCESS.md) · [MK3S+ PrusaSlicer files](../../../../print/MK3S/README.md)

[Parts and suppliers](../../../../BOM.md) · [Mechanical STEP](Nodie-B-access.step) · [SolidCraft](Nodie-B-access.sc) · [Individual STLs](print) · [Gasket patterns](gaskets.svg) · [Interactive parts guide](exploded.html)

[![Exploded enclosure with front assembly, Pi, shell and removable audio module](../../../../renders/Nodie-access-B-studio-exploded.png)](../../../../renders/Nodie-access-B-studio-exploded.png)

The 140 mm fascia holds the display. Four side screws join its clamp to the curved sleeve. Four more screws release the rear audio module. The case measures 96.3 mm front to back along its axis, including the lip and hatch. The screen leans back 5°. Two TPU feet at (−36, 20) and (36, 20) mm share a desk plane with the small flat on the sleeve at (0, 82.05) mm.

**Prototype status.** This is a digital fit check. No physical print, wiring test, cooling test or load test has been performed. Remove the side panel for USB-A and Ethernet. The microSD, power button and micro-HDMI sockets are internal. Only the captive power lead exits the closed case. The hole at the top feeds the microphone. No camera is fitted.

## Before printing the shell

Read the [print orientation and support guide](PRINTING.md) before slicing. The sleeve needs local supports. The 140 mm measurement is the fascia diameter. Allow about 143 mm for the widest part of the sleeve, plus brim and printer clearance.

1. Check the display post depths and the Pi 5 ribbon and power bundle against the [BOM](../../../../BOM.md). Measure the speaker, microphone, cable jacket and moulded connectors. Keep the display film on during dry fitting.
2. Print the [pilot coupon](print/Pilot-coupon.stl) in the intended rigid material. The three small bores are Ø3.2, 3.8 and 4.2 for the insert trials. The thin end has a Ø6.5 hole for a flexible foot stem. Test the actual inserts, pull resistance and fastener head sizes. Revise the CAD for the chosen printer and hardware.
3. Print one each of Fascia, Clamp, Sleeve-access, Port cover, Audio hatch, Speaker chamber, MEMS saddle, Cable shoe and Cable jaw in PETG-CF. Print Foot 1 and Foot 2 in flexible TPU. Dimensions are mm. Inspect the slicer preview for supports under the bosses, ducts, snap features and shelf. Clear supports from all pilot holes and acoustic passages.
4. Print the [cutting sheet](gaskets.svg) on A4 at actual size. Verify the 100 mm scale. Ring thicknesses indicate the compressed gap. Select compliant material from the measured fit. Dry-fit the unpopulated clamp and sleeve before installing electronics. The front screw envelopes extend to radius 67 at the mouth. Use reduced Ø3.4 mm heads there to gain 0.2 mm radial clearance.
5. With the electronics removed, fit the inserts flush. M3 goes in the four clamp ears and four rear sleeve bosses. M2.5 goes in the two chamber posts. M2 goes in the fascia (4), microphone cradle (2), amplifier posts (2) and cable shoe (4). Fit two more M2 inserts in the MEMS saddle and two in the sleeve ledges for the cover. Test the cover with two M2 × 6 screws before inserting the Pi.

## Fastening and feel

Use knurled brass heat-set inserts at every threaded joint in printed material. A machine screw should slide freely through the mating printed part before reaching its insert or the display's metal post. If it cuts into plastic, stop and check alignment, hole size and insert seating.

- Fit the front locating lip and rear hatch dry. Both should seat without rocking. Tighten opposite screws in stages. Check the seam stays even and the case does not click or flex when gently handled.
- Check the screw tips clear the bottoms of the holes. The cable shoe and jaw have only about 0.1 mm nominal spare depth. Verify the actual screw lengths and printed depths before tightening. A screw can feel tight while the joint is still loose.
- Check both feet and the rear flat touch the desk together. Check for free play at the display, speaker and cable clamp. Keep pressure on the supporting rim and magnet pad, clear of the active glass and speaker cone.

After exporting the STEP assembly, run `python fasteners.py` in the CAD environment. The [report](fasteners.json) pairs each shank with a coaxial insert or display post of the matching thread size. It measures axial overlap of the simplified solids. Check actual insert grip, usable thread depth and joint stiffness on the print.

## Assemble the front

1. Place the thin face gasket against the underside of the fascia lip. Seat the Ø126 display with the glass towards the front. Align the clamp notch with the connector area. Fit four M4 × 6 screws into the display posts on the 75 mm square and four small-head M2 × 8 into the fascia. Tighten evenly, stopping if the glass or board flexes.
2. Attach the FFC and power harness while their latches are accessible. Follow [Waveshare’s Pi 5 instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C). Fit the microSD, Active Cooler and fan lead. Position the Pi component side towards the rear, USB-C edge up, USB-A and Ethernet towards the right when viewed from the front.
3. Use four 14 mm plain spacers on the 58 × 49 mm posts and four M2.5 × 18 screws through the Pi. The model gives about 2.7 mm thread engagement with little spare depth. Check each post with the actual spacer and screw before applying load. Keep the ribbon clear of the fan and screw bosses.

## Assemble the rear

[![Audio hatch with cable shoe, microphone holder, amplifier and speaker](../../../../renders/Nodie-access-B-carrier.png)](../../../../renders/Nodie-access-B-carrier.png)

### Speaker and microphone

[![Section through the 40 mm driver, sealing cup and grille](../../../../renders/Nodie-B-speaker-section.png)](../../../../renders/Nodie-B-speaker-section.png)

The front of the cone faces the desk. A gasket on the driver rim directs sound through a 34 mm opening into a 32 mm duct. The circular grille has one centre hole and four full rings of holes. Leave the rear flat bare. The removable cup encloses the back of the driver and separates it from the microphone inlet at the top of the sleeve. Physical leakage, playback response and mic pickup remain unmeasured.

**Use the updated [hatch](print/Audio-hatch.stl), [cup](print/Speaker-chamber.stl) and [speaker test piece](print/Speaker-test.stl) together.** The post spacing changed from 47.8 to 51.8 mm. The old flat bridge will not fit. Replace the sleeve too for the new grille. The two front feet are unchanged.

1. Print the cup with the flat roof on the bed and the opening up. Use continuous solid perimeters across the 1.6 mm wall. Dry-fit the assembly on the sample first. Fit two M2.5 brass inserts into the posts. Measure the driver including its solder tabs and check that the insulated leads and joints fit within the Ø41.2 cup. The nominal Ø40 flange has only 0.6 mm radial clearance. Do not trap a wire under either gasket.
2. Seat the driver face down on the 1 mm rim gasket, clear of the cone. Set the outer closed-cell gasket (Ø44.4 outside, Ø41.2 inside, 0.8 installed) on the cup lip. Use the [cutting sheet](gaskets.svg). The cup roof sits 27 mm above the seated driver rim. Choose a foam pad that applies light pressure to the magnet with both ears seated. Allow about 2 mm installed for the 25 mm driver or 6 mm for the 21 mm version. Verify the actual gap.
3. Feed the two speaker leads through the Ø4.2 opening in the roof. Lower the cup before installing the microphone, cable clamp or amplifier. Keep the pad centred. Tighten the two M2.5 × 8 screws evenly into their inserts using a shaft up to Ø5. The ears must seat on both posts with the foam compressed evenly. Check the leads clear the cone, the cup sits flat and the driver cannot rattle.
4. Seal around and between the insulated leads at the roof with removable, electronics-compatible neutral-cure silicone. Follow the manufacturer's curing instructions. The CAD shows the filled opening as a solid seal. Leave a service loop outside the cup so the chamber can be removed with the leads attached. Fit the Ø36/32 duct ring (0.75 installed) under the shelf. Keep the grille and microphone port clear.
5. Fit the amplifier with two M2 × 6 screws. Check terminal and header clearance. Connect the speaker pair to the amplifier outputs. Route the amp power, ground, clock, word-select and data leads following the [wiring guide](../../../../INSTALLATION.md#3-design-b-audio-bench-test).

### Power and mic holder

1. With the supply unplugged, pass the intact USB-C plug from outside through the loose 18 × 12 rear opening. Keep the shoe loose. **The fixed mic cradle blocks one M2 × 10 jaw screw when the shoe is mounted**, even with the mic removed. Trial-fit the lead and finish the clamp as described under [Close and service](#close-and-service). Never force the moulding through the opening.
2. Attach the microphone board to the loose [6049 saddle](MEMS-saddle.step) with two M2 × 6 screws. Secure the saddle to the cradle with two M2 × 8 screws. Align the acoustic port under the inlet and fit the MEMS seal. Test shared I²S playback and recording on the bench.

## Close and service

[![Power cable through the hatch and into the Pi](../../../../renders/Nodie-power-route.png)](../../../../renders/Nodie-power-route.png)

1. Trial-fit the loose rear assembly with the power lead and harness fed through to the front. Plug the USB-C lead directly into the Pi while the front assembly remains accessible. Leave the jacket free to slide until the front can seat without pulling the connector. The [sample route](access-lead-check.json) takes about 116 mm inside the case after the plug moulding, with bends of about 15 mm radius. Check the real lead's permissible bend and spring-back.
2. Mark the jacket where it exits the outer face of the trial-fitted hatch. Slide the hatch back along the cable and unplug the lead from the Pi. Work clear of the fixed mic cradle. Align the rear face of the shoe with a second mark 4 mm towards the plug from the first mark, allowing for the plate thickness. Fit the split liner and tighten both M2 × 10 jaw screws into the loose shoe. Slide the assembled clamp towards the inside of the plate, feeding slack back out as you go. Secure the shoe from outside with two M2 × 8 screws. Check jacket grip and connector slack. If adjustment is needed, remove these two outer screws and withdraw the shoe first. Feed the unplugged lead through the sleeve. Reconnect it to the Pi while the front is accessible. Verify that the fixed length permits assembly and service without straining the socket. Stop if it pulls tight.
3. Connect the audio harness and feed the front module straight into the sleeve with the edge seal in place. Seat the hatch with the mic seal and duct seal aligned. Watch the harness through the open end as each module goes in. Stop if either seal rolls, the cable pinches or the module binds. Fasten the four side M3 × 10 screws and the four rear M3 × 8 screws.
4. Fit the [side cover](ACCESS.md#side-cover) unless you are using USB-A or Ethernet. Press the two TPU stems radially into their seats. Foot 1 goes on the left as viewed from the front. Check for rocking, tip resistance, cable pull and unobstructed grille holes on a hard level surface. Test power, temperature, playback and recording with the cover fitted.
5. To open the body, unplug power and external cables. Remove the cover, feet and side screws, then release the hatch fasteners. Support both halves. Remove the two external shoe screws, slide the hatch back along the free cable and disconnect the harness. Avoid pulling on the ribbon, speaker leads or Pi socket.

## What was checked

| Check | Result and limits |
|---|---|
| [STEP and hardware](validation.json) | The mechanical STEP re-imported as 84 valid solids. The check uses supplier references. The cooler stays a space allowance. |
| [Screw access](assembly-check.json) and [metal threads](fasteners.json) | 34 screw approaches, including two recessed cover screws. The clamp jaw must be tightened before attaching the shoe. |
| [Speaker and desk](acoustic-check.json) | 61 clear Ø2.5 bores. Minimum sampled desk gap 1.66 mm before compression. Two 15 mm soles and the integral 16.52 × 7.49 mm rear flat are coplanar. Physical stability and sound need testing. |
| [Withdrawal](access-sweep-check.json) and [ports](port-check.json) | Check the real USB plug housings and Ethernet latch. Route the audio harness away from the opening and fan. |
| [Cable route](access-lead-check.json) | Sampled Ø5 mm lead with assumed bends. Check real strain relief and slack. |
| [Print meshes](print-checks.json) | Nine rigid parts and two flexible feet, each one closed solid. Use [these STLs](print) for printing. |

## Rebuild and inspect

The dimensions are in [enclosure.py](enclosure.py), [panel.py](panel.py) and [pose.py](../pose.py). SolidCraft imports the mechanical STEP. The supplier STEP files remain under their own terms. [vendor.py](vendor.py) records the sources and hashes. Use Python 3.12 and SolidCraft CLI 0.61 from this directory. Keep the temporary cache at /tmp/ndfit local and refresh it when changing supplier revisions.

```sh
python -m pip install cadquery==2.8.0 trimesh==5.2.4 matplotlib shapely rtree
python vendor.py
python scene.py
python export.py
solidcraft-cli run --in Nodie-B-access.step --save Nodie-B-access.sc
python check.py
python port_check.py
python mems.py
python templates.py
python fasteners.py
python assembly_check.py
python acoustic_check.py
python sweep.py
python speaker_section.py
python power_section.py
python reference.py
```

The last command writes a local STEP assembly with the supplier references under `local/`. See the [render instructions](../../../../renders/README.md) for Blender and the sampled lead check.
