#!/usr/bin/env bash
# Rasterises the SVG masters: PNGs, favicon.ico, the macOS .icns files and the web icon set.
# Needs rsvg-convert (brew install librsvg), python3, and iconutil (macOS).
set -euo pipefail
cd "$(dirname "$0")/.."
png() { rsvg-convert -w "$2" -h "$3" "$1" -o "$4"; }

mkdir -p png
for f in logo/walkie-symbol logo/walkie-symbol-black logo/walkie-symbol-white; do
  for s in 512 1024; do png "$f.svg" $s $s "png/$(basename "$f")-$s.png"; done
done
for f in logo/walkie-horizontal logo/walkie-horizontal-black logo/walkie-horizontal-white logo/walkie-horizontal-reversed \
         logo/walkie-stacked logo/walkie-stacked-black logo/walkie-stacked-white logo/walkie-stacked-reversed \
         logo/walkie-wordmark logo/walkie-wordmark-white; do
  rsvg-convert -w 1200 "$f.svg" -o "png/$(basename "$f")-1200.png"
done

# macOS .icns: the small cut for 16/32 px, the full drawing from 64 px up
icns() {  # name full small
  local set; set="$(mktemp -d)/$1.iconset"; mkdir -p "$set"
  for s in 16 32 128 256 512; do
    local src="$2"; [ $s -le 32 ] && src="$3"
    png "$src" $s $s "$set/icon_${s}x${s}.png"
    local d=$((s * 2)); local src2="$2"; [ $d -le 32 ] && src2="$3"
    png "$src2" $d $d "$set/icon_${s}x${s}@2x.png"
  done
  iconutil -c icns "$set" -o "$4"
}
icns walkie app/walkie-app-icon.svg app/walkie-app-icon-small.svg app/walkie.icns
icns walkie-engine engine/walkie-engine-icon.svg engine/walkie-engine-icon-small.svg engine/walkie-engine.icns
for s in 512 1024; do
  png app/walkie-app-icon.svg $s $s "app/walkie-app-icon-$s.png"
  png engine/walkie-engine-icon.svg $s $s "engine/walkie-engine-icon-$s.png"
done

# web
for s in 16 32 48; do png web/favicon.svg $s $s "web/favicon-$s.png"; done
python3 - <<'PY'
import struct, pathlib
web = pathlib.Path("web"); imgs = [(s, (web / f"favicon-{s}.png").read_bytes()) for s in (16, 32, 48)]
head = struct.pack("<HHH", 0, 1, len(imgs)); off = 6 + 16 * len(imgs); dirs = b""; data = b""
for s, b in imgs:
    dirs += struct.pack("<BBBBHHII", s % 256, s % 256, 0, 0, 1, 32, len(b), off + len(data)); data += b
(web / "favicon.ico").write_bytes(head + dirs + data)
PY
png web/icon.svg 180 180 web/apple-touch-icon.png
png web/icon.svg 192 192 web/icon-192.png
png web/icon.svg 512 512 web/icon-512.png
png web/icon-maskable.svg 512 512 web/icon-maskable-512.png
echo "exported to $(pwd)"
