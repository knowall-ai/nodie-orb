# B · Discrete audio

The speaker points down and the microphone points up. The amplifier takes I²S from the Pi GPIO header. One USB-A port is needed for the microphone. All dimensions below are in millimetres.

| Part | Mechanical basis | Model |
|---|---|---|
| [Adafruit 3968](https://www.adafruit.com/product/3968), 4 Ω speaker | The linked [H-23071740-02 drawing, page 4](https://cdn-shop.adafruit.com/product-files/3968/H-23071740-02.pdf#page=4) gives Ø40 ±0.2 and height 21 ±0.5. The shop summary still says 20 high. | Copper cylinder at X4, Y70, maximum Ø40.2 × 21.5. Face at Z−33. |
| [Adafruit 3006](https://www.adafruit.com/product/3006), MAX98357A | 19.4 × 17.8 × 3 nominal. Current units include a terminal block. | Blue board on its own rear shelf. An additional 20 × 18 × 11 block reserves overhead space for terminals and leads. |
| [Adafruit 3367](https://www.adafruit.com/product/3367), mini USB microphone | 22.2 × 18.3 × 7 overall. | Amber block beneath a Ø4 top opening at X0, Y61. A 20 × 14 × 24 block below reserves space for a short USB extension socket. |

## Fit and acoustic checks

The 2.5 thick baffle and 2 thick amplifier shelf meet the flat rear wall at Y91 for bonding. The baffle carries a Ø34 bore aligned with the lower shell opening. The short tube stops at Z−53, leaving a gap to the curved shell. A compliant skirt could close that gap after a trial fit. Two rear feet straddle the outlet to support both sides of the speaker. Each has 30 mm lateral offset from the outlet, giving at least 0.5 mm clearance even in plan with a 12.5 mm radius foot. Keep the outlet clear of the foot mount.

The driver reaches Y90.1, leaving 0.9 to the flat rear wall. At the rear baffle corner the radial clearance is 45 − √(26² + 35.5²) ≈ 1.0. The mic top at Z62 leaves 5 to the inside of the shell along the inlet axis. These are nominal dimensions before print and assembly tolerances.

This layout assumes the current round driver. Confirm its rim and moving surround against the aperture before bonding. Measure solder-tab protrusion, terminal height, the microphone inlet position and the actual extension plug. The allowances represent local space only. Route the USB lead, I²S wires and speaker pair on a physical prototype, check the bends and add strain relief. A microphone clip and acoustic seal, driver retention, vibration isolation and a tuned rear chamber remain open. Test pickup with the fan running and evaluate echo cancellation during simultaneous playback and speech.
