<p align="center">
  <a href="https://github.com/knowall-ai/nodie"><img src="renders/title.svg" width="740" alt="Nodie Orb"></a>
</p>

# Nodie Orb

Nodie Orb is a 3D-printed desk clock and voice assistant. The 4″ round touchscreen tilts back 5° on four keyed feet. In the standard build, a **Raspberry Pi 5** runs the [Nodie](https://github.com/knowall-ai/nodie) web client in kiosk mode and connects to a separate host for speech recognition and synthesis.

<p align="center">
  <a href="cad/solidcraft/fit/service/options/a/studio.png"><img src="cad/solidcraft/fit/service/options/a/studio.png" width="620" alt="Nodie Orb with the orange voice ring and curved port cover fitted"></a>
</p>

[Parts and suppliers](BOM.md) · [Print files](#print-nodie-orb) · [Build guide](BUILD.md) · [Software setup](INSTALLATION.md) · [STEP](cad/solidcraft/fit/service/options/a/Nodie-A.step) · [SolidCraft](cad/solidcraft/fit/service/options/a/Nodie-A.sc)

We recommend the Pi 5 for running Nodie. The same enclosure also accepts a [Waveshare ESP32-P4 display module](#esp32-p4-alternative) for firmware development.

## Inside Nodie Orb

**One enclosure fits the Pi 5 with or without the optional AI HAT+ 2.** Both Pi configurations use the same [12 printed parts](cad/solidcraft/fit/service/options/a/#print-option-a) with angled audio seals (Option A). The 720 × 720 display sits in a 140 mm face. The shell measures about 146 mm at its widest point and 104.3 mm deep, excluding the USB-C socket.

[![Exploded assembly with the optional AI HAT+ 2, display ribbon, power and audio wiring, four red foam seals and both sizes of brass insert](cad/solidcraft/fit/service/options/a/exploded.png)](cad/solidcraft/fit/service/options/a/exploded.png)

Follow **purple** from the rear USB-C socket to the Pi and **green** from the right-angle GPIO socket to the audio disconnect. **Blue** runs to the microphone, **yellow** to the amplifier and **orange** to the speaker. The **turquoise ribbon** and **red and white pair** connect the display. The exploded view stretches the leads for clarity and omits the PCIe ribbon and fan lead. [Audio wiring guide](cad/solidcraft/fit/service/AUDIO.md#connections-and-routing)

| Raspberry Pi 5 | Pi 5 with optional AI HAT+ 2 |
|---|---|
| [![Section through the speaker shelf and microphone wedge](cad/solidcraft/fit/service/options/a/cutaway.png)](cad/solidcraft/fit/service/options/a/cutaway.png) | [![Section through the HAT, Active Cooler and Pi with the internal power lead highlighted](cad/solidcraft/fit/service/options/a/hat.png)](cad/solidcraft/fit/service/options/a/hat.png) |
| The audio socket plugs directly into the Pi’s GPIO header. | The [HAT mounts above the Active Cooler](cad/solidcraft/fit/service/AUDIO.md#optional-ai-hat-2) on 16 mm spacers. |

The cutaways highlight the USB-C extension in orange. The pale edges show where the section cuts through solid plastic. [Check the GPIO socket clearance](cad/solidcraft/fit/service/options/a/socket.png).

### How the Pi powers the screen

<p align="center">
  <a href="cad/solidcraft/fit/service/options/a/display.png"><img src="cad/solidcraft/fit/service/options/a/display.png" width="530" alt="Rear of the Pi 5 display assembly with the shell removed. The turquoise ribbon loops round the board above the red and white GPIO power pair."></a>
</p>

One external USB-C supply powers the Pi. The display has [two internal connections](BOM.md#electronics).

- **Data** travels over the turquoise 22-pin DSI ribbon between the screen and the Pi’s CAM/DISP 1 socket.
- **Display power** comes from the GPIO socket. The drawing uses red for 5 V and white for ground. Check pin numbers and polarity on the actual harness.

The [ESP32-P4 alternative](#esp32-p4-alternative) integrates the screen and processor and skips both Pi leads. [Display cable CAD and fit checks](cad/solidcraft/fit/service/options/a/#pi-display-leads) · [Display setup](INSTALLATION.md#2-waveshare-4-dsi-touch-c-on-pi-5)

## Ports and power

| Side access | Speaker grille and feet |
|---|---|
| [![Curved cover removed to expose the USB-A and Ethernet ports](cad/solidcraft/fit/service/options/a/uncovered.png)](cad/solidcraft/fit/service/options/a/uncovered.png) | [![Circular grille between the four keyed feet](cad/solidcraft/fit/service/options/a/underside.png)](cad/solidcraft/fit/service/options/a/underside.png) |

Remove the two M2 × 6 mm screws and lift off the right cover to reach the four USB-A sockets and Ethernet. Install the microSD card before closing the case. The power button and micro-HDMI sockets are inside.

### How the USB-C power lead connects

Plug the power supply into the rear socket. The right-angle male plug on the internal extension stays connected to the Pi. Shut down the Pi before unplugging the supply.

| Standard · Pimoroni CAB0909, 25 cm | Optional fit test · YINGAYOU, 30 cm |
|---|---|
| [![Rear hatch included on Plate B](cad/solidcraft/fit/service/options/a/rear.png)](cad/solidcraft/fit/service/options/a/rear.png) | [![Alternative rear hatch with wider clamp slots](cad/solidcraft/fit/service/options/a/slotted/Rear.png)](cad/solidcraft/fit/service/options/a/slotted/Rear.png) |
| [![Two countersunk screws through the standard hatch into the socket flange](cad/solidcraft/fit/service/options/a/pimoroni.png)](cad/solidcraft/fit/service/options/a/pimoroni.png) | [![Two countersunk screws holding the adjustable internal clamps](cad/solidcraft/fit/service/options/a/slotted/Close.png)](cad/solidcraft/fit/service/options/a/slotted/Close.png) |
| **Included on Plate B.** Two M3 × 6 mm countersunk screws attach to the socket flange at 17–19 mm centres. [Test the fit](cad/solidcraft/fit/service/print/Power-test.stl) with your [Pimoroni lead](BOM.md#rear-usb-c-power). | **Separate hatch.** Two M3 × 8 mm countersunk screws engage M3 × 5 mm brass inserts in [sliding clamps](cad/solidcraft/fit/service/options/a/slotted/Inside.png). The 32–36 mm spacing applies to the clamps, independent of the cable’s screw holes. |

For the [Amazon extension](https://www.amazon.co.uk/dp/B0GF6GF366), try the [29-minute sample and clamps](cad/solidcraft/fit/service/options/a/slotted/Nodie-USB-fit.3mf) first. If it fits, swap the hatch on Plate B for the [slotted hatch](cad/solidcraft/fit/service/options/a/slotted/Option-A-slotted-hatch.stl) and reslice. Reuse both clamps. The longer cable needs a [different internal route](cad/solidcraft/fit/service/options/a/slotted/#assumptions-and-checks).

The socket mouths and cable paths are illustrative. Check full plug insertion in both orientations, screw seating, clearance around the fan and power under load with your hardware.

## Speaker and microphone

The 40 mm speaker fires down through a single 32 mm duct and 61 grille holes. The [four keyed feet](cad/solidcraft/fit/service/README.md#fit-the-four-feet) keep the grille clear, spaced 72 mm apart at the front and 64 mm at the rear. The small inlet at the top feeds the microphone. There’s no camera.

The audio assembly uses **four foam seals**. Two seal the driver and chamber. The other two sit in 0.4 mm recesses on the 3.5° duct seat and 8° microphone wedge. The display mounts without a gasket. [See the angled seats](cad/solidcraft/fit/service/options/a/detail.png) · [Cut the foam rings](cad/solidcraft/fit/service/options/a/foam.svg) · [Fit the seals](cad/solidcraft/fit/service/options/a/#fit-and-assembly)

## Print Nodie Orb

Open each 3MF as a project in PrusaSlicer. The two plates use **Prusament PETG Carbon Fiber** on an **Original Prusa i3 MK3S+ with a 0.4 mm hardened steel nozzle**. Keep the saved positions and print by layer. Only the sleeve needs supports.

| [Plate A · Download 3MF](cad/solidcraft/fit/service/options/a/print/Nodie-Orb-Plate-A.3mf) | [Plate B · Download 3MF](cad/solidcraft/fit/service/options/a/print/Nodie-Orb-Plate-B.3mf) |
|---|---|
| [![Sleeve, clamp and four spacers on the bed](cad/solidcraft/fit/service/options/a/plate-A.png)](cad/solidcraft/fit/service/options/a/plate-A.png) | [![Fascia, hatch, chamber, cover, saddle, wedge and four feet laid flat](cad/solidcraft/fit/service/options/a/plate-B.png)](cad/solidcraft/fit/service/options/a/plate-B.png) |
| Sleeve, display clamp and four ESP32-P4 spacers | Fascia, Pimoroni hatch, speaker chamber, port cover, mic saddle, mic wedge and four feet |
| 14 h 10 min · 192.78 g | 9 h 20 min · 125.71 g |

**Both plates together take an estimated 23 h 31 min and 318.49 g.** The same two projects serve both builds. For the Pi 5, set aside the four 3.30 mm spacers printed inside the clamp. This excludes fit samples and the optional USB-C hatch. The previews show the project meshes and positions before slicing. [Print settings](cad/solidcraft/fit/service/options/a/#print-option-a) · [Fit samples](BUILD.md#assembly-order)

Fit [12 M2 × 3 mm and 14 M3 × 5 mm brass inserts](cad/solidcraft/fit/service/options/a/#heat-set-insert-access) before installing electronics. Check [iron access](cad/solidcraft/fit/service/options/a/insert-access.png) with the tool cold. Verify the hardware fit, seal compression, cooling and audio on the physical build.

[CAD sources and checks](cad/README.md) · [How the views were made](renders/README.md) · [Audio check](scripts/audio_check.py)

## ESP32-P4 alternative

The [Waveshare ESP32-P4-WIFI6-Touch-LCD-4C](https://docs.waveshare.com/ESP32-P4-WIFI6-Touch-LCD-XC) combines the processor and 4″ round touchscreen. It replaces the Pi and its DSI display. The shell, front bezel, display clamp and rear audio assembly stay the same.

Use the same [two print plates](#print-nodie-orb). Fit the four 3.30 mm spacers between the P4 display posts and the clamp with M4 × 10 mm screws. The module includes its own LCD connection.

**The P4 option covers mechanical fit.** It needs a different audio lead and native firmware. Choose the Pi 5 for kiosk mode or the optional AI HAT+ 2. Physical fit and operation still need testing.

[P4 parts and assembly](cad/solidcraft/fit/service/options/a/P4.md) · [Mounting diagram](cad/solidcraft/fit/service/options/a/mount.png) · [P4 STEP](cad/solidcraft/fit/service/options/a/Nodie-A-P4.step) · [P4 SolidCraft](cad/solidcraft/fit/service/options/a/Nodie-A-P4.sc)

## Contributing and security

[Contribution guide](CONTRIBUTING.md) · [Security and microphone privacy](SECURITY.md)

## Licence

**[MIT](LICENSE)** © 2026 Ben Weeks.

## Credits

Part of the KnowAll **Nodie** project. The screen portrait comes from concept artwork. The enclosure views are rendered from CAD. Nodie's likeness © KnowAll AI.
