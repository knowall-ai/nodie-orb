# Nodie B · Removable side panel

[Assembly](README.md) · [STEP](Nodie-B-access.step) · [SolidCraft](Nodie-B-access.sc) · [BOM](../../../../BOM.md) · [Audio wiring](../../../../INSTALLATION.md#3-design-b-audio-bench-test)

## Side cover

| Fitted | Removed |
|---|---|
| [![Side cover](../../../../renders/Nodie-access-B.png)](../../../../renders/Nodie-access-B.png) | [![USB and Ethernet](../../../../renders/Nodie-access-B-uncovered.png)](../../../../renders/Nodie-access-B-uncovered.png) |

One [sleeve](print/Sleeve-access.stl) takes a [curved cover](print/Port-cover.stl) with 0.35 mm nominal clearance per edge. The cover follows the same outer curve as the shell. The screw holes sit closer to the rear than the front. Fit the two M2 × 3 mm long heat-set inserts flush in the ledges before installing electronics. Use the two M2 × 6 mm machine screws with heads up to Ø3.8 × 1.5 mm. Tighten evenly by hand. Check the cover sits flush without rocking or pinching.

To reach the ports, remove both screws and tip the cover into your palm. Withdraw it straight out. Leave it off while cables are connected. The [clearance report](port-check.json) checks the withdrawal path and straight approaches of 21 × 18 mm for Ethernet and 22 × 17 mm for each USB pair. Test the actual mouldings together and check that the Ethernet latch can be released. The bank sits about 20 mm inside the enclosure.

Install the card before closing the case. The left wall is continuous. The top inlet is for the microphone. The board's micro-HDMI sockets and power button are internal. The [rear power lead](https://raw.githubusercontent.com/knowall-ai/nodie-orb/bfc21a4b6fab3c80a85f06f2865d6b2b0396cbcb/renders/Nodie-power-route.png) plugs into a socket on the hatch. Its internal extension plugs into the Pi.

## Print small parts first

See [print orientation and supports](PRINTING.md) and the [socket fit check](../../../../BOM.md#rear-usb-c-power).

Use the [pilot coupon](print/Pilot-coupon.stl) to check insert sizes and flexible stem retention. Then use these two cut sections from the hatch before printing the large parts. Reuse the speaker chamber on the full build.

| Trial | Parts | Acceptance check |
|---|---|---|
| Front left foot | [Pilot coupon](print/Pilot-coupon.stl) and [FL foot](print/Foot-FL.stl) | Fit a spare M3 insert to the raised circular end, then check that the pins seat freely and the screw stays below the sole. |
| Rear USB-C | [Power sample](print/Power-test.stl) | Measure the 25 mm centres and fit the panel socket from inside. Check both low-profile heads seat below the surface. Test screw retention, full plug travel and unplugging before printing the hatch. |
| Speaker | [Speaker sample](print/Speaker-test.stl), [chamber](print/Speaker-chamber.stl), [gasket pattern](gaskets.svg) | Install two M2.5 inserts. Lay the driver on its 1 mm gasket. Measure the gap to the chamber roof, then fit a compliant pad with light preload and two M2.5 × 8 screws. The cone must move freely and the rim must stay seated. Check terminal and solder clearance. |

The samples reproduce the relevant cuts and post spacing. The 3968 STEP is 25 mm deep while the [supplier drawing](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) shows 21 ± 0.5. Installed pad thickness is approximately 27 mm minus measured driver depth. All three samples are disposable. Do not count them as final assembly parts.

Follow the [speaker assembly and sealing steps](README.md#speaker-and-microphone). On the [underside](https://raw.githubusercontent.com/knowall-ai/nodie-orb/bfc21a4b6fab3c80a85f06f2865d6b2b0396cbcb/renders/Nodie-access-B-underside.png) the rear feet straddle the grille. The lowest outlet has 3.16 mm nominal desk clearance. Check on a hard, level desk.

## Build one complete set

- **Rigid front and body** · [Fascia](print/Fascia.stl), [Clamp](print/Clamp.stl), [Sleeve](print/Sleeve-access.stl), [Port cover](print/Port-cover.stl)
- **Rigid rear module** · [Audio hatch](print/Audio-hatch.stl), [Speaker chamber](print/Speaker-chamber.stl), [MEMS saddle](print/MEMS-saddle.stl)
- **Keyed feet** · [Front left](print/Foot-FL.stl), [Front right](print/Foot-FR.stl), [Rear left](print/Foot-RL.stl), [Rear right](print/Foot-RR.stl). Match the two letters on each sole and shell seat. See [fitting instructions](README.md#fit-the-four-feet).

Use 36 screws including the two socket screws, and 26 heat-set inserts. See the [assembly sequence](README.md#assemble-the-front) and [rebuild instructions](README.md#rebuild-and-inspect).
