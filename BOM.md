# Nodie Orb · Bill of materials

For one [rounded B prototype](cad/solidcraft/fit/README.md) with a 5° back tilt, three separate ball feet and discrete audio. See the [exploded view](renders/Nodie-tripod-B-exploded.png), [power route](renders/Nodie-tripod-B-power.png) and [STEP assembly](cad/solidcraft/fit/B-tripod.step).

**Check the display bundle first.** [The Pi Hut](https://thepihut.com/products/4-dsi-round-touch-display) lists 15-pin ribbons. [Waveshare’s Pi 5 instructions](https://www.waveshare.com/wiki/4-DSI-TOUCH-C) specify a 22-pin, 200 mm opposite-direction FFC and a separate GPIO power lead. Confirm both are supplied for your revision or order them separately.

## Electronics and cables

UK prices are indicative single-unit listings including VAT where shown. Check the selected variant, stock, VAT and delivery before ordering. The five priced lines total **£113.66**. Add the Pi, storage, speaker, cables, hardware and printed parts for a complete quote.

| Qty | Part | Reference and fit | Guide price |
|---:|---|---|---:|
| 1 | Round touchscreen | [Waveshare 4-DSI-TOUCH-C](https://thepihut.com/products/4-dsi-round-touch-display) · 4″, 720 × 720, DSI. Check the [Ø126 mm drawing](https://files.waveshare.com/wiki/4-DSI-TOUCH-C/4-dsi-touch-c-20250726.pdf) against the board revision. | £86.40 |
| 1 | Computer | [Raspberry Pi 5](https://thepihut.com/products/raspberry-pi-5) · 4 GB suggested for a web kiosk. RAM choice is open. [Board drawing](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008347-DS-1-raspberry-pi-5-mechanical-drawing.pdf) | Choose RAM |
| 1 | USB-C supply | [Raspberry Pi 27 W, UK plug](https://thepihut.com/products/raspberry-pi-27w-usb-c-power-supply) · [5.1 V, 5 A profile](https://www.raspberrypi.com/products/27w-power-supply/). The attached lead plugs directly into the Pi. | £11.50 |
| 1 | Active Cooler | [Pi 5 Active Cooler SC1148](https://thepihut.com/products/active-cooler-for-raspberry-pi-5) | £4.80 |
| 1 | Boot storage | [32 GB A2 microSD](https://thepihut.com/collections/raspberry-pi-sd-cards) suggested | Check price |
| 1 each | Display leads | 22-pin FFC and GPIO power harness as above | Check bundle |
| 1 | Downward-facing speaker | [Adafruit 3968](https://www.adafruit.com/product/3968) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/adafruit-industries-llc/3968/9745251) · 4 Ω, nominal Ø40 mm. CAD allows Ø40.2 × 21.5 mm per [drawing, p. 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4). | Check price |
| 1 | Mono I²S amplifier | [Adafruit 3006](https://www.adafruit.com/product/3006) · [The Pi Hut](https://thepihut.com/products/adafruit-i2s-3w-class-d-amplifier-breakout-max98357a) · MAX98357A, 19.4 × 17.8 mm. Check terminal height. | £5.70 |
| 1 | USB microphone | [Adafruit 3367](https://www.adafruit.com/product/3367) · [DigiKey UK](https://www.digikey.co.uk/en/products/detail/adafruit-industries-llc/3367/6623861) · 22.2 × 18.3 × 7 mm beneath the top inlet | £5.26 |
| 1 | USB-A extension | Short flexible male-to-female lead for the microphone. Test the socket against the 20 × 14 × 24 mm space and measure the cable path. | Size after fit test |
| 1 set | Audio wiring | Amplifier power, ground, three I²S signals and a two-conductor speaker lead. Confirm GPIO access with the display harness fitted. | Cut to fit |

## Optional detachable USB-C inlet

The CAD uses a fixed lead. To prototype a detachable inlet, try **one [DataPro 1678-0006C](https://www.datapro.net/products/usb-c-panel-mount-extension-cable.html)**. The male end goes into the Pi and the female end bolts to a revised back plate. DataPro lists a 6-inch cable, USB-PD up to 20 V / 5 A, included mounting screws and a maximum panel thickness of 2.5 mm. The plate is nominally 2.5 mm.

**Check before ordering.** The current insert has no socket mounting holes. Obtain the drawing and confirm the flange, screw spacing, speaker clearance, plug projection and usable cable length. The direct lead takes about 148 mm beyond the plug. A nominal 152 mm extension may include both connectors. Test Pi 5 power negotiation, voltage under load and both plug orientations with the intended supply before adopting it.

[Pimoroni CAB0909](https://shop.pimoroni.com/products/right-angle-panel-mount-extension-cables-25cm) is a 25 cm right-angle alternative. Pimoroni mentions Pi 5 PD support for its current batch. Confirm the 5 A rating before considering this part. Neither adapter is in the priced subtotal.

## Fabrication and mounting

| Qty | Part | Specification or remaining check |
|---:|---|---|
| 1 each | Collar, bezel, rounded sleeve, back plate and display clamp | Matte charcoal PETG suggested. Verify the seam, retention and panel attachment before printing. |
| 2 front + 1 rear | Separate feet | Flexible TPU suggested. Ø25 mm ball blanks with curved seats and Ø15 mm soles. Front centres are 72 mm apart. Use the correct saddle for each position. Bond and test on a sample first. |
| 1 pair | Split cable insert | Left and right halves for the 22 × 13 mm rear opening. Measure the cable before using the nominal Ø5.4 mm bore. |
| 1 | Cable strain relief | Select after measuring the lead. The clearance insert alone cannot retain the cable under pull. |
| 4 | M2.5 risers and matching fixing sets | CAD assumes a 13.6 mm rise above the display posts. Confirm both thread ends, stack height and screw engagement. |
| 4 | M4 clamp fixings | 75 × 75 mm display mounting pattern. Verify thread depth before choosing lengths. Check the supplied screw pack first. |
| 1 each | Speaker baffle, throat and amp shelf | Ø34 mm sound opening. Dry-fit the speaker surround and terminals. |
| 1 set | Mesh, acoustic seals and retention | Trim mesh to the vent area. Prototype the speaker seal, mic clip, amp attachment and cover fixings. |

## Prototype checks

- Feed the unplugged supply lead through the loose rear plate and sleeve, plug into the Pi, then fit the insert halves around the cable. This leaves a fixed lead. The [clearance estimate](cad/solidcraft/fit/B-tripod.power.json) assumes a 5 mm cable and a 12 × 7 × 17 mm projecting plug. Confirm bend radius and strain relief on real hardware.
- The [CAD checks](cad/solidcraft/fit/B-tripod.checks.json) cover component envelopes. Verify the assembly sequence, cable routing, cooler airflow, speaker isolation and tipping resistance with the loaded unit. The STEP includes the electronics and screen artwork. Export individual case parts for printing.
- [Route A](cad/solidcraft/fit/speakerphone.md) uses an EMEET OfficeCore M0 and a deeper enclosure. It is a separate alternative. The optional [Camera Module 3](https://thepihut.com/products/raspberry-pi-camera-module-3) would need a Pi 5 camera ribbon, mount and aperture. Neither accessory is included in this B build. See [camera privacy](SECURITY.md).
