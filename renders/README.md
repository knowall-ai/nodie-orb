# Nodie B render guide

The current [STEP](../cad/solidcraft/fit/service/Nodie-B-access.step) and [SolidCraft](../cad/solidcraft/fit/service/Nodie-B-access.sc) describe one enclosure. All current views use the same meshes. CadQuery exports the mechanical parts and SolidCraft imports the STEP. Blender Cycles renders the assembly with supplier geometry. The Pi mesh skips details under 1 mm. The portrait is a texture from the concept art. The grey block reserves space for the cooler.

| View | Details |
|---|---|
| [Studio](Nodie-access-B-studio.png) and [exploded](Nodie-access-B-studio-exploded.png) | The exploded view separates the curved port cover, two feet and audio parts. The assembly leans back 5° on the desk. |
| [Closed](Nodie-access-B.png) and [open](Nodie-access-B-uncovered.png) | The open rendering hides only the cover and its two screws. |
| [Rear](Nodie-access-B-rear.png) and [underside](Nodie-access-B-underside.png) | Check the Ø16 mm flat just ahead of the 61 speaker outlets. |
| [Audio module](Nodie-access-B-carrier.png) and [speaker section](Nodie-B-speaker-section.png) | The cup, seals, driver and path to the grille. |
| [Power cutaway](Nodie-power-route.png) | Wiring is omitted from the studio views. The [rendered cutaway](Nodie-USB-C-cutaway.png) highlights the proposed internal lead in orange. The diagram projects it onto a section through the socket. Both connector bodies are estimates. |

## Reproduce the renders

Run the [geometry export](../cad/solidcraft/fit/service/README.md#rebuild-and-inspect) first. From that service directory use a separate Python 3.11 environment with bpy 4.5 LTS.

```sh
python clearance.py
python ../product.py B --cutaway --width 1280 --samples 9
python ../product.py B --access --width 1080 --samples 7
python ../product.py B --access --uncovered --width 1080 --samples 7
python ../product.py B --access --rear --width 1010 --samples 7
python ../product.py B --access --underside --width 1150 --samples 8
python ../product.py B --access --carrier --width 1000 --samples 7
python ../product.py B --access --studio --width 1470 --samples 10
python ../product.py B --access --studio --exploded --width 2350 --samples 8
```

## Earlier images

- `render_cad_*.png`, `render_ai-*.png`, `render_face_native-*.png`, `render_exploded*.png`, `render_nodie-*.png` and `render_section-*.png` are concept art. The word “cad” in an old filename does not establish geometric accuracy.
- [The early SolidCraft hero](render_solidcraft_hero.png) depicts a [solid exterior study](../cad/solidcraft/README.md). The other `Nodie-*.png` studies, including `tripod`, `moulded` and `round`, refer to [earlier design iterations](../cad/solidcraft/fit/README.md).
