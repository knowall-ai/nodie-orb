# Set up Nodie Orb

Configure the Raspberry Pi 5 to open Nodie full-screen at startup. Test the round display and audio before you close the enclosure. This setup uses a separate host for voice services, with or without the optional AI HAT+ 2.

[Build guide](BUILD.md) · [Parts list](BOM.md) · [Audio wiring](cad/solidcraft/fit/service/AUDIO.md)

Insert the microSD before fitting the front assembly. The panel on the right exposes only USB-A and Ethernet. Set up SSH and networking in Raspberry Pi Imager before closing the case.

The [ESP32-P4 alternative](cad/solidcraft/fit/service/options/a/P4.md) needs its own firmware. These Linux instructions apply only to the Pi.

## 1. Flash Raspberry Pi OS
1. Install **Raspberry Pi OS Desktop (64-bit, Trixie or Bookworm)** with Raspberry Pi Imager.
2. Set the hostname to `nodie-orb` in Imager. Configure your user, Wi-Fi and locale, then enable SSH.
3. Boot the Pi and update its packages.
   ```bash
   sudo apt update && sudo apt full-upgrade -y
   sudo reboot
   ```

## 2. Waveshare 4-DSI-TOUCH-C on Pi 5

Power down and unplug the Pi before changing cables. Use the [Waveshare Pi 5 connection diagram](https://www.waveshare.com/wiki/4-DSI-TOUCH-C) to orient the 22-pin opposite-contact ribbon. Use CAM/DISP 1 for the example below. Connect the display power harness to 5 V and ground. Check the physical pin numbers first with `pinout`. Reserve separate supply connections for the amplifier and microphone.

On a matching current image, check that the following settings appear once under the active section of `/boot/firmware/config.txt`. For CAM/DISP 0 append `,dsi0` to the panel line. Check the installed overlay files before editing.

```ini
dtoverlay=vc4-kms-v3d
dtoverlay=vc4-kms-dsi-waveshare-panel-v2,4_0_inch_c
```

Reboot and verify the full 720 × 720 image, touch position and backlight before fastening the display.

## 3. Audio bench test

Test while the electronics are accessible. The amplifier and microphone connect over I²S, leaving [all four USB-A ports](cad/solidcraft/fit/service/ACCESS.md) free.

See the [exploded audio harness](renders/Nodie-audio-exploded.png) and [fit limits](cad/solidcraft/fit/service/AUDIO.md). The eight conductors at the inline disconnect carry two supplies, two grounds, two clocks and two data signals. Split both clocks on the hatch side. Tie SEL to microphone ground at the board. A full-width GPIO socket must also break out display power and ground on the Pi side.

Use [Adafruit’s amp wiring](https://learn.adafruit.com/adafruit-max98357-i2s-class-d-mono-amp/raspberry-pi-wiring), [mic wiring](https://learn.adafruit.com/adafruit-i2s-mems-microphone-breakout/raspberry-pi-wiring-test) and [6049 pin labels](https://learn.adafruit.com/adafruit-i2s-mems-microphone-breakout/pinouts). The microphone and amplifier share both clocks. Keep their data signals separate.

| Pi 5 physical pin | Signal | Adafruit 3006 | Adafruit 6049 |
|---|---|---|---|
| 4 | 5 V | VIN | — |
| 1 | 3.3 V | — | 3V |
| 9 and 14 | Ground | GND to 9 | GND and SEL to 14 for left channel |
| 12 | GPIO18 | BCLK | BCLK |
| 35 | GPIO19 | LRCLK | LRCL / WS |
| 38 | GPIO20 input | — | DOUT |
| 40 | GPIO21 output | DIN | — |

Use the other 5 V pin (2) and a ground such as 6 for the display, subject to its supplied harness. Keep the shared clock wires short and secure both branches. Connect the speaker across the two amplifier outputs. Keep both speaker leads separate from ground.

Start with the single overlay below as in Adafruit's microphone guide. Confirm it exists in the [Pi overlay list](https://github.com/raspberrypi/firmware/blob/master/boot/overlays/README) and the installed image. Verify simultaneous playback and capture on the Pi with the live check below.

```ini
dtoverlay=googlevoicehat-soundcard
```

Use only one I²S soundcard overlay. Reboot and inspect both ALSA lists with `aplay -l` and `arecord -l` (from `alsa-utils`). Check device numbers after each hardware change.

Run [the audio check](scripts/audio_check.py) from the hardware repository. If you already have a checkout, open its root directory. Otherwise, run the following on the Pi.

```sh
cd ~
git clone https://github.com/knowall-ai/nodie-orb.git
cd nodie-orb
```

Replace the example numbers with the actual playback and capture card numbers. The live check emits two brief low-level tones while recording three seconds locally in memory. It saves no audio. Run it in a quiet space with the mic near the speaker.

```sh
python3 scripts/audio_check.py --self-test
# Shared I²S card, example card 2
python3 scripts/audio_check.py --playback plughw:2,0
```

Expect both tones in order on at least one channel. A synthetic pass checks the detector only. A live pass checks the signal path, leaving acoustic feedback, gain, echo cancellation and continuous operation to be tested separately. If the soundcard is busy, close audio applications and check the selected device with `wpctl status`. If capture or playback is absent from the ALSA lists, resolve the driver issue before assembly.

## 4. Node.js + the Nodie web client
```bash
# Node.js 22 or later
cd ~
git clone https://github.com/knowall-ai/nodie.git
cd nodie
npm ci
cp .env.example .env
```
For an Unmute server on your trusted network, edit the existing entries in `.env`. Replace every occurrence of `black-panther` with your server’s hostname or IP address. The browser reads `UNMUTE_BACKEND_URL` directly. Leaving it at `localhost` sends requests to the Pi. Set `VOICE_MODEL` and `LLM_MODEL` to the names configured on your server.

```ini
ASSISTANT_NAME=Nodie
VOICE_MODE=unmute
UNMUTE_BACKEND_HOST=black-panther
UNMUTE_BACKEND_PORT=8767
UNMUTE_BACKEND_URL=ws://black-panther:8767
UNMUTE_BACKEND_HTTP=http://black-panther:8767
AVATAR_ENABLED=true
```

Start the client and open `http://127.0.0.1:8095` in Chromium on the Pi. Use the microphone control to enable audio and grant microphone access when prompted. Check that you can hear a reply before setting up the kiosk.

```bash
npm run web                          # serves http://127.0.0.1:8095
```

## 5. Kiosk autostart
Use your desktop’s autostart settings or a `systemd --user` service to launch Nodie at login.

1. Start `npm run web` in the `nodie` directory.
2. Once the client responds on port 8095, launch Chromium in kiosk mode.
   ```bash
   chromium-browser --kiosk --noerrdialogs --disable-infobars \
     --app=http://127.0.0.1:8095
   ```

Hide the idle cursor and disable screen blanking in your desktop settings so the display stays lit.

## 6. First run & checks
- Restart the Pi and check that Nodie fills the round screen. The idle screen depends on the client version.
- Test touch input, speaker output and microphone pickup.
- Enable the microphone in the web client, ask Nodie a question and listen for a reply.

## Updating
```bash
cd ~/nodie && git pull && npm ci     # restart the kiosk service afterwards
sudo apt update && sudo apt full-upgrade -y
```

## Troubleshooting
| Symptom | Likely cause |
|---|---|
| Blank/garbled screen | wrong DSI overlay or not using the Pi 5 DSI cable |
| No touch | SDA/SCL jumpers, or I2C disabled |
| No / quiet audio | wrong default input or output device. Check `alsamixer` |
| She doesn't respond | Check the microphone control, Chromium permission, `UNMUTE_BACKEND_URL` and server availability |
| Pi throttles / reboots | Active Cooler not fitted, or rear vents blocked |
