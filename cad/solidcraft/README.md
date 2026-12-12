# Nodie Clock-Orb · SolidCraft files

The main README shows the [ported Design B](fit/service/Nodie-B-access.sc) with the [6049 microphone](fit/service/ACCESS.md). The [closed version](fit/service/Nodie-B-service.sc) uses a [USB microphone](fit/service/README.md). These SolidCraft designs contain imported STEP solids. See the [render guide](../../renders/README.md) for the matching images and sources.

## Earlier exterior study

The `nodie_orb` files in this folder describe a solid presentation model made in [SolidCraft](https://github.com/tangency-labs/solidcraft). Its STL cannot house electronics. The [tripod study](fit/B-tripod.sc) is also an earlier revision.

## Files
- `nodie_orb.json` — the build as a SolidCraft command script (sketch/extrude/fillet/pattern/…).
- `nodie_orb.sc` — the built SolidCraft design (parametric; open in the app or re-run headless).
- `nodie_orb.step` — B-rep CAD export (import into Fusion/FreeCAD/SolidWorks).
- `nodie_orb.stl` — presentation mesh for checking the exterior shape.
- `composite_nodie.py` — helper to composite Nodie's avatar onto the rendered screen (WIP).

## Rebuild / export / render (headless)
Needs the SolidCraft CLI (`solidcraft-cli`, from the project's GitHub releases):
```bash
# build + export STEP and STL + save the design
solidcraft-cli run nodie_orb.json --out nodie_orb.step --out nodie_orb.stl --save nodie_orb.sc

# photoreal render (progressive path-tracer, HDRI + PBR)
solidcraft-cli render nodie_orb.sc --out hero.png --width 1100 --height 1100 --progressive --samples 96
```

## Notes
- Parameters live at the top of `nodie_orb.json` (`body_d`, `body_h`, `pocket_d`, …). Change one and
  re-run, e.g. `--param body_d=150`.
- The render uses a **fixed auto-framed camera**, so the model is posed *standing* in world space to
  frame as a desk clock.
- Dimensions are the current best estimates (see [the BOM](../../BOM.md)); verify against datasheets before a production print. This body is the external
  concept shell — the print-ready internals (Pi standoffs, speaker chamber, screen retainer) are
  still to be added.
- SolidCraft designs are git-friendly: `solidcraft-cli textconv nodie_orb.sc` renders a text diff.
