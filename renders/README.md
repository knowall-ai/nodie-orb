# Nodie B render guide

The standard Pi 5 gallery shows the offset, adjustable M3 socket mount. The [earlier CAD and print files](https://github.com/knowall-ai/nodie-orb/tree/bfc21a4b6fab3c80a85f06f2865d6b2b0396cbcb) use the earlier fixed 25 mm pattern. CadQuery exports the mechanical parts and SolidCraft imports the STEP. Blender Cycles renders the assembly with supplier geometry. The Pi mesh skips details under 1 mm. Only the portrait region of the [screen texture source](../cad/solidcraft/fit/assets/display-source.png) appears on the LCD. The internal views use a [drawing-based SC1148 model](../cad/solidcraft/fit/service/README.md#active-cooler-reference). Both cutaways weld coincident mesh vertices and trim closed solids. Light grey marks exposed plastic. The vents and bores remain open.

| View | Details |
|---|---|
| [GitHub social preview](Nodie-social-preview.png) | The 1280 × 640 card uses the [studio render](Nodie-access-B-studio.png), KnowAll AI mark and luminous green lettering. If the image changes, upload the new PNG under Settings → General → Social preview. |
| Optional AI HAT+ 2 · [Assembly](Nodie-optional-HAT-exploded.png), [cutaway](Nodie-optional-HAT-cutaway.png) and [audio](Nodie-optional-HAT-audio.png) | The [HAT study](../cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2) uses a drawing-based board, centred USB-C hatch, flat-sided speaker cup and estimated audio plug. The exploded view uses the current shell for orientation. The HAT cutaway splits it at 52 mm and moves the rear half back 8 mm, leaving the proposed join open. It uses the centred lead from the fit study. [Rebuild the views](../cad/solidcraft/fit/service/AUDIO.md#rebuild). |
| [Exploded audio harness](Nodie-audio-exploded.png) | Separate Pi 5 detail with plug halves apart. Colour identifies the cable bundles. Printed parts, USB-C and display wiring are hidden. [Assumptions and rebuild steps](../cad/solidcraft/fit/service/AUDIO.md). |
| [Labelled side cutaway](Nodie-B-cutaway.png) | The section removes the near wall, the amplifier on the cut side of the hatch and part of the speaker chamber to reveal the driver. The internal power route is highlighted in orange. |
| [Mounted on the Pi](Nodie-Pi5-cooler.png) and [cooler alone](SC1148-reference.png) | The drawing-based heatsink, blower and pin locations. The fan lead, latch ends and pads are omitted. |
| [Studio](Nodie-access-B-studio.png) and [exploded](Nodie-access-B-studio-exploded.png) | The exploded view separates the curved port cover, four keyed feet and audio parts. Both exploded assemblies show the [hatch disconnect and audio leads](../cad/solidcraft/fit/service/AUDIO.md#connections-and-routing) stretched for clarity. The socket sits inside the hatch and the two pan-head screws enter from outside. The assembly leans back 5° on the desk. |
| [Closed](Nodie-access-B.png) and [open](Nodie-access-B-uncovered.png) | The open rendering hides only the cover and its two screws. |
| [Rear](Nodie-access-B-rear.png) and [underside](Nodie-access-B-underside.png) | The four recessed foot screws leave all 61 speaker outlets clear. |
| [Audio module](Nodie-access-B-carrier.png) and [speaker section](Nodie-B-speaker-section.png) | Front and side sections show the cup, seals and shared passage leading to the perforated grille. |
| [Foot joint](Nodie-foot-joint.svg) | The section through the front-left screw and large pin comes from the assembly meshes via `foot_section.py`. |
| [Rear socket detail](Nodie-USB-C-detail.png) | The [plain slots](Nodie-USB-C-slots.png) allow 17–19 mm centres. The M3 × 6 pan heads rest on the exterior at 18 mm centres. The 2 mm socket projection is an estimate. |
| [Power cutaway](Nodie-power-route.png) | Purple in the exploded views traces the extension from the Pi to the rear hatch. The [rendered cutaway](Nodie-USB-C-cutaway.png) highlights the proposed internal lead in orange. The cut keeps the rear hatch, screw seats and foot supports intact. The diagram projects the route onto a section through the socket and shows the full loop in an inset. |

## Cable assumptions

The [exploded wiring script](../cad/solidcraft/fit/service/exploded_audio.py) places the right-angle plug on the Pi 5 and draws the purple cable to the exposed end of the socket housing. The socket is centred in the HAT study and offset in the standard design. The USB-C, microphone and amplifier runs pass through the sleeve in the exploded illustrations. The renderer removes part of the side wall and checks the wire meshes against the uncut sleeve and each other. Both illustrations stretch the leads to separate the components. The display, fan and PCIe cables are omitted. Use the standard cutaway to plan the internal loop.

Both cutaways and the power diagram use the [same illustrative right-angle lead](../cad/solidcraft/fit/service/preview_lead.py). The assumed 250 mm total includes 17.3 mm at the Pi end, 209.7 mm of flexible Ø5 mm cable and 23 mm at the rear socket. The plug exits towards the centre of the board. The three bends have centreline radii of 15, 14.1 and 14 mm.

The closest sampled gap between the jacket and surrounding parts was 2.7 mm at a speaker mount screw. This check uses the preview meshes. The manufacturer's connector dimensions, cable stiffness, permitted bends, service slack and power delivery still need verification. The straight lead in the mechanical clearance check is a separate reference.

## Rendering workflow

The adjustable mount, right-angle lead and `--slots` view require the M3 assembly snapshot. For the earlier straight lead, use the [fixed-mount render guide](https://github.com/knowall-ai/nodie-orb/blob/bfc21a4b6fab3c80a85f06f2865d6b2b0396cbcb/renders/README.md#reproduce-the-renders).

Run the [geometry export](../cad/solidcraft/fit/service/README.md#rebuild-and-inspect) first. It includes the three diagrams generated by `foot_section.py`, `speaker_section.py` and `power_section.py`. For the M3 assembly, `power_section.py` also writes the lead snapshot. Run `python audio_harness.py` with CadQuery in the same environment. Keep the exported meshes in place for all 13 views below.

From the service directory, use a separate Python 3.11 environment with bpy 4.5 LTS and manifold3d 4.0.0. The labelled section uses `rsvg-convert` and Lato for its callouts. Run the preview lead check only with the M3 snapshot. See the [socket preview](../README.md#how-the-usb-c-power-lead-connects) for the assumed plug clearance.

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
```
