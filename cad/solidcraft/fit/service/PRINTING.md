# Printing Design B with minimal supports

For Nodie B, see the [MK3S+ PrusaSlicer projects and SD-card files](../../../../print/MK3S/README.md). Check the nozzle and material before using the pre-sliced files.

**Keep the orientation in the [current STLs](print).** Put the small rear rim of the sleeve on the bed with the wide display end facing up. Add a 3 mm brim around the rear rim. The 140 mm front fascia is slightly narrower than the curved sleeve, which reaches about 146 mm across. Check bed clearance in the slicer.

Use local supports around the port window and interior ledges. The main areas to inspect are the port roofs, inside mounting bosses, speaker duct and microphone inlet. For a clean finish inspect every support interface in the preview. Keep contacts off the curved outer wall where possible. Make sure supports can be removed through an open end or a window. A build-plate-only rule can miss the roofs of openings.

## What to print first

1. Print the [insert and foot coupon](print/Pilot-coupon.stl) and one flexible foot. Check insert grip and barb retention. Inspect the print for splitting and the stem for damage.
2. Print the [USB-C socket trial](print/Power-test.stl). Check the [mount and plug fit](../../../../BOM.md#rear-usb-c-power) on the actual extension.
3. Print the [speaker trial](print/Speaker-test.stl) and [cup](print/Speaker-chamber.stl). Check solder tabs, cone clearance, pad compression and wire exit with the actual driver. The supplier drawing and STEP disagree on depth.
4. Test the display, ribbon, audio and cooling on the bench before the main print. See [assembly order](README.md#close-and-service), [port access](ACCESS.md) and [audio test](../../../../INSTALLATION.md#3-design-b-audio-bench-test).

## Part orientation and finish

| Part | Bed face and support plan |
|---|---|
| Sleeve-access | Rear annulus down. Use [snug supports](supports.ini) and 3 mm brim. Check the front internal pads and the long USB/Ethernet opening. Keep supports out of the shared duct, grille and screw holes. |
| Audio hatch | Flat exterior down on a clean plate with the desired texture. Use snug supports under the projecting features, especially the horizontal speaker posts. Check the vent slots, shelf and microphone cradle. Inspect the Ø6.6 mm screw recesses for first-layer spread or sag. Test the 0.8 mm depth on the socket sample first. A side-on test produced poor adhesion and collapsing overhang warnings. |
| Fascia and clamp | Flat front faces down. Start without supports. Inspect the small reliefs and horizontal insert pilots. Keep the gasket lands flat. |
| Speaker chamber | Place the cup roof on the bed with the opening facing up. |
| MEMS saddle | Rest on its broad back. Check the small horizontal holes. |
| Port cover | Flat inner face on the plate. Clear the two screw holes and keep the curved face up. Print with the clamp on plate 02. |
| TPU feet | Flat soles down. Start with a 4 mm brim. This cleared the front feet's adhesion warnings in the test slice. Test the barb underside and curved shoulder on a single print before committing to the set. |
| Test pieces | Coupon and socket trial flat. Check under the speaker posts on the speaker trial. Use the same insert and extrusion settings as the final parts. |

**Plate 04 includes a local support blocker** named `Speaker passage`. Open the 3MF as a PrusaSlicer project to retain it. The blocker controls support placement only. If slicing the STL independently, add a blocker over the duct and grille. In the saved print orientation its size is 37.8 × 29.5 × 42.1 mm, centred at bed X125.05, Y45.75, Z23.85 mm. Confirm the preview shows the open duct and the curved grille without internal scaffolding. Check the slope for sag on a trial print.

Remove the brim from the mating rim. Clear all 61 grille bores, the mic inlet and insert pilots. The rear flat sits directly on the desk. Inspect its finish along with both TPU soles before installing electronics. Check the nearest grille outlet stays clear when loaded.

## Support profile

The [snug settings](supports.ini) use a 35° threshold, 4 mm spacing, no sheath, two interface layers at 0.25 mm spacing and a 0.20 mm top gap. Review the sleeve window, bosses and grille in preview. The sleeve is 81.52 mm high on the print bed. If the opening bridges poorly, test a denser interface locally. The two feet print separately in flexible material.
