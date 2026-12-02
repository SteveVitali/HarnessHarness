"""raster — deterministic PNG writer + the double-frame glyph rasterizer
(REQ-XF-107). Stdlib `zlib`/`struct` only; no timestamps, fixed zlib
level, byte-stable across builds.

Glyph geometry (design/39 §Wordmark): a 32-unit canvas; two concentric
square frames — outer 24 units at offset 4, inner 16 units at offset 8 —
with 2-unit strokes; the needle is a 2-unit bar at x=15 spanning y=2..22.
The geometry is rectangles only, so pixels are exact.

R8.15 (REQ-LB-245, Q-L39; note 48 F18; ADR-0468) adds a hand-authored
5 × 7 bitmap font (``FONT``: the project's own glyph table — letters and
the punctuation the OG card needs, deliberately **no digits**, so the card
can never carry a result numeral) and the text-bearing OG card and the
180 px apple-touch icon, still rectangles only and byte-stable.
"""
import struct
import zlib

CANVAS = 32
OUTER = (4, 24)   # offset, size
INNER = (8, 16)
NEEDLE = (15, 2, 2, 20)  # x, y, w, h
STROKE = 2


def _ring(u, v, off, size, stroke):
    return (off <= u < off + size and off <= v < off + size and
            (u < off + stroke or u >= off + size - stroke or
             v < off + stroke or v >= off + size - stroke))


def glyph_pixel(u, v):
    """'ink' | 'needle' | None at unit coords (u, v) in [0, 32)."""
    nx, ny, nw, nh = NEEDLE
    if nx <= u < nx + nw and ny <= v < ny + nh:
        return "needle"
    if _ring(u, v, *OUTER, STROKE) or _ring(u, v, *INNER, STROKE):
        return "ink"
    return None


def paint_glyph(buf, img_w, img_h, ox, oy, scale, ink_rgba, needle_rgba):
    """Paint the glyph into an RGBA bytearray at pixel offset (ox, oy),
    `scale` device pixels per unit. Pixels are unit-exact (rectangles
    only), so output is byte-stable."""
    for py in range(img_h):
        for px in range(img_w):
            u = (px - ox) / scale
            v = (py - oy) / scale
            if not (0 <= u < CANVAS and 0 <= v < CANVAS):
                continue
            kind = glyph_pixel(u, v)
            if kind is None:
                continue
            rgba = needle_rgba if kind == "needle" else ink_rgba
            i = (py * img_w + px) * 4
            buf[i:i + 4] = bytes(rgba)


def write_png(width, height, rgba):
    """RGBA bytearray -> PNG bytes. 8-bit RGBA, filter 0 per scanline,
    fixed compression — deterministic."""
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))
    raw = b"".join(
        b"\x00" + bytes(rgba[y * width * 4:(y + 1) * width * 4])
        for y in range(height))
    return (b"\x89PNG\r\n\x1a\n" +
            chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress(raw, 9)) +
            chunk(b"IEND", b""))


def favicon_png(tokens, size=64):
    """Transparent-ground glyph PNG; frames in --ink, needle in --needle
    (light-theme token values — the PNG is theme-fixed, favicon.svg
    carries the media query)."""
    buf = bytearray(size * size * 4)
    ink = tuple(int(tokens["light"]["ink"][i:i + 2], 16) for i in (1, 3, 5)) + (255,)
    needle = tuple(int(tokens["light"]["needle"][i:i + 2], 16) for i in (1, 3, 5)) + (255,)
    paint_glyph(buf, size, size, 0, 0, size / CANVAS, ink, needle)
    return write_png(size, size, buf)


def _rgba(tokens, name):
    v = tokens["light"][name]
    return tuple(int(v[i:i + 2], 16) for i in (1, 3, 5)) + (255,)


