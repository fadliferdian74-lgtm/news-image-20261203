"""Assemble the 3 December 2026 broadsheet page and render page.png.

Layout, in a 1024x1024 page: a giant serif date masthead under the red
kicker THE WORLD ON ONE PAGE, header counters, THE DAY IN UTC and THE
DAY IN NUMBERS strips, thirteen illustrated panels, a WHERE IT HAPPENED
dot-grid map with numbered pins beside a DATE CHECK box, the remaining
twenty stories as numbered one-liners in three columns, and a footer
with the chip legend. Sources print directly beneath every story.

Text is measured with PIL against the real font files so nothing
overflows its box; the page is drawn as SVG, rendered at twice size
with cairosvg and downscaled with PIL for a sharp finish. The map's
land dots and projection come from the news-image kit's worldmap
module, used at build time only; the pins are drawn here.
"""

import sys
from pathlib import Path
from xml.sax.saxutils import escape

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, "/home/hatch/workspace/news-image-kit")

from PIL import ImageFont

import scenes
import stories
import worldmap

# ------------------------------------------------------------------ fonts
FONT_DIR = Path("/usr/share/fonts/truetype")
SERIF = str(FONT_DIR / "dejavu/DejaVuSerif-Bold.ttf")
SANS = str(FONT_DIR / "dejavu/DejaVuSans.ttf")
SANS_B = str(FONT_DIR / "dejavu/DejaVuSans-Bold.ttf")
DISPLAY = str(FONT_DIR / "noto/NotoSerifDisplay-Black.ttf")

_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(path, int(size * 4))
    return _cache[key]


def width(text, path, size):
    return font(path, size).getlength(text) / 4.0


def wrap(text, path, size, max_w):
    """Greedy word wrap measured against the real font."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if width(trial, path, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ svg in
INK = "#1a2332"
PAPER = "#f7f2e7"
RED = "#b33a2b"
MUTED = "#5d6a7a"
PANEL_BG = "#fffdf6"
STATUS_COLORS = {"CONFIRMED": "#2e7d4f", "OFFICIAL": "#2b5ea7",
                 "REPORTED": "#a86a12"}

F_SERIF = "'DejaVu Serif', serif"
F_SANS = "'DejaVu Sans', sans-serif"
F_DISPLAY = "'Noto Serif Display', 'DejaVu Serif', serif"

WARNINGS = []


def text(x, y, s, size, family=F_SANS, fill=INK, anchor="start",
         weight="normal", spacing=0, style=""):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    st = f' font-style="{style}"' if style else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" '
            f'font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{sp}{st}>{escape(s)}</text>')


def rect(x, y, w, h, fill, stroke=None, sw=0, opacity=1.0):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" '
            f'fill="{fill}"{s} fill-opacity="{opacity}"/>')


def circ(cx, cy, r, fill):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"/>'


def check_fit(label, lines, path, size, max_w, max_lines):
    for ln in lines:
        if width(ln, path, size) > max_w + 1:
            WARNINGS.append(f"{label}: line too wide: {ln!r}")
    if len(lines) > max_lines:
        WARNINGS.append(f"{label}: {len(lines)} lines > {max_lines}")


# ------------------------------------------------------------------ panels
def source_row(x, y, story):
    """Status chip and the story's sources, beneath the story."""
    color = STATUS_COLORS[story["status"]]
    out = circ(x + 4, y - 3, 4, color)
    out += text(x + 12, y, story["status"], 8, F_SANS, color, weight="bold",
                spacing=0.5)
    sx = x + 12 + width(story["status"], SANS_B, 8) + 12
    out += text(sx, y, "SOURCES", 7.5, F_SANS, MUTED, weight="bold")
    out += text(sx + width("SOURCES", SANS_B, 7.5) + 5, y,
                story["sources"], 8.5, F_SANS, INK, weight="bold")
    return out


def source_block_stacked(x, y_status, y_sources, story):
    """Mini-panel source block: status line, sources on their own line."""
    color = STATUS_COLORS[story["status"]]
    out = circ(x + 4, y_status - 3, 4, color)
    out += text(x + 12, y_status, story["status"], 8, F_SANS, color,
                weight="bold", spacing=0.5)
    sx = x + 12 + width(story["status"], SANS_B, 8) + 12
    out += text(sx, y_status, "SOURCES", 7.5, F_SANS, MUTED, weight="bold")
    out += text(x, y_sources, story["sources"], 8.5, F_SANS, INK,
                weight="bold")
    return out


