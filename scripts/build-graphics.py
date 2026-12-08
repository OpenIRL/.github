#!/usr/bin/env python3
"""Build the SVG graphics for the OpenIRL organization profile.

Every graphic is written twice, as <name>-dark.svg and <name>-light.svg, using
the colour tokens of the OpenIRL style on openirl.net. Text is converted to
paths so the graphics look the same everywhere: GitHub shows SVGs as images,
and an image cannot load web fonts.

Usage:
    pip install fonttools brotli
    python scripts/build-graphics.py <font-dir>

<font-dir> holds the website's fonts in the same layout as the theme:
    space-grotesk/space-grotesk-{500,700}.woff2
    dm-sans/dm-sans-{400,500,600}.woff2
"""

from __future__ import annotations

import sys
from functools import lru_cache
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent.parent / "profile" / "assets"

# --------------------------------------------------------------------------
# Brand tokens (theme/styles/openirl.json on openirl.net)
# --------------------------------------------------------------------------

THEMES = {
    "dark": {
        "bg": "#0B0F14",
        "bg2": "#121923",
        "card": "#121923",
        "text": "#E8EDF2",
        "text2": "#93A1B0",
        "border": "#233140",
        "border2": "#3A4D61",
        "brand": "#19E3A1",
        "on_brand": "#04110C",
        "tint": "rgba(25,227,161,0.12)",
        "warn": "#FFB020",
        "warn_tint": "rgba(255,176,32,0.12)",
        "chip": "#1C2734",
        "glow": 0.20,
    },
    "light": {
        "bg": "#F6F8FA",
        "bg2": "#EEF2F6",
        "card": "#FFFFFF",
        "text": "#0B0F14",
        "text2": "#4A5866",
        "border": "#D3DBE3",
        "border2": "#B2BFCB",
        "brand": "#007A56",
        "on_brand": "#FFFFFF",
        "tint": "rgba(0,122,86,0.10)",
        "warn": "#8A5A00",
        "warn_tint": "rgba(138,90,0,0.10)",
        "chip": "#EEF2F6",
        "glow": 0.12,
    },
}

# GitHub's language colours, so the cards read like the rest of GitHub.
LANG_COLORS = {"C++": "#f34b7d", "TypeScript": "#3178c6", "React Native": "#61dafb"}

# --------------------------------------------------------------------------
# Logo and icons
# --------------------------------------------------------------------------

MARK_INK = (
    "M100 0C100 55.23 55.23 100 0 100C-55.23 100-100 55.23-100 0C-100-55.23-55.23-100 0-100"
    "C20.68-100 39.9-93.72 55.85-82.97C43.85-79.84 34.72-69.62 33.2-57.05C23.45-62.74 12.11-66"
    " 0-66C-36.45-66-66-36.45-66 0C-66 36.45-36.45 66 0 66C36.45 66 66 36.45 66 0C66-8.01 64.57"
    "-15.69 61.96-22.79C62.5-22.77 63.04-22.75 63.58-22.75C75.93-22.75 86.58-30.07 91.41-40.61"
    "C96.93-28.2 100-14.46 100 0Z"
)
MARK_ACCENT = (63.58, -53.35, 18.7)  # cx, cy, r

WORDMARK_VIEWBOX = "-14.8 30.1 687.0 233.9"
WORDMARK_INK = (
    "M134.40 240.00V100.80H159.20V112.80H162.80Q166.20 107.00 173.40 102.50Q180.60 98.00 194.00 98.00Q206.00 98.00 216.20 103.90Q226.40 109.80 232.60 121.20Q238.80 132.60 238.80 148.80V152.00Q238.80 168.20 232.60 179.60Q226.40 191.00 216.20 196.90Q206.00 202.80 194.00 202.80Q185.00 202.80 178.90 200.70Q172.80 198.60 169.10 195.30Q165.40 192.00 163.20 188.60H159.60V240.00ZM61.20 202.80Q46.40 202.80 34.60 196.80Q22.80 190.80 16.00 179.40Q9.20 168.00 9.20 152.00V148.80Q9.20 132.80 16.00 121.40Q22.80 110.00 34.60 104.00Q46.40 98.00 61.20 98.00Q76.00 98.00 87.80 104.00Q99.60 110.00 106.40 121.40Q113.20 132.80 113.20 148.80V152.00Q113.20 168.00 106.40 179.40Q99.60 190.80 87.80 196.80Q76.00 202.80 61.20 202.80ZM305.20 202.80Q290.40 202.80 279.10 196.50Q267.80 190.20 261.50 178.70Q255.20 167.20 255.20 151.60V149.20Q255.20 133.60 261.40 122.10Q267.60 110.60 278.80 104.30Q290.00 98.00 304.80 98.00Q319.40 98.00 330.20 104.50Q341.00 111.00 347.00 122.50Q353.00 134.00 353.00 149.20V157.80H280.80Q281.20 168.00 288.40 174.40Q295.60 180.80 306.00 180.80Q316.60 180.80 321.60 176.20Q326.60 171.60 329.20 166.00L349.80 176.80Q347.00 182.00 341.70 188.10Q336.40 194.20 327.60 198.50Q318.80 202.80 305.20 202.80ZM373.40 200.00V100.80H398.20V113.80H401.80Q404.20 108.60 410.80 103.90Q417.40 99.20 430.80 99.20Q442.40 99.20 451.10 104.50Q459.80 109.80 464.60 119.10Q469.40 128.40 469.40 140.80V200.00H444.20V142.80Q444.20 131.60 438.70 126.00Q433.20 120.40 423.00 120.40Q411.40 120.40 405.00 128.10Q398.60 135.80 398.60 149.60V200.00ZM623.00 200.00V60.00H648.20V200.00ZM545.80 200.00V100.80H570.60V112.00H574.20Q576.40 106.00 581.50 103.20Q586.60 100.40 593.40 100.40H605.40V122.80H593.00Q583.40 122.80 577.20 127.90Q571.00 133.00 571.00 143.60V200.00ZM186.40 180.80Q198.20 180.80 205.90 173.30Q213.60 165.80 213.60 151.40V149.40Q213.60 135.00 205.80 127.50Q198.00 120.00 186.40 120.00Q174.80 120.00 167.00 127.500Q159.20 135.00 159.20 149.40V151.40Q159.20 165.80 167.00 173.30Q174.80 180.80 186.40 180.80ZM61.20 180.40Q72.80 180.40 80.40 172.90Q88.00 165.40 88.00 151.40V149.40Q88.00 135.40 80.50 127.90Q73.00 120.40 61.20 120.40Q49.60 120.40 42.00 127.90Q34.40 135.40 34.40 149.40V151.40Q34.40 165.40 42.00 172.90Q49.60 180.40 61.20 180.40ZM494.60 200.00V100.80H519.80V200.00ZM281.00 139.00H327.40Q326.60 130.40 320.50 125.20Q314.40 120.00 304.60 120.00Q294.40 120.00 288.40 125.20Q282.40 130.40 281.00 139.00Z"
)
WORDMARK_ACCENT = (507.2, 73.2, 19.05)

