<!--
SPDX-License-Identifier: CC-BY-NC-SA-4.0
Copyright (c) 2026 Yash Mulgaonkar - https://github.com/yashmulgaonkar/FlightScnr_Pi
Commercial use is prohibited without separate permission.
-->

# Black screen after an update — recovery

**Symptom:** the Pi is powered (lights on) but the round screen stays black,
usually after an update that was interrupted by a power cut. An HDMI monitor
shows a normal text console.

**Cause:** `config.txt` on the boot partition was left empty. Without
`dtoverlay=vc4-kms-v3d` and the panel overlay there is no graphics driver, so
the desktop and the FlightScnr app cannot start. Fixed for future updates in
release 2026.12.11.3 and later: boot files are only rewritten when they
actually change, are written crash-safely with a validated backup, and a
blank/corrupt file is rebuilt automatically on the next install or update.

## Confirm it

On the Pi (SSH, or keyboard + HDMI monitor):

```bash
ls -la /boot/firmware/ | grep -i config
grep -v '^#' /boot/firmware/config.txt     # prints nothing if it is blank
ls /dev/dri/                               # "No such file" confirms it
```

## Fix A — you can reach a terminal (SSH or keyboard + HDMI)

```bash
curl -fsSL https://raw.githubusercontent.com/yashmulgaonkar/FlightScnr_Pi/main/scripts/repair-boot.sh -o repair-boot.sh
sudo bash repair-boot.sh --dry-run     # optional: preview, writes nothing
sudo bash repair-boot.sh
sudo reboot
```

The script only rebuilds files that are empty, comment-only or garbled; a
good `config.txt` is never touched (unless you pass `--force`, and then the old
one is kept as `config.txt.flightscnr.bak`). Pick your display if it is not the
original 4″ panel:

| Display | Option |
|---|---|
| Waveshare 4inch DSI LCD (C) — original | *(default)* or `--panel 4in` |
| Waveshare 4-DSI-TOUCH-C — newer | `--panel 4in-v2` |
| Waveshare 7″ 1080×1080 (HDMI) | `--panel 7in` (auto-detected if `/etc/flightscnr.env` says `DISPLAY_PROFILE=7in`) |
| Anything else | `--panel none`, then add your own lines |

After the screen is back, run **Update Now** in the portal (or
`curl -fsSL https://raw.githubusercontent.com/yashmulgaonkar/FlightScnr_Pi/main/scripts/repair-ota.sh | bash`).

## Fix B — no terminal, only the SD card

1. Power off, remove the SD card, insert it into a PC/Mac.
2. Open the small drive named **bootfs** (or **boot**) and open `config.txt`.
3. Replace its contents with the block below, then change the **last line** for
   your display (see the table under the block). Save as plain text, eject,
   and put the card back.

```ini
# FlightScnr recovery config
dtparam=audio=on
camera_auto_detect=1
display_auto_detect=1
auto_initramfs=1
dtoverlay=vc4-kms-v3d
max_framebuffers=2
disable_fw_kms_setup=1
arm_64bit=1
disable_overscan=1
arm_boost=1

[cm4]
otg_mode=1

[cm5]
dtoverlay=dwc2,dr_mode=host

[all]
disable_splash=1
dtoverlay=gpio-fan,gpiopin=14,temp=60000
dtoverlay=vc4-kms-dsi-waveshare-panel,4_0_inchC
```

| Display | Last line |
|---|---|
| 4inch DSI LCD (C) — original | `dtoverlay=vc4-kms-dsi-waveshare-panel,4_0_inchC` (as above) |
| 4-DSI-TOUCH-C — newer | `dtoverlay=vc4-kms-dsi-waveshare-panel-v2,4_0_inch_c` |
| 7″ 1080×1080 HDMI | delete it and add the five `hdmi_*` lines from the wiki's Software Setup page |

Keep only **one** panel line. If you run 32-bit Raspberry Pi OS, delete `arm_64bit=1`.

4. Also open `cmdline.txt`. It must be **one line** containing `root=PARTUUID=…`.
   If it is empty, ask for help — do not guess the PARTUUID.
5. Boot the Pi.

## Still black?

- `ls /dev/dri/` now exists but the panel is dark: power off completely and
  reseat the DSI ribbon cable.
- The service loops on "waiting for X": `cd ~/FlightScnr_Pi && sudo bash install-pi.sh`
  (switches the session to X11 and reboots).
- Open an issue with the output of the "Confirm it" commands and
  `/var/lib/flightscnr/update.log`.
