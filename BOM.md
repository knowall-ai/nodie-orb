# Nodie Orb B · Parts for one serviceable prototype

[Build sequence](cad/solidcraft/fit/service/README.md) · [Exploded view](renders/Nodie-service-B-exploded.png) · [Mechanical STEP](cad/solidcraft/fit/service/Nodie-B-service.step) · [Print files](cad/solidcraft/fit/service/print)

**For external port access** use the [access assembly](cad/solidcraft/fit/service/ACCESS.md), [ported sleeve](cad/solidcraft/fit/service/print/Sleeve-access.stl) and Adafruit 6049 microphone. The 6049 replaces the USB mic and extension. Check the [shared I²S wiring and bench test](INSTALLATION.md#3-design-b-audio-bench-test) before printing. Both versions use the [power and speaker fit samples](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first).

## Where to buy in the UK

**Start with The Pi Hut for the Pi, display, cooler and supply.** Its [payment FAQ](https://thepihut.com/pages/faqs) lists Bitcoin. Buy the exact speaker, amp and microphone from Adafruit or a distributor. [The Pi Hut’s amp](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) showed sold out when checked. I couldn't verify a single UK shop or Amazon basket covering every exact part. [Pimoroni](https://shop.pimoroni.com/pages/frequently-asked-questions) is another source for Pi hardware, though I couldn't confirm Bitcoin there.

**Order the display and speaker before committing to the full print.** Check the display cable pack and measure the speaker from rim to magnet. The [speaker drawing, page 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) gives 21 ± 0.5 mm. The supplier STEP measures 25 mm. Select the magnet pad for the measured depth and check that the tabs and leads clear the Ø41.2 speaker chamber.

**Indicative subtotals from the linked listings below.** The display (£84.70), cooler (£4.80) and UK supply (£11.50) total **£101.00**. Adafruit listed the speaker ($4.95), amp ($5.95) and either USB mic ($5.95) or MEMS mic ($8.95) for **US$16.85 or US$19.85**. Add the Pi, storage, cables, hardware, prints, delivery and applicable import charges.

### Electronics

Each line has quantity one unless stated. **STEP** links identify the exact manufacturer files used in the [fit checks](cad/solidcraft/fit/service/validation.json). A drawing or space allowance still requires measurement. Amazon UK search links are shopping aids only. Verify product IDs, variants, stock, VAT and delivery before paying.

| Part | Supplier / UK source | Fit evidence and selection | Amazon UK |
|---|---|---|---|
| 4″ 720 × 720 touchscreen | [Waveshare 4-DSI-TOUCH-C, WAV-24603](https://thepihut.com/products/4-dsi-round-touch-display) | [STEP ZIP](https://files.waveshare.com/wiki/4-DSI-TOUCH-C/4-DSI-TOUCH-C_3d.zip) · Ø126 module, 75 × 75 M4 pattern. Choose the DSI C version. | [Search](https://www.amazon.co.uk/s?k=Waveshare+24603+4-DSI-TOUCH-C) |
| Computer | [Raspberry Pi 5](https://thepihut.com/products/raspberry-pi-5) · [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-5) | [STEP ZIP](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-010083-CA-1-rpi-5%203D%20STEP%20-%20No%20Graphics%20small%20file.zip) · 4 GB suggested for kiosk use | [Search](https://www.amazon.co.uk/s?k=Raspberry+Pi+5+4GB+board) |
| Display FFC and GPIO power cable, one each | [Waveshare instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C) · check display bundle first | For Pi 5 check for 22-pin, 200 mm opposite-contact FFC and separate 5 V/GND harness. The Pi Hut pack description mentions 15-pin cables. Check both connector ends and contact pitch. | [FFC search](https://www.amazon.co.uk/s?k=22+pin+FFC+200mm+opposite+contacts) |
| Power supply | [Raspberry Pi 27 W USB-C UK](https://thepihut.com/products/raspberry-pi-27w-usb-c-power-supply) | [Power profiles](https://www.raspberrypi.com/products/27w-power-supply/) · attached lead, allow 12 × 7 × 17 mm projecting plug and Ø5 cable, both unverified | [UK plug listing](https://www.amazon.co.uk/Raspberry-Pi-USB-C-Power-Supply/dp/B0CQ5DB9JY) |
| Active Cooler | [Raspberry Pi SC1148](https://thepihut.com/products/active-cooler-for-raspberry-pi-5) | [Mechanical drawing](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008187-DS-1-raspberry-pi-active-cooler-mechanical-drawing.pdf) · 63.5 × 42.5 × 13.7 allowance only, check fan and clips | [Search](https://www.amazon.co.uk/s?k=SC1148+Raspberry+Pi+5) |
| Boot storage | [32 GB A2 microSD](https://thepihut.com/collections/raspberry-pi-sd-cards) | Insert before closing. Check card access with front withdrawn. | [Search](https://www.amazon.co.uk/s?k=Raspberry+Pi+32GB+A2+microSD) |
| Speaker, Ø40, 4 Ω, 5 W | [Adafruit 3968](https://www.adafruit.com/product/3968) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/adafruit-industries-llc/3968/9745251) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3968%20Speaker%2040mm) · measure depth and check solder tabs | [Search](https://www.amazon.co.uk/s?k=Adafruit+3968+speaker) |
| I²S mono amplifier | [Adafruit 3006 MAX98357A](https://www.adafruit.com/product/3006) · [The Pi Hut](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3006%20MAX98357) · 12.7 mm mounting centres. Check terminal block separately. | [Search](https://www.amazon.co.uk/s?k=Adafruit+3006+MAX98357A) |
| Audio harness | [Stranded hookup wire](https://www.adafruit.com/product/1970) · [GPIO leads](https://thepihut.com/search?q=jumper+wires) | Power, ground, clock, word select and data to amp. Two insulated conductors from amp outputs to speaker. Allow slack for disassembly. | [Search](https://www.amazon.co.uk/s?k=flexible+stranded+hookup+wire+jumper+leads) |

### Choose one microphone

| Route | Purchase | Fit and remaining work |
|---|---|---|
| **Preferred for STEP coverage** | [Adafruit 6049 ICS-43434](https://www.adafruit.com/product/6049) · [Amazon UK search](https://www.amazon.co.uk/s?k=Adafruit+6049+ICS-43434) | [Manufacturer STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/6049%20I2S%20MEMS%20Microphone) · [tested saddle](cad/solidcraft/fit/service/MEMS-saddle.step). Add 2 M2 × 6 screws and 2 M2 inserts, a seal and flying leads. Replaces the USB keeper, pad, shim and extension. Verify simultaneous I²S input and output on the Pi before choosing this route. |
| **USB, shown in the assembly** | [Adafruit 3367](https://www.adafruit.com/product/3367) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/adafruit-industries-llc/3367/6623861) · [Amazon UK search](https://www.amazon.co.uk/s?k=Adafruit+3367+microphone) | No verified STEP. Space reserved for 18.3 × 7 × 22.2 mm mic. Needs one [short right-angle USB-A extension](https://www.amazon.co.uk/s?k=short+right+angle+USB+A+male+female+extension). Check orientation, 20 × 14 × 23 mm female housing and 14 × 8 × 14 mm plug projection before buying. |

### Fasteners and soft parts

**All screws in Design B engage metal threads.** Use machine screws with knurled brass heat-set inserts in every printed mounting boss. The display's own threaded posts accept the other eight screws. Keep the printed holes in mating parts clear so the screws can clamp the joint. Do not tap the prints or use self-tapping screws.

Dimensions in mm. Lengths measured under the head. These are nominal CAD sizes. Match the supplier's head, insert and pilot drawings to the [test coupon](cad/solidcraft/fit/service/print/Pilot-coupon.stl) before buying a full set. Hardware links are UK searches. The parts have simplified geometry in the assembly and no verified supplier STEP.

| Qty | Item | Location / limit |
|---:|---|---|
| 4 | [M4 × 6](https://www.amazon.co.uk/s?k=M4+x+6+low+profile+screws) | Display posts, head ≤ Ø7.8 × 2.2 |
| 4 | [M2.5 × 18](https://www.amazon.co.uk/s?k=M2.5+x+18+low+profile+screws) | Pi to display, head ≤ Ø4.5 × 1.65. Check blind depth before tightening. |
| 4 | [14 mm unthreaded M2.5 spacers](https://www.amazon.co.uk/s?k=M2.5+14mm+unthreaded+spacer) | Nominal Ø4.84 outside, Ø2.64 bore. Cut tube to length if needed. |
| 4 + 4 | [M3 × 10 and M3 × 8](https://www.amazon.co.uk/s?k=M3+8mm+10mm+low+profile+screws) | Side ears and rear hatch respectively, head ≤ Ø5.8 × 1.9 |
| 2 | [M2.5 × 8](https://www.amazon.co.uk/s?k=M2.5+x+8+low+profile+screws) | Speaker chamber, head ≤ Ø4.8 × 1.8 |
| 8 | [M2 × 8](https://www.amazon.co.uk/s?k=M2+x+8+small+head+machine+screws) | 4 fascia, 2 mic, 2 cable shoe. Use ≤ Ø3.4 heads on fascia to leave 0.2 radial clearance at the mouth. |
| 2 + 2 | [M2 × 6 and M2 × 10](https://www.amazon.co.uk/s?k=M2+6mm+10mm+low+profile+screws) | Amp and cable jaw respectively. General M2 head ≤ Ø3.8 × 1.5. |
| 12 + 2 + 8 | [Knurled brass heat-set inserts](https://www.amazon.co.uk/s?k=M2+M2.5+M3+short+heat+set+inserts) | M2 length 3, M2.5 length 4, M3 length 5. Pilot diameters 3.2, 3.8, 4.2 respectively. Adjust for the chosen insert. |
| 1 set | [Compliant foam sheet](https://www.amazon.co.uk/s?k=thin+closed+cell+foam+sheet+assorted+thickness) | Cut to [A4 gasket pattern](cad/solidcraft/fit/service/gaskets.svg). Select stock by compressed thickness. |
| 1 ring | [Closed-cell foam](https://www.amazon.co.uk/s?k=closed+cell+foam+sheet+1mm) | Cut the chamber gasket from the [template](cad/solidcraft/fit/service/gaskets.svg), Ø44.4 outside, Ø41.2 inside. Installed gap 0.8 mm. Include this ring in the foam set above. |
| Small amount | [Electronics-grade neutral-cure silicone](https://www.amazon.co.uk/s?k=electronics+neutral+cure+removable+silicone+sealant) | Seal around both insulated wires at the chamber roof. Confirm compatibility before application. |
| 1 | [Split silicone sleeve](https://www.amazon.co.uk/s?k=thin+wall+silicone+tubing+5mm+ID) | Cable liner, 11 long, nominal Ø6.3 outside, Ø5 inside. Size for grip on the measured jacket and test under pull. |
| 8 rigid + 3 flexible | [PETG](https://www.amazon.co.uk/s?k=matte+charcoal+PETG+filament) and [TPU](https://www.amazon.co.uk/s?k=black+flexible+TPU+filament) | [Individual STLs](cad/solidcraft/fit/service/print). Use one mic holder only. The coupon is a separate test print. |

The USB build uses **30 screws and 22 inserts**. The MEMS route uses **32 screws and 24 inserts**. The [fastener check](cad/solidcraft/fit/service/fasteners.json) covers both exported assemblies. The [hardware inventory](cad/solidcraft/fit/service/hardware.json) gives the USB assembly counts.

The [speaker chamber](cad/solidcraft/fit/service/print/Speaker-chamber.stl) replaces the earlier flat bridge. Print the matching [audio hatch](cad/solidcraft/fit/service/print/Audio-hatch.stl) with 51.8 mm post spacing. See the [section view](renders/Nodie-B-speaker-section.png) and [assembly order](cad/solidcraft/fit/service/README.md#speaker-and-microphone).

### Rear USB-C and alternatives

The unplugged supply lead passes through the loose hatch and connects directly to the Pi. A removable shoe and jaw grip its jacket through a liner. [Tighten the jaw before mounting the shoe](cad/solidcraft/fit/service/README.md#close-and-service) to keep both screws accessible. There is **no detachable rear socket**. [DataPro 1678-0006C](https://www.datapro.net/products/usb-c-panel-mount-extension-cable.html) and [Pimoroni CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm) would require a redesigned hatch, verified connector STEP and a Pi power test. Leave both off this order.

The [speakerphone design](cad/solidcraft/fit/speakerphone.md) and optional camera belong to other concepts. Neither is included in this enclosure.
