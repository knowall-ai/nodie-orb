# Nodie Orb · two audio layouts

> For the latest build, use the [serviceable B enclosure](service/README.md). The studies below use earlier dimensions and power hardware.

## Earlier design · B with three ball feet

[![Nodie B, three feet and split cable insert](../../../renders/Nodie-tripod-B-underside.png)](../../../renders/Nodie-tripod-B-underside.png)

[Assembled](../../../renders/Nodie-tripod-B.png) · [Exploded view](../../../renders/Nodie-tripod-B-exploded.png) · [Interactive parts guide](exploded.html) · [SolidCraft](B-tripod.sc) · [STEP](B-tripod.step) · [Solid checks](B-tripod.checks.json)

The 94 mm body and screen tilt back together by 5°. In desk coordinates the two front feet sit at X ±36, Y 20 mm and the rear foot sits at X 0, Y 56 mm. This gives 72 mm between front centres. The lowest point of the sleeve clears the desk by 5.5 mm. Each starts as a 25 mm ball. The top follows the shell and the 15 mm flat sole lands at Z −76 mm. The rear foot sits forward of the acoustic holes. Check bonding, grip and tipping with the actual display and cable installed.

### Power through the rear panel

[![Proposed lead highlighted in orange from the back plate to the Pi, with sleeve and feet removed](../../../renders/Nodie-tripod-B-power.png)](../../../renders/Nodie-tripod-B-power.png)

