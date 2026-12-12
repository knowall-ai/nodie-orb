# C · Flush exterior screws

**The 14 × 8 mm plug housing cannot reach the flush socket.** The CAD study shows the interference at full insertion. Keep this draft for comparison with [A · internal clamp](https://github.com/knowall-ai/nodie-orb/pull/1) and [B · sliding carrier](https://github.com/knowall-ai/nodie-orb/pull/2). Production CAD, BOM and print files are unchanged.

![Section with interference in red and an illustrative stepped plug beside it](section.png)

## What the panel would look like

| Two screws seated from outside | Empty opening and countersunk slots |
|---|---|
| ![Estimated black cross-head screws](outside.png) | ![Merged cutouts in the bare hatch](slots.png) |

| Exploded assembly | Inside the loose hatch |
|---|---|
| ![Two screws, hatch and cable socket](exploded.png) | ![Socket above the speaker chamber](inside.png) |

The two external M3 screws run through the hatch into the socket's own threaded ears. The [Pimoroni listing](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) specifies M3. The [photo](https://cdn.shopify.com/s/files/1/0174/1800/files/cab0909-new.jpg?v=1764340206) suggests a flush mouth. The screw shape, 90° taper, Ø6 mm head, 7 mm overall length and 17.1 mm pitch are **assumptions**. The nominal screw reach through the 4 mm hatch is 3 mm into the flange. The model represents the threads as smooth bores.

The flange measures 26 × 9.5 × 4 mm in this model. Its location and shoulder envelope match A and B. The socket is 5.03 mm clear of the speaker chamber. The short cable tail illustrates the exit on the detached hatch.

## Why the plug stops

The 16 × 10 mm opening admits the centred plug housing on its own. With the socket flush against the inside of the hatch, the housing needs to pass between the heads for the plug to seat as deeply as it does with the socket loose. At the estimated pitch, subtracting the 6 mm head diameter from 17.1 mm gives only 11.1 mm of clear width. A straight 14 mm housing would need **more than 20 mm pitch** for positive clearance.

| Screw centres | Clear width | Interference on each side | Total volume shared with plug |
|---:|---:|---:|---:|
| 17.0 mm | 11.0 mm | 1.50 mm | 6.117 mm³ |
| 17.1 mm | 11.1 mm | 1.45 mm | 5.697 mm³ |
| 18.0 mm | 12.0 mm | 1.00 mm | 2.384 mm³ |
| 19.0 mm | 13.0 mm | 0.50 mm | 0.442 mm³ |

[CAD results](check.json) use solid intersections with both screws. The [STEP mockup](hatch.step) includes the hatch, socket, liner, tongue and two screws at 17.1 mm centres. All six solids passed reimport checks. The external plug is a test envelope only. In the section, red shows material overlap and the tip is omitted.

The 4.3 × 3.3 mm slots allow ±0.5 mm travel per screw about the 18 mm pattern. Each 90° countersink reaches 7 × 6 mm at the outer face. The slots and seats break into the central opening. The centre section cuts through the long axis of each slot, so the remaining bearing surface lies above and below that section. The partial seats may distort or pull through. Changing to round holes at the same centres would still leave the heads in the plug path.

## What could change the result

A **hypothetical** stepped plug with a 10 × 6 mm nose reaching 4.5 mm before widening to 14 × 8 mm clears both heads by at least 0.5 mm in these trials. No actual supply plug has been verified to match. A plug whose exposed tip allows its housing to stay outside the panel could also change the result.

Measure the real screw heads, shoulder, insertion depth, socket projection, pitch and thread depth before revisiting C. Verify seat strength and full insertion in both orientations on a sample before any build. The printed fit, cable route, retention and electrical operation remain untested.

## Reproduce

Use the [project CAD environment](../README.md#rebuild-and-inspect) with Matplotlib from this directory. The first two commands generate the STEP, measurements, local scene and section. The remaining commands use the [Blender Python environment](../../../../../renders/README.md#rendering-workflow). The renders use CAD meshes with small highlights on selected edges. All lengths are in millimetres in the screen frame.

```sh
python model.py
python section.py
python render.py outside 1180 8
python render.py exploded 1240 8
python render.py slots 1100 7
python render.py inside 1240 8
```
