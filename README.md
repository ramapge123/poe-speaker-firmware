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

1. Change `firmware/poe-speaker.yaml` and bump `esphome.project.version` (e.g. `0.3.1`).
2. Commit, then tag and push: `git tag v0.3.1 && git push origin main v0.3.1`.
3. The **Publish firmware** workflow compiles it, makes a GitHub release with the
   binaries, and updates the Pages site. Boards see it within 6 hours.

The tag must match the version in the YAML or the workflow stops.

## One-time GitHub setup

- The repo must be **public** (GitHub Pages on a free account, and the boards download without logging in).
- Settings → Pages → Source: **GitHub Actions**.

## Notes for testers

- Needs Ethernet: PoE+ (802.3at) or 24 V on the barrel jack.
- Each board names itself `poe-speaker-xxxxxx` from its MAC address.
- Home Assistant sets the API encryption key when you add the board.
- Some cheap PoE switches don't power the board (detection issue under investigation). Branded 802.3at switches and injectors work.