def panel(x, y, w, h, story, num, ill_h, head_size, head_lh, body_size,
          body_lh, body_lines, stacked=False):
    out = rect(x, y, w, h, PANEL_BG, INK, 1.2)
    # illustration strip across the top, scene slice-cropped to fill
    out += (f'<svg x="{x + 1:.1f}" y="{y + 1:.1f}" width="{w - 2:.1f}" '
            f'height="{ill_h:.1f}" viewBox="0 0 620 300" '
            f'preserveAspectRatio="xMidYMid slice">'
            + scenes.SCENES[story["scene"]]() + "</svg>")
    # number badge over the illustration's top-left corner
    out += rect(x, y, 21, 21, RED)
    out += text(x + 10.5, y + 15, str(num), 12, F_SANS, "#ffffff",
                anchor="middle", weight="bold")
    # place label on a paper chip at the illustration's top-right
    pw = width(story["place"], SANS_B, 8.5) + 12
    out += rect(x + w - pw - 4, y + 4, pw, 15, PAPER, opacity=0.92)
    out += text(x + w - pw + 2, y + 15.5, story["place"], 8.5, F_SANS, RED,
                weight="bold", spacing=0.6)
    tx = x + 10
    ty = y + ill_h + 2
    head = wrap(story["headline"], SERIF, head_size, w - 20)
    check_fit(f"panel {num} headline", head, SERIF, head_size, w - 20, 2)
    for ln in head:
        ty += head_lh
        out += text(tx, ty, ln, head_size, F_SERIF, INK, weight="bold")
    body = wrap(story["body"], SANS, body_size, w - 20)
    check_fit(f"panel {num} body", body, SANS, body_size, w - 20, body_lines)
    for ln in body:
        ty += body_lh
        out += text(tx, ty, ln, body_size, F_SANS, INK)
    if ty > y + h - (24 if stacked else 13):
        WARNINGS.append(f"panel {num}: text runs into source row")
    if stacked:
        out += source_block_stacked(tx, y + h - 16, y + h - 5, story)
    else:
        out += source_row(tx, y + h - 5, story)
    return out


# ------------------------------------------------------------------ strips
def header():
    out = text(26, 26, "THE WORLD ON ONE PAGE", 15, F_SANS, RED,
               weight="bold", spacing=3)
    out += text(998, 26, "ONE DAY · ONE PAGE · EVERY STORY SOURCED", 10,
                F_SANS, MUTED, anchor="end", weight="bold", spacing=1)
    out += text(512, 84, "THURSDAY 3 DECEMBER 2026", 52, F_DISPLAY, INK,
                anchor="middle", weight="900")
    out += rect(26, 96, 972, 3, INK) + rect(26, 101, 972, 1, INK)
    out += text(512, 118, "33 STORIES · 6 CONTINENTS · 27 DATELINES · "
                          "EVERY STORY SOURCED TWICE", 13, F_SANS, INK,
                anchor="middle", weight="bold", spacing=1)
    entries = [f"{h} {p} — {t}" for h, p, t in stories.TIMELINE]
    line1 = "THE DAY IN UTC — " + " · ".join(entries[:4])
    line2 = " · ".join(entries[4:])
    for label, ln in (("utc1", line1), ("utc2", line2)):
        if width(ln, SANS, 9.8) > 972:
            WARNINGS.append(f"{label} too wide")
    out += rect(26, 126, 972, 0.8, MUTED)
    out += text(26, 139, line1, 9.8, F_SANS, INK)
    out += text(26, 152, line2, 9.8, F_SANS, INK)
    # THE DAY IN NUMBERS
    out += rect(26, 159, 972, 0.8, MUTED)
    col_w = 972 / 6
    for i, (big, label) in enumerate(stories.NUMBERS):
        cx = 26 + i * col_w
        out += rect(cx + 2, 166, 22, 3, RED)
        out += text(cx + 2, 190, big, 23, F_SERIF, INK, weight="bold")
        ly = 190
        for ln in label.split("\n"):
            ly += 10.5
            out += text(cx + 2, ly, ln, 8.3, F_SANS, MUTED)
    out += rect(26, 214, 972, 0.8, MUTED)
    return out


def map_band(y):
    h = 172
    out = rect(26, y, 396, h, PANEL_BG, INK, 1.2)
    out += text(36, y + 17, "WHERE IT HAPPENED", 12, F_SANS, INK,
                weight="bold", spacing=1)
    out += text(36, y + 30, "Pins mark the thirteen panel stories.",
                8.5, F_SANS, MUTED)
    out += text(36, y + 42, stories.REGION_COUNTS, 7.9, F_SANS, INK,
                weight="bold")
    # dot-grid world from the kit's Natural Earth dots, scaled to fit
    scale = 0.40
    tx = 26 + (396 - 620 * scale) / 2
    ty = y + 46
    dots = "".join(
        f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="3.4" fill="#8a97a8"/>'
        for dx, dy in worldmap.land_dots())
    out += f'<g transform="translate({tx:.1f},{ty:.1f}) scale({scale})">{dots}</g>'
    # pins drawn in page coordinates so the numerals stay legible
    for num, lon, lat in stories.PINS:
        px, py = worldmap.project(lon, lat)
        cx, cy = tx + px * scale, ty + py * scale
        out += circ(cx, cy, 6.8, RED)
        out += (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6.8" fill="none" '
                f'stroke="{INK}" stroke-width="0.8"/>')
        out += text(cx, cy + 3.4, str(num), 9.5, F_SANS, "#ffffff",
                    anchor="middle", weight="bold")
    # DATE CHECK
    out += rect(434, y, 564, h, PANEL_BG, INK, 1.2)
    out += text(444, y + 17, "DATE CHECK — LEFT OUT ON PURPOSE", 12,
                F_SANS, RED, weight="bold", spacing=1)
    dy = y + 38
    for headline, when in stories.DATE_CHECK:
        out += text(444, dy, headline, 10.5, F_SERIF, INK, weight="bold")
        hw = width(headline, SERIF, 10.5)
        out += text(444 + hw + 8, dy, f"— {when}", 9.5, F_SANS, MUTED)
        dy += 17
    out += text(444, dy + 6, "Each was a big story — of another day. This "
                             "page carries 3 December only.", 9.5, F_SANS,
                INK, style="italic")
    out += text(444, dy + 22, "Stories are dated by when they happened or "
                              "were first reported, in any time zone.",
                9.5, F_SANS, INK, style="italic")
    return out


