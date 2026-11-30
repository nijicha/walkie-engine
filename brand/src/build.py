# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools"]
# ///
"""Builds the walkie logo masters (SVG) from LINE Seed Sans TH ExtraBold.

    uv run brand/src/build.py            # writes brand/logo, brand/app, brand/engine

The letter and the wordmark are outlined from the font, so the SVGs need no font.
WALKIE_LOGO_FONT points at another copy of LINESeedSansTH_XBd.otf (OFL).
"""
import os
import re
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = Path(__file__).resolve().parents[1]
FONT = Path(os.environ.get("WALKIE_LOGO_FONT", "~/Library/Fonts/LINESeedSansTH_XBd.otf")).expanduser()

INK, PAPER, SIGNAL = "#111111", "#f6f6f3", "#ff4f00"

font = TTFont(FONT)
gs, cmap, upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


def glyph_bounds(ch):
    bp = BoundsPen(gs); gs[cmap[ord(ch)]].draw(bp); return bp.bounds


def glyph_path(ch, s, ox, oy):
    """Glyph at scale s (px per unit), its origin at (ox, oy) baseline, y down."""
    p = SVGPathPen(gs); gs[cmap[ord(ch)]].draw(TransformPen(p, (s, 0, 0, -s, ox, oy))); return p.getCommands()


def rrect(x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
    return (f"M{f(x+r)} {f(y)}H{f(x+w-r)}A{f(r)} {f(r)} 0 0 1 {f(x+w)} {f(y+r)}V{f(y+h-r)}"
            f"A{f(r)} {f(r)} 0 0 1 {f(x+w-r)} {f(y+h)}H{f(x+r)}A{f(r)} {f(r)} 0 0 1 {f(x)} {f(y+h-r)}"
            f"V{f(y+r)}A{f(r)} {f(r)} 0 0 1 {f(x+r)} {f(y)}Z")


# ---- the symbol, on a 200 x 200 frame -------------------------------------------------------
# Construction (units of the 200 frame):
#   w      LINE Seed Sans TH ExtraBold 'w', 120 wide, centred
#   voice  a text dash (2u) then four voice bars (1u), u = 15, gap 0.55u, heights 1.6/3/2.2/1.2 u
#   radius every bar corner = 0.18u, the same softness as LINE Seed's corners
#   the content block sits 2 units above centre (optical centre)
def content(size=200, w_width=120, u=15, bars=(1.6, 3.0, 2.2, 1.2), dash=2.0, gap_wv=0.0):
    a, b, c, d = glyph_bounds("w")
    s = w_width / (c - a)
    w_h = (d - b) * s
    gap = u * 0.55
    cap_h = max(bars) * u
    space = gap_wv or u * 1.15                       # w to voice
    block = w_h + space + cap_h
    top = (size - block) / 2 - 2                     # optical lift
    ox = (size - w_width) / 2 - a * s
    wpath = glyph_path("w", s, ox, top + d * s)
    cy = top + w_h + space + cap_h / 2
    total = (dash * u + gap if dash else 0) + len(bars) * u + (len(bars) - 1) * gap
    x = (size - total) / 2
    parts = []
    if dash:
        parts.append(rrect(x, cy - u / 2, dash * u, u, 0.18 * u)); x += dash * u + gap
    for h in bars:
        parts.append(rrect(x, cy - h * u / 2, u, h * u, 0.18 * u)); x += u + gap
    return wpath, " ".join(parts)


def svg(path, body, w, h, title="walkie logo"):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    body = re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.2f}".rstrip("0").rstrip("."), body)
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}">'
                    f"<title>{title}</title>{body}</svg>\n")


# the small cut, for 32 px and below: a bigger w, a dash and two bars
SMALL = dict(w_width=132, u=20, bars=(2.2, 1.4), dash=2.0)


def symbol_d(small=False):
    wp, vp = content(**SMALL) if small else content()
    return f"M0 0H200V200H0Z {wp} {vp}"


def wordmark(size, x0, base, tracking=-0.01):
    s = size / upm; p = SVGPathPen(gs); x = x0
    for ch in "walkie":
        g = gs[cmap[ord(ch)]]; g.draw(TransformPen(p, (s, 0, 0, -s, x, base))); x += g.width * s + tracking * size
    return p.getCommands(), x - tracking * size


def ascender(text_size):
    """Height of the 'l' above the baseline, in px, for a wordmark size."""
    return glyph_bounds("l")[3] * text_size / upm