The Pi 5 socket faces upwards inside the enclosure. The older rear socket was a visual placeholder. This prototype uses the captive lead of the [Raspberry Pi 27 W supply](https://www.raspberrypi.com/products/27w-power-supply/) directly, leaving a fixed cable at the back.

1. With power disconnected, remove the sleeve and leave both insert halves out. Feed the USB-C plug through the 22 × 13 mm opening in the loose back plate and through the sleeve from the rear.
2. Plug into the Pi before closing the housing. The orange path loops over the top, passes between the microphone and amplifier shelf and turns above the speaker. Keep the lead clear of the fan and check the loop as the sleeve slides on.
3. Fit the two insert halves around the lead at the panel. The 5.4 mm bore provides clearance only. The insert needs retention and a separate strain relief so a tug cannot load the Pi connector.

The [optional DataPro inlet](../../../BOM.md#optional-detachable-usb-c-inlet) would require a different insert and a panel connection verified for USB Power Delivery and 5 A, including a voltage check under load. A cable extension is absent from this design.

### What the CAD checks cover

The native model and STEP contain 44 closed solid bodies. SolidCraft reported no overlapping bodies or unchecked pairs. The power and exploded diagrams use screen-aligned coordinates for clarity. The assembled view and CAD retain the 5° tilt. They include simplified electronic envelopes, two insert halves and three feet. The power cable and plug are separate render and clearance probes in [power.py](power.py). The orange overlay marks the proposed lead. The exploded rendering adds illustrative electronic detail.

[The sampled route](B-tripod.power.json) assumes a 5 mm round cable and a 12 × 7 mm plug projecting 17 mm above the socket. It uses about 148 mm of lead inside the housing beyond the plug and bend radii of 16.3 and 17 mm. The closest component is the amplifier shelf at 1.5 mm nominal clearance. The model checks the resting position only. Confirm the real moulding including its flexible tail, bend radius, cable diameter, assembly path, other wires and tolerances on the bench. Foot attachment, enclosure fasteners and audio seals also need development. Do not slice the entire assembly.

To regenerate with SolidCraft 0.61 and the Blender Python environment below, run these commands from this directory.

```sh
python3 -B tripod.py
solidcraft-cli export-snapshot B-tripod.sc --out fitB-tripod.json --tolerance 0.018
python -B power.py fitB-tripod.json > B-tripod.power.json
python -B product.py B --tripod --snapshots . --width 1260 --samples 10
python -B product.py B --tripod --underside --snapshots . --width 1200 --samples 9
python -B product.py B --tripod --exploded --snapshots . --width 2260 --samples 10
python -B product.py B --power --snapshots . --width 1010 --samples 7
```

## Previous study · B with moulded feet

[![Exploded rounded B](../../../renders/Nodie-exploded-B.png)](../../../renders/Nodie-exploded-B.png)

[Assembled](../../../renders/Nodie-moulded-B.png) · [Underside](../../../renders/Nodie-moulded-B-underside.png) · [SolidCraft](B-moulded.sc) · [STEP](B-moulded.step) · [Checks](B-moulded.checks.json)

The two 48 × 18 mm feet are joined to the 94 mm deep sleeve before hollowing. Each has a 4 mm toe radius and a 2.3 mm blend into the housing. Their flat soles span 40 × 10 mm at X ±29 mm on the same Z −76 mm plane. The four rows of speaker holes stay clear. The body and both feet form one continuous closed solid.

The display, Pi 5, cooler and discrete audio envelopes are now inside this rounded variant. The speaker centre is at X0, Y65.5, with its face at Z−49. A circular seat and 2 mm throat replace the long outlet and rectangular shelf in the earlier B. The amp shelf stops at Y89. SolidCraft measured all 42 bodies as closed in the native and reimported STEP models. The overlap check found no intersections and left no pairs unchecked.

**Prototype status.** These checks allow touching surfaces. They exclude cables outside the local space reservations, fastening hardware, assembly paths, production tolerances and load stability. The sleeve must come off to reach the Pi ports. The USB-C extension, audio seals and ducts, mic clip, component retention and cover fasteners still need design and testing. The assembly includes electronic envelopes and screen graphics. Do not slice the entire STEP.

The exploded view groups the display with its bezel, separates the clamp, spacers, Pi and cooler, spreads the audio parts vertically, then shows the moulded shell, mesh, socket and rear plate. The cooler is turned around to show its fan. Board details, sockets, driver basket, mic and fan are illustrative render geometry in [exploded.py](exploded.py). The CAD checks use simplified envelopes. The portrait is a display texture. This is a parts guide, not an assembly sequence.

Run the following from this directory with the dependencies described under Studio renders. The earlier A, B and Round-B studies remain separate.

```sh
python -B moulded.py
python -B product.py B --moulded --samples 12
python -B product.py B --underside --width 1280 --samples 10
python -B product.py B --exploded --width 2680 --samples 14
```

## Rounded cover proposal

[![Rounded rear panels with six vents, USB-C recesses and curved lower grilles](../../../renders/Nodie-round-pair-rear.png)](../../../renders/Nodie-round-pair-rear.png)

[Front view](../../../renders/Nodie-round-pair.png) · [Original rear reference](../../../renders/render_cad_rear.png)

These separate SolidCraft exterior studies keep the 140 mm front and the depths of the two layouts. The curved sleeve widens slightly before tapering into a circular inset panel. The back includes six 56 mm slots, a recessed USB-C representation and four staggered rows totalling 74 lower perforations. The rear feet move forward to meet the taper.

| Exterior | Overall depth | Maximum diameter | SolidCraft | STEP |
|---|---:|---:|---|---|
| A, left | 112 mm | 142.3 mm | [Round-A.sc](Round-A.sc) | [Round-A.step](Round-A.step) |
| B, right | 94 mm | 142.8 mm | [Round-B.sc](Round-B.sc) | [Round-B.step](Round-B.step) |

**Access trade-off.** The proposed sleeve covers the Pi port windows during use. Reaching the ports would require removing the sleeve. The rear USB-C detail assumes a panel extension. The current files omit that cable, the sleeve release, internal electronics, audio fixtures and air ducts. The new panel would cover the M0 controls on A. The speaker and microphone on B need duct and clearance checks. The closed-solid checks for these exteriors do not establish component fit. Use the full-access assemblies below for the existing collision reports.

Generate both exterior models with `python3 -B rounded.py` using the same SolidCraft CLI as below. The paired images use `python product.py pair --rounded --width 2000 --samples 12` and `python product.py pair --rounded --rear --width 2000 --samples 12`.

## Full-access fit studies

[![Nodie in the same studio, speakerphone on the left and discrete audio on the right](../../../renders/Nodie-pair.png)](../../../renders/Nodie-pair.png)

Open [the comparison](compare.html) locally to switch between studio, internal and rear views. A is on the left and B on the right.

**Mechanical review only.** Both SolidCraft assemblies use the same 140 mm face, 3 mm shell, mounting pattern and Pi access openings. The coloured blocks show component and connector space. The CAD includes those blocks and the display graphics. Keep them out of the slicer.

| A · USB speakerphone | B · discrete audio |
|---|---|
| [![A, studio](../../../renders/Nodie-A.png)](../../../renders/Nodie-A.png) | [![B, studio](../../../renders/Nodie-B.png)](../../../renders/Nodie-B.png) |
| [![A, internal layout](A-layout.png)](A-layout.png) | [![B, internal layout](B-layout.png)](B-layout.png) |
| [![A, rear view](A-rear.png)](A-rear.png) | [![B, rear view](B-rear.png)](B-rear.png) |
| **112 mm deep** · rear radius 14 mm · three feet | **94 mm deep** · rear radius 25 mm · four feet |
| The cyan EMEET M0 faces an 84 mm square opening. Its microphone array faces away from the user. | The copper driver fires down between two rear feet. The amber microphone sits under a separate top opening. The blue amplifier sits on a shelf. |
| [SolidCraft](A.sc) · [STEP](A.step) · [Fit report](A.checks.json) · [Cradle and USB notes](speakerphone.md) | [SolidCraft](B.sc) · [STEP](B.step) · [Fit report](B.checks.json) · [Parts and acoustic notes](discrete.md) |

**Prototype B first for the slimmer profile.** Test speech pickup during playback with the fan running before committing to the discrete mic. If echo control or assembly simplicity dominates, bench-test the intact M0 in its proposed orientation. Both routes use one USB-A socket.

## Mechanical reference

All dimensions are in millimetres. X goes right looking at the front, Y goes from the screen towards the back and Z points up. Both units stand upright. The floor is at Z −76. The glass reveal is Ø123.5 and the Ø98 ring and progress stroke represent pixels. The optional camera, portrait and decorative front grille are omitted.

* The [Waveshare 4-DSI-TOUCH-C drawing](https://files.waveshare.com/wiki/4-DSI-TOUCH-C/4-dsi-touch-c-20250726.pdf) gives Ø126, 8.5 main stack, Ø102.12 viewing aperture and 4.8 / 2.9 post heights. The [product table](https://www.waveshare.com/product/raspberry-pi/4-dsi-touch-c.htm) gives 101.52 display area. Use that smaller value for pixels. Confirm the ordered revision matches. The [Pi 5 instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C) specify a 22-pin 200 mm opposite-direction FFC and GPIO power.
* Four M4 posts on 75 × 75 support a 2.5 thick annular clamp with Ø4.5 clearance holes and a connector relief. The M2.5 posts are offset. Reading the rear drawing in model coordinates puts them at X = −35, 23 and Z = −27.5, 21.5. The nominal bores stand in for threads. Outer post diameters, the 13.6 riser length, the clamp-to-housing joint and the FFC/power reserve are provisional.
* The [Pi 5 drawing](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008347-DS-1-raspberry-pi-5-mechanical-drawing.pdf) gives 85 × 56, four Ø2.7 holes at 58 × 49 spacing. The board occupies Y26–27.6 with its components facing the rear. The [Active Cooler drawing](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008187-DS-1-raspberry-pi-active-cooler-mechanical-drawing.pdf) gives 63.5 × 42.5 × 13.7. The cooler envelope ends at Y44.3. Seating height, board thickness, connector envelopes and spacing from nearby components need physical confirmation.

## Access and checks

The native models have three open windows. With this board orientation, cables emerge at the side and top. Check the depth of the recessed sockets with real plugs.

| Bank | Approach from outside | Straight space tested |
|---|---|---|
| Four USB-A and Ethernet | Right (+X) | 26 deep × 63 high, starting at X48.5 |
| USB-C and both micro-HDMI | Top (+Z) | 59 wide × 20 deep, starting at Z26 |
| microSD and button | Left (−X) | 23 deep × 27 high, starting at X−38.5 |

The build checks closed, positive-volume bodies in the native design and reimported STEP, and the bounds of each shell. SolidCraft checks for overlapping solids across the assembly and separately against three temporary rectangular plug volumes. A zero count permits face contact. It cannot prove finger reach, simultaneous plug fit, cable bends, socket alignment, tolerance clearance or access to internal headers. GPIO, fan, camera/display ribbons and PCIe require assembly access. No rear extension panel is modelled.

Before printing, check the connectors against a physical Pi and the selected display, route the FFC and USB leads, test fan intake and exhaust, and verify loaded stability. Design the front fasteners, screen retention, audio restraints and foot bonds. The models show part locations and mating faces. Assembly order, mounting strength, thermal and acoustic performance remain untested.

## Studio renders

[product.py](product.py) exports the native SolidCraft bodies to temporary meshes with 0.012 mm chord tolerance. Blender Cycles renders the two assemblies at a common scale with a matte charcoal finish, dark rubber feet, glass reflections, soft lighting and a grey tabletop. Material choices are illustrative. The portrait uses the inner screen region of the [original concept](../../../renders/render_cad_hero.png) as a texture on the active pixels. The orange ring and progress indicator use the CAD display bodies. The top and side cutouts remain open, and the internal components are simplified shapes.

To rerender after building both assemblies, use the standalone SolidCraft CLI and a Python 3.11 environment with `bpy==4.5.3` and `numpy<2`. From this directory run

```sh
python product.py pair
python product.py A
python product.py B
```

The pair shows the left side of each model. The individual images show the opposite side. Use `--width`, `--samples` and `--angle` to adjust the output. The defaults use 18 samples with adaptive sampling and Open Image Denoise.

## Reproduce the CAD and inspection views

Use Python 3 and the standalone SolidCraft CLI 0.61.0. Set SOLIDCRAFT_CLI to the executable if needed. From this directory run

```sh
python3 -B build.py
python3 -B render.py
```

Pass A or B to either command to rebuild one variant. The Python sources generate the command files. Change dimensions there and rerun the checks because some features use fixed coordinates. The studio recipe uses SolidCraft's headless renderer with six samples per pixel for review. The two emissions refer to zero-based body indices 4 and 5. The other views are shaded CAD snapshots with the same camera for each pair. The layout view makes the housing translucent.
