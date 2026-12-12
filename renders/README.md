# Which images match the CAD?

Use the filenames below for the two current Design B assemblies. The two versions share the front assembly, feet, speaker chamber and hatch. The port openings and mic mount differ.

| Image family | Geometry | What to look for |
|---|---|---|
| [Nodie-access-B-studio](Nodie-access-B-studio.png) and [studio exploded](Nodie-access-B-studio-exploded.png) | [Ported STEP](../cad/solidcraft/fit/service/Nodie-B-access.step) · [SolidCraft](../cad/solidcraft/fit/service/Nodie-B-access.sc) | Dark studio, three feet, Adafruit 6049 mic. The assembled perspective hides the third foot and most of the top. |
| Other `Nodie-access-B` images | Same ported assembly | [USB bank](Nodie-access-B.png), [rear and card slot](Nodie-access-B-rear.png), [underside](Nodie-access-B-underside.png), [exploded](Nodie-access-B-exploded.png) on a light background. |
| `Nodie-service-B` images | [Closed STEP](../cad/solidcraft/fit/service/Nodie-B-service.step) · [SolidCraft](../cad/solidcraft/fit/service/Nodie-B-service.sc) | No Pi port windows. The USB microphone and extension use simplified envelopes. |
| [Speaker section](Nodie-B-speaker-section.png) | [Section script](../cad/solidcraft/fit/service/speaker_section.py) | Cuts through the ported assembly meshes and plots the common grille pattern. This is a geometric check. Actual sound leakage has yet to be measured. |

## How to reproduce the views

The CadQuery generators produce both the mechanical STEP and the matching render meshes. SolidCraft imports the STEP solids. Blender Cycles reads the meshes and adds the supplier models, materials and lights. The [scene builder](../cad/solidcraft/fit/service/scene.py) omits sub-millimetre Pi details. The [layout](../cad/solidcraft/fit/service/render.py) separates parts along the display axis for the exploded view, removing the assembled 5° tilt. The camera, projection and lighting also change.

The portrait is a texture sampled from earlier concept art. The orange ring and arc are display graphics. The cooler block, amplifier terminal and USB mic are space allowances. Wiring is omitted. Use the CAD and [fit reports](../cad/solidcraft/fit/service/README.md#rebuild-and-inspect) for dimensions.

1. Follow the [closed build](../cad/solidcraft/fit/service/README.md#rebuild-and-inspect) and [ported build](../cad/solidcraft/fit/service/ACCESS.md#regenerate) instructions. Rebuild both caches after a shared geometry change.
2. Compare the STEP data sections and the corresponding `assembly.json` files against the previous build. The closed meshes use `/tmp/ndfit` and the ported meshes use its `access` subdirectory. Both use the same `purchased.json`.
3. Re-render every view of a changed assembly, including side views where the speaker chamber is visible through the openings. Regenerate the speaker section after changes to the sound path.

## Earlier images

- `render_cad_*.png`, `render_ai-*.png`, `render_face_native-*.png`, `render_exploded*.png`, `render_nodie-*.png` and `render_section-*.png` are concept art. The word “cad” in an old filename does not establish geometric accuracy.
- [The early SolidCraft hero](render_solidcraft_hero.png) depicts a [solid exterior study](../cad/solidcraft/README.md). The other `Nodie-*.png` studies, including `tripod`, `moulded` and `round`, refer to [earlier design iterations](../cad/solidcraft/fit/README.md).
