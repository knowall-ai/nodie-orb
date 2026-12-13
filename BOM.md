# Nodie Orb parts list

**[Option A build and two-plate projects](cad/solidcraft/fit/service/options/a/#print-option-a)** use 12 printed parts. Use the revised sleeve, hatch and speaker chamber plus the mic wedge. Fit the [1 mm duct and mic rings](cad/solidcraft/fit/service/options/a/foam.svg) with the mic ring on the wedge. Keep the standard driver and chamber rings. The 11-part print set, SD archive and flat seals below belong to the baseline design. Add thin electrically insulating transfer adhesive for the mic wedge, about 0.10 mm installed.

[Build sequence](cad/solidcraft/fit/service/README.md) · [Exploded view](renders/Nodie-access-B-studio-exploded.png) · [Mechanical STEP](cad/solidcraft/fit/service/Nodie-B-access.step) · [Print files](cad/solidcraft/fit/service/print)

Quantities cover one Nodie Orb. Both Pi configurations use the same printed set. Use the [12-part Option A projects](cad/solidcraft/fit/service/options/a/print/) or the baseline [eleven printed parts](cad/solidcraft/fit/service/ACCESS.md#build-one-complete-set). For the optional AI HAT+ 2, add the board and 16 mm spacers and choose the longer [mounting screws](#fasteners-and-soft-parts). Check the [I²S wiring](INSTALLATION.md#3-audio-bench-test) and [fit samples](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first) before printing the body.

## Where to buy in the UK

**Consolidate orders with The Pi Hut, Pimoroni, Adafruit and Amazon UK.** Keep new parts within this supplier list. Flag any sourcing gaps for review. Start with the Waveshare display at The Pi Hut, the CAB0909 lead at Pimoroni and the 3968 speaker at Adafruit. Add the remaining electronics to those orders as shown below. Allow separately for fasteners, consumables and filament. Check the display power harness before ordering extras.

| Shop | Parts | What to confirm |
|---|---|---|
| [The Pi Hut](https://thepihut.com/) | Display, Pi 5, Active Cooler, UK power supply, microSD and a 90° GPIO socket | Check socket depth with the finished solder joints and heat-shrink. Verify display cable contents. The [payment FAQ](https://thepihut.com/pages/faqs) lists Bitcoin. |
| [Pimoroni](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) | CAB0909 USB-C extension | Choose USB-C. Confirm spacing and socket depth before printing the hatch. |
| [Adafruit](https://www.adafruit.com/) | 3968 speaker, 3006 amplifier, 6049 microphone, wire and optional 6036 display ribbon | The Pi Hut also lists the amp and mic. Pimoroni also carries the amp. |
| [Amazon UK](https://www.amazon.co.uk/) | Alternative source for the Pi, cooler, PSU, microSD, wiring and sealant. Searches for hardware and foam. | [Check the evidence for each listing](#amazon-uk-alternatives) and compare dimensions before ordering. |
| [Prusa Research](https://www.prusa3d.com/product/prusament-petg-carbon-fiber-filament/) | Prusament PETG Carbon Fiber | The MK3S+ print files use this filament profile. |

### Amazon UK alternatives

The [electronics table](#electronics) keeps the specialist suppliers alongside Amazon UK. **UK listing** means the item appeared in an indexed Amazon UK product page. **UK record** means a price tracker or catalogue identified the Amazon UK item number (ASIN). **Search** links and overseas ASINs are leads only. Check the selected variant, seller and UK delivery at checkout. Live stock is unconfirmed.

| Item | Amazon UK | Evidence and limits |
|---|---|---|
| Pi 5, 4 GB | [B0CK3L9WD3](https://www.amazon.co.uk/dp/B0CK3L9WD3) | [UK record](https://www.desertcart.co.uk/products/592579327-raspberry-pi-5-4gb) for the SC1111 board. Check the 4 GB variant. |
| Active Cooler | [B0CLXZBR5P](https://www.amazon.co.uk/dp/B0CLXZBR5P) | [UK record](https://trackpin.co/uk/p/B0CLXZBR5P). Check for the official SC1148. |
| 27 W UK supply | [B0CQ5DB9JY](https://www.amazon.co.uk/Raspberry-Pi-USB-C-Power-Supply/dp/B0CQ5DB9JY) | UK listing for the black Type G version. |
| Boot storage | [Lexar Silver Plus 64 GB](https://www.amazon.co.uk/Lexar-MicroSDXC-Adapter-Handheld-Consoles/dp/B0CZKLCQCF) | UK listing for an A2 microSDXC card. Install Raspberry Pi OS before assembly. |
| GPIO leads | [ELEGOO jumper kit](https://www.amazon.co.uk/dp/B01EV70C78) | [UK record](https://trackpin.co/uk/p/B01EV70C78). Includes female sockets for the Pi header. Check connector height and lead routing. |
| Speaker wire | [TUOFENG 24 AWG](https://www.amazon.co.uk/dp/B07G72FZCR) | [UK record](https://www.desertcart.co.uk/products/82059035-tuofeng-24-awg-silicone-wire-kit-6-colors-30ft-9m). Check both insulated wires fit through the Ø4.2 mm chamber hole together. |
| Wire seal | [ASI 388 clear RTV](https://www.amazon.co.uk/dp/B0063U2RT8) | [UK record](https://www.desertcart.co.uk/products/5611514-388-clear-electronic-grade-silicone-2-8-oz-squeeze-tube) for electronics-grade neutral-cure sealant. Check adhesion to the wire insulation and printed material. |

**Overseas listings worth checking.** [Adafruit 3006](https://www.desertcart.in/products/381692324-i2s-3w-class-d-amplifier-breakout-max98357a-ada3006) has ASIN [B01K5GCFA6](https://www.amazon.co.uk/dp/B01K5GCFA6). UK availability is unknown. The [4″ DSI listing](https://www.desertcart.ae/products/918894247-waveshare-4inch-dsi-round-touch-display-720-720-resolution-10) under [B0D2TW8CPX](https://www.amazon.co.uk/dp/B0D2TW8CPX) names Waveshare in the title and UeeKKoo in the brand field. Require confirmation of **4-DSI-TOUCH-C / 24603** before buying.

Keep the specified [speaker](https://www.adafruit.com/product/3968), [microphone](https://www.adafruit.com/product/6049) and [USB-C cable](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) unless you can verify replacements against the CAD. Speaker depth, microphone port position and the socket flange all affect fit.

### Sourcing notes

**Manufacturer references.** [Waveshare](https://www.waveshare.com/product/raspberry-pi/4-dsi-touch-c.htm) documents the display kit. [Raspberry Pi](https://www.raspberrypi.com/products/27w-power-supply/) provides the board and cooler drawings and power supply specifications. [Pimoroni Wholesale](https://wholesale.pimoroni.com/products/right-angle-usb-micro-b-panel-mount-extension-cables-25cm) lists the extension under the same barcode. No separate orders are needed for these references.

**Other USB-C suppliers reviewed.** [USBFever](https://www.usbfever.com/right-angle-panel-mount-usb-c-male-to-panel-mount-usb-c-female-cable), [SparkFun](https://www.sparkfun.com/panel-mount-usb-c-extension-cable-6.html) ([DongGuan PengLian drawing](https://cdn.sparkfun.com/assets/8/0/8/7/4/ACCA-2517_Model.pdf)), [DataPro](https://www.datapro.net/products/panel-mount-usb-c-extension-cable-right-angle.html), [Adafruit](https://www.adafruit.com/product/6069) and [Neutrik](https://www.neutrik.co.uk/product/nausbc-5g) are listed for comparison only. See [rear USB-C power](#rear-usb-c-power) for fit limitations.

**Before ordering hardware.** Confirm fastener head sizes, insert diameters, spacer and foam sizes and the display power harness before ordering. Check the display kit first. Use Prusa’s direct link if the exact filament is unavailable at the first four shops. Keep the 5 mm M3 inserts for the feet, side and rear mounts. [The Pi Hut’s 4 mm inserts](https://thepihut.com/products/brass-heat-set-inserts-for-plastic-m3-x-4mm-50-pack) are shorter than the design calls for. A different PETG-CF needs its own slicer settings.

**Order the display and speaker before committing to the full print.** Check the display cable pack and measure the speaker from rim to magnet. The [speaker drawing, page 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) gives 21 ± 0.5 mm. The supplier STEP measures 25 mm. Select the magnet pad for the measured depth and check that the tabs and leads clear the Ø41.2 speaker chamber.

**Indicative subtotals from the linked listings below.** The display (£84.70), cooler (£4.80) and UK supply (£11.50) total **£101.00**. Adafruit listed the speaker ($4.95), amp ($5.95) and MEMS mic ($8.95) for **US$19.85**. Add the Pi, storage, cables, hardware, prints, delivery and applicable import charges.

### Electronics

Each line has quantity one unless stated. **STEP** links identify the exact manufacturer files used in the [fit checks](cad/solidcraft/fit/service/validation.json). For parts modelled from drawings or estimated dimensions, check the actual part before assembly. Amazon UK search links are shopping aids only. Verify product IDs, variants, stock, VAT and delivery before paying.

| Part | Supplier / UK source | Fit evidence and selection | Amazon UK |
|---|---|---|---|
| 4″ 720 × 720 touchscreen | [Waveshare 4-DSI-TOUCH-C, WAV-24603](https://thepihut.com/products/4-dsi-round-touch-display) | [STEP ZIP](https://files.waveshare.com/wiki/4-DSI-TOUCH-C/4-DSI-TOUCH-C_3d.zip) · Ø126 module, 75 × 75 M4 pattern. Choose the DSI C version. | [Search](https://www.amazon.co.uk/s?k=Waveshare+24603+4-DSI-TOUCH-C) |
| Raspberry Pi 5, 4 GB | [The Pi Hut](https://thepihut.com/products/raspberry-pi-5?variant=42531604922563) · [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-5?variant=41044580204627) · [Adafruit 5812](https://www.adafruit.com/product/5812) | [STEP ZIP](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-010083-CA-1-rpi-5%203D%20STEP%20-%20No%20Graphics%20small%20file.zip) · 4 GB suggested for kiosk use | [4 GB board](https://www.amazon.co.uk/dp/B0CK3L9WD3) |
| **Optional** Raspberry Pi AI HAT+ 2 | [The Pi Hut](https://thepihut.com/products/raspberry-pi-ai-hat-2) · [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-ai-hat-2) | [Mounting and clearance checks](cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2). Excluded from the standard build and cost. Uses the same printed parts. See the alternative fasteners below. | Unverified |
| Display FFC and GPIO power cable, one each | Check the [Waveshare pack](https://www.waveshare.com/product/raspberry-pi/4-dsi-touch-c.htm) first. 200 mm, 22-pin, 0.5 mm A–B ribbon from [Adafruit 6036](https://www.adafruit.com/product/6036) or [The Pi Hut, 20 cm](https://thepihut.com/products/22-pin-0-5mm-pitch-fpc-flex-cable-for-raspberry-pi-5-and-hstx?variant=43954483364035). | [Waveshare Pi 5 instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C) specify opposite contacts. Verify both ends and the separate 5 V/GND harness. The Pi Hut’s linked 20 cm variant is ADA6036. Check for a 22-pin cable in the display kit before ordering one. | [FFC search](https://www.amazon.co.uk/s?k=22+pin+0.5mm+FFC+200mm+type+B+opposite+contacts) |
| Raspberry Pi 27 W USB-C UK, black | [The Pi Hut](https://thepihut.com/products/raspberry-pi-27w-usb-c-power-supply?variant=42531604103363) · [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-27w-usb-c-power-supply?variant=41120791232595) | [Power profiles](https://www.raspberrypi.com/products/27w-power-supply/) · external plug goes into the hatch | [UK plug listing](https://www.amazon.co.uk/Raspberry-Pi-USB-C-Power-Supply/dp/B0CQ5DB9JY) |
| Internal USB-C extension | [Pimoroni CAB0909, USB-C](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) | Right-angle male to panel socket, 250 mm. [Fit and power checks required](#rear-usb-c-power). | [CAB0909 search](https://www.amazon.co.uk/s?k=0769894016015) · [Alternatives](https://www.amazon.co.uk/s?k=right+angle+USB+C+panel+mount+extension+M3) need separate checks |
| Raspberry Pi Active Cooler SC1148 | [The Pi Hut](https://thepihut.com/products/active-cooler-for-raspberry-pi-5) · [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-5-active-cooler) · [Adafruit 5815](https://www.adafruit.com/product/5815) | [Mechanical drawing](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008187-DS-1-raspberry-pi-active-cooler-mechanical-drawing.pdf) · [Drawing-based STEP](cad/solidcraft/fit/service/SC1148-reference.step) · [Limits and pin checks](cad/solidcraft/fit/service/README.md#active-cooler-reference). Verify clips, pads and fan lead. | [Active Cooler](https://www.amazon.co.uk/dp/B0CLXZBR5P) |
| Boot storage | [A2 microSD, 32 GB or larger](https://thepihut.com/collections/raspberry-pi-sd-cards) · [64 GB with Raspberry Pi OS](https://thepihut.com/products/noobs-preinstalled-sd-card?variant=12264303165502) | Insert before closing. Check card access with front withdrawn. | [64 GB A2](https://www.amazon.co.uk/Lexar-MicroSDXC-Adapter-Handheld-Consoles/dp/B0CZKLCQCF) |
| Speaker, Ø40, 4 Ω, 5 W | [Adafruit 3968](https://www.adafruit.com/product/3968) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3968%20Speaker%2040mm) · measure depth and check solder tabs | [Search](https://www.amazon.co.uk/s?k=Adafruit+3968+speaker) |
| I²S mono amplifier | [Adafruit 3006 MAX98357A](https://www.adafruit.com/product/3006) · [The Pi Hut](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) · [Pimoroni](https://shop.pimoroni.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3006%20MAX98357) · 12.7 mm mounting centres. Check terminal block separately. | [3006, UK unverified](https://www.amazon.co.uk/dp/B01K5GCFA6) |
| Removable GPIO socket, 1 | [The Pi Hut 102876, 2 × 20 right-angle female header](https://thepihut.com/products/0-1-2x20-pin-strip-right-angle-female-header) · [thin heat-shrink](https://thepihut.com/search?q=heat+shrink) | Solder each wire to the loose socket. [Choose the orientation before wiring](cad/solidcraft/fit/service/AUDIO.md#individual-gpio-wires). Measure the finished plug, especially with the optional HAT. | Candidate only. No matching STEP verified. |
| Audio disconnect, 1 pair | Both halves of a detachable eight-way connector. | [Envelope limits](cad/solidcraft/fit/service/AUDIO.md). Check the crimp bodies, latches and bends before printing. | No verified inline pair |
| Audio harness | [Stranded hookup wire](https://www.adafruit.com/product/1970) · [GPIO leads](https://thepihut.com/search?q=jumper+wires) | Power, ground, clock, word select and data to amp. Two insulated conductors from amp outputs to speaker. Allow slack for disassembly. | [Wire](https://www.amazon.co.uk/dp/B07G72FZCR) · [GPIO leads](https://www.amazon.co.uk/dp/B01EV70C78) |
| I²S MEMS microphone | [Adafruit 6049 ICS-43434](https://www.adafruit.com/product/6049) · [The Pi Hut](https://thepihut.com/products/adafruit-i2s-mems-microphone-breakout-ics-43434) | [Manufacturer STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/6049%20I2S%20MEMS%20Microphone) · [saddle](cad/solidcraft/fit/service/MEMS-saddle.step). Include a seal and flying leads. Verify simultaneous playback and capture. | [Search](https://www.amazon.co.uk/s?k=Adafruit+6049+ICS-43434) |

### Fasteners and soft parts

**[Option A fasteners](cad/solidcraft/fit/service/options/a/#heat-set-insert-access)** use two insert sizes. For the build, order **12 M2 × 3 mm** and **14 M3 × 5 mm**. For the build plus pilot, foot and [speaker sample](cad/solidcraft/fit/service/options/a/parts/Speaker-test.stl), allow **13 M2 and 18 M3**. The inserts are specified by thread and length. Leave the Ø3.8 mm pilot on the coupon empty. Use six M3 × 8 screws, including two for the speaker. Keep the M2.5 Pi screws and spacers.

**All 36 screws engage metal threads.** Use machine screws with knurled brass heat-set inserts in every printed mounting boss. Eight screws use the display posts. Two use the panel socket’s metal threads. Keep the printed holes in mating parts clear so the screws can clamp the joint. Do not tap the prints or use self-tapping screws.

Dimensions in mm. Measure countersunk screws from the flat top of the head to the tip. Measure the other screws from under the head. These are nominal CAD sizes. Match the supplier's head, insert and pilot drawings to the [test coupon](cad/solidcraft/fit/service/print/Pilot-coupon.stl) before buying a full set. Most hardware links are UK searches. The parts have simplified geometry in the assembly and no verified supplier STEP.

| Qty | Item | Location / limit |
|---:|---|---|
| 4 | [M4 × 6](https://www.amazon.co.uk/s?k=M4+x+6+low+profile+screws) | Display posts, head ≤ Ø7.8 × 2.2 |
| 4 | [M2.5 × 18](https://www.amazon.co.uk/s?k=M2.5+x+18+low+profile+screws) | Pi without HAT to display, head ≤ Ø4.5 × 1.65. Check blind depth before tightening. |
| 4 each, HAT only | [M2.5 × 35 mm machine screws](https://www.amazon.co.uk/s?k=M2.5+x+35+pan+head+machine+screws) and [16 mm plain M2.5 spacers](https://www.amazon.co.uk/s?k=16mm+M2.5+unthreaded+spacer) | Use these through-screws instead of the four 18 mm screws. Keep the 14 mm lower spacers. Allow heads up to Ø5 × 2 and upper spacers Ø5 with Ø2.7 bore. Check thread engagement and head clearance. Search links only. |
| 4 | [14 mm unthreaded M2.5 spacers](https://www.amazon.co.uk/s?k=M2.5+14mm+unthreaded+spacer) | Both builds. Nominal Ø4.84 outside, Ø2.64 bore. Cut tube to length if needed. |
| 8 + 6 (baseline 8 + 4) | [M3 × 10 and M3 × 8](https://www.amazon.co.uk/s?k=M3+8mm+10mm+low+profile+screws) | Four side ears and four feet take M3 × 10. Four rear hatch screws take M3 × 8. Option A adds two M3 × 8 for the chamber. All these heads must be ≤ Ø5.8 × 1.9. |
| 2, baseline only | [M2.5 × 8](https://www.amazon.co.uk/s?k=M2.5+x+8+low+profile+screws) | Speaker chamber, head ≤ Ø4.8 × 1.8 |
| 6 | [M2 × 8](https://www.amazon.co.uk/s?k=M2+x+8+small+head+machine+screws) | 4 fascia, 2 mic. Use heads ≤ Ø3.4 × 1.5 on the fascia. Align the Ø4 clamp tabs with the sleeve slots. |
| 6 | [M2 × 6](https://www.amazon.co.uk/s?k=M2+6mm+low+profile+screws) | Two each for the amp, mic board and port cover. General M2 head ≤ Ø3.8 × 1.5. |
| 2 | Black M3 × 6 countersunk, 90° · [DIN 965 dimensions](https://static.mercateo.com/a0/a9ebb46da4d94f64a151322fe6150be5/pdf/tds_din_965.pdf) · [UK search](https://www.amazon.co.uk/s?k=M3+6+DIN+965+countersunk+black) | Rear USB-C socket. Check the included M3 screws first. The model assumes a Ø5.6 × 1.65 mm cross-recessed head and 6 mm overall length. Pimoroni confirms the thread size only. |
| 12 + 14 | [Knurled brass heat-set inserts](https://www.amazon.co.uk/s?k=M2x3+M3x5+knurled+brass+heat+set+inserts) | Option A uses M2 length 3 and M3 length 5 with Ø3.2 and Ø4.2 pilots. The baseline replaces two M3 with M2.5 length 4, Ø3.8 pilot. Check the chosen inserts. |
| 1 set | [Closed-cell foam sheets · Amazon UK search](https://www.amazon.co.uk/s?k=single+sided+self+adhesive+closed+cell+foam+sheet) | Use single-sided adhesive foam. Include the backing adhesive in the thickness. Use either the [standard A4 template](cad/solidcraft/fit/service/gaskets.svg) or the [three-ring trial](#three-ring-trial). Save an offcut for the pad below. |
| 2 strips | Smooth 0.05 mm film offcuts | 38 and 8 mm wide, long enough to reach out through the front. Temporary [hatch fitting aids](cad/solidcraft/fit/service/README.md#sliding-seals). Remove both. |
| 1 | [Speaker magnet pad](#speaker-magnet-pad) · 14 × 6 mm | Cut from soft foam. [The Pi Hut 103427](https://thepihut.com/products/double-sided-foam-tape-10m) is an optional fit-test material. Choose the 6 mm width. |
| Small amount | [Electronics-grade neutral-cure silicone, ASI 388](https://www.amazon.co.uk/dp/B0063U2RT8) | Seal around both insulated wires at the chamber roof. Confirm compatibility before application. |
| 12 parts (baseline 11) | [Prusament PETG Carbon Fiber](https://www.prusa3d.com/product/prusament-petg-carbon-fiber-filament/) · [Amazon UK search](https://www.amazon.co.uk/s?k=Prusament+PETG+Carbon+Fiber+1.75) | [Option A projects](cad/solidcraft/fit/service/options/a/print/) or [baseline STLs](cad/solidcraft/fit/service/print). Includes four feet. Test pieces are separate. |

### Speaker magnet pad

The pad sits between the speaker magnet and the chamber roof. Measure the gap with the speaker seated on its gasket. For the standard assembly, **installed thickness ≈ 27 mm minus rim-to-magnet depth**. The 25 mm STEP model leaves 2 mm. The [drawing on page 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) implies about 6 mm, and the [product page](https://www.adafruit.com/product/3968) lists a 20 mm height. Measure the actual speaker before choosing foam.

Cut one **14 × 6 mm** piece of soft foam slightly thicker than the measured gap. For a trial, cut 14 mm lengths of The Pi Hut’s 1 mm thick tape and layer as needed. Leave the magnet-side liner on during fitting. The tape’s stiffness and long-term compression are unverified. On the [speaker test piece](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first), both chamber ears should seat without force, the rim should stay put and the cone should move freely.

### Speaker duct seal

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

The [speaker chamber](cad/solidcraft/fit/service/print/Speaker-chamber.stl) bolts to two posts 51.8 mm apart on the [audio hatch](cad/solidcraft/fit/service/print/Audio-hatch.stl). See the [section view](renders/Nodie-B-speaker-section.png) and [assembly order](cad/solidcraft/fit/service/README.md#speaker-and-microphone).

### Rear USB-C power

The [Pimoroni CAB0909 250 mm right-angle lead](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm?variant=32013609664595) comes with M3 bolts. Pimoroni confirms that the current batch connects the Power Delivery CC pins. The connector dimensions and 5 A rating are unverified. The [cutaway](renders/Nodie-USB-C-cutaway.png) shows an illustrative right-angle plug and an estimated cable path. Check the plug and full cable length on the bench before closing the hatch.

**Supplier evidence.** The barcode 0769894016015 leads to [Pimoroni Wholesale](https://wholesale.pimoroni.com/products/right-angle-usb-micro-b-panel-mount-extension-cables-25cm). The [product data](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm.js) lists the vendor as Generic. The original factory and mounting dimensions remain unverified.

**Spacing estimate.** On [Pimoroni’s 2048 px photo](https://cdn.shopify.com/s/files/1/0174/1800/files/cab0909-new.jpg?v=1764340206), the screw centres at the flange span roughly 460 horizontal pixels. The inside opening spans about 224 horizontal pixels. Scaling by the [USB-IF nominal 8.34 mm opening, Table B-5](https://www.usb.org/sites/default/files/USB%20Type-C_Compliance%20Document_Rev_2_1b_June_2021.pdf#page=55) gives about **17.1 mm**. Moving each estimated screw centre by 5 pixels and each opening edge by 2 pixels changes the result to roughly 16.5–17.8 mm. Perspective, hidden centres and the actual opening add uncertainty. This calculation shows sensitivity only. Measure the real socket.

**Adjustable mount.** The [hatch](cad/solidcraft/fit/service/print/Audio-hatch.stl) and [power sample](cad/solidcraft/fit/service/print/Power-test.stl) accept **17–19 mm screw centres** on a centred socket. Each screw moves ±0.5 mm horizontally about the nominal 18 mm pattern. The [STEP check](cad/solidcraft/fit/service/assembly-check.json) covers both ends and the middle of each slot. Check other extensions against all of the following.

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
