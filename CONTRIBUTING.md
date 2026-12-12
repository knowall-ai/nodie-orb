# Contributing to Nodie Clock-Orb

Thanks for your interest! This is an open hardware + docs project for a 3D-printed Nodie desk
device. Contributions of all sizes are welcome — a cleaner CAD module, a build you've printed, a
fix to the wiring notes, a better speaker mount, or just a photo of yours on a shelf.

## Ways to help
- **Print it and report back** — tell us what fit, what didn't, your printer/material/settings.
- **CAD** — edit the [CadQuery source](cad/solidcraft/fit/service/enclosure.py) and follow the [rebuild and inspection guide](cad/solidcraft/fit/service/README.md#rebuild-and-inspect).
- **Docs** — tighten BUILD.md / INSTALLATION.md, fix part links in BOM.md, add gotchas.
- **Software** — the clock-idle → wake-to-Nodie front-end lives in the main
  [`nodie`](https://github.com/knowall-ai/nodie) repo; open issues/PRs there for the client itself.

## Ground rules
- **Keep it parametric.** Name dimensions in millimetres and identify estimates in the source.
- **Check printability.** Document the bed face, local supports and access for support removal. Re-slice affected [MK3S+ projects](print/MK3S/README.md).
- **Check fit.** Cite the supplier STEP, drawing or measurement. Record any differences from the [parts list](BOM.md).
- **Keep the views consistent.** Regenerate the [affected renders](renders/README.md) from the updated assembly.
- **One change per PR** where possible. Distinguish digital checks from physical tests.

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
