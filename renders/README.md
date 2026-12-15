# Nodie Orb render guide

The gallery shows the Pi 5 and optional AI HAT+ 2 in the same enclosure. CadQuery exports the mechanical parts and SolidCraft imports the STEP. Blender Cycles renders the assembly with supplier geometry. The Pi mesh skips details under 1 mm. Only the portrait region of the [screen texture source](../cad/solidcraft/fit/assets/display-source.png) appears on the LCD. The internal views use a [drawing-based SC1148 model](../cad/solidcraft/fit/service/README.md#active-cooler-reference). Both cutaways weld coincident mesh vertices and trim closed solids. Light grey marks exposed plastic. The vents and bores remain open.

## Current gallery

The [README](../README.md) uses the [12-part assembly](../cad/solidcraft/fit/service/options/a/). The [P4 mounting diagram](../cad/solidcraft/fit/service/options/a/mount.png) uses sections through both mechanical assemblies and Waveshare display models. See the [P4 reproduction steps](../cad/solidcraft/fit/service/options/a/P4.md#reproduce-the-fit-check). The bed views read the mesh and placement of each part from the corresponding 3MF. PrusaSlicer adds the brim, skirt and supports at slice time. The [slotted hatch](../cad/solidcraft/fit/service/options/a/slotted/#rebuild) uses its own STEP and render commands.

Follow the [assembly and render steps](../cad/solidcraft/fit/service/options/a/#reproduce) for the snapshots, Pi cutaway and wired exploded view. Generate the [display overlays](../cad/solidcraft/fit/service/options/a/display_leads.py) in the CAD environment before rendering the two cutaways and the open display. From `cad/solidcraft/fit/service`, use the same Blender Python environment for these views.

```sh
src=/tmp/ndfit/option-a
python ../product.py --snapshots "$src" --studio --width 1440 --samples 9 --out options/a/studio.png
python ../product.py --snapshots "$src" --rear --width 960 --samples 6 --out options/a/rear.png
python ../product.py --snapshots "$src" --socket --width 890 --samples 6 --out options/a/pimoroni.png
python ../product.py --snapshots "$src" --cutaway --hat --width 1280 --samples 7 --out options/a/hat.png
python ../product.py --snapshots "$src" --uncovered --width 890 --samples 6 --out options/a/uncovered.png
python ../product.py --review --underside --width 890 --samples 6
python ../product.py --review --plate A --width 1000 --samples 6
python ../product.py --review --plate B --width 1000 --samples 6
```

## Earlier 11-part gallery and reference files

| View | Details |
|---|---|
| [MK3S+ plate A](Nodie-plate-A.png) and [plate B](Nodie-plate-B.png) | The [two print projects](../print/MK3S/README.md#two-flat-plates) supply the meshes and positions. The grid shows the 250 × 210 mm print area. Only printed parts appear. PrusaSlicer generates the brim, skirt and supports when you slice. |
| [Sleeve ramps](Nodie-sleeve-ramps.png) | View through the rear opening with the hatch removed. Green highlights the permanent 60° surfaces under the microphone inlet and the two port-cover insert mounts. The sleeve prints in one material. |
| [GitHub social preview](Nodie-social-preview.png) | The 1280 × 640 card uses concept artwork with a shallower shell. Use the assembly views below for part dimensions and placement. |
| Optional AI HAT+ 2 · [Assembly](Nodie-optional-HAT-exploded.png), [cutaway](Nodie-optional-HAT-cutaway.png) and [audio](Nodie-optional-HAT-audio.png) | The [HAT option](../cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2) uses a drawing-based board, centred USB-C hatch, flat-sided speaker cup and estimated audio plug. Both assemblies use the same continuous sleeve and rear module. [Rebuild the views](../cad/solidcraft/fit/service/AUDIO.md#rebuild). |
| [Exploded audio harness](Nodie-audio-exploded.png) | Separate Pi 5 detail with plug halves apart. Colour identifies the cable bundles. Printed parts, USB-C and display wiring are hidden. [Assumptions and rebuild steps](../cad/solidcraft/fit/service/AUDIO.md). |
| [Labelled side cutaway](Nodie-B-cutaway.png) | The section removes the near wall, the amplifier on the cut side of the hatch and part of the speaker chamber to reveal the driver. The internal power route is highlighted in orange. |
| [Mounted on the Pi](Nodie-Pi5-cooler.png) and [cooler alone](SC1148-reference.png) | The drawing-based heatsink, blower and pin locations. The fan lead, latch ends and pads are omitted. |
| [Studio](Nodie-access-B-studio.png) and [exploded](Nodie-access-B-studio-exploded.png) | The exploded view separates the curved port cover, four keyed feet and audio parts. Both exploded assemblies show the [hatch disconnect and audio leads](../cad/solidcraft/fit/service/AUDIO.md#connections-and-routing) stretched for clarity. The socket sits inside the hatch and the two countersunk screws enter from outside. The assembly leans back 5° on the desk. |
| [Closed](Nodie-access-B.png) and [open](Nodie-access-B-uncovered.png) | The open rendering hides only the cover and its two screws. |
| [Rear](Nodie-access-B-rear.png) and [underside](Nodie-access-B-underside.png) | The four recessed foot screws leave all 61 speaker outlets clear. |
| [Audio module](Nodie-access-B-carrier.png), [speaker section](Nodie-B-speaker-section.png) and [hatch seals](Nodie-hatch-seals.png) | Front and side sections show the cup, seals and shared passage leading to the perforated grille. |
| [Foot joint](Nodie-foot-joint.svg) | The section through the front-left screw and large pin comes from the assembly meshes via `foot_section.py`. |
| [Rear socket detail](Nodie-USB-C-detail.png) and [screw section](Nodie-USB-C-joint.svg) | The [tapered slots](Nodie-USB-C-slots.png) allow 17–19 mm centres. The black M3 × 6 screw heads sit 0.1 mm below the face at 18 mm centres. The head dimensions and 1 mm socket projection are estimates. |
| [Power cutaway](Nodie-power-route.png) | Purple in the exploded views traces the extension from the Pi to the rear hatch. The [rendered cutaway](Nodie-USB-C-cutaway.png) highlights the internal lead in orange. The cut keeps the rear hatch, screw seats and foot supports intact. The diagram projects the route onto a section through the socket and shows the full loop in an inset. |

## Red gaskets

The STEP assembly, SolidCraft appearance script and both exploded views use red for the four flat foam rings. The assembly views show only the exposed edges. In the exploded views the rings below the speaker are the chamber, driver rim and duct seals from top to bottom. The first two share the upper shelf face. The duct seal stays on the sleeve. The rectangular magnet pad and wire seal are separate. See [fitting the sliding seals](../cad/solidcraft/fit/service/README.md#sliding-seals).

## Cable assumptions

The [exploded wiring script](../cad/solidcraft/fit/service/exploded_audio.py) places the right-angle plug on the Pi 5 and draws the purple cable to the exposed end of the socket housing. The socket is centred on both builds. The USB-C, microphone and amplifier runs pass through the sleeve in the exploded illustrations. The renderer removes part of the side wall and checks the wire meshes against the uncut sleeve and each other. Both illustrations stretch the leads to separate the components. The current gallery adds the [Pi display wiring](../cad/solidcraft/fit/service/options/a/#pi-display-leads). The older gallery omits both screen leads. Both galleries omit the fan and PCIe cables. Use the standard cutaway to plan the internal loop.

Both cutaways and the power diagram use the [same illustrative right-angle lead](../cad/solidcraft/fit/service/preview_lead.py). The illustrated 249 mm path approximates the nominal 250 mm extension. It includes 17.3 mm at the Pi end, 209.7 mm of flexible Ø5 mm cable and 22 mm at the rear socket. The plug exits towards the centre of the board. The three bends have centreline radii of 15, 14 and 14 mm.

The [jacket clearance report](../cad/solidcraft/fit/service/access-lead-check.json) samples the rendered path against the Pi-only assembly. The [HAT check](../cad/solidcraft/fit/service/hat-check.json) includes the optional board. Check the actual connector dimensions, cable stiffness, bend radii, service slack and power delivery with the [socket sample and assembly](../BOM.md#rear-usb-c-power).

## Rendering workflow

Run the [geometry export](../cad/solidcraft/fit/service/README.md#rebuild-and-inspect) first. It includes the five diagrams generated by `foot_section.py`, `socket_section.py`, `speaker_section.py`, `seal_section.py` and `power_section.py`. For the M3 assembly, `power_section.py` also writes the lead snapshot. Run `python audio_harness.py` with CadQuery in the same environment. Keep the exported meshes in place for the assembly views below.

From the service directory, use a separate Python 3.11 environment with bpy 4.5 LTS and manifold3d 4.0.0. The labelled section uses `rsvg-convert` and Lato for its callouts. Run the preview lead check only with the M3 snapshot. See the [socket detail](../README.md#how-the-usb-c-power-lead-connects) for the assumed plug clearance.

```sh
python clearance.py
python preview_lead.py --check
python ../product.py --section --width 1880 --samples 9
python ../product.py --cooler --width 1320 --samples 12
python ../product.py --mounted --width 1440 --samples 9
python ../product.py --cutaway --width 1280 --samples 9
python ../product.py --socket --width 1120 --samples 9
python ../product.py --slots --width 1120 --samples 9
python ../product.py --width 1080 --samples 7
python ../product.py --uncovered --width 1080 --samples 7
python ../product.py --rear --width 1010 --samples 8
python ../product.py --underside --width 1150 --samples 8
python ../product.py --carrier --width 1000 --samples 8
python ../product.py --studio --width 1470 --samples 10
python ../product.py --studio --exploded --width 2350 --samples 8
python ../product.py --plate A --width 1260 --samples 10
python ../product.py --plate B --width 1260 --samples 10
python ../product.py --ramps --width 1280 --samples 12
```
