# Build brief: Nodie Clock-Orb enclosure (parametric 3D CAD)

You are an expert in parametric CAD for 3D printing. Build a **clean, construction-aware,
parametric OpenSCAD model** of a round desktop "smart clock" enclosure that houses the
specific components below. The three attached images show the intended look (exterior with
the assistant's face on the round screen), the exploded part breakdown, and a **cutaway
cross-section** that is the authoritative internal layout. Match that cutaway's arrangement.

Deliver into this directory (`~/nodie-orb/`):
- `nodie_orb_v2.scad`  — the model: a top PARAMETERS block, one `module` per part, and a
  `PART` selector ("body" | "rear_cap" | "foot" | "speaker_mount" | "assembly").
- `README_v2.md` — how to render/export each STL, print orientation + settings per part,
  a short BOM, the fastener list, and a clearly-marked list of **dimensions to VERIFY against
  datasheets** (my component dims below are best estimates, not gospel).
You cannot render here (no OpenSCAD/Blender installed), so be meticulous that the SCAD is
valid, manifold, and uses `$fn` sensibly. Favour FDM-friendly geometry (fillets/chamfers,
avoid steep unsupported overhangs, 0.2 mm clearances on mating/press-fit features).

## Components to fit (parametrise everything; these are DEFAULTS to verify)
1. **Display — Waveshare 4" DSI Round Touch, 720x720.**
   - Round module outer glass dia ~103 mm; active/visible circle ~90 mm; glass+panel stack ~5 mm.
   - A small display driver PCB sits on the back, joined by an FFC; the DSI/FPC ribbon exits ONE side.
   - Connects to the Pi by a 15-pin MIPI DSI FFC (to the Pi DSI port) + 4 jumper wires
     (5V, GND, SDA, SCL to the 40-pin header) for power and I2C touch. Leave routing clearance.
2. **Raspberry Pi 5** — 85 x 56 mm board; 4 mounting holes on a 58 x 49 mm rectangle,
   2.7 mm dia (M2.5), 3.5 mm from edges; ~20 mm tallest-connector height.
   - USB-C power + 2x micro-HDMI are on one SHORT (56 mm) edge.
   - 4x USB-A + Gigabit Ethernet are on one LONG (85 mm) edge.
   - 40-pin GPIO along the opposite long edge.
   - For this product we only need to bring out **USB-C power** (route it to the rear/bottom).
     Everything else can stay internal/blanked. Add an OPTIONAL cut-out for the USB/Ethernet edge.
3. **Speaker** — a small full-range driver, DOWN-FIRING. Default driver dia 40 mm, depth 18 mm
   (parametrise). It sits in a lower internal chamber and fires DOWNWARD through a perforated
   grille on the BOTTOM/underside of the body (NOT the front face — the screen fills the front).
   Provide an alternative comment for swapping it for an all-in-one USB speakerphone module.

## Construction requirements
- **Two-part shell**: `body` (front: bezel + barrel + screen shelf + Pi/driver mounts + speaker
  chamber) and `rear_cap`, joined by 3-4 M3 screws into integral bosses, with a register lip.
- **Screen retention**: panel seats on a front internal shelf (with a thin foam-gasket allowance);
  retained from behind by a ring or the sub-assembly. Include the side FPC exit slot.
- **Pi 5 standoffs**: M2.5 posts on the 58x49 pattern, positioned per the cutaway (Pi behind the
  screen, upper-middle), oriented so USB-C power reaches the rear cut-out and the DSI FFC reaches
  the display. Add a small bracket/shelf for the display driver board.
- **Speaker**: lower chamber + baffle that seals the driver to the bottom grille; grille = a field
  of perforations (parametrise hole dia/pitch) on the underside.
- **Feet**: THREE separate feet (printed in TPU), each a smooth dome with a ~6 mm stem that
  press-fits (0.2 mm interference) into a socket on the base, with an optional M3-from-inside
  retention. Place the three sockets so the device sits tilted ~12 deg back AND the down-firing
  speaker has clearance to the desk.
- **Rear cap**: USB-C power cut-out (rear/bottom), ventilation slots for Pi 5 thermals, and a
  cable strain-relief notch. Add vents low-front too if helpful.
- **Depth**: the body may be DEEPER than the screen stack — drive `body_depth` from the Pi +
  speaker stack so everything fits. It does NOT have to be a thin puck.

## Style
Matte, minimal, softly-rounded round body (see images). Bezel thin. The assistant's round screen
is the hero; the body is quiet charcoal. Keep it printable on a 220 mm bed.

Output the files, then print a short summary of the key parameters, the part count, the fastener
list, and anything you had to assume. Keep the SCAD well-commented.