# Material icons (24x24), the same set the website uses.
ICONS = {
    "link": "M3.9 12c0-1.71 1.39-3.1 3.1-3.1h4V7H7c-2.76 0-5 2.24-5 5s2.24 5 5 5h4v-1.9H7c-1.71 0-3.1-1.39-3.1-3.1zM8 13h8v-2H8v2zm9-6h-4v1.9h4c1.71 0 3.1 1.39 3.1 3.1s-1.39 3.1-3.1 3.1h-4V17h4c2.76 0 5-2.24 5-5s-2.24-5-5-5z",
    "bolt": "M7 2v11h3v9l7-12h-4l4-8z",
    "globe": "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.54c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.39z",
    "compass": "M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8zm-5.5-2.5l7.51-3.49L17.5 6.5 9.99 9.99 6.5 17.5zm5.5-6.6c.61 0 1.1.49 1.1 1.1s-.49 1.1-1.1 1.1-1.1-.49-1.1-1.1.49-1.1 1.1-1.1z",
    "wrench": "M22.7 19l-9.1-9.1c.9-2.3.4-5-1.5-6.9-2-2-5-2.4-7.4-1.3L9 6 6 9 1.6 4.7C.4 7.1.9 10.1 2.9 12.1c1.9 1.9 4.6 2.4 6.9 1.5l9.1 9.1c.4.4 1 .4 1.4 0l2.3-2.3c.5-.4.5-1.1.1-1.4z",
    "code": "M9.4 16.6L4.8 12l4.6-4.6L8 6l-6 6 6 6 1.4-1.4zm5.2 0l4.6-4.6-4.6-4.6L16 6l6 6-6 6-1.4-1.4z",
    "phone": "M17 1.01L7 1c-1.1 0-2 .9-2 2v18c0 1.1.9 2 2 2h10c1.1 0 2-.9 2-2V3c0-1.1-.9-1.99-2-1.99zM17 19H7V5h10v14z",
    "video": "M17 10.5V7c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1v10c0 .55.45 1 1 1h12c.55 0 1-.45 1-1v-3.5l4 4v-11l-4 4z",
    "broadcast": "M7.76 16.24C6.67 15.16 6 13.66 6 12s.67-3.16 1.76-4.24l1.42 1.42C8.45 9.9 8 10.9 8 12c0 1.1.45 2.1 1.17 2.83l-1.41 1.41zm8.48 0C17.33 15.16 18 13.66 18 12s-.67-3.16-1.76-4.24l-1.42 1.42C15.55 9.9 16 10.9 16 12c0 1.1-.45 2.1-1.17 2.83l1.41 1.41zM12 10c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm8 2c0 2.21-.9 4.21-2.35 5.65l1.42 1.42C20.88 17.26 22 14.76 22 12s-1.12-5.26-2.93-7.07l-1.42 1.42C19.1 7.79 20 9.79 20 12zM6.35 6.35L4.93 4.93C3.12 6.74 2 9.24 2 12s1.12 5.26 2.93 7.07l1.42-1.42C4.9 16.21 4 14.21 4 12s.9-4.21 2.35-5.65z",
    "chat": "M20 2H4c-1.1 0-1.99.9-1.99 2L2 22l4-4h14c1.1 0 2-.9 2-2V4c0-1.1-.9-2-2-2zM6 9h12v2H6V9zm8 5H6v-2h8v2zm4-6H6V6h12v2z",
    "heart": "M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z",
    "repo": "M4 4.5A2.5 2.5 0 0 1 6.5 2H20v16H6.5a.5.5 0 0 0 0 1H20v3H6.5A2.5 2.5 0 0 1 4 19.5v-15zM8 5v2h8V5H8z",
    "github": "M12 .3a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2c-3.3.7-4-1.6-4-1.6-.6-1.4-1.4-1.8-1.4-1.8-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 0-.8.4-1.3.7-1.6-2.7-.3-5.5-1.3-5.5-6 0-1.2.5-2.3 1.3-3.1-.2-.4-.6-1.6 0-3.2 0 0 1-.3 3.4 1.2a11.5 11.5 0 0 1 6 0c2.3-1.5 3.3-1.2 3.3-1.2.6 1.6.2 2.8.1 3.2.8.8 1.3 1.9 1.3 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .3",
}

