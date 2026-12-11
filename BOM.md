# Nodie Clock-Orb — Bill of Materials (UK build)

A round desktop "smart clock" that runs the Nodie voice-assistant web client (pointed at the
backend on *Black Panther*): idles as a clock, wakes to Nodie's voice-ring / face, and can
optionally *see* you via a camera for face recognition.
Raspberry Pi 5 + Waveshare 4″ DSI Round touchscreen in a 3D-printed enclosure.

> Prices are **approximate, incl. VAT, Dec 2026** — confirm at purchase. Links are UK suppliers
> (**The Pi Hut**, **Pimoroni**, **RobotShop UK**, **Amazon UK**). Verify stock/price before buying.

---

## ⚠️ Read before ordering — Pi 5 compatibility
- **Display DSI cable:** The Pi Hut listing for the 4″ DSI Round quotes **Pi 4B / 3B+ / 3A+** and
  does **not** clearly list the **Pi 5**. The Pi 5 uses a different **22-pin, 0.5 mm DSI connector**,
  so you'll likely need a **Pi 5 display FPC cable** and must confirm the driver supports Pi 5 on
  current Raspberry Pi OS.
- **Camera cable:** the Camera Module 3 ships with a **15-pin** cable; the Pi 5 needs the **22-pin
  Pi 5 camera cable**.

**Action:** sort both cables + Pi 5 support before ordering.

---

