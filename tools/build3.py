#!/usr/bin/env python3
"""v3 profile assets: handwritten name and two small contact buttons, light and dark.

Text is drawn as glyph outlines so it looks the same on every device.
Fonts (not committed): Kalam Bold and Noto Sans (variable) from github.com/google/fonts.
Usage: python3 tools/build3.py /path/to/fonts
"""
import os, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.varLib import instancer

FONTS = sys.argv[1] if len(sys.argv) > 1 else "fonts"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets")

THEME = {
    # GitHub's own text and button colours, so the page has no colour theme of its own
    "light": dict(text="#1f2328", btn="#f6f8fa", border="#d1d9e0"),
    "dark": dict(text="#f0f6fc", btn="#212830", border="#3d444d"),
}


class Font:
    def __init__(self, path, wght=None):
        f = TTFont(path)
        if wght and "fvar" in f:
            f = instancer.instantiateVariableFont(f, {"wght": wght, "wdth": 100})
        self.f = f
        self.gs = f.getGlyphSet()
        self.cmap = f.getBestCmap()
        self.upm = f["head"].unitsPerEm
        self.hmtx = f["hmtx"]

    def width(self, text, size):
        return sum(self.hmtx[self.cmap[ord(c)]][0] for c in text) * size / self.upm

    def path(self, text, x, y, size):
        """SVG path data for text with its baseline at y."""
        k = size / self.upm
        out, cx = [], x
        for ch in text:
            g = self.cmap[ord(ch)]
            pen = SVGPathPen(self.gs)
            self.gs[g].draw(pen)
            d = pen.getCommands()
            if d:
                out.append(f'<path transform="translate({cx:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" d="{d}"/>')
            cx += self.hmtx[g][0] * k
        return "".join(out)


def name_svg(font, t, size=46, h=64):
    w = int(font.width("Maha Fatima", size)) + 8
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f'<title>Maha Fatima</title><g fill="{t["text"]}">{font.path("Maha Fatima", 2, h - 16, size)}</g></svg>')


def button_svg(font, t, label, w, h=32, size=14):
    tx = (w - font.width(label, size)) / 2
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f'<title>{label}</title>'
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="6" fill="{t["btn"]}" stroke="{t["border"]}"/>'
            f'<g fill="{t["text"]}">{font.path(label, tx, h / 2 + 5, size)}</g></svg>')


def main():
    kalam = Font(os.path.join(FONTS, "Kalam-Bold.ttf"))
    sans = Font(os.path.join(FONTS, "NotoSans.ttf"), wght=600)
    for theme, t in THEME.items():
        files = {
            f"name-{theme}.svg": name_svg(kalam, t),
            f"btn-email-{theme}.svg": button_svg(sans, t, "Email me", 104),
            f"btn-linkedin-{theme}.svg": button_svg(sans, t, "LinkedIn", 104),
        }
        for fn, svg in files.items():
            with open(os.path.join(ASSETS, fn), "w") as fh:
                fh.write(svg + "\n")
            print("wrote assets/" + fn)


if __name__ == "__main__":
    main()