# --------------------------------------------------------------------------
# Text to paths
# --------------------------------------------------------------------------


def num(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


class Font:
    def __init__(self, path: Path):
        self.font = TTFont(path)
        self.glyphs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()
        self.upm = self.font["head"].unitsPerEm
        self.hmtx = self.font["hmtx"]
        self._pairs = self._kern_subtables()

    def _kern_subtables(self):
        if "GPOS" not in self.font:
            return []
        gpos = self.font["GPOS"].table
        indices = {
            i
            for rec in gpos.FeatureList.FeatureRecord
            if rec.FeatureTag == "kern"
            for i in rec.Feature.LookupListIndex
        }
        subtables = []
        for i in sorted(indices):
            lookup = gpos.LookupList.Lookup[i]
            for st in lookup.SubTable:
                if lookup.LookupType == 9:
                    st = st.ExtSubTable
                if getattr(st, "LookupType", 2) == 2 or lookup.LookupType == 2:
                    subtables.append(st)
        return subtables

    @lru_cache(maxsize=None)
    def kern(self, left: str, right: str) -> float:
        for st in self._pairs:
            cov = st.Coverage.glyphs
            if left not in cov:
                continue
            if st.Format == 1:
                for rec in st.PairSet[cov.index(left)].PairValueRecord:
                    if rec.SecondGlyph == right:
                        return getattr(rec.Value1, "XAdvance", 0) or 0
            elif st.Format == 2:
                c1 = st.ClassDef1.classDefs.get(left, 0)
                c2 = st.ClassDef2.classDefs.get(right, 0)
                value = st.Class1Record[c1].Class2Record[c2].Value1
                adv = getattr(value, "XAdvance", 0) or 0
                if adv:
                    return adv
        return 0

    def _names(self, text: str):
        missing = [c for c in text if ord(c) not in self.cmap]
        if missing:
            raise ValueError(f"glyphs missing in font: {missing!r} in {text!r}")
        return [self.cmap[ord(c)] for c in text]

    def width(self, text: str, size: float, ls: float = 0) -> float:
        names = self._names(text)
        units = sum(self.hmtx[n][0] for n in names)
        units += sum(self.kern(a, b) for a, b in zip(names, names[1:]))
        return units * size / self.upm + ls * size * max(len(names) - 1, 0)

    @lru_cache(maxsize=None)
    def outline(self, name: str) -> str:
        """The glyph outline in font units, y pointing up."""
        pen = SVGPathPen(self.glyphs, ntos=lambda v: str(round(v)))
        self.glyphs[name].draw(pen)
        return pen.getCommands()

    def place(self, text: str, size: float, x: float, ls: float = 0) -> list[tuple[str, float]]:
        """Glyph names with their x positions; spaces are left out."""
        scale = size / self.upm
        names = self._names(text)
        out, cx = [], x
        for i, name in enumerate(names):
            if self.outline(name):
                out.append((name, cx))
            cx += self.hmtx[name][0] * scale + ls * size
            if i + 1 < len(names):
                cx += self.kern(name, names[i + 1]) * scale
        return out

    def wrap(self, text: str, size: float, max_width: float) -> list[str]:
        lines, line = [], ""
        for word in text.split():
            candidate = f"{line} {word}".strip()
            if line and self.width(candidate, size) > max_width:
                lines.append(line)
                line = word
            else:
                line = candidate
        if line:
            lines.append(line)
        return lines


FONTS: dict[str, Font] = {}
# Glyphs used by the graphic being built: each outline is defined once and
# placed with <use>, which keeps text-heavy graphics small.
GLYPHS: dict[str, str] = {}


def text(s: str, font: str, size: float, x: float, y: float, fill: str,
         ls: float = 0, anchor: str = "start", opacity: float | None = None) -> str:
    f = FONTS[font]
    if anchor != "start":
        w = f.width(s, size, ls)
        x -= w / 2 if anchor == "middle" else w
    scale = f"{size / f.upm:.6g}"
    uses = []
    for name, gx in f.place(s, size, x, ls):
        key = f"{font}:{name}"
        if key not in GLYPHS:
            GLYPHS[key] = f"g{len(GLYPHS)}"
        uses.append(f'<use href="#{GLYPHS[key]}" transform="translate({num(gx)} {num(y)}) scale({scale} -{scale})"/>')
    op = f' opacity="{num(opacity)}"' if opacity is not None else ""
    return f'<g fill="{fill}"{op}>{"".join(uses)}</g>'


def glyph_defs() -> str:
    if not GLYPHS:
        return ""
    paths = []
    for key, gid in GLYPHS.items():
        font, name = key.split(":", 1)
        paths.append(f'<path id="{gid}" d="{FONTS[font].outline(name)}"/>')
    return f"<defs>{''.join(paths)}</defs>"


def width(s: str, font: str, size: float, ls: float = 0) -> float:
    return FONTS[font].width(s, size, ls)


def icon(name: str, x: float, y: float, size: float, fill: str) -> str:
    s = size / 24
    return f'<path fill="{fill}" transform="translate({num(x)} {num(y)}) scale({num(s)})" d="{ICONS[name]}"/>'


def mark(cx: float, cy: float, scale: float, t: dict) -> str:
    """The OpenIRL mark, unchanged: never animate or decorate it."""
    ax, ay, ar = MARK_ACCENT
    out = [
        f'<g transform="translate({num(cx)} {num(cy)}) scale({num(scale)})">',
        f'<path fill="{t["text"]}" d="{MARK_INK}"/>',
    ]
    out.append(f'<circle cx="{ax}" cy="{ay}" r="{ar}" fill="{t["brand"]}"/>')
    out.append("</g>")
    return "".join(out)


def wordmark(x: float, y: float, height: float, t: dict) -> str:
    vb = [float(v) for v in WORDMARK_VIEWBOX.split()]
    w = height * vb[2] / vb[3]
    ax, ay, ar = WORDMARK_ACCENT
    return (
        f'<svg x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(height)}" viewBox="{WORDMARK_VIEWBOX}">'
        f'<path fill="{t["text"]}" d="{WORDMARK_INK}"/>'
        f'<circle cx="{ax}" cy="{ay}" r="{ar}" fill="{t["brand"]}"/></svg>'
    )


def arrow(x: float, y: float, size: float, fill: str) -> str:
    """A right arrow; the fonts have no arrow glyph."""
    s = size / 24
    d = "M4 11h12.17l-5.59-5.59L12 4l8 8-8 8-1.41-1.41L16.17 13H4v-2z"
    return f'<path fill="{fill}" transform="translate({num(x)} {num(y)}) scale({num(s)})" d="{d}"/>'


def svg(w: float, h: float, label: str, body: str, style: str = "") -> str:
    css = f"<style>{style}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>" if style else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{num(w)}" height="{num(h)}" '
        f'viewBox="0 0 {num(w)} {num(h)}" role="img" aria-label="{label}" fill="none">'
        f"<title>{label}</title>{css}{glyph_defs()}{body}</svg>\n"
    )


