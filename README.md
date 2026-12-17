# PoE Speaker firmware

ESPHome firmware for the PoE+ ESP32-S3 stereo speaker (Rev A base board with an
ESP32-S3 DevKitC-1 N16R8). Wired Ethernet only (W5500), TAS5805M amp, Sendspin
player for Music Assistant.

- **Install page:** https://ramapge123.github.io/poe-speaker-firmware/ (first flash over USB)
- **Config:** [`firmware/poe-speaker.yaml`](firmware/poe-speaker.yaml)

## How updates work

The board checks `firmware/manifest.json` on this repo's GitHub Pages every 6 hours.
When the version there is newer than the one it runs, Home Assistant shows a
firmware update for it. Installing downloads `poe-speaker.ota.bin` over HTTPS and
checks its MD5 before rebooting.

## Releasing

1. Change `firmware/poe-speaker.yaml` and bump `esphome.project.version` (e.g. `0.4.1`).
2. Commit and push to `main`.
3. Actions → **Publish firmware** → **Run workflow** (or push a matching tag `v0.4.1`).

The workflow compiles the firmware, updates the Pages site the boards check, and
creates the GitHub release `v<version>` with the binaries and release notes.
Running it again without bumping the version just replaces that release's files;
boards only offer an update when the version number goes up.

## One-time GitHub setup

- The repo must be **public** (GitHub Pages on a free account, and the boards download without logging in).
- Settings → Pages → Source: **GitHub Actions**.

## Notes for testers

- Needs Ethernet: PoE+ (802.3at) or 24 V on the barrel jack.
- Each board names itself `poe-speaker-xxxxxx` from its MAC address.
- Home Assistant sets the API encryption key when you add the board.
- Some cheap PoE switches don't power the board (detection issue under investigation). Branded 802.3at switches and injectors work.
