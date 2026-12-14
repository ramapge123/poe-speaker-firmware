"""Collect the ESPHome build output into a GitHub Pages site folder.

Usage: python tools/make_manifest.py <yaml> <site_dir> <version> <release_url>

Writes <site_dir>/firmware/:
  poe-speaker.factory.bin  full image for the first flash over USB (ESP Web Tools)
  poe-speaker.ota.bin      app image for over-the-air updates
  manifest.json            read by ESP Web Tools and by the board's update check
"""
import hashlib
import json
import pathlib
import shutil
import sys

yaml_path, site_dir, version, release_url = sys.argv[1:5]
build_root = pathlib.Path(yaml_path).parent / ".esphome" / "build"


def find(name: str) -> pathlib.Path:
    hits = sorted(build_root.rglob(name), key=lambda p: p.stat().st_mtime, reverse=True)
    if not hits:
        sys.exit(f"{name} not found under {build_root}")
    return hits[0]


out = pathlib.Path(site_dir) / "firmware"
out.mkdir(parents=True, exist_ok=True)
factory = out / "poe-speaker.factory.bin"
ota = out / "poe-speaker.ota.bin"
shutil.copy(find("firmware.factory.bin"), factory)
shutil.copy(find("firmware.ota.bin"), ota)

manifest = {
    "name": "PoE Speaker",
    "version": version,
    "home_assistant_domain": "esphome",
    "new_install_prompt_erase": True,
    "builds": [
        {
            "chipFamily": "ESP32-S3",
            "parts": [{"path": factory.name, "offset": 0}],
            "ota": {
                "path": ota.name,
                "md5": hashlib.md5(ota.read_bytes()).hexdigest(),
                "summary": f"PoE Speaker firmware {version}",
                "release_url": release_url,
            },
        }
    ],
}
(out / "manifest.json").write_text(json.dumps(manifest, indent=2))
print(json.dumps(manifest, indent=2))
