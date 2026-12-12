# Nodie B · Removable side panel

[Assembly](README.md) · [STEP](Nodie-B-access.step) · [SolidCraft](Nodie-B-access.sc) · [BOM](../../../../BOM.md) · [Audio wiring](../../../../INSTALLATION.md#3-design-b-audio-bench-test)

## Side cover

| Fitted | Removed |
|---|---|
| [![Side cover](../../../../renders/Nodie-access-B.png)](../../../../renders/Nodie-access-B.png) | [![USB and Ethernet](../../../../renders/Nodie-access-B-uncovered.png)](../../../../renders/Nodie-access-B-uncovered.png) |

One [sleeve](print/Sleeve-access.stl) takes a [curved cover](print/Port-cover.stl) with 0.35 mm nominal clearance per edge. The cover follows the same outer curve as the shell. The screw holes sit closer to the rear than the front. Fit the two M2 × 3 mm long heat-set inserts flush in the ledges before installing electronics. Use the two M2 × 6 mm machine screws with heads up to Ø3.8 × 1.5 mm. Tighten evenly by hand. Check the cover sits flush without rocking or pinching.

To reach the ports, remove both screws and tip the cover into your palm. Withdraw it straight out. Leave it off while cables are connected. The [clearance report](port-check.json) checks the withdrawal path and straight approaches of 21 × 18 mm for Ethernet and 22 × 17 mm for each USB pair. Test the actual mouldings together and check that the Ethernet latch can be released. The bank sits about 20 mm inside the enclosure.

Install the card before closing the case. The left wall is continuous. The top inlet is for the microphone. The board's micro-HDMI sockets and power button are internal. The [rear power lead](../../../../renders/Nodie-power-route.png) passes through a lined clamp and plugs directly into the Pi.

## Print small parts first

See [print orientation and supports](PRINTING.md) for the port window, hidden bosses and external finish. Follow the [clamp sequence](README.md#close-and-service) on the full hatch. The power sample omits the mic cradle that blocks one jaw screw.

Use the [pilot coupon](print/Pilot-coupon.stl) to check insert sizes and flexible stem retention. Then use these two cut sections from the hatch before printing the large parts. Reuse the speaker chamber, shoe and jaw on the full build.

| Trial | Parts | Acceptance check |
|---|---|---|
| Rear lead | [Power sample](print/Power-test.stl), [shoe](print/Cable-shoe.stl), [jaw](print/Cable-jaw.stl) | Pass the unplugged USB-C plug through the 18 × 12 opening. Fit four M2 inserts in the shoe. Clamp around the split liner with two M2 × 10 screws, then attach the shoe to the plate with two M2 × 8 screws. Check the jacket can be retained without marking it. Measure the plug projection, lead diameter and relaxed bend. |
| Speaker | [Speaker sample](print/Speaker-test.stl), [chamber](print/Speaker-chamber.stl), [gasket pattern](gaskets.svg) | Install two M2.5 inserts. Lay the driver on its 1 mm gasket. Measure the gap to the chamber roof, then fit a compliant pad with light preload and two M2.5 × 8 screws. The cone must move freely and the rim must stay seated. Check terminal and solder clearance. |

The samples reproduce the relevant cuts and post spacing. The 3968 STEP is 25 mm deep while the [supplier drawing](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) shows 21 ± 0.5. Installed pad thickness is approximately 27 mm minus measured driver depth. Both samples are disposable. Do not count them as final assembly parts.

Follow the [speaker assembly and sealing steps](README.md#speaker-and-microphone). The [underside](../../../../renders/Nodie-access-B-underside.png) has a circular grille and a small flat behind it. Test on a hard desk. The lowest outlet has only 1.66 mm nominal clearance before the feet compress.

## Build one complete set

- **Rigid front and body** · [Fascia](print/Fascia.stl), [Clamp](print/Clamp.stl), [Sleeve](print/Sleeve-access.stl), [Port cover](print/Port-cover.stl)
- **Rigid rear module** · [Audio hatch](print/Audio-hatch.stl), [Speaker chamber](print/Speaker-chamber.stl), [MEMS saddle](print/MEMS-saddle.stl), [Cable shoe](print/Cable-shoe.stl), [Cable jaw](print/Cable-jaw.stl)
- **TPU front feet** · [Left](print/Foot-1.stl), [Right](print/Foot-2.stl)

Use 34 screws and 26 inserts. The rear flat is integral to the sleeve. See the [assembly sequence](README.md#assemble-the-front) and [rebuild instructions](README.md#rebuild-and-inspect).