def pill(x: float, y: float, label: str, fg: str, bg: str, size: float = 14,
         font: str = "sans500", dot: bool = False, anchor: str = "start") -> tuple[str, float]:
    pad = size * 0.95
    h = size * 2.1
    tw = width(label, font, size)
    dot_w = size * 0.9 if dot else 0
    w = tw + 2 * pad + dot_w
    if anchor == "end":
        x -= w
    out = [f'<rect x="{num(x)}" y="{num(y)}" width="{num(w)}" height="{num(h)}" rx="{num(h / 2)}" fill="{bg}"/>']
    tx = x + pad
    if dot:
        out.append(f'<circle class="blink" cx="{num(tx + size * 0.25)}" cy="{num(y + h / 2)}" r="{num(size * 0.25)}" fill="{fg}"/>')
        tx += dot_w
    out.append(text(label, font, size, tx, y + h / 2 + size * 0.36, fg))
    return "".join(out), w


# --------------------------------------------------------------------------
# Graphics
# --------------------------------------------------------------------------

# Gap between cards, in the 1280-unit grid of the full-width graphics. Repo
# cards sit side by side at 50% each (640 units); each leaves half the gap
# transparent on its inner side, so their gap matches the features grid.
GAP = 24

ANIM = (
    "@keyframes flow{to{stroke-dashoffset:-40}}"
    ".flow{stroke-dasharray:6 14;animation:flow 1.2s linear infinite}"
    "@keyframes blink{50%{opacity:.35}}"
    ".blink{animation:blink 2s ease-in-out infinite}"
)


