# Nodie Clock-Orb v2

Parametric OpenSCAD enclosure following the cutaway: screen at the front, display driver behind it, Pi in the upper-middle with its component side facing rear, and a down-firing speaker below. The front has **no speaker grille**. The front rim flares into a deeper round barrel with a flat perforated underside.

**Status:** source and numerical checks only. Checks passed for delimiter balance, default stack dimensions, front flare, nominal display loading clearance, raised carrier/speaker separation, carrier screw/post spacing, cap register relief and coplanar foot contact. OpenSCAD/Blender are unavailable here; no render, STL manifold check, slicer check, or physical fit test has been performed. Render every part with F6 and inspect the sliced layers before committing to a full print. The supplied images are appearance/layout references, not measured engineering drawings.

## Files and parts

`nodie_orb_v2.scad` is self-contained, uses millimetres and OpenSCAD 2021.01 syntax, and starts with editable parameters. Nothing imports the reference images or the previous model.

**Seven printed pieces, five unique designs:** one body, rear cap, speaker mount, screen-retaining carrier, and three identical TPU feet. The five requested selectors are supported; **`screen_retainer` is an additional selector needed to export the removable carrier**.

The carrier combines the rear screen retaining ring, driver shelves and four Pi standoffs. This is a deliberate construction adjustment to the brief's integral body mounts: permanent cross-bar mounts would obstruct rear insertion of a 103 mm display. Body bosses remain integral; four screws attach the removable carrier. The carrier is a single printed part, not several loose islands.

## Default geometry

| Parameter / feature | Default |
| --- | --- |
| Main barrel diameter / front rim diameter | 144 / 115 mm (front chamfer reduces the leading edge) |
| Body depth / rear cap thickness | 95 / 3 mm |
| Shell / register engagement | 3 / 4 mm |
| Register fit | 0.2 mm radial clearance, 0.4 mm diametral |
| Display glass / visible aperture | 103 / 91 mm |
| Glass pocket | 103.4 mm; 0.2 mm radial clearance |
| Screen stack / compressed front foam | 5 / 0.6 mm |
| Driver envelope | 48 × 38 × 6.6 mm, centred at X=0, Y=8 |
| Pi board / hole pitch | 85 × 56 / 58 × 49 mm |
| Pi board front surface | Z=34.9 mm; board centre Y=12 mm |
| Speaker motor diameter / depth | 40 / 18 mm |
| Speaker flange envelope / hole pitch | 46 mm square / 32 mm square |
| Baffle / diaphragm opening | 60 mm square × 3 / Ø36 mm |
| Speaker front duct | 7 mm tall above the 3 mm floor |
| Underside grille | Ø2.8 mm holes, 4.8 mm pitch, within radius 18 mm |
| Foot dome / stem | Ø18 × 12 mm / Ø6 × 7 mm |
| Stem socket | Ø5.8 mm: **0.2 mm diametral interference** |
| Backward tilt | 12° |

Coordinates: X right, Y up, Z rearward; front face Z=0. `assembly` rotates this into a Z-up desk scene. `body_depth` is **derived** from the larger of the Pi/cooling/cable stack and the speaker duct plus rear foot clearance. Changing the components updates it.

The 115 mm front rim grows to 144 mm over 18 mm, with 1.2 mm edge chamfers. The internal flare follows it. The screen shelf masks only the inactive glass. The screen sits at Z=3.4–8.4 mm, the carrier begins at Z=8.9, and driver PCB starts at Z=16.3.

Front sockets are X=±32, Z=10; rear socket is X=0, Z=88. Front plinths extend below the base so that all three identical feet touch a level desk at the chosen tilt. Socket axes follow the desk normal. This produces approximately **21.1 mm desk clearance at the grille centre**, about 17 mm at its rearmost perforations. No tilted or different-height foot variants are needed. The body and plinths fit within roughly 144 × 157 mm in the print plane, comfortably inside a 220 mm bed.

The acoustic duct seals the **front of the driver** to the underside grille using perimeter foam under the removable baffle and a separate flange gasket. The driver's rear shares the main electronics volume; this is not a tuned or sealed rear speaker box. Speaker impedance, amplifier, volume and EQ need acoustic testing.

## Render and export

