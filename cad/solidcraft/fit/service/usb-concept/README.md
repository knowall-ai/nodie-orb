# B · Slide-in carrier

The carrier holds the socket flange and slides between two rails on the loose hatch. Once the hatch is on the orb, the shell blocks the tab at the open end. The four existing hatch screws retain the assembly. There are no additional socket screws or inserts.

![Carrier in the guide rails above the speaker chamber](inside.png)

## Assembly on the loose hatch

1. Remove the cable's supplied M3 screws. Place the flange inside the carrier with the cable exiting through the open side. The two pads represent 0.25 mm each at installed thickness. Adjust them to suit the flange.
2. Hold the socket in its carrier. Slide them together from the rim along the rails to the end stop. Centre the socket and check the plug fit. The flange's screw spacing does not locate the carrier.
3. Keep the tab in place while seating the hatch. Use the existing four hatch screws. On removal, support the tab as soon as the shell clears it.

![Carrier and socket withdrawn to the left of the open rails](exploded.png)

## Digital checks

The [CAD checks](check.json) move the loaded carrier 44 mm along the loose hatch in 1 mm steps. Its nearest nominal gap to the sleeve is 0.75 mm. Moving it 1.5 mm towards the open end with the hatch fitted produces interference with the sleeve, demonstrating the stop. The [STEP assembly](hatch.step) reimported with seven solids. The shell is shown in section for context.

The 45° rails have 0.3 mm nominal clearance per side on the straight faces. Test sliding friction, tab play and rocking after printing. Lateral play at the tab and in the pocket could consume the plug clearance. Check plug insertion at both travel limits and tune the stop or add a shim as needed.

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
