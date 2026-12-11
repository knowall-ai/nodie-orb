# Contributing to Nodie Clock-Orb

Thanks for your interest! This is an open hardware + docs project for a 3D-printed Nodie desk
device. Contributions of all sizes are welcome — a cleaner CAD module, a build you've printed, a
fix to the wiring notes, a better speaker mount, or just a photo of yours on a shelf.

## Ways to help
- **Print it and report back** — tell us what fit, what didn't, your printer/material/settings.
- **CAD** — improve the OpenSCAD model (`cad/nodie_orb_v2.scad`) or add parts/variants.
- **Docs** — tighten BUILD.md / INSTALLATION.md, fix part links in BOM.md, add gotchas.
- **Software** — the clock-idle → wake-to-Nodie front-end lives in the main
  [`nodie`](https://github.com/knowall-ai/nodie) repo; open issues/PRs there for the client itself.

## Ground rules
- **Keep it parametric.** Don't hard-code a dimension inline — add a named parameter at the top of
  the `.scad` with a comment, and mark anything unverified `// VERIFY`.
- **Printability first.** No part should need exotic supports; respect a ~220 mm bed. State print
  orientation for any new part.
- **Verify dimensions against sources** (Pi 5 mechanical drawing, Waveshare datasheet, the driver's
  own datasheet) — not against the renders, which are illustrative.
- **No spaces in file or folder names** (kebab-case for files, `snake_case` for SCAD modules).
- **One change per PR** where you can; describe what you printed/tested.

## Workflow
1. Fork and branch (`feature/...` or `fix/...`).
2. Make the change; if it's CAD, export and eyeball the affected STL.
3. Open a PR describing the change, your test (printed? previewed?), and any new parameters.
4. A maintainer reviews for printability and fit.

## Code of conduct
Be kind and constructive. Assume good faith, keep feedback about the work, and make this a
welcoming place for beginners — many people here are printing their first enclosure.

## Licence
By contributing you agree your contributions are licensed under the project's
**[MIT Licence](LICENSE)**.