def banner(t: dict) -> str:
    W, H = 1280, 470
    b = [
        "<defs>",
        f'<clipPath id="c"><rect width="{W}" height="{H}" rx="28"/></clipPath>',
        f'<pattern id="dots" width="28" height="28" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="{t["border2"]}"/></pattern>',
        '<linearGradient id="fade" x1="0" x2="1"><stop offset="0.35" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".55"/></linearGradient>',
        '<mask id="m"><rect width="1280" height="470" fill="url(#fade)"/></mask>',
        f'<radialGradient id="glow"><stop offset="0" stop-color="{t["brand"]}" stop-opacity="{t["glow"]}"/><stop offset="1" stop-color="{t["brand"]}" stop-opacity="0"/></radialGradient>',
        "</defs>",
        '<g clip-path="url(#c)">',
        f'<rect width="{W}" height="{H}" fill="{t["bg"]}"/>',
        f'<rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#m)"/>',
        '<circle cx="1050" cy="235" r="330" fill="url(#glow)"/>',
        "</g>",
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="27.5" stroke="{t["border"]}"/>',
        wordmark(72, 58, 40, t),
    ]
    p, _ = pill(72, 142, "Source available", t["brand"], t["tint"], 15, dot=True)
    b.append(p)
    hs, ls = 58, -0.03
    b.append(text("Stream from anywhere.", "display700", hs, 72, 254, t["text"], ls))
    line2 = "Open to everyone"
    b.append(text(line2, "display700", hs, 72, 318, t["text"], ls))
    b.append(text(".", "display700", hs, 72 + width(line2, "display700", hs, ls) + ls * hs, 318, t["brand"]))
    b.append(text("Professional IRL streaming on the go: simpler,", "sans400", 21, 72, 376, t["text2"]))
    b.append(text("more stable and open to everyone.", "sans400", 21, 72, 408, t["text2"]))

    # Visual: an encoder bonds three connections into the relay, which goes
    # live. The phone is the one from the diagram on openirl.net.
    px, py, pw, ph = 810, 175, 68, 120
    b += [
        f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{t["bg"]}" stroke="{t["border2"]}" stroke-width="2"/>',
        f'<rect x="{px + 22}" y="{py + 10}" width="24" height="4" rx="2" fill="{t["border2"]}"/>',
    ]
    x0, x1, cy = px + pw, 975, 235
    paths = [
        f"M{x0} {cy - 30}C{x0 + 40} {cy - 60} {x1 - 50} {cy - 6} {x1} {cy}",
        f"M{x0} {cy}H{x1}",
        f"M{x0} {cy + 30}C{x0 + 40} {cy + 60} {x1 - 50} {cy + 6} {x1} {cy}",
    ]
    for d, op in zip(paths, (1, 0.75, 0.5)):
        b.append(f'<path d="{d}" stroke="{t["brand"]}" stroke-opacity="{op * 0.3}" stroke-width="3" stroke-linecap="round"/>')
        b.append(f'<path class="flow" d="{d}" stroke="{t["brand"]}" stroke-opacity="{op}" stroke-width="3" stroke-linecap="round"/>')
    for label, ly in (("LTE", cy - 52), ("5G", cy - 10), ("WLAN", cy + 64)):
        b.append(text(label, "sans500", 13, 920, ly, t["text2"], anchor="middle"))
    b.append(mark(1062, cy, 0.86, t))
    b.append(f'<path class="flow" d="M1158 {cy}H1188" stroke="{t["brand"]}" stroke-width="3" stroke-linecap="round"/>')
    p, _ = pill(1196, cy - 15, "LIVE", t["on_brand"], t["brand"], 13, "sans600")
    b.append(p)
    return svg(W, H, "OpenIRL: Stream from anywhere. Open to everyone.", "".join(b), ANIM)


def section(label: str, title: str, t: dict, accent_dot: bool = False) -> str:
    W, H = 1280, 112
    b = [text(label.upper(), "display500", 17, 2, 30, t["brand"], 0.14)]
    b.append(text(title, "display700", 42, 0, 92, t["text"], -0.02))
    if accent_dot:
        b.append(text(".", "display700", 42, width(title, "display700", 42, -0.02) - 0.84, 92, t["brand"]))
    return svg(W, H, f"{label}: {title}", "".join(b))


def node(x, y, w, h, ico, title, caption, t, highlight=False, mark_icon=False) -> str:
    stroke = t["brand"] if highlight else t["border"]
    b = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{t["card"]}" stroke="{stroke}" stroke-width="{2 if highlight else 1.5}"/>']
    b.append(f'<rect x="{x + 22}" y="{y + 22}" width="44" height="44" rx="13" fill="{t["tint"]}"/>')
    if mark_icon:
        b.append(mark(x + 44, y + 44, 0.12, {**t, "text": t["brand"]}))
    else:
        b.append(icon(ico, x + 33, y + 33, 22, t["brand"]))
    b.append(text(title, "display700", 21, x + 22, y + 100, t["text"], -0.01))
    for i, line in enumerate(FONTS["sans400"].wrap(caption, 16, w - 40)):
        b.append(text(line, "sans400", 16, x + 22, y + 128 + i * 23, t["text2"]))
    return "".join(b)


def edge_label(x, y, s, t, anchor="middle") -> str:
    return text(s, "sans500", 15, x, y, t["text2"], anchor=anchor)


