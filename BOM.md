# Nodie Orb parts list

[Wired assembly](cad/solidcraft/fit/service/options/a/exploded.png) · [Build guide](BUILD.md) · [Mechanical STEP](cad/solidcraft/fit/service/options/a/Nodie-A.step) · [Print files](cad/solidcraft/fit/service/options/a/#print-option-a) · [USB-C mount comparison](README.md#how-the-usb-c-power-lead-connects)

Quantities cover one 12-part Raspberry Pi 5 build (Option A). Use the [angled duct and microphone rings](cad/solidcraft/fit/service/options/a/foam.svg) with the standard driver and chamber rings. Add thin electrically insulating transfer adhesive for the mic wedge, about 0.10 mm installed. The two print projects include the Pimoroni hatch. For the [optional Amazon extension](cad/solidcraft/fit/service/options/a/slotted/), allow two extra M3 × 5 mm inserts and replace the two M3 × 6 mm socket screws with M3 × 8 mm countersunk screws.

For the optional AI HAT+ 2, add the board and 16 mm spacers and choose the longer [mounting screws](#fasteners-and-soft-parts). Check the [I²S wiring](INSTALLATION.md#3-audio-bench-test) and [fit samples](BUILD.md#assembly-order) before printing the body.

For the integrated display version, see [ESP32-P4 substitutions](#esp32-p4-substitutions).

## Where to buy in the UK

Start with the [electronics](#electronics), then choose the [fasteners and soft parts](#fasteners-and-soft-parts) for your board stack. The [Pi Hut payment FAQ](https://thepihut.com/pages/faqs) lists Bitcoin. Prusa supplies the filament used in the print profiles.

### Amazon UK alternatives

**An exact Amazon-only order is still incomplete.** Keep Pimoroni’s CAB0909 and Adafruit’s 3968 for the reference build. Confirm the inline connector, spacers and display power harness before ordering. Use Prusa for the exact profile filament. [Possible substitutes](#possible-substitutes) need a separate fit check.

- **Prime** means the specific listing showed a Prime badge during a UK browser check on 13 December 2026. This refers to delivery only. Recheck the variant, seller and delivery date. Free delivery alone does not count.
- **Check** means a candidate with an unresolved dimension, rating or variant. A matching thread and length still require a check of the head, insert profile or pilot hole.
- **Search** opens a query. A dash means no suitable listing was established at that shop. Stock and delivery can change.

### Sourcing notes

**Manufacturer references.** [Waveshare](https://www.waveshare.com/product/raspberry-pi/4-dsi-touch-c.htm) documents the display kit. [Raspberry Pi](https://www.raspberrypi.com/products/27w-power-supply/) provides the board and cooler drawings and power supply specifications. [Pimoroni Wholesale](https://wholesale.pimoroni.com/products/right-angle-usb-micro-b-panel-mount-extension-cables-25cm) lists the extension under the same barcode. No separate orders are needed for these references.

**Other USB-C suppliers reviewed.** [USBFever](https://www.usbfever.com/right-angle-panel-mount-usb-c-male-to-panel-mount-usb-c-female-cable), [SparkFun](https://www.sparkfun.com/panel-mount-usb-c-extension-cable-6.html) ([DongGuan PengLian drawing](https://cdn.sparkfun.com/assets/8/0/8/7/4/ACCA-2517_Model.pdf)), [DataPro](https://www.datapro.net/products/panel-mount-usb-c-extension-cable-right-angle.html), [Adafruit](https://www.adafruit.com/product/6069) and [Neutrik](https://www.neutrik.co.uk/product/nausbc-5g) are listed for comparison only. See [rear USB-C power](#rear-usb-c-power) for fit limitations.

**Before ordering hardware.** Confirm fastener head sizes, insert diameters, spacer and foam sizes and the display power harness before ordering. Check the display kit first. Use Prusa’s direct link if the exact filament is unavailable at the first four shops. Keep the 5 mm M3 inserts for the feet, side and rear mounts. [The Pi Hut’s 4 mm inserts](https://thepihut.com/products/brass-heat-set-inserts-for-plastic-m3-x-4mm-50-pack) are shorter than the design calls for. A different PETG-CF needs its own slicer settings.

**Order the display and speaker before committing to the full print.** Check the display cable pack and measure the speaker from rim to magnet. The [speaker drawing, page 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) gives 21 ± 0.5 mm. The supplier STEP measures 25 mm. Select the magnet pad for the measured depth and check that the tabs and leads clear the Ø41.2 speaker chamber.

### Electronics

One each unless stated. Choose one Pi and one memory card. Check the [display pack](https://www.waveshare.com/product/raspberry-pi/4-dsi-touch-c.htm) for both cables. The STEP links identify the reference parts used in the [fit checks](cad/solidcraft/fit/service/validation.json).

| Part | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Selection and fit |
|---|---|---|---|---|---|
| Waveshare 24603 · 4″ 720 × 720 DSI | [4-DSI-TOUCH-C](https://www.amazon.co.uk/dp/B0G2SGBMK8) | [Waveshare 4-DSI-TOUCH-C, WAV-24603](https://thepihut.com/products/4-dsi-round-touch-display) | — | — | [STEP ZIP](https://files.waveshare.com/wiki/4-DSI-TOUCH-C/4-DSI-TOUCH-C_3d.zip) · Ø126 module, 75 × 75 M4 pattern. Choose the DSI C version. |
| Raspberry Pi 5 · 8 GB or 4 GB | [8 GB](https://www.amazon.co.uk/dp/B0CK2FCG1K) · [4 GB](https://www.amazon.co.uk/dp/B0CK3L9WD3) | [Select RAM](https://thepihut.com/products/raspberry-pi-5) | [Select RAM](https://shop.pimoroni.com/products/raspberry-pi-5) | [8 GB](https://www.adafruit.com/product/5813) · [4 GB](https://www.adafruit.com/product/5812) | [STEP ZIP](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-010083-CA-1-rpi-5%203D%20STEP%20-%20No%20Graphics%20small%20file.zip) · 8 GB preferred. Either board fits. |
| **Optional** Raspberry Pi AI HAT+ 2 | [AI HAT+ 2](https://www.amazon.co.uk/dp/B0GXKV2F7B) | [The Pi Hut](https://thepihut.com/products/raspberry-pi-ai-hat-2) | [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-ai-hat-2) | [6451](https://www.adafruit.com/product/6451) | [Mounting and clearance checks](cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2). Excluded from the standard build and cost. Uses the same printed parts. See the alternative fasteners below. |
| DSI FFC · 22 pins, 0.5 mm, 200 mm | [Type B](https://www.amazon.co.uk/dp/B09R93MSJQ) | [The Pi Hut, 20 cm](https://thepihut.com/products/22-pin-0-5mm-pitch-fpc-flex-cable-for-raspberry-pi-5-and-hstx?variant=43954483364035) | — | [Adafruit 6036](https://www.adafruit.com/product/6036) | [Pi 5 instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C) require opposite contacts. Verify both ends. |
| Display 5 V and GND cable | [Check kit](https://www.amazon.co.uk/dp/B0G2SGBMK8) | [Check kit](https://thepihut.com/products/4-dsi-round-touch-display) | — | — | [Waveshare’s 4-DSI-TOUCH-C packing list](https://www.waveshare.com/4-DSI-TOUCH-C.htm) includes an MX1.25 2-pin to 2.54 mm 3-pin lead and two opposite-contact 22-pin ribbons. Check the seller’s bundle and ribbon length before buying extras. The Pi Hut lists 15-pin ribbons. |
| Raspberry Pi 27 W USB-C UK, black | [Check UK plug](https://www.amazon.co.uk/dp/B0CQ5DB9JY) | [The Pi Hut](https://thepihut.com/products/raspberry-pi-27w-usb-c-power-supply?variant=42531604103363) | [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-27w-usb-c-power-supply?variant=41120791232595) | — | Require Type G, SC1154, barcode 5056561803371. Verify the [supply profile](https://www.raspberrypi.com/products/27w-power-supply/) and test through the extension. |
| Internal USB-C extension | [Search](https://www.amazon.co.uk/s?k=Pimoroni+CAB0909+0769894016015) | — | [Pimoroni CAB0909, USB-C](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) | — | Right-angle male to panel socket, 250 mm. [Fit and power checks required](#rear-usb-c-power). |
| Raspberry Pi Active Cooler SC1148 | [SC1148](https://www.amazon.co.uk/dp/B0CLXZBR5P) **Prime** | [The Pi Hut](https://thepihut.com/products/active-cooler-for-raspberry-pi-5) | [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-5-active-cooler) | [Adafruit 5815](https://www.adafruit.com/product/5815) | [Mechanical drawing](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008187-DS-1-raspberry-pi-active-cooler-mechanical-drawing.pdf) · [Drawing-based STEP](cad/solidcraft/fit/service/SC1148-reference.step) · [Limits and pin checks](cad/solidcraft/fit/service/README.md#active-cooler-reference). Verify clips, pads and fan lead. |
| microSD · A2, 32 GB minimum | [Lexar 64 GB A2](https://www.amazon.co.uk/dp/B0CZKLCQCF) **Prime** | [64 GB](https://thepihut.com/products/noobs-preinstalled-sd-card?variant=12264303165502) | [Select capacity](https://shop.pimoroni.com/products/microsd-card-with-raspberry-pi-os) | [6011](https://www.adafruit.com/product/6011) | Verify speed class. Install Raspberry Pi OS before assembly. |
| Speaker, Ø40, 4 Ω, 5 W | [Search](https://www.amazon.co.uk/s?k=Adafruit+3968+speaker+40mm) | — | — | [Adafruit 3968](https://www.adafruit.com/product/3968) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3968%20Speaker%2040mm) · measure depth and check solder tabs |
| I²S mono amplifier | [ADA3006](https://www.amazon.co.uk/dp/B01K5GCFA6) | [The Pi Hut](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) | [Pimoroni](https://shop.pimoroni.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) | [Adafruit 3006 MAX98357A](https://www.adafruit.com/product/3006) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3006%20MAX98357) · 12.7 mm mounting centres. Check terminal block separately. |
| I²S MEMS microphone | [ADA6049](https://www.amazon.co.uk/dp/B0DYKCZ5J8) | [The Pi Hut](https://thepihut.com/products/adafruit-i2s-mems-microphone-breakout-ics-43434) | — | [Adafruit 6049 ICS-43434](https://www.adafruit.com/product/6049) | [Manufacturer STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/6049%20I2S%20MEMS%20Microphone) · [saddle](cad/solidcraft/fit/service/MEMS-saddle.step). Include a seal and flying leads. Verify simultaneous playback and capture. |
| GPIO · 2 × 20 female, 90°, 2.54 mm | [Check depth](https://www.amazon.co.uk/dp/B07DNV1467) | [102876](https://thepihut.com/products/0-1-2x20-pin-strip-right-angle-female-header) | [Check depth](https://shop.pimoroni.com/products/female-40-pin-2x20-right-angle-hat-header?variant=37583395658) | — | Solder each wire to the loose socket. [Choose the orientation before wiring](cad/solidcraft/fit/service/AUDIO.md#individual-gpio-wires). Measure the finished plug, especially with the optional HAT. |
| 8-way inline audio connector · 1 pair | [Check Komodo crimp kit](https://www.amazon.co.uk/dp/B0BH94KSYL) | — | — | [4976 pre-wired pair](https://www.adafruit.com/product/4976) | Choose one. Prefer the pre-wired pair. The Komodo contacts exclude the amp’s 26 AWG leads. See [connector and tool selection](#audio-connector-and-optional-crimper). |
| Signal and mic leads · 30 AWG | [Ø0.8 mm](https://www.amazon.co.uk/dp/B0CCJQ5Y7X) · [Ø0.8 mm kit](https://www.amazon.co.uk/dp/B0FCY2ZXD5) | [30 AWG](https://thepihut.com/products/silicone-cover-stranded-core-wire-50ft-30awg-white) | — | [2005](https://www.adafruit.com/product/2005) | Target Ø0.8 mm over insulation. Verify crimp range, load and [bundle limits](cad/solidcraft/fit/service/AUDIO.md#wire-sizes-and-bundle-clearance). |
| Amp supply and speaker pair · 26 AWG | [Check Ø1.3 mm PVC](https://www.amazon.co.uk/dp/B0C7TKK79B) | [Ø1.4 mm](https://thepihut.com/collections/all/products/silicone-cover-stranded-core-wire-2m-26awg-blue) | — | [1970](https://www.adafruit.com/product/1970) | Reference Ø1.4 mm silicone. PVC is a different material. Check bend radius, current and termination. Both speaker leads must pass through Ø4.2 mm. |
| Thin heat-shrink | [Check 1.5 mm](https://www.amazon.co.uk/dp/B01LFJCOJ4) | [Range](https://thepihut.com/collections/prototyping-wire-heat-shrink) | [Check kit](https://shop.pimoroni.com/products/heat-shrinkable-tube-kit-multicolour-10cm-170-pcs) | — | Select tubing that slips over each joint and shrinks securely. Measure against the 1.8 mm finished joint allowance. |

### Audio connector and optional crimper

**Pre-wired option.** [Adafruit 4976](https://www.adafruit.com/product/4976) includes both halves with approximately 10 cm leads on each side. Skip the crimper. Check reach and service slack before cutting. For either option, verify the amplifier supply current, pin mapping and fit inside the [12 × 9 × 16 mm space](cad/solidcraft/fit/service/AUDIO.md#connections-and-routing), including clearance for the wire exits.

**Loose-contact option.** The [Komodo 1.25 mm wire-to-wire kit](https://www.amazon.co.uk/dp/B0BH94KSYL) requires crimping both ends of all eight circuits. [Komodo specifies](https://komodoelectronics.co.uk/products/1-25-wire-to-wire-crimp-connector) 28–32 AWG, Ø0.5–1.0 mm insulation and 1 A maximum. **Do not crimp the 26 AWG amp supply wires into these terminals.** Only choose this route after verifying a compatible supply lead and current rating.

| Optional workshop tool | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Selection and fit |
|---|---|---|---|---|---|
| 1 × open-barrel micro crimper | [Check ENGINEER PAD-11](https://www.amazon.co.uk/dp/B00IWD9XT6) **Prime** | — | — | — | Choose the complete tool with size S dies. PAD-11S is the spare die set alone. |

[ENGINEER’s compatibility chart, page 5](https://www.engineertools-jp.com/_files/ugd/104650_6e17d0e74c9f4c8fa815527c997276de.pdf#page=5) lists the PAD-11 for Molex 50058 and 50125 reference terminals. Compatibility with Komodo’s contacts is unconfirmed. Test a spare plug and socket contact for retention, insulation grip and full seating before making the loom.

### Fasteners and soft parts

**[Option A fasteners](cad/solidcraft/fit/service/options/a/#heat-set-insert-access)** use two insert sizes. For the build, order **12 M2 × 3 mm** and **14 M3 × 5 mm**. For the build plus pilot, foot and [speaker sample](cad/solidcraft/fit/service/options/a/parts/Speaker-test.stl), allow **13 M2 and 18 M3**. The inserts are specified by thread and length. Leave the Ø3.8 mm pilot on the coupon empty. Use six M3 × 8 screws, including two for the speaker. The Pi uses M2.5 screws and plain spacers.

**All 36 screws engage metal threads.** Use machine screws with knurled brass heat-set inserts in every printed mounting boss. Eight screws use the display posts. Two use the panel socket’s metal threads. Keep the printed holes in mating parts clear so the screws can clamp the joint. Do not tap the prints or use self-tapping screws.

Dimensions in mm. Measure countersunk screws from the flat top of the head to the tip. Measure the other screws from under the head. These are nominal CAD sizes. Match the supplier's head, insert and pilot drawings to the [test coupon](cad/solidcraft/fit/service/print/Pilot-coupon.stl) before buying a full set. The parts have simplified geometry in the assembly and no verified supplier STEP.

| Qty × item | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Selection and fit |
|---|---|---|---|---|---|
| 4 × M4 × 6 | [Button head](https://www.amazon.co.uk/dp/B08VNS6MMV) **Prime** | — | — | — | Display posts. Listed Ø7.24–7.6 × 1.95–2.2, limit Ø7.8 × 2.2. |
| 4 × M2.5 × 18 · Pi only | [Check button head](https://www.amazon.co.uk/dp/B0DKXQBZXR) | — | — | — | Omit with HAT. Head ≤ Ø4.5 × 1.65. Check blind depth. |
| 4 × M2.5 × 35 · HAT only | [Pan head](https://www.amazon.co.uk/dp/B0DCBXQR6C) **Prime** | — | — | — | Replace the 18 mm screws. Head ≤ Ø5 × 2. Check engagement. |
| 4 × 14 mm plain spacers | [Search](https://www.amazon.co.uk/s?k=M2.5+unthreaded+spacer+14mm+OD+5mm) | — | — | — | Both versions. Ø4.84 outside, Ø2.64 bore. Measure or cut tube to length. |
| 4 × 16 mm plain spacers · HAT only | [Search](https://www.amazon.co.uk/s?k=M2.5+unthreaded+spacer+16mm+OD+5mm) | — | — | — | Upper spacers Ø5 with Ø2.7 bore. Keep the four lower spacers too. |
| 8 × M3 × 10 | [Ø5.5 button head](https://www.amazon.co.uk/dp/B019ZC3MD0) | — | — | — | Four side ears and four feet. Head ≤ Ø5.8 × 1.9. |
| 6 × M3 × 8 | [Button head](https://www.amazon.co.uk/dp/B0HDSBFXRM) **Prime** | — | — | — | Four rear hatch and two chamber screws. Head ≤ Ø5.8 × 1.9. Baseline uses four. |
| 6 × M2 × 8 | [Low profile](https://www.amazon.co.uk/dp/B0GZWS2XWG) | — | — | — | Four fascia, two mic. Fascia head ≤ Ø3.4 × 1.5. Align Ø4 clamp tabs with sleeve slots. |
| 6 × M2 × 6 | [Low profile](https://www.amazon.co.uk/dp/B0GZX1Y3HN) | — | — | — | Two each for amp, mic PCB and port cover. Flat bearing face, head ≤ Ø3.8 × 1.5. |
| 2 × M3 × 6 countersunk, 90° | [Check hex drive](https://www.amazon.co.uk/dp/B0FD2CKB8C) **Prime** | — | [Included with CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) | — | Use supplied screws if they fit. Only M3 thread confirmed. [DIN 965 reference](https://static.mercateo.com/a0/a9ebb46da4d94f64a151322fe6150be5/pdf/tds_din_965.pdf) · CAD assumes cross drive, black Ø5.6 × 1.65 head, 6 overall. |
| 12 × M2 × 3 brass inserts | [TOP-VIGOR · 120](https://www.amazon.co.uk/dp/B0DC6Q7JJR) **Prime** | — | — | — | Ø3.5 outside. Test Ø3.2 pilot. Allow 13 including samples. |
| 14 × M3 × 5 brass inserts | [sourcing map · 60](https://www.amazon.co.uk/dp/B0FH2B9JN5) **Prime** · [TOP-VIGOR · 60](https://www.amazon.co.uk/dp/B0DC6TXK79) | — | — | — | Ø5 outside. Test Ø4.2 pilot. Allow 18 including samples. Baseline uses 12 in the build. |

**11-part baseline only.** The chamber uses two [M2.5 × 8 screws](https://www.amazon.co.uk/s?k=M2.5+x+8+low+profile+screws) with heads ≤ Ø4.8 × 1.8 and two [M2.5 × 4 inserts](https://www.amazon.co.uk/s?k=M2.5+x+4+heat+set+inserts) in Ø3.8 pilots. Both links are searches. Skip these for Option A.

### Seals and printing materials

| Qty × item | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Selection and fit |
|---|---|---|---|---|---|
| 1 set · closed-cell adhesive foam | [Check EVA](https://www.amazon.co.uk/dp/B0C98FWSPD) | — | — | — | Use soft single-sided stock. [Inclined duct and mic rings](cad/solidcraft/fit/service/options/a/foam.svg) need 1 mm including adhesive. Cut the [driver and chamber rings](cad/solidcraft/fit/service/gaskets.svg) to suit 1.0 and 0.8 mm installed gaps. Verify compression. |
| 1 mic wedge bond | [Check 467MP](https://www.amazon.co.uk/dp/B007Y7CV86) | — | — | — | Thin electrically insulating transfer adhesive. Target 0.10 mm installed. Check bond thickness and clearance at the port. |
| 2 temporary strips · 0.05 mm PET | [Clear PET](https://www.amazon.co.uk/dp/B0FKBLZTQZ) | — | — | — | Use smooth offcuts 38 and 8 mm wide, long enough to reach out of the front. Remove both [after fitting](cad/solidcraft/fit/service/README.md#sliding-seals). |
| 1 magnet pad · 14 × 6 mm | [Check foam tape](https://www.amazon.co.uk/dp/B08BNKVDQJ) | [103427 · select 6 mm](https://thepihut.com/products/double-sided-foam-tape-10m) | — | — | Use a foam offcut or trial 1 mm layers. [Measure the actual gap](#speaker-magnet-pad). |
| Wire seal · small amount | [Check GordonGlass](https://www.amazon.co.uk/dp/B0063U2RT8) | — | — | — | Require electronics-grade neutral-cure silicone. Confirm formulation, adhesion and compatibility before sealing the chamber roof. |

| Material | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Prusa |
|---|---|---|---|---|---|
| Prusament PETG Carbon Fiber · 1.75 mm | [Search](https://www.amazon.co.uk/s?k=Prusament+PETG+Carbon+Fiber+1.75) | — | — | — | [Profile filament](https://www.prusa3d.com/product/prusament-petg-carbon-fiber-filament/) |

Use [Plates A and B](README.md#print-nodie-orb) for 12 shared parts plus four ESP32-P4 spacers. Set those printed spacers aside for a Pi 5 build. Print the samples separately.

### ESP32-P4 substitutions

For the [P4 build](cad/solidcraft/fit/service/options/a/P4.md), replace the Pi and DSI display with one **Waveshare 31522**. Omit the cooler, HAT, Pi mounting kit, display cables, OS card and right-angle Pi GPIO socket. Keep the external microphone, amplifier, speaker and disconnect. Check power and J8 wiring before assembly.

| Item | Amazon UK | The Pi Hut | Pimoroni | Adafruit | Specification |
|---|---|---|---|---|---|
| 1 × ESP32-P4-WIFI6-Touch-LCD-4C | [Search](https://www.amazon.co.uk/s?k=Waveshare+31522+4C) | — | — | — | [Waveshare](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-XC) · [RobotShop UK](https://uk.robotshop.com/products/waveshare-esp32-p4-4-round-touch-display-development-board-720720-dual-microphones-wi-fi-6-bluetooth-5) |
| 4 × M4 × 10 mm button heads | [Search](https://www.amazon.co.uk/s?k=M4+x+10+ISO+7380+button+head) | — | — | — | Replace M4 × 6. Check head Ø7.8 × 2.2 mm maximum and thread depth. |
| 1 × straight 2 × 20 male header | [Search](https://www.amazon.co.uk/s?k=2x20+2.54mm+straight+male+pin+header) | — | — | — | 2.54 mm pitch. For a body inside the window, use ≤50.8 × 5.1 mm. If the shoulder sits above the cover, allow ≥0.80 mm extra pin reach. [Check J8 fit](cad/solidcraft/fit/service/options/a/P4.md#p4-audio-lead) before soldering. |
| 4 × printed spacers | — | — | — | — | [Plate A](cad/solidcraft/fit/service/options/a/print/Nodie-Orb-Plate-A.3mf) includes all four. |

### Possible substitutes

Keep these out of the reference order until checked.

- **Wire.** The [TUOFENG 26 AWG](https://www.amazon.co.uk/dp/B07G732HNX) and [30 AWG](https://www.amazon.co.uk/dp/B07G712DY4) kits showed Prime. The 26 AWG jacket is about Ø1.5 mm. Consider it only for the speaker after checking the wire seal. Verify the 30 AWG jacket before using it for signals.
- **Speaker.** [Grobo](https://www.amazon.co.uk/dp/B0H2LXFCD6) and [another 40 mm pair](https://www.amazon.co.uk/dp/B0B3WK2DG9) list 4 Ω and 5 W. Neither establishes the Adafruit 3968 frame, depth or tab positions.
- **Panel lead.** [YINGAYOU](https://www.amazon.co.uk/dp/B0GF6GF366) is 30 cm. Use the [slotted hatch sample](cad/solidcraft/fit/service/options/a/slotted/) to check this alternative. Allow two additional M3 × 5 mm brass inserts and substitute two 90° countersunk M3 × 8 screws for the M3 × 6 socket screws. Check the bend, extra length, flange, socket reach and [power requirements](#rear-usb-c-power). The [JSADZKJ listing](https://www.amazon.co.uk/dp/B0FQNPK1SQ) mentions Type-E as well as USB-C. Confirm both ends before considering it.
- **Filament.** [ERYONE](https://www.amazon.co.uk/dp/B0D6G98F3K) and [TINMORRY](https://www.amazon.co.uk/dp/B0BYZC99QH) PETG-CF require their own profiles and a new slice.

### Speaker magnet pad

The pad sits between the speaker magnet and the chamber roof. Measure the gap with the speaker seated on its gasket. For the standard assembly, **installed thickness ≈ 27 mm minus rim-to-magnet depth**. The 25 mm STEP model leaves 2 mm. The [drawing on page 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) implies about 6 mm, and the [product page](https://www.adafruit.com/product/3968) lists a 20 mm height. Measure the actual speaker before choosing foam.

Cut one **14 × 6 mm** piece of soft foam slightly thicker than the measured gap. For a trial, cut 14 mm lengths of The Pi Hut’s 1 mm thick tape and layer as needed. Leave the magnet-side liner on during fitting. The tape’s stiffness and long-term compression are unverified. On the [speaker test piece](cad/solidcraft/fit/service/options/a/parts/Speaker-test.stl), both chamber ears should seat without force, the rim should stay put and the cone should move freely.

### Speaker duct seal

For Option A use the [inclined template](cad/solidcraft/fit/service/options/a/foam.svg) and [assembly instructions](cad/solidcraft/fit/service/options/a/). The following flat-seat dimensions and ring trials apply to the baseline only.

Stick this thin ring to the flat sleeve floor around the sound passage. Its free face seals against the underside of the speaker shelf. Include it in the foam set above. The larger chamber gasket sits on top of the hatch shelf.

Use the same foam assortment as the other seals. The flat duct ring measures **36 mm outside and 32 mm inside, with a 0.75 mm installed gap**. A 1 mm foam sample needs to compress by 25%. Check that the hatch seats without forcing it.

**Amazon UK duct candidates.** [Sourcing Map B08F1YG24S](https://www.amazon.co.uk/dp/B08F1YG24S) and [uxcell B08F23TSMG](https://www.amazon.co.uk/dp/B08F23TSMG) both list 10 red silicone O-rings, **36 mm OD × 34 mm ID × 1 mm round section**. The uxcell listing specifies 50 durometer. Select the correct size. Neither is a confirmed substitute for the flat foam ring.

The [STEP check](cad/solidcraft/fit/service/gasket_check.py) confirms that the free ring footprint sits on both faces when centred. At the narrowest point the whole 1 mm width is used, with no groove to retain the ring. The 0.75 mm gap requires 25% squeeze. The silicone can spread or roll as the hatch slides in. Try one on the empty assembly first. Stop if the hatch resists, and check for displacement, even contact and buzz before relying on it. Keep the foam ring as the baseline.

### Four stock O-rings

The [grooved seat trial](cad/solidcraft/fit/service/ring-test/) uses one ring at each location. Verify the selected variant before ordering, as the links may open on a different size. The dimensions below are outside diameter × inside diameter × round section in mm.

| Location | Size | Candidate |
|---|---|---|
| Speaker rim | 40 × 36 × 2 | [Mandouer nitrile](https://www.amazon.co.uk/dp/B0G8DTR2XP) |
| Chamber rim | 45 × 41 × 2 | [Mandouer nitrile, select 45 × 41](https://www.amazon.co.uk/dp/B0G8DTR2XP) |
| Duct inlet | 36 × 34 × 1 | [Sourcing Map silicone](https://www.amazon.co.uk/dp/B08F1YG24S) |
| Mic inlet | 6 × 4 × 1 | [uxcell silicone, select 6 × 4](https://www.amazon.co.uk/dp/B08F23TSMG) |

Use the [test plate](cad/solidcraft/fit/service/ring-test/Seal-test.3mf) first. The standard hatch and sleeve use flat foam seals. The trial retains the small magnet pad and wire seal.

### Three-ring trial

Use the [three-ring A4 template](cad/solidcraft/fit/service/gaskets-trial.svg) and [dimensions](cad/solidcraft/fit/service/gasket-trial.csv) for a reversible trial. Print at 100% and verify the 100 mm reference line. Keep the magnet pad and speaker wire seal. The [standard dimensions](cad/solidcraft/fit/service/gasket-sizes.csv) and [full-size template](cad/solidcraft/fit/service/gaskets.svg) remain available for all four acoustic rings.

- Keep the duct ring and microphone ring. These close the gaps around the speaker outlet and microphone inlet.
- Try one **44.4 mm OD × 34 mm ID** flat foam washer in place of the separate driver and chamber rings. Both sit on the same shelf. The [STEP check](cad/solidcraft/fit/service/gasket_check.py) verifies the nominal installed envelope. The two contact zones have different heights. For example, 1.2 mm soft foam would compress about 17% under the driver and 33% under the cup. Check the material and actual driver before choosing stock.

Try the washer on the speaker test piece. Confirm that both cup ears seat, the driver stays put under light magnet-pad pressure and the foam clears the cone and solder tabs. Check for even contact around both rims, then listen for leaks and buzz during playback. Revert to the two separate rings if either rim fails to seal. The standard STEP and print files use separate seals. The combined washer has only been checked in CAD.

### Assembly checks

The four M4 posts carry the display. The fascia meets the sleeve directly. Leave the front lip and case seam free of foam. Check the 0.55 mm lip gap, 0.45 mm minimum screen clearance and even rim contact. Stop if the display moves or flexes. Never use screw tension to close an uneven joint.

**Baseline only.** The [fastener check](cad/solidcraft/fit/service/fasteners.json) pairs **36 screws** with **26 inserts**, eight display posts and two assumed socket threads. See the [hardware inventory](cad/solidcraft/fit/service/hardware.json). Two M2 inserts go in the sleeve ledges behind the cover. Each foot uses one of the twelve M3 inserts. Check the chosen 5 mm long insert against the Ø4.2 mm pilot on the [fit coupon](cad/solidcraft/fit/service/print/Pilot-coupon.stl). For the three pilot holes, foot test and two speaker test posts, add one M2, three M2.5 and two M3 inserts. That brings the shopping totals to 13 M2, 5 M2.5 and 14 M3. The [Lightning Piggy M4 inserts](https://github.com/BenGWeeks/lightning-piggy-model/blob/main/BOM.md) are too large for these seats.

For Option A, use the [M3 chamber](cad/solidcraft/fit/service/options/a/parts/Speaker-chamber.stl) with its [matching hatch](cad/solidcraft/fit/service/options/a/parts/Audio-hatch.stl). The baseline [speaker chamber](cad/solidcraft/fit/service/print/Speaker-chamber.stl) bolts to two posts 51.8 mm apart on the [audio hatch](cad/solidcraft/fit/service/print/Audio-hatch.stl). See the [section view](renders/Nodie-B-speaker-section.png) and [assembly order](cad/solidcraft/fit/service/README.md#speaker-and-microphone).

### Rear USB-C power

The [Pimoroni CAB0909 250 mm right-angle lead](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) comes with M3 bolts. Pimoroni confirms that the current batch connects the Power Delivery CC pins. The connector dimensions and 5 A rating are unverified. The [Option A cutaway](cad/solidcraft/fit/service/options/a/cutaway.png) shows an illustrative right-angle plug and an estimated cable path. Check the plug and full cable length on the bench before closing the hatch.

**Supplier evidence.** The barcode 0769894016015 leads to [Pimoroni Wholesale](https://wholesale.pimoroni.com/products/right-angle-usb-micro-b-panel-mount-extension-cables-25cm). The [product data](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm.js) lists the vendor as Generic. The original factory and mounting dimensions remain unverified.

**Spacing estimate.** On [Pimoroni’s 2048 px photo](https://cdn.shopify.com/s/files/1/0174/1800/files/cab0909-new.jpg?v=1764340206), the screw centres at the flange span roughly 460 horizontal pixels. The inside opening spans about 224 horizontal pixels. Scaling by the [USB-IF nominal 8.34 mm opening, Table B-5](https://www.usb.org/sites/default/files/USB%20Type-C_Compliance%20Document_Rev_2_1b_June_2021.pdf#page=55) gives about **17.1 mm**. Moving each estimated screw centre by 5 pixels and each opening edge by 2 pixels changes the result to roughly 16.5–17.8 mm. Perspective, hidden centres and the actual opening add uncertainty. This calculation shows sensitivity only. Measure the real socket.

**Adjustable mount.** The [Option A hatch](cad/solidcraft/fit/service/options/a/parts/Audio-hatch.stl) and [power sample](cad/solidcraft/fit/service/print/Power-test.stl) accept **17–19 mm screw centres** on a centred socket. Each screw moves ±0.5 mm horizontally about the nominal 18 mm pattern. The [STEP check](cad/solidcraft/fit/service/assembly-check.json) covers both ends and the middle of each slot. Check other extensions against all of the following.

| Feature | Fit requirement |
|---|---|
| Inside pocket | The 40 × 14 mm pocket is 1.6 mm deep in the 4 mm hatch. It brings the flange closer to the outside so the plug can seat fully. The model assumes a 3.4 mm nose. Without the pocket the socket would sit 0.6 mm below the surface. |
| [Tapered slots](renders/Nodie-USB-C-slots.png) · [Section](renders/Nodie-USB-C-joint.svg) | Each 6.8 × 5.8 mm recess has a 0.31 mm lip and a 45° taper on each side. The 4.3 × 3.3 mm through-slot runs straight for the last 0.84 mm. The narrowest strip beside the socket opening is 0.85 mm. |
| [Countersunk screws](renders/Nodie-USB-C-detail.png) | Two M3 × 6 screws pass through 2.4 mm of plastic and engage the socket’s metal threads. Nominal head recess is 0.1 mm and thread reach is 3.7 mm. |
| Socket and plug | Check body size, nose projection, cable routing, screw depth and power delivery on each extension. A matching pitch alone is insufficient. |

**Examples for comparison.** [USBFever’s 17 mm socket](https://www.usbfever.com/right-angle-panel-mount-usb-c-male-to-panel-mount-usb-c-female-cable) has a locking plug. [SparkFun CAB-15455](https://www.sparkfun.com/panel-mount-usb-c-extension-cable-6.html) uses M3 on 18 mm centres. Its [DongGuan PengLian drawing ACCA-2517](https://cdn.sparkfun.com/assets/8/0/8/7/4/ACCA-2517_Model.pdf) shows a straight plug and 2 mm nose projection, which would leave the port 0.4 mm below the face. The hatch could prevent full plug insertion. Neither cable is confirmed for this enclosure or identified as the source of CAB0909.

**Fit and power checks**

1. With power disconnected, check the screws and seat the socket in the sample. The assumed 3.4 mm nose passes through the 9.5 × 5.4 mm opening and projects 1 mm beyond the hatch. That gives a 14 × 8 mm plug housing 1.1 mm of clearance over the screw heads in CAD. Measure the actual projection. A socket flush with its own flange would sit 2.4 mm inside the hatch. Confirm full insertion before using the mount. Check that the screws clamp without bottoming out or distorting the tapered seats. Compare plug insertion loose and mounted in both orientations. Stop if the plug cannot seat fully or the flange rocks. Adjust the [mount](cad/solidcraft/fit/service/enclosure.py) to the measured parts before printing the hatch.
2. The [centred route](cad/solidcraft/fit/service/access-lead-check.json) assumes 209.7 mm of flexible Ø5 mm cable with 14–15 mm bends. Confirm clearance for both actual mouldings, the fan and the surplus cable. Check for strain and leave slack to remove the hatch.
3. Before closing the case, test the official supply directly and through the extension in both external plug orientations. Verify [5 V / 5 A detection](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-009856-WP-1-USB%20Power%20delivery%20on%20Raspberry%20Pi%205.pdf), loaded voltage and temperature with display, audio and peripherals running. Stop on undervoltage warnings, unexpected current limits or hot connectors. A wattage rating alone cannot confirm Pi 5 operation.

**Other leads checked.** [DataPro 1678-0006R](https://www.datapro.net/products/panel-mount-usb-c-extension-cable-right-angle.html) uses incompatible #4-40 threads and a 2.5 mm panel limit. [Adafruit 6069](https://www.adafruit.com/product/6069) needs a round hole. The [Neutrik NAUSBC-5G-FL15](https://www.neutrik.co.uk/product/nausbc-5g) has a straight plug. Its [supplier STEP check](cad/solidcraft/fit/service/usb-candidate.json) found interference at both ends.