def one_liners(y):
    out = text(26, y, "THE REST OF THE DAY — IN ONE LINE EACH", 11.5,
               F_SANS, INK, weight="bold", spacing=1)
    out += rect(26, y + 5, 972, 1.4, INK)
    top = y + 20
    row_h = 17
    cols = [26, 354, 682]
    for i, (place, headline, sources, status) in enumerate(
            stories.ONE_LINERS):
        num = 14 + i
        cx = cols[i // 7]
        cy = top + (i % 7) * row_h
        line1 = f"{num} · {place} — {headline}"
        if width(line1, SANS_B, 9.3) > 306:
            WARNINGS.append(f"one-liner {num} too wide: {line1!r}")
        out += text(cx, cy, line1, 9.3, F_SANS, INK, weight="bold")
        color = STATUS_COLORS[status]
        out += circ(cx + 3, cy + 6.5, 3, color)
        out += text(cx + 10, cy + 9, status, 7.3, F_SANS, color,
                    weight="bold")
        sx = cx + 10 + width(status, SANS_B, 7.3) + 8
        out += text(sx, cy + 9, sources, 7.8, F_SANS, MUTED, weight="bold")
    return out


def footer():
    out = rect(26, 1008, 972, 0.8, MUTED)
    legend = ("CHIPS: ● CONFIRMED = TWO OR MORE OUTLETS · ● OFFICIAL = ON "
              "THE RECORD · ● REPORTED = ONE OUTLET, FRAMED AS REPORTED")
    out += text(26, 1020, legend, 7.8, F_SANS, MUTED, weight="bold")
    out += text(998, 1020, "DRAWN BY PROGRAM · SOURCES BENEATH EVERY STORY",
                7.8, F_SANS, MUTED, anchor="end", weight="bold")
    return out


def build_svg():
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1024" '
             'height="1024" viewBox="0 0 1024 1024">']
    parts.append(rect(0, 0, 1024, 1024, PAPER))
    parts.append(header())
    p = stories.PANELS
    parts.append(panel(26, 222, 480, 126, p[0], 1, 40, 18, 19, 10, 12, 2))
    parts.append(panel(518, 222, 480, 126, p[1], 2, 40, 18, 19, 10, 12, 2))
    for row, yy in ((0, 355), (1, 472)):
        for col in range(3):
            idx = 2 + row * 3 + col
            parts.append(panel(26 + col * 328, yy, 316, 110, p[idx],
                               idx + 1, 30, 14, 16, 9.6, 11, 3))
    for col in range(5):
        idx = 8 + col
        parts.append(panel(26 + col * 196, 589, 186, 92, p[idx], idx + 1,
                           18, 12, 13, 9, 10.5, 2, stacked=True))
    parts.append(map_band(688))
    parts.append(one_liners(872))
    parts.append(footer())
    parts.append("</svg>")
    return "".join(parts)


def main():
    svg = build_svg()
    Path("/tmp/page.svg").write_text(svg)
    import cairosvg
    raw = cairosvg.svg2png(bytestring=svg.encode(),
                           output_width=2048, output_height=2048)
    from io import BytesIO
    from PIL import Image
    img = Image.open(BytesIO(raw)).resize((1024, 1024), Image.LANCZOS)
    out = Path(__file__).resolve().parent / "page.png"
    img.save(out, optimize=True)
    size = out.stat().st_size
    print(f"page.png: {img.size[0]}x{img.size[1]}, {size} bytes")
    if size > 1_048_576:
        img.convert("RGB").quantize(colors=256, method=Image.FASTOCTREE) \
            .save(out, optimize=True)
        print(f"quantized: {out.stat().st_size} bytes")
    for w in WARNINGS:
        print("WARNING:", w)
    if not WARNINGS:
        print("no layout warnings")


if __name__ == "__main__":
    main()
