"""Draws the profile banner (light and dark) as SVG with outlined text.

Usage: make_banner.py <output-dir>
"""
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONT_DIR = "/System/Library/Fonts/Supplemental/"
DISPLAY = TTFont(FONT_DIR + "DIN Alternate Bold.ttf")
LABEL = TTFont(FONT_DIR + "DIN Condensed Bold.ttf")

W, H = 760, 232
LEFT, RIGHT = 36, W - 36


def fmt(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def kern_pairs(font):
    pairs = {}
    if "kern" in font:
        for table in font["kern"].kernTables:
            if hasattr(table, "kernTable"):
                pairs.update(table.kernTable)
    return pairs


KERN = {id(DISPLAY): kern_pairs(DISPLAY), id(LABEL): kern_pairs(LABEL)}


def layout(font, text, size, tracking=0.0):
    """Returns (glyph names with x offsets in px, total width in px)."""
    scale = size / font["head"].unitsPerEm
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    kern = KERN[id(font)]
    names = [cmap[ord(ch)] for ch in text]
    x = 0.0
    placed = []
    for i, name in enumerate(names):
        if i:
            x += kern.get((names[i - 1], name), 0) * scale
        placed.append((name, x))
        x += hmtx[name][0] * scale + tracking
    return placed, x - tracking


def text_path(font, text, size, x, y, anchor="start", tracking=0.0):
    placed, width = layout(font, text, size, tracking)
    if anchor == "end":
        x -= width
    scale = size / font["head"].unitsPerEm
    glyphs = font.getGlyphSet()
    pen = SVGPathPen(glyphs, ntos=fmt)
    for name, dx in placed:
        glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, x + dx, y)))
    return pen.getCommands()


def banner(ink, muted, accent):
    line_y = 150
    r = 8  # open station radius
    stops = [
        # (centre x, label x, anchor, city, detail)
        (LEFT + r + 2, LEFT, "start", "Hyderabad", "DrishteAI, 2020–2022"),
        (300, 300 - r - 2, "start", "Gurugram", "Medikabazaar, 2022–2026"),
        (RIGHT - 16, RIGHT, "end", "Tokyo", "Rakuten, since 2026"),
    ]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
        "<title>Deepak Dev Panwar, Senior Software Engineer at Rakuten, Tokyo</title>",
        f'<path fill="{ink}" d="{text_path(DISPLAY, "Deepak Dev Panwar", 58, LEFT - 3, 66)}"/>',
        f'<path fill="{muted}" d="{text_path(DISPLAY, "Senior Software Engineer at Rakuten", 23, LEFT, 103)}"/>',
    ]
    # Route segments stop short of each open station so the rings stay hollow.
    gap = r + 5
    segments = [
        (stops[0][0] + gap, stops[1][0] - gap),
        (stops[1][0] + gap, stops[2][0] - 21),
    ]
    for x1, x2 in segments:
        out.append(
            f'<line x1="{x1}" y1="{line_y}" x2="{x2}" y2="{line_y}" stroke="{accent}" stroke-width="6" stroke-linecap="round"/>'
        )
    for cx, _, _, _, _ in stops[:2]:
        out.append(
            f'<circle cx="{cx}" cy="{line_y}" r="{r}" fill="none" stroke="{accent}" stroke-width="4"/>'
        )
    cx = stops[2][0]
    out.append(f'<circle cx="{cx}" cy="{line_y}" r="15" fill="none" stroke="{accent}" stroke-width="2"/>')
    out.append(f'<circle cx="{cx}" cy="{line_y}" r="9" fill="{accent}"/>')
    for _, lx, anchor, city, detail in stops:
        out.append(f'<path fill="{ink}" d="{text_path(LABEL, city, 25, lx, 195, anchor, 0.4)}"/>')
        out.append(f'<path fill="{muted}" d="{text_path(LABEL, detail, 18, lx, 218, anchor, 0.3)}"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "banner-light.svg").write_text(banner("#1f2328", "#59636e", "#3346c2"))
    (dest / "banner-dark.svg").write_text(banner("#f0f6fc", "#9198a1", "#8b9bff"))
    print("wrote", [p.name for p in sorted(dest.glob("banner-*.svg"))])
