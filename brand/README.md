# walkie logo

<img src="logo/walkie-horizontal.svg" alt="walkie" height="64">

**The idea:** a walkie frame. The **w** is on screen, and under it a line of caption text turns into voice: text-to-speech at a glance. The frame is the video; on a macOS app tile, the tile becomes the frame.

The w is LINE Seed Sans TH ExtraBold. The voice bars share its weight and its soft corners (radius 0.18 × bar width).

## Files

| Use | File |
|---|---|
| Logo, on light backgrounds | `logo/walkie-horizontal.svg` |
| Logo, on dark backgrounds | `logo/walkie-horizontal-reversed.svg` (orange symbol) or `-white.svg` |
| Logo, one colour | `logo/walkie-horizontal-black.svg`, `-white.svg` |
| Stacked (narrow spaces) | `logo/walkie-stacked.svg` and the same variants |
| Symbol only | `logo/walkie-symbol.svg`, `-black.svg`, `-white.svg` |
| Symbol, 32 px and smaller | `logo/walkie-symbol-small.svg` (bigger w, a dash and two bars) |
| Wordmark only | `logo/walkie-wordmark.svg`, `-white.svg` |
| Mac app icon | `app/walkie.icns`; `app/walkie-app-icon.svg` (master); `app/layers/foreground.svg` for Icon Composer, on a `#ff4f00` background |
| Engine icon (Homebrew, GitHub, docs, CLI) | `engine/walkie-engine.icns`, `engine/walkie-engine-icon.svg` |
| Web | `web/favicon.ico`, `web/favicon.svg`, `web/apple-touch-icon.png`, `web/icon-*.png`, `web/site.webmanifest` |
| PNGs | `png/` (symbols at 512 and 1024, lockups 1200 wide) |
| Presentation | `board/walkie-board.html`, `board/slides/*.png` |

```html
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
```

## The two icons

| Mac app | Engine |
|---|---|
| <img src="app/walkie-app-icon.svg" width="128"> | <img src="engine/walkie-engine-icon.svg" width="128"> |
| Signal orange tile, paper w and voice | Ink tile, paper w, signal orange voice |

## Clear space

Keep a clear zone of **¼ of the symbol's width** around the logo on every side. The horizontal lockup already puts ⅕ of the symbol's width between symbol and wordmark; don't change it.

## Minimum size

| Version | Screen | Print |
|---|---|---|
| Horizontal | 160 px wide | 30 mm wide |
| Symbol | 48 px | 10 mm |
| Symbol, small cut | 16 px | 5 mm |

Below 48 px use `walkie-symbol-small.svg`: the full drawing's four bars blur together.

## Colour

| Name | HEX | RGB | CMYK | Pantone (nearest, check a swatch) |
|---|---|---|---|---|
| Signal | `#ff4f00` | 255 79 0 | 0 69 100 0 | Orange 021 C |
| Ink | `#111111` | 17 17 17 | 0 0 0 93 | Neutral Black C |
| Paper | `#f6f6f3` | 246 246 243 | 0 0 1 4 | (uncoated white stock) |

These are the colours of the default video profile (`profiles/default/theme.json`), so the logo and the videos match.

Contrast: ink on paper 17.4:1. Signal on white 3.3:1 and paper on signal 3.0:1 pass for graphics (3:1), not for small text: don't set body text in orange.

**Approved pairs:** signal symbol + ink wordmark on white or paper · signal symbol + paper wordmark on ink · all-black on light · all-white on dark or on photos (on a calm area).

## Type

- Logo and wordmark: **LINE Seed Sans TH** ExtraBold, outlined, so the files need no font. SIL Open Font License.
- The videos use Prompt (`profiles/default/fonts`).

## Don't

Don't stretch, rotate or recolour outside the palette. Don't add shadows, outlines or gradients. Don't move the voice bars or change their number. Don't put the symbol's frame inside another tile: on a tile, use the glyph (`logo/walkie-glyph-white.svg`). Don't retype the wordmark.

## Rebuild

```bash
uv run brand/src/build.py   # SVG masters, from ~/Library/Fonts/LINESeedSansTH_XBd.otf (WALKIE_LOGO_FONT to override)
brand/src/export.sh         # PNGs, .icns, favicon.ico, web icons (rsvg-convert, iconutil)
```

The presentation board is made with the logo-design skill's `presentation_board.py` from `board/spec.json`.