Open the SCAD file, select `PART`, press **F6**, then File → Export → Export as STL. Set `QUALITY=64` for draft or 128 for final. Small holes use their own 24–48 segment resolution. `PRINT_ORIENT=true` makes individual exports bed-ready, including reversing the cap so its outer face is down. Assembly ignores that flag.

CLI equivalents, once OpenSCAD is installed:

```sh
mkdir -p stl
openscad -o stl/body.stl -D 'PART="body"' nodie_orb_v2.scad
openscad -o stl/rear_cap.stl -D 'PART="rear_cap"' nodie_orb_v2.scad
openscad -o stl/screen_retainer.stl -D 'PART="screen_retainer"' nodie_orb_v2.scad
openscad -o stl/speaker_mount.stl -D 'PART="speaker_mount"' nodie_orb_v2.scad
openscad -o stl/foot.stl -D 'PART="foot"' nodie_orb_v2.scad
```

Print **three copies of foot.stl**. `PART="assembly"` is a fit/layout view, not a combined printable export. Set `SECTION=true` for a half-cut assembly and `SHOW_COMPONENTS=false` to hide the coarse component envelopes. The electronics envelopes omit actual connector detail, cooling hardware and wiring and cannot prove fit. A sectioned assembly must never be used to generate production STLs.

## Printing

Use a 0.4 mm nozzle, 0.2 mm layers, and calibrated extrusion/XY dimensions. Start with small socket, screw-pilot and register coupons in the intended material; 0.2 mm fits are nominal targets, not guaranteed across printers.

| Part | Material / orientation | Settings and supports |
| --- | --- | --- |
| Body | PETG or ASA; front bezel on bed, rear opening upward | 4–5 walls, 5 top/bottom layers, 20–30% infill. Brim around annular front rim. Painted/tree supports for front foot plinths, underside duct corners and rear screw bosses; permit internal supports and remove them through rear opening. Inspect horizontal underside grille tunnels and socket bores in slicer. Flared shell itself stays below 45° from vertical. |
| Rear cap | Same rigid material; exported outer face down, register up | 4 walls, 5 solid layers, 20% infill. No general support; check short vent bridges and screw counterbores. Textured bed suits matte exterior. |
| Screen-retaining carrier | PETG/ASA; retaining ring flat down, Pi posts upward | 4 walls, 25–35% infill. **Internal removable supports required** under raised driver shelves and both carrier rings/Pi rails. Use support interface and inspect removal access between rings; remove all supports outside enclosure before installation. Keep gasket seat flat. |
| Speaker mount | PETG/ASA; broad face flat down | 4 walls, 5 solid layers, 30% infill. No supports. Smooth the gasket lands. |
| Foot ×3 | TPU ~95A; flat dome base on bed, stem up | 3 walls, 20–35% infill, 0.16–0.2 mm layers; slow speed appropriate to TPU. No supports. Stem chamfer aids insertion. |

The carrier's narrow retaining rim touches only the inactive glass perimeter. Deburr all screen/FPC edges and use foam; never preload bare glass against a printed ridge. The carrier and internal ledges make this a supported FDM build, not a support-free vase print. Optional foot retention adds long interior head-access bores that must be cleared before assembly.

## BOM and fasteners

- One Waveshare 4-inch 720×720 DSI round touch display **of the exact revision measured**, including its controller PCB.
- One Raspberry Pi 5, microSD/storage, suitable USB-C supply, measured cooling solution and flexible/right-angle USB-C lead.
- One **Pi-5-compatible 22-pin-to-15-pin display cable** if the measured display end is the older 15-pin type; verify contact orientation and pitch at both ends. Four GPIO power/touch wires for the older display arrangement, if required by its revision.
- One 40 mm nominal passive speaker with measured flange; a suitable USB audio amplifier/DAC or I2S amplifier, speaker wire and insulated mounting tape. **No amplifier mount is dimensioned:** measure the selected amplifier and fasten it clear of the Pi, duct and cap with insulated tape/ties; reserve additional space by increasing `rear_wiring_clear` if needed.
- Compressed 0.6 mm closed-cell foam screen seat, 0.5 mm rear screen perimeter foam, 0.5 mm baffle perimeter foam and 0.5 mm speaker flange foam. Thin foam tape for driver PCB; at least three small cable ties (two for driver shelves, one rear cable restraint).
- Seven printed pieces listed above. Printed bosses use plastic tapping pilots, **not heat-set insert pockets**. Use appropriate plastic-thread screws or carefully pre-tap for machine screws; do not force a machine screw into an uncalibrated pilot.

