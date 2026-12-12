# Print Nodie Orb with minimal supports

Start with the [MK3S+ PrusaSlicer projects and SD-card files](../../../../print/MK3S/README.md). Use the matching fascia, clamp, sleeve and [seam gasket](gaskets.svg) from this set. Align the four clamp tabs with the grooves in the sleeve.

**Keep the orientation in the [supplied STLs](print).** Put the small rear rim of the sleeve on the bed with the wide display end facing up. Add a 3 mm brim around the rear rim. The 140 mm front fascia is slightly narrower than the curved sleeve, which reaches about 146 mm across. Check bed clearance in the slicer.

Use local supports around the port window and interior ledges. The main areas to inspect are the port roofs, inside mounting bosses, speaker duct and microphone inlet. For a clean finish inspect every support interface in the preview. Keep contacts off the curved outer wall where possible. Make sure supports can be removed through an open end or a window. A build-plate-only rule can miss the roofs of openings.

## What to print first

1. Print the [insert and foot coupon](print/Pilot-coupon.stl) on plate 00. Test the front-left foot from plate 01 on the raised end before printing the sleeve. Check both pins seat and the M3 screw holds without bottoming out.
2. Print the [USB-C socket sample](print/Power-test.stl). Check the [mount and plug fit](../../../../BOM.md#rear-usb-c-power) on the actual extension.
3. Print the [speaker sample](print/Speaker-test.stl) and [cup](print/Speaker-chamber.stl). Inspect the short bridge in the arch and the horizontal insert holes. Try a Ø32 mm gauge through the arch without forcing it. Check solder tabs, cone clearance, pad compression and wire exit with the actual driver. The supplier drawing and STEP disagree on depth.
4. Test the display, ribbon, audio and cooling on the bench before the main print. See [assembly order](README.md#close-and-service), [port access](ACCESS.md) and [audio test](../../../../INSTALLATION.md#3-audio-bench-test).

## Part orientation and finish

| Part | Bed face and support plan |
|---|---|
| Sleeve-access | Rear annulus down. Use [snug supports](supports.ini) and 3 mm brim. Check the front internal pads and the long USB/Ethernet opening. Keep supports out of the shared duct, grille and screw holes. |
| Audio hatch | Flat exterior down, supports off. Keep the 0.20 mm layers for the stepped screw recesses. Check the four Ø6.3 × 2.0 mm hatch seats for droop. The 45° USB-C slots narrow as they print. Inspect the 0.85 mm strips between the seats and the socket opening on the fit sample. |
| Fascia and clamp | Flat front faces down. Start without supports. Inspect the small reliefs and horizontal insert pilots. Keep the gasket lands flat. |
| Speaker chamber | Place the cup roof on the bed with the opening facing up. |
| MEMS saddle | Rest on its broad back. Check the small horizontal holes. |
| Port cover | Flat inner face on the plate. Clear the two screw holes and keep the curved face up. Print with the clamp on plate 01. |
| Four feet | Print flat soles down together on plate 01. Check the recessed letters, pin tips, screw recesses and curved shoulders. Keep the pin spacing intact. |
| Test pieces | Keep the supplied orientations. The speaker and socket samples print on their exterior faces like the hatch. Use the same insert and extrusion settings as the final parts. |

## Rear hatch without supports

The [hatch](print/Audio-hatch.stl) prints as one piece. Two ribs flare at 60° from the bed into the speaker posts. The baffle uses two approximately 37° slopes and an 11 mm bridge to preserve the Ø32 mm sound path within the Ø34 mm driver gasket. The four recessed hatch holes close in stages over a slot and a square, one 0.20 mm layer each. Keep the print orientation and layer height. Check the actual bridge and both USB-C slots with the fit samples. If the bridge sags, add local support under the arch and re-slice. Keep supports out of the insert bores.

## Sleeve supports

**Plate A and plate 03 both include eight support blockers.** Open the 3MF as a PrusaSlicer project to retain them. The microphone inlet and both port-cover insert mounts grow from 60° ramps inside the sleeve. Keep the supports under the long port roof and the short speaker ledge. When slicing the sleeve STL separately, use these box dimensions and bed coordinates in mm for the numbered plate 03 with the part centred at X125, Y105 in its supplied orientation.

| Blocker | Size X × Y × Z | Centre X, Y, Z |
|---|---|---|
| Speaker passage | 37.8 × 29.5 × 40.1 | 125.05, 45.75, 24.85 |
| Foot FL sockets | 16 × 10.4 × 15.8 | 89.05, 38.36, 76.11 |
| Foot FR sockets | 16 × 10.4 × 15.8 | 161.05, 38.36, 76.11 |
| Foot RL sockets | 16 × 10.4 × 15.8 | 93.05, 43.41, 18.30 |
| Foot RR sockets | 16 × 10.4 × 15.8 | 157.05, 43.41, 18.30 |
| Mic inlet | 7 × 26 × 7 | 125, 164, 27 |
| Port cover lower insert | 9 × 5 × 5 | 177, 68.5, 64.5 |
| Port cover upper insert | 9 × 5 × 5 | 177, 135.5, 64.5 |

The mic bore and the two port-cover insert holes bridge over short spans. Check the top of the Ø4.8 mm mic passage for droop and check that the M2 inserts seat squarely. The loose port cover should sit flush before you tighten it.

The speaker blocker starts at Z4.8 mm. Keep the small support under the duct ledge that starts printing at Z4.4 mm. Remove it from the open rear before assembly. Confirm the preview shows clear bores and an open sound passage. Check for sag at the bore roofs on the actual print. The coupon tests the pin spacing and insert fit. Its holes print vertically, so also inspect the near-horizontal holes in the sleeve.

Remove the brim from the mating rim. Clear all 61 grille bores, the mic inlet and insert pilots. Inspect all four foot seats and remove support traces from the locating holes before fitting inserts. Check the nearest grille outlet stays clear when loaded.

## Support profile

The [snug settings](supports.ini) use a 35° threshold, 6 mm spacing, no sheath, two interface layers at 0.25 mm spacing and a 0.20 mm top gap. Review the sleeve window, bosses and grille in preview. The side mounting pads grow from 60° ramps. The sleeve is 89.52 mm high on the print bed. If the opening bridges poorly, test a denser interface locally. All four feet print in PETG-CF. Check for first-layer spread around the sole markings.
