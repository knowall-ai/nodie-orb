# Nodie Clock-Orb — OpenSCAD v2 build guide

> For the 5° SolidCraft design B, see the [prototype notes](cad/solidcraft/fit/service/README.md) and [BOM](BOM.md). The 12° pose, foot sockets and fixings below belong to the older OpenSCAD design.

How to build the round desktop Nodie endpoint: a Raspberry Pi 5 + Waveshare 4″ DSI Round
touchscreen in a 3D-printed enclosure, running the Nodie web client in kiosk mode pointed at the
backend on **Black Panther**. Idles as a clock, wakes to Nodie — optionally with a camera so she
can see you.

- Parts to buy: see **[BOM.md](BOM.md)**.
- Enclosure model: `cad/nodie_orb_v2.scad` (+ CAD build notes in `cad/README_v2.md`).
- Software setup: see **[INSTALLATION.md](INSTALLATION.md)**.

> ⚠️ Before anything: confirm **Pi 5 compatibility + the correct DSI cable** (and the **Pi 5 camera
> cable** if fitting the camera) — see BOM.md. Don't order the display until that's settled.

---

## Stage 0 — Decisions (lock these first)
- **Audio route:** A (USB speakerphone) or B (discrete speaker + mic) — fixes the internal layout.
- **Camera:** fitting one or not.
- **Pi RAM:** 4 GB (fine) or 8 GB.
- **Feet:** printed TPU or stick-on silicone bumpers.

## Stage 1 — Print the enclosure
Open `cad/nodie_orb_v2.scad` in **OpenSCAD**, set the `PART` parameter, press **F6**, then
*File ▸ Export ▸ STL*. Print each:

| Part (`PART=`) | Material | Orientation | Notes |
|---|---|---|---|
| `body` | PLA/PETG | screen-face **down** | best screen-rim finish |
| `rear_cap` | PLA/PETG | outside **down** | bridges the vent slots |
| `screen_retainer` | PLA/PETG | flat | holds the panel from behind |
| `speaker_mount` | PLA/PETG | as sliced | Route B discrete driver only |
| `foot` ×3 | **TPU** | dome down | flexible/grippy; or use stick-on bumpers |

Suggested FDM settings: 0.2 mm layers, 3 walls, 20–30 % infill, supports *touching buildplate* only.
Read `cad/README_v2.md` first — it lists the dimensions to **measure and confirm** before a long print.

## Stage 2 — Heat-set inserts
With a soldering iron, press **M3** inserts into the rear-cap bosses and **M2.5** inserts into the
Pi standoffs. Let them cool square.

## Stage 3 — Prepare the Pi, display, audio & camera (software)
Full software steps — OS flash, display overlay, audio defaults, optional camera, the Nodie web
client and the kiosk autostart — are in **[INSTALLATION.md](INSTALLATION.md)**. Do that setup and
confirm the screen, touch, audio and camera all work on the bench **before** you close the case.

## Stage 4 — Final assembly (rear-loading)
The shell loads from the back, in this order:
1. Seat the **round screen** into the body's front shelf (thin foam gasket if supplied).
2. Fit the **`screen_retainer`** behind it and secure.
3. (Route B) fit the **speaker** into the `speaker_mount` in the lower chamber, firing **down**
   toward the bottom grille. (Route A) fit the **USB speakerphone** in the lower cavity instead.
4. Mount the **Pi 5** on the M2.5 standoffs; connect the DSI FFC + the 4 power/touch jumpers.
5. **Camera (optional):** mount the Camera Module 3 behind the upper front aperture and route its
   CSI cable to the Pi. *(A `camera` aperture parameter is a planned CAD addition — see
   `cad/README_v2.md`; until then, position it behind the upper bezel.)*
6. Dress cables; bring **USB-C power** out through the rear-cap cut-out.
7. Close the **rear cap** with M3 screws into the inserts. Don't pinch the FFCs.
8. Press the **three feet** into the base sockets (TPU stems are an interference fit; add a dab of
   glue or an M3 from inside if needed), or stick on the silicone bumpers.

## Stage 5 — First light & test
- Power via the 27 W USB-C PSU; it should boot into the client on the round screen.
- Check: display + touch, audio **out** (she speaks) and **in** (she hears), camera lists (if
  fitted), and that she connects to Black Panther and wakes to *"Nodie…"*.
- Stability: it should sit ~12° back on the three feet with the bottom grille clear of the desk.

## Troubleshooting
See the table in **[INSTALLATION.md](INSTALLATION.md#troubleshooting)** (blank screen, no touch,
camera not listed, quiet audio, no response, thermal throttling).

---
*Dimensions to verify before a live print live in `cad/README_v2.md` and [the BOM](BOM.md). Confirm the Waveshare panel outline and the Pi 5 DSI/camera cables before you commit a
long print.*