# ── the 5 × 7 bitmap font (R8.15) ──────────────────────────────────────
# Each glyph: seven rows, top to bottom, of five bits (1 = ink). Hand-
# authored for this project; letters, space and . , : / - — ' · only.
FONT = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "C": "01110 10001 10000 10000 10000 10001 01110",
    "D": "11100 10010 10001 10001 10001 10010 11100",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "G": "01110 10001 10000 10111 10001 10001 01111",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "01110 00100 00100 00100 00100 00100 01110",
    "J": "00111 00010 00010 00010 00010 10010 01100",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "L": "10000 10000 10000 10000 10000 10000 11111",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "N": "10001 10001 11001 10101 10011 10001 10001",
    "O": "01110 10001 10001 10001 10001 10001 01110",
    "P": "11110 10001 10001 11110 10000 10000 10000",
    "Q": "01110 10001 10001 10001 10101 10010 01101",
    "R": "11110 10001 10001 11110 10100 10010 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
    "T": "11111 00100 00100 00100 00100 00100 00100",
    "U": "10001 10001 10001 10001 10001 10001 01110",
    "V": "10001 10001 10001 10001 10001 01010 00100",
    "W": "10001 10001 10001 10101 10101 10101 01010",
    "X": "10001 10001 01010 00100 01010 10001 10001",
    "Y": "10001 10001 10001 01010 00100 00100 00100",
    "Z": "11111 00001 00010 00100 01000 10000 11111",
    "a": "00000 00000 01110 00001 01111 10001 01111",
    "b": "10000 10000 10110 11001 10001 10001 11110",
    "c": "00000 00000 01110 10000 10000 10001 01110",
    "d": "00001 00001 01101 10011 10001 10001 01111",
    "e": "00000 00000 01110 10001 11111 10000 01110",
    "f": "00110 01001 01000 11100 01000 01000 01000",
    "g": "00000 01111 10001 10001 01111 00001 01110",
    "h": "10000 10000 10110 11001 10001 10001 10001",
    "i": "00100 00000 01100 00100 00100 00100 01110",
    "j": "00010 00000 00110 00010 00010 10010 01100",
    "k": "10000 10000 10010 10100 11000 10100 10010",
    "l": "01100 00100 00100 00100 00100 00100 01110",
    "m": "00000 00000 11010 10101 10101 10001 10001",
    "n": "00000 00000 10110 11001 10001 10001 10001",
    "o": "00000 00000 01110 10001 10001 10001 01110",
    "p": "00000 00000 11110 10001 11110 10000 10000",
    "q": "00000 00000 01101 10011 01111 00001 00001",
    "r": "00000 00000 10110 11001 10000 10000 10000",
    "s": "00000 00000 01110 10000 01110 00001 11110",
    "t": "01000 01000 11100 01000 01000 01001 00110",
    "u": "00000 00000 10001 10001 10001 10011 01101",
    "v": "00000 00000 10001 10001 10001 01010 00100",
    "w": "00000 00000 10001 10001 10101 10101 01010",
    "x": "00000 00000 10001 01010 00100 01010 10001",
    "y": "00000 00000 10001 10001 01111 00001 01110",
    "z": "00000 00000 11111 00010 00100 01000 11111",
    " ": "00000 00000 00000 00000 00000 00000 00000",
    ".": "00000 00000 00000 00000 00000 01100 01100",
    ",": "00000 00000 00000 00000 01100 00100 01000",
    ":": "00000 01100 01100 00000 01100 01100 00000",
    "/": "00000 00001 00010 00100 01000 10000 00000",
    "-": "00000 00000 00000 11111 00000 00000 00000",
    "—": "00000 00000 00000 11111 00000 00000 00000",
    "'": "01100 00100 01000 00000 00000 00000 00000",
    "·": "00000 00000 00000 01100 01100 00000 00000",
}
ADVANCE = 6  # five columns + one column of space, in font units


def text_width(text, scale):
    return len(text) * ADVANCE * scale


def paint_text(buf, img_w, x, y, text, scale, rgba):
    """Paint ``text`` with its top-left at (x, y), ``scale`` pixels per
    font unit. An unknown character (any digit among them) refuses: the
    card cannot carry a numeral (REQ-LB-245)."""
    if x + text_width(text, scale) > img_w:
        raise ValueError("raster: %r overflows the card at scale %d"
                         % (text, scale))
    px = bytes(rgba)
    for n, ch in enumerate(text):
        if ch not in FONT:
            raise ValueError("raster: no glyph for %r (the OG font carries "
                             "no digits by design)" % ch)
        for r, row in enumerate(FONT[ch].split()):
            for c, bit in enumerate(row):
                if bit != "1":
                    continue
                x0 = x + (n * ADVANCE + c) * scale
                y0 = y + r * scale
                for yy in range(y0, y0 + scale):
                    i = (yy * img_w + x0) * 4
                    buf[i:i + 4 * scale] = px * scale


def fill_rect(buf, img_w, x, y, w, h, rgba):
    px = bytes(rgba)
    for yy in range(y, y + h):
        i = (yy * img_w + x) * 4
        buf[i:i + 4 * w] = px * w


def og_png(tokens, width=1200, height=630, glyph_size=256, lines=None):
    """1200×630 social card on --paper (REQ-LB-245, Q-L39): the glyph,
    the wordmark ("Harness" in --ink, the second in --ink-2), a needle
    rule, the tagline and the URL in the bitmap font — no result
    numerals (the font has no digits), so it can never go stale.
    ``lines`` = (tagline lines, url); None keeps design/39's glyph-only
    card (the mock build)."""
    paper, ink = _rgba(tokens, "paper"), _rgba(tokens, "ink")
    ink2, needle = _rgba(tokens, "ink-2"), _rgba(tokens, "needle")
    buf = bytearray(paper * (width * height))
    if lines is None:
        size = 288
        paint_glyph(buf, width, height, (width - size) // 2,
                    (height - size) // 2, size / CANVAS, ink, needle)
        return write_png(width, height, buf)
    tagline, url = lines
    gx, gy = 72, (height - glyph_size) // 2
    paint_glyph(buf, width, height, gx, gy, glyph_size / CANVAS, ink, needle)
    tx = gx + glyph_size + 56
    paint_text(buf, width, tx, 120, "Harness", 8, ink)
    paint_text(buf, width, tx + text_width("Harness", 8), 120, "Harness", 8,
               ink2)
    fill_rect(buf, width, tx, 208, text_width("HarnessHarness", 8) - 8, 6,
              needle)
    for n, line in enumerate(tagline):
        paint_text(buf, width, tx, 248 + n * 52, line, 5, ink)
    paint_text(buf, width, tx, height - 120, url, 3, ink2)
    return write_png(width, height, buf)


def touch_icon_png(tokens, size=180):
    """The 180 px apple-touch icon (REQ-LB-244): the glyph on an opaque
    --paper ground (home screens do not composite transparency)."""
    buf = bytearray(_rgba(tokens, "paper") * (size * size))
    g = CANVAS * 5  # 160 px: an integer scale
    paint_glyph(buf, size, size, (size - g) // 2, (size - g) // 2, 5,
                _rgba(tokens, "ink"), _rgba(tokens, "needle"))
    return write_png(size, size, buf)