| Joint | Quantity / nominal fastener | Notes |
| --- | --- | --- |
| Rear cap to body | 4 × M3 × 10 socket/pan screws | Ø3.4 clearance, Ø2.5 blind pilot 11 mm deep; Ø6.4 × 1.6 counterbore partially recesses head. |
| Carrier to front body bosses | 4 × M3 × 25 pan/socket screws | Through carrier towers, ~5 mm engagement in body. Install **before Pi**; choose head diameter ≤6.4 mm. Four thin M3 washers optional; recheck screw engagement if added. |
| Pi to carrier posts | 4 × M2.5 × 6 screws | Ø2.1 pilot 5 mm deep. Thin insulating washers if needed; verify screw ends don't bottom. |
| Removable baffle to duct pads | 4 × M3 × 8 screws | 3 mm plate + 0.5 mm compressed foam, ~4.5 mm thread engagement. |
| Speaker flange to baffle | 4 × M3 × 6 pan screws | Assumes ~1.5 mm flange plus 0.5 mm foam and 3 mm plate; screws can extend slightly into front duct. Match the actual speaker's mounting holes. |
| Optional foot retention | 3 × M3 × 8 pan screws | Set `FOOT_SCREWS=true` for both body and feet. Interior counterbores provide head access and a short socket ceiling; screws enter TPU stem pilots. Light hand torque only. |

Default total: **20 screws** (16 M3, 4 M2.5); optional feet add three M3. Lengths are under-head nominal values and depend on actual compressed gasket, flange and washer thicknesses. Plastic pilot diameters are adjustable; assess boss strength on a sample.

## Assembly and wiring

1. Remove supports and deburr all bores. Dry-fit cap register and feet. Clear the underside holes; keep the front rim and gasket lands flat.
2. Fit front foam to shelf. Load display through the rear, glass toward the front; the fixed duct top is below the display insertion envelope. Place its FPC on the selected side (`fpc_side_angle`, default right).
3. Outside the shell, slide the insulated driver PCB onto the carrier's two shelves, at Z=16.3 mm in assembled coordinates, and secure it with foam tape and two ties through shelf slots. Board components face rear. Feed the FPC without sharp folds; rotating the slot does not automatically rotate the PCB.
4. Fit 0.5 mm rear glass perimeter foam, insert the carrier, connect display FPC as access allows, then secure its four long screws through the carrier towers. Tighten evenly until foam is lightly compressed. The side corridor cuts through both carrier rings. Raised rings have open lower arcs to clear the speaker duct and baffle. Verify the actual FPC bend radius and strain isolation.
5. Attach the speaker flange and gasket to its baffle outside the body. Install the baffle over continuous duct-rim foam, with the cone facing the bottom grille and magnet up. The four outer screws go into duct corner pads. Install before the Pi to preserve tool access; a compact/right-angle screwdriver may be useful. Route speaker wires behind the baffle; do not notch the sealed front duct.
6. Mount Pi on four posts, component side rearward, USB/Ethernet side toward +X, GPIO along +Y, USB-C/micro-HDMI along -Y. Connect DSI and display power/touch wires, fit cooling and amplifier, and route a flexible/right-angle USB-C cable to the rear aperture. A straight plug and arbitrary cable bend are **not** guaranteed by the 12 mm wiring allowance. Keep wires off the speaker cone and cooling fan.
7. Feed the external supply lead through the rear cap's 14 × 9 mm aperture, seat its cable sleeve in the key notch if used, and use a tie through the two adjacent cap slots to restrain the cable jacket. This is a cable pass-through, **not a panel-mount USB-C socket**; there is no extension receptacle bracket. Leave a service loop so cap removal does not pull the Pi connector. Test electronics before closing.
8. Push the three identical feet into the sockets; optional screws enter from inside before cap closure. Seat register and fit four cap screws. Check all feet contact the desk, stability when touching the display, acoustic leaks and temperatures under sustained load.