## 1. Core components
| # | Part | Product (link) | ~£ |
|---|------|----------------|----|
| 1 | **Round touchscreen** | [Waveshare 4″ DSI Round Touch 720×720 — The Pi Hut](https://thepihut.com/products/4-dsi-round-touch-display) · [RobotShop UK](https://uk.robotshop.com/products/waveshare-4inch-dsi-round-touch-display-720x720-ips-10-point-touch) | 86 |
| 2 | **Computer** | [Raspberry Pi 5 (4 GB) — The Pi Hut](https://thepihut.com/products/raspberry-pi-5) *(8 GB for heavier local AI)* | 57 / 66 |
| 3 | **Power supply** | [Official Raspberry Pi 27 W USB-C PSU — The Pi Hut](https://thepihut.com/products/raspberry-pi-27w-usb-c-power-supply) | 12 |
| 4 | **Cooling** | [Active Cooler for Raspberry Pi 5 — The Pi Hut](https://thepihut.com/products/active-cooler-for-raspberry-pi-5) *(required)* | 5 |
| 5 | **Storage** | 32 GB A2 microSD ([The Pi Hut](https://thepihut.com/collections/raspberry-pi-sd-cards) / Amazon UK) | 8 |
| 6 | **Display cable** | [Pi 5 display (DSI) FPC cable — The Pi Hut](https://thepihut.com/products/camera-cable-for-raspberry-pi-5) *(confirm variant; may ship with display)* | 0–4 |

## 2. Camera — OPTIONAL (face recognition / presence)
Omit entirely if you don't want a camera. See [SECURITY.md](SECURITY.md) for privacy guidance.
| Part | Product (link) | ~£ |
|---|---|---|
| Camera | [Raspberry Pi Camera Module 3 — The Pi Hut](https://thepihut.com/products/raspberry-pi-camera-module-3) *(Wide / NoIR variants also exist)* | 25 |
| Camera cable | [Pi 5 camera (22-pin) cable — The Pi Hut](https://thepihut.com/products/camera-cable-for-raspberry-pi-5) | 3 |

## 3. Audio — choose ONE route
Nodie needs to **speak and hear**.

**Route A — All-in-one USB speakerphone (recommended, hands-free)** — speaker + mic array + hardware
echo-cancellation in one USB device. Mounts inside, firing down through the bottom grille.
| Part | Product (link) | ~£ |
|---|---|---|
| USB speakerphone | [eMeet OfficeCore M0](https://emeet.com/products/speakerphone-m0) (or similar) — search [Amazon UK](https://www.amazon.co.uk/s?k=usb+speakerphone+echo+cancellation) | 30–45 |

*Replaces the discrete driver below and slightly changes the internal layout.*

**Route B — Discrete speaker + mic (integrated, cheaper, more wiring)**
| Part | Product (link) | ~£ |
|---|---|---|
| USB sound card + 3W amp | [Picade Max USB Audio — The Pi Hut](https://thepihut.com/products/picade-max-usb-audio) | 16.50 |
| Speaker driver | [Speakers 4Ω 3W — The Pi Hut](https://thepihut.com/collections/speakers) (3″, or mono enclosed) | 3–4 |
| Microphone | [USB mini microphone](https://www.amazon.co.uk/s?k=usb+mini+microphone) — Amazon UK | 6 |
| *(I2S alt to Picade)* | [Audio Amp SHIM (MAX98357A) — Pimoroni](https://shop.pimoroni.com/products/audio-amp-shim-3w-mono-amp) | 8.75 |

## 4. Enclosure (3D-printed) + hardware
| Part | Detail / link | ~£ |
|---|---|---|
| Filament — body/cap | PLA or PETG, matte charcoal (~150 g) — [Amazon UK](https://www.amazon.co.uk/s?k=petg+filament) | ~4 (part roll) |
| Filament — feet | TPU (flexible, grippy) — OR [stick-on silicone bumper feet ×3](https://www.amazon.co.uk/s?k=silicone+bumper+feet) | ~4 |
| Screws | M3 × 8/10 mm (shell), M2.5 × 6 mm (Pi standoffs) — [assortment, Amazon UK](https://www.amazon.co.uk/s?k=m3+m2.5+screw+assortment) | 6 |
| Heat-set inserts | M3 + M2.5 brass threaded inserts (+ iron tip) — [Amazon UK](https://www.amazon.co.uk/s?k=heat+set+inserts+m3+m2.5) | 6 |
| Jumper wires | 4× female-female Dupont — [The Pi Hut](https://thepihut.com/products/premium-female-female-jumper-wires-40-x-6) | 2 |

## 5. Tools (likely already owned)
3D printer · soldering iron (heat-set inserts) · small Phillips/hex drivers · calipers (to verify fit).

---

## Indicative total
| Config | ~£ |
|---|---|
| **Route A** (speakerphone, 4 GB Pi, no camera) | **~205** |
| **Route B** (discrete audio, 4 GB Pi, no camera) | **~190** |
| **+ optional camera** | **+28** |
*(+£9 for 8 GB Pi; excludes a 3D printer and tools.)*

---

## Exact-fit dimensions to lock into the CAD
Verify against the official sources — not guesses, not the renders. The CAD's own
[`cad/README_v2.md`](cad/README_v2.md) has a fuller "measure before you print" checklist.
- **Raspberry Pi 5** — 85 × 56 mm; mounting holes 58 × 49 mm, Ø2.7 (M2.5), 3.5 mm from edges;
  USB-A + Ethernet on one 56 mm edge; USB-C power + 2× micro-HDMI on one 85 mm edge.
  *([Raspberry Pi 5 mechanical drawing](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008347-DS-1-raspberry-pi-5-mechanical-drawing.pdf).)*
- **Waveshare 4″ DSI Round** — module outer Ø ≈ 103 mm, active Ø ≈ 90 mm, stack ≈ 5 mm; mounting
  holes + FPC exit per datasheet. *([Waveshare wiki](https://www.waveshare.com/wiki/4inch_DSI_LCD_%28C%29) — VERIFY; revisions differ.)*
- **Camera Module 3** — 25 × 24 × ~11.5 mm board; needs a small front aperture + lens clearance.
- **Speaker** — fix once the driver (Route A/B) is chosen; feed its datasheet Ø + depth.

## Open decisions
- [ ] Confirm **Pi 5 + DSI cable** compatibility for the display.
- [ ] **Camera**: yes/no (and standard vs Wide vs NoIR).
- [ ] Audio **Route A (speakerphone)** vs **Route B (discrete)** → fixes the internal layout.
- [ ] Pi **4 GB vs 8 GB**.
- [ ] Feet: **printed TPU** vs **stick-on silicone bumpers**.
