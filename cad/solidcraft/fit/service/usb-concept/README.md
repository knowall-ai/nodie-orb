# A · Internal screw clamp

A U-shaped bridge presses the socket flange against the inside of the hatch. The two screws enter brass inserts in separate bosses. The mount stays together when you remove the hatch. All four existing hatch screws stay in place during normal use.

![Clamp and screw heads above the speaker chamber](inside.png)

## Assembly on the loose hatch

1. Fit two M2.5 × 4 mm heat-set inserts in the Ø3.8 mm pilots. Check the pilot against the insert you have.
2. Remove the cable's supplied M3 screws. Place the flange between the guides against the flat seat. The socket's own screw spacing does not locate the clamp.
3. Slip the bridge over the cable. The two thin pads represent 0.25 mm each at installed thickness. Adjust pad thickness to suit the actual flange. The pads bear on the two wings.
4. Fit two M2.5 × 8 mm screws through the 3.5 mm bridge. Tighten evenly against the bosses. Check for rocking and ensure the screws clamp before bottoming out.

![Bridge, pads and screws pulled away from the hatch](exploded.png)

## Digital checks

The [CAD checks](check.json) sample the socket and bridge approach over 30 mm at 1 mm intervals. A Ø5.6 mm driver clears both screw approaches on the loose hatch. The [STEP assembly](hatch.step) reimported with 11 solids including the hatch, inserts and hardware. The model uses a simple thread envelope. Check insert pull-out, bridge stiffness and screw depth on a test piece.

## External plug clearance

![Exterior of the socket with the supplied screws removed](outside.png)

![Section through the flange, retainer and plug housing](section.png)

The [Pimoroni CAB0909 photo](https://cdn.shopify.com/s/files/1/0174/1800/files/cab0909-new.jpg?v=1764340206) suggests a flush socket. This study assumes a **26 × 9.5 × 4 mm** flange and a **13 × 8 mm** neck. The unused mounting holes can show at the sides. All cable dimensions are provisional.

The socket centre sits 2.5 mm higher than on the published hatch to clear the speaker area. A centred 14 × 8 mm plug housing fits 4 mm into the 16 × 10 mm opening with a 1 mm nominal gap per side. The orange shape represents the plug housing envelope. The modelled socket clears the speaker chamber by 5.03 mm. The lead in the inside view illustrates the exit on the detached hatch.

**Mockup only.** Check the actual flange, strain relief, plug shoulder and socket depth. Compare insertion loose and mounted in both orientations, then check retention through repeated connections. The full cable route, electrical operation, material strength and print tolerances remain untested. The production CAD and print files are unchanged.

## Reproduce

Run from this directory with the [project CAD environment](../README.md#rebuild-and-inspect) and Matplotlib. The STEP uses the screen coordinate frame in millimetres. The preview borrows the hatch generator for one process and replaces only its power mount. Run the last three commands with the [Blender Python environment](../../../../../renders/README.md#rendering-workflow). Green highlights the removable part. Cycles uses a 0.085 mm edge bevel for highlights.

```sh
python model.py
python section.py
python render.py inside 1240 8
python render.py exploded 1240 8
python render.py outside 1060 7
```