def diagram(t: dict) -> str:
    W, H = 1280, 652
    NW, NH = 224, 180
    row = 236
    enc = (2, row)
    relay = (410, row)
    obs = (764, row)
    plat = (1054, row)
    console = (410, 2)
    noalbs = (764, 470)
    b = []
    cy = enc[1] + NH / 2
    # bonded uplinks
    x0, x1 = enc[0] + NW, relay[0]
    for d, op in (
        (f"M{x0} {cy - 34}C{x0 + 70} {cy - 70} {x1 - 90} {cy - 8} {x1} {cy}", 1),
        (f"M{x0} {cy}H{x1}", 0.75),
        (f"M{x0} {cy + 34}C{x0 + 70} {cy + 70} {x1 - 90} {cy + 8} {x1} {cy}", 0.5),
    ):
        b.append(f'<path d="{d}" stroke="{t["brand"]}" stroke-opacity="{op * 0.3}" stroke-width="3" stroke-linecap="round"/>')
        b.append(f'<path class="flow" d="{d}" stroke="{t["brand"]}" stroke-opacity="{op}" stroke-width="3" stroke-linecap="round"/>')
    mid = (x0 + x1) / 2
    b.append(edge_label(mid, cy - 66, "LTE · 5G · WLAN", t))
    b.append(edge_label(mid, cy + 84, "SRTLA, bonded", t))

    def link(xa, xb, label, dashed=False):
        dash = ' stroke-dasharray="6 8"' if dashed else ""
        out = [f'<path d="M{xa} {cy}H{xb - 10}" stroke="{t["brand"]}" stroke-width="3" stroke-linecap="round"{dash}/>']
        out.append(f'<path d="M{xb - 14} {cy - 8}L{xb - 2} {cy}L{xb - 14} {cy + 8}" stroke="{t["brand"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
        out.append(edge_label((xa + xb) / 2, cy - 16, label, t))
        return "".join(out)

    b.append(link(relay[0] + NW + 8, obs[0] - 6, "SRT"))
    b.append(link(obs[0] + NW + 8, plat[0] - 6, "go live"))

    # Console manages the relay; NOALBS reads stats and switches OBS scenes.
    rx = relay[0] + NW / 2
    b.append(f'<path d="M{rx} {console[1] + NH - 4}V{relay[1]}" stroke="{t["border2"]}" stroke-width="2" stroke-dasharray="5 7"/>')
    b.append(edge_label(rx + 12, (console[1] + NH + relay[1]) / 2 + 8, "manages", t, "start"))
    nx = noalbs[0] + 40
    stats = f"M{rx} {relay[1] + NH}V{noalbs[1] + NH / 2 - 18}Q{rx} {noalbs[1] + NH / 2} {rx + 18} {noalbs[1] + NH / 2}H{noalbs[0]}"
    b.append(f'<path d="{stats}" stroke="{t["border2"]}" stroke-width="2" stroke-dasharray="5 7"/>')
    b.append(edge_label((rx + noalbs[0]) / 2 + 8, noalbs[1] + NH / 2 - 12, "stats", t))
    b.append(f'<path d="M{nx} {noalbs[1]}V{obs[1] + NH}" stroke="{t["border2"]}" stroke-width="2" stroke-dasharray="5 7"/>')
    b.append(edge_label(nx + 12, (noalbs[1] + obs[1] + NH) / 2 + 6, "switches scenes", t, "start"))

    b.append(node(*enc, NW, NH, "phone", "Your encoder", "Moblin, IRL Pro or BELABOX", t))
    b.append(node(*relay, NW, NH, None, "OpenIRL Relay", "Bonds and relays at sub-second latency", t, True, True))
    b.append(node(*obs, NW, NH, "video", "OBS", "Or any other streaming software", t))
    b.append(node(*plat, NW, NH, "broadcast", "Your platform", "Twitch, YouTube, Kick and more", t))
    b.append(node(*console, NW, NH, "globe", "OpenIRL Console", "Streams, keys, URLs and live stats", t, True))
    b.append(node(*noalbs, NW, NH, "compass", "NOALBS", "Reads the relay stats", t))

    # legend
    lx, ly = 1054, 40
    b.append(f'<rect x="{lx}" y="{ly}" width="18" height="18" rx="5" fill="{t["card"]}" stroke="{t["brand"]}" stroke-width="2"/>')
    b.append(text("OpenIRL", "sans500", 16, lx + 28, ly + 15, t["text"]))
    b.append(f'<rect x="{lx}" y="{ly + 32}" width="18" height="18" rx="5" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.5"/>')
    b.append(text("Your tools", "sans500", 16, lx + 28, ly + 47, t["text"]))
    label = ("Your encoder sends over LTE, 5G and WLAN, bonded with SRTLA, to OpenIRL Relay. "
             "The relay passes the stream over SRT to OBS, which goes live on your platform. "
             "OpenIRL Console manages the relay; NOALBS reads its stats and switches scenes in OBS.")
    return svg(W, H, label, "".join(b), ANIM)


FEATURES = [
    ("link", "SRTLA bonding", "Bonds several mobile connections so your video signal arrives in one piece, even on the move. A single SRT connection works too."),
    ("bolt", "Sub-second latency", "The relay passes your stream on as it arrives. No transcoding: the same codec goes in and out."),
    ("globe", "OpenIRL Console", "Create streams in the browser. Each gets an ingest key and a player key. Copy the URLs or scan a QR code into Moblin or IRL Pro."),
    ("compass", "Stats for NOALBS", "Bitrate, round-trip time and dropped packets per stream, and per connection when bonded. NOALBS switches scenes based on them."),
    ("wrench", "Quick setup", "One script installs the relay with Docker on any x86-64 Linux server. You get HTTPS even without your own domain."),
    ("code", "Free to use", "The code is public. Stream with it for free, private or commercial, at any scale."),
]


def features(t: dict) -> str:
    cols, gap, W = 2, GAP, 1280
    cw = (W - gap * (cols - 1)) / cols
    size, lh = 20, 32
    wrapped = [FONTS["sans400"].wrap(d, size, cw - 72) for _, _, d in FEATURES]
    ch = 36 + 56 + 26 + 30 + 14 + max(len(w) for w in wrapped) * lh + 26
    rows = (len(FEATURES) + cols - 1) // cols
    H = rows * ch + (rows - 1) * gap
    b = []
    for i, ((ico, title, _), lines) in enumerate(zip(FEATURES, wrapped)):
        x = (i % cols) * (cw + gap)
        y = (i // cols) * (ch + gap)
        b.append(f'<rect x="{num(x + .75)}" y="{num(y + .75)}" width="{num(cw - 1.5)}" height="{num(ch - 1.5)}" rx="20" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.5"/>')
        b.append(f'<rect x="{num(x + 36)}" y="{num(y + 36)}" width="56" height="56" rx="16" fill="{t["tint"]}"/>')
        b.append(icon(ico, x + 50, y + 50, 28, t["brand"]))
        b.append(text(title, "display700", 28, x + 36, y + 36 + 56 + 26 + 24, t["text"], -0.01))
        for j, line in enumerate(lines):
            b.append(text(line, "sans400", size, x + 36, y + 36 + 56 + 26 + 30 + 14 + 22 + j * lh, t["text2"]))
    label = "Features: " + "; ".join(f"{ti}: {d}" for _, ti, d in FEATURES)
    return svg(W, H, label, "".join(b))


REPOS = {
    "openirl-relay": {
        "owner": "OpenIRL /",
        "badge": ("Core", "brand"),
        "side": "left",
        "desc": "The relay server. Takes your stream in over SRT or bonded SRTLA and passes it on at sub-second latency, with no transcoding.",
        "lang": "C++",
        "tags": ["SRT", "SRTLA", "Docker"],
        "cta": "View repository",
    },
    "openirl-console": {
        "owner": "OpenIRL /",
        "badge": ("Web UI", "brand"),
        "side": "right",
        "desc": "The web interface for your relay: create streams, copy keys and URLs, watch live stats and set up Moblin, IRL Pro, BELABOX, OBS and NOALBS.",
        "lang": "TypeScript",
        "tags": ["React Router", "Docker"],
        "cta": "View repository",
    },
    "srt": {
        "owner": "OpenIRL /",
        "badge": ("Fork", "neutral"),
        "side": "left",
        "desc": "Haivision SRT with a built-in SRTLA receiver. The relay uses it to take in bonded streams.",
        "lang": "C++",
        "tags": ["SRT", "SRTLA", "MPL-2.0"],
        "cta": "View repository",
    },
    "openirl-chat": {
        "owner": "App",
        "title": "OpenIRL Chat",
        "badge": ("In development", "warn"),
        "side": "right",
        "desc": "Twitch alerts for IRL streamers: collects the alerts of all your channels into one queue and plays them back as jingle, speech and an OBS overlay.",
        "lang": "iOS & Android",
        "tags": ["Closed source for now"],
        "cta": None,
    },
}


def repo_card(key: str, t: dict) -> str:
    r = REPOS[key]
    W, H, P = 640 - GAP // 2, 344, 40
    ox = GAP // 2 if r["side"] == "right" else 0
    title = r.get("title", key)
    b = [f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="28" fill="{t["card"]}" stroke="{t["brand"] if key == "openirl-relay" else t["border"]}" stroke-width="1.5"/>']
    b.append(icon("chat" if key == "openirl-chat" else "repo", P, P - 3, 22, t["text2"]))
    b.append(text(r["owner"], "sans500", 18, P + 32, P + 15, t["text2"]))
    label, kind = r["badge"]
    fg, bg = {"brand": (t["brand"], t["tint"]), "warn": (t["warn"], t["warn_tint"]),
              "neutral": (t["text2"], t["chip"])}[kind]
    p, _ = pill(W - P, P - 10, label, fg, bg, 16, "sans600", dot=kind == "warn", anchor="end")
    b.append(p)
    b.append(text(title, "display700", 38, P, P + 76, t["text"], -0.02))
    for i, line in enumerate(FONTS["sans400"].wrap(r["desc"], 20, W - 2 * P)):
        b.append(text(line, "sans400", 20, P, P + 124 + i * 32, t["text2"]))
    # footer: language, tags, call to action
    fy = H - P
    cta_x = W - P
    if r["cta"]:
        cw = width(r["cta"], "sans600", 18)
        cta_x = W - P - 26 - cw
        b.append(text(r["cta"], "sans600", 18, cta_x, fy, t["brand"]))
        b.append(arrow(W - P - 21, fy - 17, 21, t["brand"]))
    color = LANG_COLORS.get(r["lang"])
    x = P
    if color:
        b.append(f'<circle cx="{x + 7}" cy="{fy - 6}" r="7" fill="{color}"/>')
    else:
        b.append(icon("phone", x - 3, fy - 19, 21, t["text2"]))
    x += 24
    b.append(text(r["lang"], "sans500", 18, x, fy, t["text"]))
    x += width(r["lang"], "sans500", 18) + 16
    for tag in r["tags"]:
        p, w = pill(x, fy - 23, tag, t["text2"], t["chip"], 15, "sans500")
        if x + w > cta_x - 16:
            break
        b.append(p)
        x += w + 8
    alt = f"{title}: {r['desc']}"
    body = f'<g transform="translate({ox} 0)">{"".join(b)}</g>'
    return svg(W + GAP // 2, H, alt, body, ANIM if key == "openirl-chat" else "")


BUTTONS = {
    "setup": ("Set up your relay", "primary", None, True),
    "website": ("openirl.net", "secondary", "globe", False),
    "tip": ("Tip on StreamElements", "primary", "heart", False),
    "sponsor": ("Sponsor on GitHub", "secondary", "heart", False),
}


def button(key: str, t: dict) -> str:
    label, kind, ico, trailing_arrow = BUTTONS[key]
    size, H = 18, 56
    pad = 28
    tw = width(label, "sans600", size)
    W = pad * 2 + tw + (30 if ico else 0) + (28 if trailing_arrow else 0)
    if kind == "primary":
        fg = t["on_brand"]
        b = [f'<rect width="{num(W)}" height="{H}" rx="{H / 2}" fill="{t["brand"]}"/>']
    else:
        fg = t["text"]
        b = [f'<rect x="1" y="1" width="{num(W - 2)}" height="{H - 2}" rx="{H / 2 - 1}" fill="{t["card"]}" stroke="{t["border2"]}" stroke-width="2"/>']
    x = pad
    if ico:
        b.append(icon(ico, x, H / 2 - 11, 22, t["brand"] if kind == "secondary" else fg))
        x += 30
    b.append(text(label, "sans600", size, x, H / 2 + 6.5, fg))
    if trailing_arrow:
        b.append(arrow(x + tw + 8, H / 2 - 10, 20, fg))
    return svg(W, H, label, "".join(b))


def cta(t: dict) -> str:
    W, H = 1280, 250
    b = [
        "<defs>",
        f'<radialGradient id="g" cx="1" cy="0" r="1"><stop offset="0" stop-color="{t["brand"]}" stop-opacity="{t["glow"] * 1.3}"/><stop offset=".7" stop-color="{t["brand"]}" stop-opacity="0"/></radialGradient>',
        "</defs>",
        f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="28" fill="{t["card"]}" stroke="{t["border"]}" stroke-width="1.5"/>',
        f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="28" fill="url(#g)"/>',
    ]
    title = "Get involved"
    b.append(text(title, "display700", 48, 64, 110, t["text"], -0.02))
    b.append(text(".", "display700", 48, 64 + width(title, "display700", 48, -0.02) - 0.96, 110, t["brand"]))
    b.append(text("OpenIRL lives on its community. Bug report, feature request or pull", "sans400", 20, 64, 158, t["text2"]))
    b.append(text("request: every contribution counts.", "sans400", 20, 64, 190, t["text2"]))
    label = "Open an issue"
    tw = width(label, "sans600", 18)
    bw = tw + 56 + 28
    bx, by = W - 64 - bw, H / 2 - 28
    b.append(f'<rect x="{num(bx)}" y="{num(by)}" width="{num(bw)}" height="56" rx="28" fill="{t["brand"]}"/>')
    b.append(text(label, "sans600", 18, bx + 28, by + 34.5, t["on_brand"]))
    b.append(arrow(bx + 28 + tw + 8, by + 18, 20, t["on_brand"]))
    return svg(W, H, "Get involved. OpenIRL lives on its community. Bug report, feature request or pull request: every contribution counts.", "".join(b))


SECTIONS = {
    "how": ("How it works", "From the road to your stream", False),
    "features": ("Features", "What OpenIRL does", False),
    "code": ("Code", "The building blocks", False),
    "start": ("Quick start", "Your own relay in one command", False),
    "support": ("Support", "Keep OpenIRL on air", True),
}


def main() -> None:
    font_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    if not font_dir or not font_dir.is_dir():
        sys.exit(__doc__)
    FONTS.update(
        display500=Font(font_dir / "space-grotesk/space-grotesk-500.woff2"),
        display700=Font(font_dir / "space-grotesk/space-grotesk-700.woff2"),
        sans400=Font(font_dir / "dm-sans/dm-sans-400.woff2"),
        sans500=Font(font_dir / "dm-sans/dm-sans-500.woff2"),
        sans600=Font(font_dir / "dm-sans/dm-sans-600.woff2"),
    )
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = {"banner": banner, "diagram": diagram, "features": features, "cta": cta}
    jobs |= {f"section-{k}": (lambda t, v=v: section(v[0], v[1], t, v[2])) for k, v in SECTIONS.items()}
    jobs |= {f"repo-{k}": (lambda t, k=k: repo_card(k, t)) for k in REPOS}
    jobs |= {f"button-{k}": (lambda t, k=k: button(k, t)) for k in BUTTONS}
    for name, build in jobs.items():
        for theme, tokens in THEMES.items():
            GLYPHS.clear()
            (OUT / f"{name}-{theme}.svg").write_text(build(tokens), encoding="utf-8")
    print(f"wrote {len(jobs) * len(THEMES)} files to {OUT}")


if __name__ == "__main__":
    main()
