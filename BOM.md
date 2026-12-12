# Nodie Orb B · Parts for one serviceable prototype

[Build sequence](cad/solidcraft/fit/service/README.md) · [Exploded view](https://raw.githubusercontent.com/knowall-ai/nodie-orb/bfc21a4b6fab3c80a85f06f2865d6b2b0396cbcb/renders/Nodie-access-B-studio-exploded.png) · [Mechanical STEP](cad/solidcraft/fit/service/Nodie-B-access.step) · [Print files](cad/solidcraft/fit/service/print)

The [enclosure](cad/solidcraft/fit/service/ACCESS.md) includes the [removable cover](cad/solidcraft/fit/service/print/Port-cover.stl), four keyed PETG-CF feet and an Adafruit 6049 microphone. Check the [I²S wiring](INSTALLATION.md#3-design-b-audio-bench-test) and [fit samples](cad/solidcraft/fit/service/ACCESS.md#print-small-parts-first) before printing the body.

## Where to buy in the UK

**Start with The Pi Hut for the Pi, display, cooler and supply.** Its [payment FAQ](https://thepihut.com/pages/faqs) lists Bitcoin. Buy the exact speaker, amp and microphone from Adafruit or a distributor. [The Pi Hut’s amp](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) showed sold out when checked. I couldn't verify a single UK shop or Amazon basket covering every exact part. [Pimoroni](https://shop.pimoroni.com/pages/frequently-asked-questions) is another source for Pi hardware, though I couldn't confirm Bitcoin there.

**Amazon UK coverage is incomplete.** The [27 W supply](https://www.amazon.co.uk/Raspberry-Pi-USB-C-Power-Supply/dp/B0CQ5DB9JY) has a product listing. Check the plug variant and current stock. I could not confirm UK listings for the exact Waveshare display, Adafruit audio parts, DataPro extension or NBK screws. Use the part numbers and supplier links below. A search link does not verify availability or mechanical fit.

**Order the display and speaker before committing to the full print.** Check the display cable pack and measure the speaker from rim to magnet. The [speaker drawing, page 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) gives 21 ± 0.5 mm. The supplier STEP measures 25 mm. Select the magnet pad for the measured depth and check that the tabs and leads clear the Ø41.2 speaker chamber.

**Indicative subtotals from the linked listings below.** The display (£84.70), cooler (£4.80) and UK supply (£11.50) total **£101.00**. Adafruit listed the speaker ($4.95), amp ($5.95) and MEMS mic ($8.95) for **US$19.85**. Add the Pi, storage, cables, hardware, prints, delivery and applicable import charges.

### Electronics

Each line has quantity one unless stated. **STEP** links identify the exact manufacturer files used in the [fit checks](cad/solidcraft/fit/service/validation.json). A drawing or space allowance still requires measurement. Amazon UK search links are shopping aids only. Verify product IDs, variants, stock, VAT and delivery before paying.

| Part | Supplier / UK source | Fit evidence and selection | Amazon UK |
|---|---|---|---|
| 4″ 720 × 720 touchscreen | [Waveshare 4-DSI-TOUCH-C, WAV-24603](https://thepihut.com/products/4-dsi-round-touch-display) | [STEP ZIP](https://files.waveshare.com/wiki/4-DSI-TOUCH-C/4-DSI-TOUCH-C_3d.zip) · Ø126 module, 75 × 75 M4 pattern. Choose the DSI C version. | [Search](https://www.amazon.co.uk/s?k=Waveshare+24603+4-DSI-TOUCH-C) |
| Computer | [Raspberry Pi 5](https://thepihut.com/products/raspberry-pi-5) · [Pimoroni](https://shop.pimoroni.com/products/raspberry-pi-5) | [STEP ZIP](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-010083-CA-1-rpi-5%203D%20STEP%20-%20No%20Graphics%20small%20file.zip) · 4 GB suggested for kiosk use | [Search](https://www.amazon.co.uk/s?k=Raspberry+Pi+5+4GB+board) |
| Display FFC and GPIO power cable, one each | [Waveshare instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C) · check display bundle first | For Pi 5 check for 22-pin, 200 mm opposite-contact FFC and separate 5 V/GND harness. The Pi Hut pack description mentions 15-pin cables. Check both connector ends and contact pitch. | [FFC search](https://www.amazon.co.uk/s?k=22+pin+FFC+200mm+opposite+contacts) |
| Power supply | [Raspberry Pi 27 W USB-C UK](https://thepihut.com/products/raspberry-pi-27w-usb-c-power-supply) | [Power profiles](https://www.raspberrypi.com/products/27w-power-supply/) · external plug goes into the hatch | [UK plug listing](https://www.amazon.co.uk/Raspberry-Pi-USB-C-Power-Supply/dp/B0CQ5DB9JY) |
| Internal USB-C extension | [DataPro 1678-0006C, 6 in](https://www.datapro.net/products/usb-c-panel-mount-extension-cable.html) | Male to female, straight plug, captive #4-40 nuts. Buy the two recessed screws separately. [Check fit first](#rear-usb-c-power) | [30 cm right-angle example](https://www.amazon.co.uk/dp/B0FQNPK1SQ) has a different route and is unverified |
| Active Cooler | [Raspberry Pi SC1148](https://thepihut.com/products/active-cooler-for-raspberry-pi-5) | [Mechanical drawing](https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008187-DS-1-raspberry-pi-active-cooler-mechanical-drawing.pdf) · [Drawing-based STEP](cad/solidcraft/fit/service/SC1148-reference.step) · [Limits and pin checks](cad/solidcraft/fit/service/README.md#active-cooler-reference). Verify clips, pads and fan lead. | [Search](https://www.amazon.co.uk/s?k=SC1148+Raspberry+Pi+5) |
| Boot storage | [32 GB A2 microSD](https://thepihut.com/collections/raspberry-pi-sd-cards) | Insert before closing. Check card access with front withdrawn. | [Search](https://www.amazon.co.uk/s?k=Raspberry+Pi+32GB+A2+microSD) |
| Speaker, Ø40, 4 Ω, 5 W | [Adafruit 3968](https://www.adafruit.com/product/3968) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/adafruit-industries-llc/3968/9745251) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3968%20Speaker%2040mm) · measure depth and check solder tabs | [Search](https://www.amazon.co.uk/s?k=Adafruit+3968+speaker) |
| I²S mono amplifier | [Adafruit 3006 MAX98357A](https://www.adafruit.com/product/3006) · [The Pi Hut](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/3006%20MAX98357) · 12.7 mm mounting centres. Check terminal block separately. | [Search](https://www.amazon.co.uk/s?k=Adafruit+3006+MAX98357A) |
| Audio harness | [Stranded hookup wire](https://www.adafruit.com/product/1970) · [GPIO leads](https://thepihut.com/search?q=jumper+wires) | Power, ground, clock, word select and data to amp. Two insulated conductors from amp outputs to speaker. Allow slack for disassembly. | [Search](https://www.amazon.co.uk/s?k=flexible+stranded+hookup+wire+jumper+leads) |
| I²S MEMS microphone | [Adafruit 6049 ICS-43434](https://www.adafruit.com/product/6049) | [Manufacturer STEP](https://github.com/adafruit/Adafruit_CAD_Parts/tree/main/6049%20I2S%20MEMS%20Microphone) · [saddle](cad/solidcraft/fit/service/MEMS-saddle.step). Include a seal and flying leads. Verify simultaneous playback and capture. | [Search](https://www.amazon.co.uk/s?k=Adafruit+6049+ICS-43434) |

### Fasteners and soft parts

**All screws in Design B engage metal threads.** Use machine screws with knurled brass heat-set inserts in every printed mounting boss. Eight screws use the display posts. Two use the panel socket’s metal threads. Keep the printed holes in mating parts clear so the screws can clamp the joint. Do not tap the prints or use self-tapping screws.

Dimensions in mm. Lengths measured under the head. These are nominal CAD sizes. Match the supplier's head, insert and pilot drawings to the [test coupon](cad/solidcraft/fit/service/print/Pilot-coupon.stl) before buying a full set. Most hardware links are UK searches. The parts have simplified geometry in the assembly and no verified supplier STEP.

| Qty | Item | Location / limit |
|---:|---|---|
| 4 | [M4 × 6](https://www.amazon.co.uk/s?k=M4+x+6+low+profile+screws) | Display posts, head ≤ Ø7.8 × 2.2 |
| 4 | [M2.5 × 18](https://www.amazon.co.uk/s?k=M2.5+x+18+low+profile+screws) | Pi to display, head ≤ Ø4.5 × 1.65. Check blind depth before tightening. |
| 4 | [14 mm unthreaded M2.5 spacers](https://www.amazon.co.uk/s?k=M2.5+14mm+unthreaded+spacer) | Nominal Ø4.84 outside, Ø2.64 bore. Cut tube to length if needed. |
| 8 + 4 | [M3 × 10 and M3 × 8](https://www.amazon.co.uk/s?k=M3+8mm+10mm+low+profile+screws) | Four side ears and four feet take M3 × 10. Four rear hatch screws take M3 × 8. All M3 heads ≤ Ø5.8 × 1.9. |
| 2 | [M2.5 × 8](https://www.amazon.co.uk/s?k=M2.5+x+8+low+profile+screws) | Speaker chamber, head ≤ Ø4.8 × 1.8 |
| 6 | [M2 × 8](https://www.amazon.co.uk/s?k=M2+x+8+small+head+machine+screws) | 4 fascia, 2 mic. Use ≤ Ø3.4 heads on the fascia for 0.2 radial clearance. |
| 6 | [M2 × 6](https://www.amazon.co.uk/s?k=M2+6mm+low+profile+screws) | Two each for the amp, mic board and port cover. General M2 head ≤ Ø3.8 × 1.5. |
| 2 | [NBK SETS-#4-40-1/4](https://www.nbk1560.com/en/products/specialscrew/nedzicom/hexalobularscrew/SETS%28INCH%29/SETS-%EF%BC%834-40/SETS-%EF%BC%834-40-1_4/?SelectedLanguage=en) | Stainless #4-40 UNC × ¼″, head Ø5.99 × 0.61, size 5 hexalobular drive. Replace the screws bundled with the extension. Check the [socket fit](#rear-usb-c-power). |
| 12 + 2 + 12 | [Knurled brass heat-set inserts](https://www.amazon.co.uk/s?k=M2+M2.5+M3+short+heat+set+inserts) | M2 length 3, M2.5 length 4, M3 length 5. Pilot diameters 3.2, 3.8, 4.2 respectively. Adjust for the chosen insert. |
| 1 set | [Compliant foam sheet](https://www.amazon.co.uk/s?k=thin+closed+cell+foam+sheet+assorted+thickness) | Cut to [A4 gasket pattern](cad/solidcraft/fit/service/gaskets.svg). Select stock by compressed thickness. |
| 1 ring | [Closed-cell foam](https://www.amazon.co.uk/s?k=closed+cell+foam+sheet+1mm) | Cut the chamber gasket from the [template](cad/solidcraft/fit/service/gaskets.svg), Ø44.4 outside, Ø41.2 inside. Installed gap 0.8 mm. Include this ring in the foam set above. |
| Small amount | [Electronics-grade neutral-cure silicone](https://www.amazon.co.uk/s?k=electronics+neutral+cure+removable+silicone+sealant) | Seal around both insulated wires at the chamber roof. Confirm compatibility before application. |
| 11 parts | [Prusament PETG Carbon Fiber](https://www.prusa3d.com/product/prusament-petg-carbon-fiber-filament/) | [Individual STLs](cad/solidcraft/fit/service/print) including the four feet. Excludes three test pieces. |

The [fastener check](cad/solidcraft/fit/service/fasteners.json) pairs **36 screws** with **26 inserts**, eight display posts and two assumed socket threads. See the [hardware inventory](cad/solidcraft/fit/service/hardware.json). Two M2 inserts go in the sleeve ledges behind the cover. Each foot uses one of the twelve M3 inserts. Check the chosen 5 mm long insert against the Ø4.2 mm pilot on the [fit coupon](cad/solidcraft/fit/service/print/Pilot-coupon.stl). Allow spares for testing. The [Lightning Piggy M4 inserts](https://github.com/BenGWeeks/lightning-piggy-model/blob/main/BOM.md) are too large for these seats.

The [speaker chamber](cad/solidcraft/fit/service/print/Speaker-chamber.stl) replaces the earlier flat bridge. Print the matching [audio hatch](cad/solidcraft/fit/service/print/Audio-hatch.stl) with 51.8 mm post spacing. See the [section view](renders/Nodie-B-speaker-section.png) and [assembly order](cad/solidcraft/fit/service/README.md#speaker-and-microphone).

### Rear USB-C power

The [DataPro 1678-0006C](https://www.datapro.net/products/usb-c-panel-mount-extension-cable.html) is the proposed 152.4 mm extension. DataPro lists 5 A at 20 V, #4-40 nuts and 2.5 mm maximum panel thickness. Its drawing and STEP require an account. **The connector sizes, screw pitch, bends and cable length between mouldings have not been verified.** The assembly uses estimated connector solids. The [power diagram](https://raw.githubusercontent.com/knowall-ai/nodie-orb/bfc21a4b6fab3c80a85f06f2865d6b2b0396cbcb/renders/Nodie-power-route.png) shows the proposed route.

The [recessed mount](https://raw.githubusercontent.com/knowall-ai/nodie-orb/bfc21a4b6fab3c80a85f06f2865d6b2b0396cbcb/renders/Nodie-USB-C-detail.png) has two Ø3.3 mm holes on **fixed 25 mm centres**. Measure the adapter before printing. If the spacing differs, change `USB_PITCH` in [enclosure.py](cad/solidcraft/fit/service/enclosure.py) and regenerate the sample, hatch and print files. The Ø6.6 × 0.8 mm counterbores leave 1.4 mm of plastic and place the NBK heads [0.19 mm below the surface](cad/solidcraft/fit/service/assembly-check.json).

1. Try the [power sample](cad/solidcraft/fit/service/print/Power-test.stl) first. Check the 40 × 14 mm inner pocket, 11 × 5.4 mm opening and 2.2 mm panel thickness. The screws project 4.95 mm beyond the plastic. Confirm they clamp the socket without bottoming out. Check full plug seating and retention through repeated insertion and removal.
2. The [sampled path](cad/solidcraft/fit/service/access-lead-check.json) uses about 104 mm of flexible Ø5 cable, an 18 mm exposed plug and 21 mm socket depth. Only 0.55 mm nominal clearance remains at the sleeve. Check actual end dimensions, bend limits, connector orientation and service slack. Do not force the lead.
3. Before closing the case, test the official supply directly and through the extension in both external plug orientations. Verify [5 V / 5 A detection](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-009856-WP-1-USB%20Power%20delivery%20on%20Raspberry%20Pi%205.pdf), loaded voltage and temperature with display, audio and peripherals running. Stop on undervoltage warnings, unexpected current limits or hot connectors. A wattage rating alone cannot confirm Pi 5 operation.