def build():
    sym = symbol_d(); small = symbol_d(small=True)
    for name, d in (("walkie-symbol", sym), ("walkie-symbol-small", small)):
        for suffix, col in (("", SIGNAL), ("-black", INK), ("-white", PAPER)):
            svg(f"logo/{name}{suffix}.svg", f'<path fill="{col}" fill-rule="evenodd" d="{d}"/>', 200, 200)

    # wordmark: the 'l' rises to 56% of the symbol height
    size = 200 * 0.56 / (glyph_bounds("l")[3] / upm)
    asc = ascender(size)
    wd, wend = wordmark(size, 0, asc)
    for suffix, col in (("", INK), ("-white", PAPER)):
        svg(f"logo/walkie-wordmark{suffix}.svg", f'<path fill="{col}" d="{wd}"/>', round(wend + 2), round(asc + 2))

    # horizontal: symbol, gap of 1/5 symbol, wordmark centred on the symbol's middle (ascender to baseline)
    gap = 40
    base = (200 + asc) / 2
    hw, hend = wordmark(size, 200 + gap, base)
    W = round(hend + 2)
    for suffix, scol, wcol in (("", SIGNAL, INK), ("-black", INK, INK), ("-white", PAPER, PAPER), ("-reversed", SIGNAL, PAPER)):
        svg(f"logo/walkie-horizontal{suffix}.svg",
            f'<path fill="{scol}" fill-rule="evenodd" d="{sym}"/><path fill="{wcol}" d="{hw}"/>', W, 200)

    # stacked: symbol above, wordmark 1.3x the symbol width, gap of 3/20 symbol
    ssize = size * 0.62
    sasc = ascender(ssize)
    _, sw = wordmark(ssize, 0, 0)
    Wst = max(200, sw)
    sx = (Wst - 200) / 2
    sword, _ = wordmark(ssize, (Wst - sw) / 2, 200 + 30 + sasc)
    Hst = round(200 + 30 + sasc + 4)
    for suffix, scol, wcol in (("", SIGNAL, INK), ("-black", INK, INK), ("-white", PAPER, PAPER), ("-reversed", SIGNAL, PAPER)):
        svg(f"logo/walkie-stacked{suffix}.svg",
            f'<g transform="translate({sx:g} 0)"><path fill="{scol}" fill-rule="evenodd" d="{sym}"/></g>'
            f'<path fill="{wcol}" d="{sword}"/>', round(Wst), Hst)

    # macOS app icon (1024 grid: 824 tile at 100, radius 185). The tile is the frame.
    def tile(bg, wcol, vcol, small_cut=False):
        wp, vp = content(**SMALL) if small_cut else content()
        k = 824 / 200
        return (f'<rect x="100" y="100" width="824" height="824" rx="185" fill="{bg}"/>'
                f'<g transform="translate(100 100) scale({k:g})"><path fill="{wcol}" d="{wp}"/><path fill="{vcol}" d="{vp}"/></g>')
    svg("app/walkie-app-icon.svg", tile(SIGNAL, PAPER, PAPER), 1024, 1024, "walkie app icon")
    svg("app/walkie-app-icon-small.svg", tile(SIGNAL, PAPER, PAPER, True), 1024, 1024, "walkie app icon (small sizes)")
    # layers for Icon Composer (macOS 26): background colour + foreground glyph
    k = 824 / 200
    wp, vp = content()
    svg("app/layers/foreground.svg",
        f'<g transform="translate(100 100) scale({k:g})"><path fill="{PAPER}" d="{wp} {vp}"/></g>', 1024, 1024, "walkie foreground")
    svg("logo/walkie-glyph-white.svg", f'<path fill="{PAPER}" d="{wp} {vp}"/>', 200, 200, "walkie glyph (for tiles)")
    svg("engine/walkie-engine-icon.svg", tile(INK, PAPER, SIGNAL), 1024, 1024, "walkie engine icon")
    svg("engine/walkie-engine-icon-small.svg", tile(INK, PAPER, SIGNAL, True), 1024, 1024, "walkie engine icon (small sizes)")

    # web: favicon = the small cut; full-bleed tiles for touch/PWA icons (the platform rounds them)
    svg("web/favicon.svg", f'<path fill="{SIGNAL}" fill-rule="evenodd" d="{small}"/>', 200, 200, "walkie")
    swp, svp = content(**SMALL)
    svg("web/icon.svg", f'<rect width="200" height="200" fill="{SIGNAL}"/><path fill="{PAPER}" d="{swp} {svp}"/>', 200, 200, "walkie")
    (ROOT / "web/site.webmanifest").write_text(
        '{\n  "name": "walkie",\n  "short_name": "walkie",\n  "icons": [\n'
        '    {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},\n'
        '    {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},\n'
        '    {"src": "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}\n'
        f'  ],\n  "theme_color": "{SIGNAL}",\n  "background_color": "{PAPER}",\n  "display": "standalone"\n}}\n')
    svg("web/icon-maskable.svg", f'<rect width="200" height="200" fill="{SIGNAL}"/>'
        f'<g transform="translate(20 20) scale(0.8)"><path fill="{PAPER}" d="{swp} {svp}"/></g>', 200, 200, "walkie")


if __name__ == "__main__":
    build()
    print("wrote", ROOT)
