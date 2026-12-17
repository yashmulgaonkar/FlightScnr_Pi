<!--
SPDX-License-Identifier: CC-BY-NC-SA-4.0
Copyright (c) 2026 Yash Mulgaonkar - https://github.com/yashmulgaonkar/FlightScnr_Pi
Commercial use is prohibited without separate permission.
-->

# Black screen after an update — recovery

Same steps as [Troubleshooting topic 16](https://github.com/yashmulgaonkar/FlightScnr_Pi/wiki/Troubleshooting) on the wiki.

## Symptom

The Pi is powered and boots (an HDMI monitor shows a text console), but the round panel stays black. `flightscnr.service` loops on "activating (start-pre)" waiting for X, and `/dev/dri/` does not exist.

## Cause

Power was lost during or shortly after an update, before the rewritten `/boot/firmware/config.txt` reached the SD card, leaving it empty. Without `dtoverlay=vc4-kms-v3d` and the panel overlay there is no graphics driver, so X and the app never start. On builds before **2026.12.11.5** the web portal runs inside the app, so it is down too and **Update Now** cannot fix it. Fixed in **2026.12.11.3** and later: the installer only rewrites boot files when they change, writes them crash-safely with a backup, and repairs a blank one on the next install or update. From **2026.12.11.5** the portal runs as its own service (`flightscnr-portal`) and stays reachable even when the screen is black, and a blank `config.txt` that has a backup is restored automatically at boot (the Pi reboots once by itself; see `/var/lib/flightscnr/bootcheck.log`). If there is no backup (for example, the device broke before updating to 2026.12.11.3), use the fixes below.

## Confirm it

```bash
grep -v '^#' /boot/firmware/config.txt   # prints nothing if blank
ls /dev/dri/                             # "No such file" = no graphics driver
```

## Fix A: you have a terminal (SSH, or keyboard + HDMI monitor)

Copy the whole block for **your** screen and paste it into the terminal. Nothing needs editing. Enter your password if asked; the Pi reboots by itself when it is done. If it prints **Repair INCOMPLETE**, it stops without rebooting. Copy the messages into an issue.

Round 4" display (the standard FlightScnr build):

```bash
curl -fsSL https://raw.githubusercontent.com/yashmulgaonkar/FlightScnr_Pi/main/scripts/repair-boot.sh -o repair-boot.sh &&
sudo bash repair-boot.sh --panel 4in &&
sudo reboot
```

7" HDMI panel:

```bash
curl -fsSL https://raw.githubusercontent.com/yashmulgaonkar/FlightScnr_Pi/main/scripts/repair-boot.sh -o repair-boot.sh &&
sudo bash repair-boot.sh --panel 7in &&
sudo reboot
```

Newer round 4" display (Waveshare **4-DSI-TOUCH-C**; its separate power cable must also be connected):

```bash
curl -fsSL https://raw.githubusercontent.com/yashmulgaonkar/FlightScnr_Pi/main/scripts/repair-boot.sh -o repair-boot.sh &&
sudo bash repair-boot.sh --panel 4in-v2 &&
sudo reboot
```

Optional: to only *see* what would change (writes nothing, no reboot):

```bash
curl -fsSL https://raw.githubusercontent.com/yashmulgaonkar/FlightScnr_Pi/main/scripts/repair-boot.sh -o repair-boot.sh &&
sudo bash repair-boot.sh --dry-run
```

After the Pi has rebooted and the screen is back, run **Update Now** in the portal (or `curl -fsSL https://raw.githubusercontent.com/yashmulgaonkar/FlightScnr_Pi/main/scripts/repair-ota.sh | bash`).

## Fix B: SD card only

Put the card in a PC/Mac and open `config.txt` on the **bootfs** drive (Notepad / TextEdit is fine). Select everything in it, delete it, paste in the whole block for **your** screen, save, then put the card back in the Pi.

Round 4" display (the standard FlightScnr build):

```ini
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
disable_splash=1
[cm4]
otg_mode=1
[cm5]
dtoverlay=dwc2,dr_mode=host
[all]
dtoverlay=vc4-kms-dsi-waveshare-panel,4_0_inchC
dtoverlay=gpio-fan,gpiopin=14,temp=60000
```

7" HDMI panel:

```ini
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
disable_splash=1
[cm4]
otg_mode=1
[cm5]
dtoverlay=dwc2,dr_mode=host
[all]
dtoverlay=gpio-fan,gpiopin=14,temp=60000
hdmi_force_hotplug=1
hdmi_group=2
hdmi_mode=87
hdmi_pixel_freq_limit=200000000
hdmi_timings=1080 0 80 20 80 1080 0 10 10 14 0 0 0 60 0 84210000 0
```

Newer round 4" display (Waveshare **4-DSI-TOUCH-C**; its separate power cable must also be connected):

```ini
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
disable_splash=1
[cm4]
otg_mode=1
[cm5]
dtoverlay=dwc2,dr_mode=host
[all]
dtoverlay=vc4-kms-dsi-waveshare-panel-v2,4_0_inch_c
dtoverlay=gpio-fan,gpiopin=14,temp=60000
```

`cmdline.txt` must be a single line containing `root=PARTUUID=…`; if it is empty, open an issue rather than guessing.

## Still black after the fix?

- `/dev/dri/` exists but the panel is dark: power off fully and reseat the DSI ribbon (and check the overlay matches your panel: [Troubleshooting topic 5](https://github.com/yashmulgaonkar/FlightScnr_Pi/wiki/Troubleshooting)).
- `/dev/dri/` exists but `flightscnr.service` still waits for X: run `cd ~/FlightScnr_Pi && sudo bash install-pi.sh` (switches the desktop to X11 and reboots).

Still stuck? Open an issue at https://github.com/yashmulgaonkar/FlightScnr_Pi/issues with the output of the "Confirm it" commands and `/var/lib/flightscnr/update.log`.
