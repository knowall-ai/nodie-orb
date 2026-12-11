# Nodie Clock-Orb — Software Installation

Setting up the Raspberry Pi 5 so the orb boots straight into the Nodie web client, with the round
display, audio, and optional camera working. For the **physical** build (printing & assembly) see
**[BUILD.md](BUILD.md)**; for parts see **[BOM.md](BOM.md)**.

> Assumes a Pi 5 with the 4″ DSI Round display, a speaker + mic (or a USB speakerphone), and —
> optionally — a Pi Camera Module 3. The backend voice services already run on **Black Panther**.

## 1. Flash Raspberry Pi OS
1. Install **Raspberry Pi OS (64-bit, Bookworm)** with Raspberry Pi Imager.
2. In Imager's settings, preset: hostname `nodie-orb`, your user, Wi-Fi, locale, and enable SSH.
3. Boot, then update:
   ```bash
   sudo apt update && sudo apt full-upgrade -y
   sudo reboot
   ```

## 2. Display — Waveshare 4″ DSI Round
1. With the Pi powered off, connect the display's **DSI FFC** (via the **Pi 5 DSI cable**) and the
   4 power/touch jumpers (5V, GND, SDA, SCL) to the 40-pin header.
2. Add Waveshare's overlay for this panel to `/boot/firmware/config.txt` (follow Waveshare's
   current Pi 5 wiki instructions for the 4inch DSI LCD (C)), then reboot.
3. Confirm the round image shows and **touch** responds. Enable I2C if touch is dead:
   ```bash
   sudo raspi-config   # Interface Options → I2C → enable
   ```

## 3. Audio
**USB speakerphone (Route A):** plug in, then make it the default:
```bash
pactl list short sinks ; pactl list short sources   # find the device names
# set defaults via raspi-config, wpctl, or ~/.asoundrc
```
**Discrete speaker + mic (Route B):** connect the speaker to the Picade Max USB Audio (or Audio Amp
SHIM), plug in the USB sound card and USB mic, then set them as default sink/source as above.

Test:
```bash
speaker-test -c2 -twav         # output
arecord -d3 t.wav && aplay t.wav   # input
alsamixer                      # levels, if quiet
```

## 4. Optional camera — Pi Camera Module 3
1. Power off; connect the camera to the Pi 5 **CSI** port using the **Pi 5 camera cable**
   (cameras ship with the older 15-pin cable — the Pi 5 needs the 22-pin one).
2. Boot and verify:
   ```bash
   rpicam-hello --list-cameras     # should list the IMX708 (Camera Module 3)
   rpicam-hello -t 2000            # 2s preview
   ```
3. Face recognition is handled by the Nodie stack (prefer on-device processing — see
   [SECURITY.md](SECURITY.md)). Leave this section out entirely if you're not fitting a camera.

## 5. Node.js + the Nodie web client
```bash
# Node 22+ (via nvm or NodeSource)
git clone https://github.com/knowall-ai/nodie.git
cd nodie
npm ci
cp .env.example .env
```
Edit `.env` to point at Black Panther:
```ini
ASSISTANT_NAME=Nodie
VOICE_MODE=realtime                 # Unmute realtime backend on Black Panther
UNMUTE_BACKEND_HOST=black-panther   # hostname/IP of Black Panther on your LAN
UNMUTE_BACKEND_PORT=8767
AVATAR_ENABLED=true
```
Run and open it:
```bash
npm run web                          # serves http://127.0.0.1:8095
```

## 6. Kiosk autostart
Launch Chromium full-screen on boot, pointed at the local client. A simple user-level approach
(`~/.config/wayfire.ini` autostart, or a `systemd --user` service) that:
1. starts the web server (`npm run web`) in the background, then
2. opens the kiosk once it's up:
   ```bash
   chromium-browser --kiosk --noerrdialogs --disable-infobars \
     --app=http://127.0.0.1:8095
   ```
Also: hide the cursor (`unclutter -idle 0.5`) and disable screen blanking (`xset s off` /
`wlr-randr`), so the clock face stays lit.

## 7. First run & checks
- Powers up into the client on the round screen.
- Display + touch OK; audio **out** (she speaks) and **in** (she hears); camera lists (if fitted).
- She connects to Black Panther and responds when you say *"Nodie…"*.

## Updating
```bash
cd nodie && git pull && npm ci     # restart the kiosk service afterwards
sudo apt update && sudo apt full-upgrade -y
```

## Troubleshooting
| Symptom | Likely cause |
|---|---|
| Blank/garbled screen | wrong DSI overlay or not using the Pi 5 DSI cable |
| No touch | SDA/SCL jumpers, or I2C disabled |
| Camera not listed | 15-pin cable instead of the Pi 5 22-pin camera cable; reseat FFC |
| No / quiet audio | wrong default sink/source; check `alsamixer` |
| She doesn't respond | `UNMUTE_BACKEND_HOST` wrong, Black Panther down, or LAN/firewall |
| Pi throttles / reboots | Active Cooler not fitted, or rear vents blocked |
