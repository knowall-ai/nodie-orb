# Nodie Orb · Adjustable USB-C mount

**Optional fit test for the [30 cm YINGAYOU USB-C extension](https://www.amazon.co.uk/dp/B0GF6GF366).** The two clamps slide independently to hold the ends of the flange. The [standard Option A projects](../#print-option-a) retain the Pimoroni mount.

[Open the 3MF sample](Nodie-USB-fit.3mf) · [Hatch assembly STEP](Slotted-hatch.step) · [Hatch STL](Option-A-slotted-hatch.stl) · [Clamp STL × 2](Sliding-clamp-print-two.stl) · [Test plate STL](Socket-test.stl) · [Clearance checks](checks.json)

[![Assembled Orb with the slotted rear hatch](Rear.png)](Rear.png)

| Countersunk screw slots | Two sliding clamps |
|---|---|
| ![Bare plate](Plate.png) | ![Clamps highlighted in green, with a black block reserving space for the socket](Inside.png) |

![Installed socket detail with room for the charger housing](Close.png)

These views use the revised STEP geometry. The external USB-C mouth is illustrative. The black block in the inside view represents the space reserved for the socket. The supplier diagram gives the flange size but leaves the screw spacing unclear. This design does not use the socket’s screw holes.

## Fit test

Add two M3 × 5 mm brass inserts to the [parts list](../../../../../../../BOM.md#fasteners-and-soft-parts). Replace the two M3 × 6 socket screws with M3 × 8 countersunk screws. Keep the separate low-profile speaker and hatch fasteners.

1. Open Nodie-USB-fit.3mf as a project. It contains one 52 × 20 mm sample and two identical clamps. MK3S+, 0.4 mm hardened nozzle, Prusament PETG Carbon Fiber, 0.20 mm layers, no supports. PrusaSlicer estimated 29 min 23 s and 4.27 g.
2. Fit one M3 × 5 mm brass insert in each Ø4.2 pilot, flush with the small face of the clamp. Confirm insert compatibility on scrap. The 6.5 mm blind pilots leave 1.7 mm of material at the back.
3. Seat the socket from inside. Turn the two projecting toes towards each other over the flange ends. The brass inserts face the panel and the small ends of the clamps slide in the shallow tracks. Use two M3 × 8 mm **90° countersunk** screws from outside, nominal head Ø5.6 × 1.65 mm. Check head size, engagement and bottoming before tightening. The original M3 × 6 socket screws are shorter.
4. Slide the clamps in evenly with the port centred. The screw spacing adjusts from 32 to 36 mm. Start at 32.5 mm for a 25 mm flange. The clamps grip the ends independently of the factory screw holes. Tighten gently. Check the screws sit flush, both toes bear on the flange, and neither the socket nor the clamps move with repeated insertion and withdrawal.
5. With power disconnected, compare full seating free and mounted in both orientations. Stop for rocking, flex, loose inserts or partial seating. Adjust the shoulder depth to the measured flange if necessary. Check the complete route and operating power before using the assembly.

## Assumptions and checks

CAD checks used 24.5, 25, 26.5 and 28.5 mm wide solid flange envelopes, 10.2 mm high and 5 mm thick, with a 16.4 × 11.4 mm neck. Real rounded ends, holes, thickness and bearing area need physical checks. An 18 × 11 mm rounded opening cleared a rectangular 17.6 × 10 mm plug housing in the model. The outermost slider cleared the amp mounting boss by 1.82 mm and the board bounds by 1.90 mm. All three STL meshes passed closed-volume checks. The 3MF is only the test sample and clamps.

For the full hatch use Option-A-slotted-hatch.stl in place of the original angled-seat hatch and reuse both clamps. Leave out the original socket screws. The 30 cm lead needs a new flexible route. The diagram suggests 238 mm of flexible cable against 209.7 mm in the existing route. Allow space for the longer socket body and point the Pi elbow towards the centre. Its final bend, plug fit and Pi 5 power operation have not been tested.

## Rebuild

Use CadQuery 2.8 and trimesh. From `cad/solidcraft/fit/service`, run the following commands. Each script writes its outputs alongside the source.

```sh
PYTHONPATH=. python options/a/slotted/slotted.py
python options/a/slotted/recheck.py
python options/a/slotted/fitplate.py
```

To regenerate the pictures, first build the [Option A render inputs](../) in the standard cache. From this folder, run `python mesh.py` with CadQuery and then `python studio.py 12 1250 Rear Plate Inside Close` with Blender’s Python module (bpy 4.5).
