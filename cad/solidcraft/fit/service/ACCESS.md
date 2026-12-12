# Design B with accessible Pi ports

[Mechanical STEP](Nodie-B-access.step) · [SolidCraft](Nodie-B-access.sc) · [Sleeve STL](print/Sleeve-access.stl) · [BOM](../../../../BOM.md) · [Audio wiring](../../../../INSTALLATION.md#3-design-b-audio-bench-test)

<a href="../../../../renders/Nodie-access-B-studio.png"><img src="../../../../renders/Nodie-access-B-studio.png" width="640" alt="Assembled Nodie with the ported sleeve, angled touchscreen and orange voice ring"></a>

[![Exploded studio view of the same assembly](../../../../renders/Nodie-access-B-studio-exploded.png)](../../../../renders/Nodie-access-B-studio-exploded.png)

The small blue board above the speaker chamber is the Adafruit 6049 microphone. The grey block beside the Pi marks the cooler clearance. Open [the parts guide](exploded.html) locally and choose **Show ported version** to locate each part. The display uses the original concept portrait as a texture.

| USB and Ethernet side | Card and button side |
|---|---|
| [![Port bank and top opening](../../../../renders/Nodie-access-B.png)](../../../../renders/Nodie-access-B.png) | [![Card slot, button access and rear lead opening](../../../../renders/Nodie-access-B-rear.png)](../../../../renders/Nodie-access-B-rear.png) |

This version keeps the 5° tilt, three separate feet and 72 mm front stance. It pairs the ported sleeve with the Adafruit 6049 I²S microphone, leaving all four USB-A sockets free. The USB-C socket is occupied by the power lead from the rear. The images omit wiring. The upper rectangular opening serves the two micro-HDMI connections. The small top hole is the microphone inlet.

**Build status** · Digitally checked prototype. Test the plug bodies, card retrieval, Ethernet latch, cable routing, thermals, stability and simultaneous audio on the bench. The openings expose the electronics to dust. Choose the [closed sleeve and USB microphone](README.md) if you prefer the uninterrupted exterior.

## Print small parts first

See [print orientation and supports](PRINTING.md) for the port window, hidden bosses and external finish. Follow the [clamp sequence](README.md#close-and-service) on the full hatch. The power sample omits the mic cradle that blocks one jaw screw.

Use the [pilot coupon](print/Pilot-coupon.stl) to check insert sizes and flexible stem retention. Then use these two cut sections from the hatch before printing the large parts. Reuse the speaker chamber, shoe and jaw on the full build.

| Trial | Parts | Acceptance check |
|---|---|---|
| Rear lead | [Power sample](print/Power-test.stl), [shoe](print/Cable-shoe.stl), [jaw](print/Cable-jaw.stl) | Pass the unplugged USB-C plug through the 18 × 12 opening. Fit four M2 inserts in the shoe. Clamp around the split liner with two M2 × 10 screws, then attach the shoe to the plate with two M2 × 8 screws. Check the jacket can be retained without marking it. Measure the plug projection, lead diameter and relaxed bend. |
| Speaker | [Speaker sample](print/Speaker-test.stl), [chamber](print/Speaker-chamber.stl), [gasket pattern](gaskets.svg) | Install two M2.5 inserts. Lay the driver on its 1 mm gasket. Measure the gap to the chamber roof, then fit a compliant pad with light preload and two M2.5 × 8 screws. The cone must move freely and the rim must stay seated. Check terminal and solder clearance. |

The samples reproduce the relevant cuts and post spacing. The 3968 STEP is 25 mm deep while the [supplier drawing](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) shows 21 ± 0.5. Installed pad thickness is approximately 27 mm minus measured driver depth. Both samples are disposable. Do not count them as final assembly parts.

Follow the [speaker assembly and sealing steps](README.md#speaker-and-microphone). Fit the new hatch and chamber together. The cup replaces the flat bridge and uses wider post spacing. The [revised underside grille](../../../../renders/Nodie-access-B-underside.png) leaves all 24 openings clear of the rear foot in CAD.

## Build one complete set

Follow the [assembly sequence](README.md#assemble-the-front) with the [MEMS mic option](README.md#assemble-the-rear). Use 32 screws and 24 inserts as specified in the [BOM](../../../../BOM.md). Print one of each item in the following groups.

- **Rigid front and body** · [Fascia](print/Fascia.stl), [Clamp](print/Clamp.stl), [Sleeve access](print/Sleeve-access.stl)
- **Rigid rear module** · [Audio hatch](print/Audio-hatch.stl), [Speaker chamber](print/Speaker-chamber.stl), [MEMS saddle](print/MEMS-saddle.stl), [Cable shoe](print/Cable-shoe.stl), [Cable jaw](print/Cable-jaw.stl)
- **Flexible feet** · [Left](print/Foot-1.stl), [Right](print/Foot-2.stl), [Rear](print/Foot-3.stl)

Leave out the plain Sleeve, Mic keeper, USB mic, extension, shim and USB mic pad. Use the smaller MEMS seal. Route the two I²S clock branches clear of the fan and external plug paths. Insert the card before closing and confirm the [audio test](../../../../scripts/audio_check.py) with the actual speaker and mic.

[![Exploded B with ported sleeve and MEMS audio module](../../../../renders/Nodie-access-B-exploded.png)](../../../../renders/Nodie-access-B-exploded.png)

## What the openings accommodate

The [port report](port-check.json) records seven straight approaches and two cooler mounting axes. The CAD uses the display frame, with X to the right when viewed from the front, Y towards the rear and Z up. All sizes below are millimetres. The allowance is for approach to the socket, excluding the inserted plug tongue and any cable bend.

| Position | Opening | Clearance model |
|---|---|---|
| Right | 28 × 60 with rounded corners | One 21 × 18 Ethernet path and two 22 × 17 paths, one per stacked USB pair. The bank is recessed about 20. Check that neighbouring plugs can coexist and the latch can release. |
| Top | 29.2 × 14 | Two 12 × 10 plug paths at X −12.7 and +0.7, about 44 below the top. Use narrow straight mouldings. |
| Left | 6.95 × 16.4 | 1.5 × 11.8 card path. The slot is about 34 inside the case. Unplug power first. Open the front if the card cannot be retrieved easily. |
| Left | Ø4.1 | Ø1.8 nonconductive button tool aligned to the switch, about 31 deep. No external actuator is installed. |

The Raspberry Pi [small STEP](https://pip.raspberrypi.com/categories/892-raspberry-pi-5) provides the USB and Ethernet casings, microSD holder, button and two Ø3.1 cooler holes. The imported solids omit the micro-HDMI sockets, so their centres come from the [official board drawing](https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-008347-DS-1-raspberry-pi-5-mechanical-drawing.pdf). The [Active Cooler drawing](https://pip.raspberrypi.com/categories/993-raspberry-pi-active-cooler) supplies a 63.5 × 42.5 × 13.7 allowance. A nominal Ø3 cylinder on each clip axis clears the enclosure. The actual hooks, thermal interface, air path and connector mouldings require inspection. The grey block in the exploded image represents this allowance.

The [extraction check](access-sweep-check.json) projects the rigid meshes along the sleeve axis. The [power check](access-lead-check.json) samples the proposed Ø5 lead and leaves 1.463 mm to the shell. The closest hard clamp surface is 0.648 mm from the jacket before fitting the liner. Actual cable stiffness and the shared audio harness are outside those checks. The STEP and SolidCraft files contain 80 mechanical bodies including simplified hardware. The supplier models are available in a separate local assembly.

## Regenerate

Start in this folder with the [service build prerequisites](README.md#rebuild-and-inspect). Run `vendor.py` and `scene.py` first. The following commands create the ported assembly, test prints, checks and optional local reference.

```sh
python access.py
python port_check.py
python -c 'from sweep import sweep, CACHE; sweep(CACHE / "access", "access-sweep-check.json")'
solidcraft-cli run --in Nodie-B-access.step --save Nodie-B-access.sc
python reference.py --access
```

The final command writes `local/B-access-with-references.step` with the Waveshare display, Pi 5, amp, speaker and MEMS microphone. Use the Blender Python environment for these commands.

```sh
python clearance.py --access
python ../product.py B --access --samples 10 --width 1080
python ../product.py B --access --rear --samples 10 --width 1080
python ../product.py B --access --underside --width 1150 --samples 12
python ../product.py B --access --exploded --samples 9 --width 2260
python ../product.py B --access --studio --width 1600 --samples 14
python ../product.py B --access --studio --exploded --width 2600 --samples 12
```
