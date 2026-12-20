# PoE Speaker firmware

ESPHome firmware for the PoE+ ESP32-S3 stereo speaker (Rev A base board with an
ESP32-S3 DevKitC-1 N16R8). Ethernet (W5500) with Wi-Fi as a fallback, TAS5805M
amp, Sendspin player for Music Assistant.

- **Install page:** https://ramapge123.github.io/poe-speaker-firmware/ (first flash over USB)
- **Config:** [`firmware/poe-speaker.yaml`](firmware/poe-speaker.yaml)

## How updates work

The board checks `firmware/manifest.json` on this repo's GitHub Pages every 6 hours.
When the version there is newer than the one it runs, Home Assistant shows a
firmware update for it. Installing downloads `poe-speaker.ota.bin` over HTTPS and
checks its MD5 before rebooting.

## Releasing

1. Change `firmware/poe-speaker.yaml` and bump `esphome.project.version` (e.g. `0.4.2`).
2. Commit and push to `main`.

That's it. The **Publish firmware** workflow sees a version with no release yet,
compiles the firmware, updates the Pages site the boards check, and creates the
GitHub release `v<version>` with the binaries and release notes. Boards offer the
update within 6 hours.

- Pushes that don't change the version (or don't touch `firmware/`) build nothing.
- **Run workflow** in the Actions tab forces a rebuild of the current version and
  refreshes its release (boards only update when the version number goes up).

## One-time GitHub setup

- The repo must be **public** (GitHub Pages on a free account, and the boards download without logging in).
- Settings → Pages → Source: **GitHub Actions**.

## Notes for testers

- Power: PoE+ (802.3at) on the network port, or 24 V on the barrel jack.
- Network: Ethernet is used whenever it has a link. With no Ethernet link for
  30 s (for example on the barrel jack with no network cable), Wi-Fi turns on.
  The first time, the board opens a **PoE Speaker Setup** hotspot: join it and
  choose your Wi-Fi on the page that opens (or set it over USB with Improv at
  https://web.esphome.io). When Ethernet comes back, Wi-Fi turns off again. The
  "Wi-Fi fallback when Ethernet is down" switch in Home Assistant turns this off.
- Each board names itself `poe-speaker-xxxxxx` from its MAC address.
- Home Assistant sets the API encryption key when you add the board.
- Some cheap PoE switches don't power the board (detection issue under investigation). Branded 802.3at switches and injectors work.
