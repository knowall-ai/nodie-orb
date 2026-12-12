# Printing Design B with minimal supports

For the ported case, see the [MK3S+ PrusaSlicer projects and SD-card files](../../../../print/MK3S/README.md). Check the nozzle and material before using the pre-sliced files.

**Keep the orientation in the [current STLs](print).** Put the small rear rim of the sleeve on the bed with the wide display end facing up. Add a 3 mm brim around the rear rim. The 140 mm front fascia is slightly narrower than the curved sleeve, which reaches about 143 mm across. Check bed clearance in the slicer.

Both sleeves triggered long bridge and floating anchor warnings with supports disabled. The main areas to inspect are the port roofs, inside mounting bosses, speaker duct and microphone inlet. For a clean finish inspect every support interface in the preview. Keep contacts off the curved outer wall where possible. Make sure supports can be removed through an open end or a window. A build-plate-only rule can miss the roofs of openings.

## What to print first

1. Print the [insert and foot coupon](print/Pilot-coupon.stl) and one flexible foot. Check insert grip and barb retention. Inspect the print for splitting and the stem for damage.
2. Print the [cable trial](print/Power-test.stl), [shoe](print/Cable-shoe.stl) and [jaw](print/Cable-jaw.stl). Try the unplugged supply lead. Tighten the jaw **off the hatch** before mounting the shoe. The coupon omits the fixed microphone cradle that obstructs a driver in the full assembly.
3. Print the [speaker trial](print/Speaker-test.stl) and [cup](print/Speaker-chamber.stl). Check solder tabs, cone clearance, pad compression and wire exit with the actual driver. The supplier drawing and STEP disagree on depth.
4. Test the display, ribbon, audio and cooling on the bench before the main print. See [assembly order](README.md#close-and-service), [port access](ACCESS.md) and [audio test](../../../../INSTALLATION.md#3-design-b-audio-bench-test).

## Part orientation and finish

| Part | Bed face and support plan |
|---|---|
| Sleeve or Sleeve-access | Rear annulus down. Use [snug supports](supports.ini) and 3 mm brim. Check the front internal pads, both sides of the duct and the long USB/Ethernet opening on the ported version. Avoid trapped material in the grille and screw holes. |
| Audio hatch | Flat exterior down on a clean plate with the desired texture. Use snug supports under the projecting features, especially the horizontal speaker posts. Check the vent slots, shelf and microphone cradle. A side-on test produced poor adhesion and collapsing overhang warnings. |
| Fascia and clamp | Flat front faces down. Start without supports. Inspect the small reliefs and horizontal insert pilots. Keep the gasket lands flat. |
| Speaker chamber, cable jaw, mic keeper | Flat cup roof, flat jaw back and broad keeper face down respectively. The cup opening and cable groove face up. These sliced without support material even with automatic supports enabled in the 45° trial. |
| Cable shoe and MEMS saddle | Hatch-facing end of the shoe down, cable channel vertical. Saddle on its broad flat back. Check the small horizontal holes. Both sliced without stability warnings in these orientations. |
| TPU feet | Flat soles down. Start with a 4 mm brim. This cleared the front feet's adhesion warnings in the test slice. Test the barb underside and curved shoulder on a single print before committing to the set. |
| Test pieces | Coupon and cable trial flat. Check under the speaker posts on the speaker trial. Use the same insert and extrusion settings as the final parts. |

Remove the brim from the mating rim and clear the 24 grille bores, mic inlet, insert pilots and seal seats. Test the dry joint before installing electronics. Check the rear foot under load because the nearest grille edge has only 0.63 mm nominal clearance.

## Slicer comparison

PrusaSlicer 2.9.4, 0.4 mm nozzle, 0.20 mm first and subsequent layers, 1.75 mm filament, three perimeters and 15% infill. Volumes count support and interface extrusion only. They exclude brims, travel, purge and the part itself. These are digital estimates. Plate adhesion, bridge sag, overhang quality, support removal and fit still need a physical trial.

| Part | Previous orientation, 45° snug | Current STL with lighter settings | Reduction |
|---|---:|---:|---:|
| Ported sleeve | 21.42 cm³ | 7.51 cm³ | 65% |
| Closed sleeve | 18.29 cm³ | 4.50 cm³ | 75% |
| Audio hatch | 3.09 cm³ | 1.94 cm³ | 37% |

The original sleeves stood on the front rim. The hatch orientation stayed the same. The comparison uses 2.5 mm support spacing, a sheath and a solid interface for the 45° baseline. The [support settings](supports.ini) use a 35° threshold, 4 mm spacing, no sheath, two interface layers at 0.25 mm spacing and 0.20 mm top gap. Check with your filament and profile. Increase support density if a column is unstable or an interface sags.

### Reproduce the ported sleeve estimate

Run in this directory. The INI contains only support settings. Use a fresh slicer data directory for the comparison. Generate production toolpaths separately with your own machine and material profiles.

```sh
trial=$(mktemp -d)
prusa-slicer --datadir "$trial" --load supports.ini --export-gcode \
  --layer-height 0.2 --first-layer-height 0.2 --nozzle-diameter 0.4 \
  --filament-diameter 1.75 --perimeters 3 --fill-density 15% --skirts 0 \
  --brim-width 3 --output "$trial/ported.gcode" print/Sleeve-access.stl
python3 support_volume.py "$trial/ported.gcode"
```

For the closed version use `print/Sleeve.stl`. For the hatch use `print/Audio-hatch.stl` and omit the brim. The estimator reads PrusaSlicer text G-code with a single extruder and absolute E values in millimetres.