Upper exhaust slots and two low intake slots are in the cap. The design reserves 7 mm extra cooling height beyond the nominal 20 mm connector envelope; that allowance does not establish compatibility with a particular heatsink/fan or acceptable Pi 5 temperatures. `OPTIONAL_IO_CUTOUT=true` opens the +X USB/Ethernet edge broadly; leave false for the quiet exterior.

## VERIFY AGAINST DATASHEETS AND PHYSICAL PARTS — before final printing

The brief's dimensions are estimates. The model deliberately preserves the 103/90/5 mm display defaults rather than substituting dimensions from a potentially different revision.

- **Display identification and geometry:** distinguish Waveshare `4inch DSI LCD (C)` from newer `4-DSI-TOUCH-C` variants. Measure cover outline/flat/flex tails, actual active-circle diameter, stack thickness, permissible masked perimeter, rear protrusions and mounting datums. Confirm the entire rear-loading envelope clears the duct and carrier. Recheck retention foam pressure.
- **Driver PCB:** actual footprint, components on both sides, connector access, fixing holes and FPC length/exit/contact orientation. Default shelves use tape/ties rather than invented board hole positions; ensure ties land on safe PCB edges. Check PCB underside overhang and insulating tape thickness.
- **Pi:** actual 85 × 56 board, asymmetric mounting-hole origin, 58 × 49 pitch, hole diameters, underside parts, connector overhang and cooler. Default holes are X=-39,+19 and Y=-12.5,+36.5; holes are **not centred on the 85 mm width**. Reference physical component keepouts as well as the mechanical outline.
- **Port-edge correction:** the brief swaps long/short connector edges. With the model orientation, USB/Ethernet are on the **56 mm edge at +X**; USB-C/micro-HDMI sit along the **85 mm edge at -Y**, GPIO along +Y. Confirm this against your actual board and cable routing.
- **DSI connector correction:** Pi 5 uses the smaller 22-pin camera/display connectors. A plain 15-pin cable is insufficient at the Pi end. Confirm a compatible 22-to-15 cable, display revision and GPIO power/touch wiring from the applicable Waveshare installation instructions; some revisions differ.
- **Speaker:** frame shape, motor diameter/depth, cutout, cone surround movement, flange thickness, mounting-hole pitch/diameter and gasket land. The 46 mm square frame and 32 mm pitch are provisional. Check driver flange and screw heads clear the outer baffle screws. The model reserves speaker motor volume, not a complete USB speakerphone.
- **USB speakerphone substitution:** measure its full PCB, mic, speaker and cable envelope, replace `speaker_mount()` with a matching cradle, and rework the acoustic seal and mic access. It is not a direct fit promised by these defaults.
- **Power and accessory wiring:** supply cable plug moulding, bend radius, amplifier dimensions, FPC bend radius, four-wire GPIO strain relief, rear pass-through dimensions and cable tie strength. Unused port plugs and cables can require more depth than bare connectors.
- **Mechanical fits:** gasket compression, M3/M2.5 pilots, screw lengths, cap head diameter, 0.2 mm radial register/glass clearance, TPU stem interference and optional screw retention. Verify cap lip reliefs clear bosses and bottom floor in F6/slicer.
- **Desk use:** centre of mass with actual components/cables, touch-induced tipping, three-point contact, tilt, underside clearance and rear cable drag. Socket equations create the nominal tilt; TPU compression changes it slightly.
- **Manufacturing:** F6 render, STL connectedness/manifoldness, slicer walls around every hole, support accessibility, no trapped supports, and printed dimension coupons. Parameter assertions catch selected layout failures, not every possible edited configuration.

Manufacturer references checked while preparing this design: [Waveshare older display product](https://www.waveshare.com/product/raspberry-pi/4inch-dsi-lcd-c.htm), [Waveshare installation wiki](https://www.waveshare.com/wiki/4inch_DSI_LCD_%28C%29), [newer display family](https://www.waveshare.com/4-dsi-touch-c.htm), [Pi 5 display cable](https://www.raspberrypi.com/products/display-cable/), and [Raspberry Pi 5 mechanical drawing](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008347-DS-1-raspberry-pi-5-mechanical-drawing.pdf). These establish product/board context; they do not validate the estimated display and speaker dimensions used here.
