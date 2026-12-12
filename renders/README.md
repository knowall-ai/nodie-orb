# Nodie B render guide

The current [STEP](../cad/solidcraft/fit/service/Nodie-B-access.step) and [SolidCraft](../cad/solidcraft/fit/service/Nodie-B-access.sc) describe one enclosure. All current views use the same meshes. CadQuery exports the mechanical parts and SolidCraft imports the STEP. Blender Cycles renders the assembly with supplier geometry. The Pi mesh skips details under 1 mm. Only the portrait region of the [screen texture source](../cad/solidcraft/fit/assets/display-source.png) appears on the LCD. The internal views use a [drawing-based SC1148 model](../cad/solidcraft/fit/service/README.md#active-cooler-reference). Both cutaways weld coincident mesh vertices and trim closed solids. Light grey marks exposed plastic. The vents and bores remain open.

| View | Details |
|---|---|
| [GitHub social preview](Nodie-social-preview.png) | The 1280 × 640 card uses the [studio render](Nodie-access-B-studio.png), KnowAll AI mark and luminous green lettering. If the image changes, upload the new PNG under Settings → General → Social preview. |
| [Labelled side cutaway](Nodie-B-cutaway.png) | The near wall and part of the speaker chamber are cut away to reveal the driver. The internal power route is highlighted in orange. |
| [Mounted on the Pi](Nodie-Pi5-cooler.png) and [cooler alone](SC1148-reference.png) | The drawing-based heatsink, blower and pin locations. The fan lead, latch ends and pads are omitted. |
| [Studio](Nodie-access-B-studio.png) and [exploded](Nodie-access-B-studio-exploded.png) | The exploded view separates the curved port cover, four keyed feet and audio parts. The assembly leans back 5° on the desk. |
| [Closed](Nodie-access-B.png) and [open](Nodie-access-B-uncovered.png) | The open rendering hides only the cover and its two screws. |
| [Rear](Nodie-access-B-rear.png) and [underside](Nodie-access-B-underside.png) | The four recessed foot screws leave all 61 speaker outlets clear. |
| [Audio module](Nodie-access-B-carrier.png) and [speaker section](Nodie-B-speaker-section.png) | Front and side sections show the cup, seals and shared passage leading to the perforated grille. |
| [Foot joint](Nodie-foot-joint.svg) | The section through the front-left screw and large pin comes from the assembly meshes via `foot_section.py`. |
| [Rear socket detail](Nodie-USB-C-detail.png) | The two Ø6.6 mm recesses take low-profile NBK screws on assumed 25 mm centres. |
| [Power cutaway](Nodie-power-route.png) | Wiring is omitted from the studio views. The [rendered cutaway](Nodie-USB-C-cutaway.png) highlights the proposed internal lead in orange. The diagram projects it onto a section through the socket. Both connector bodies are estimates. |

## Reproduce the renders

Run the [geometry export](../cad/solidcraft/fit/service/README.md#rebuild-and-inspect) first. From that service directory use a separate Python 3.11 environment with bpy 4.5 LTS and manifold3d 4.0.0. The labelled section uses `rsvg-convert` and Lato for its callouts. The two technical diagrams come from `speaker_section.py` and `power_section.py` in the geometry export step.

```sh
python clearance.py
python ../product.py --section --width 1880 --samples 9
python ../product.py --cooler --width 1320 --samples 12
python ../product.py --mounted --width 1440 --samples 9
python ../product.py --cutaway --width 1280 --samples 9
python ../product.py --socket --width 1120 --samples 9
python ../product.py --width 1080 --samples 7
python ../product.py --uncovered --width 1080 --samples 7
python ../product.py --rear --width 1010 --samples 8
python ../product.py --underside --width 1150 --samples 8
python ../product.py --carrier --width 1000 --samples 8
python ../product.py --studio --width 1470 --samples 10
python ../product.py --studio --exploded --width 2350 --samples 8
```
