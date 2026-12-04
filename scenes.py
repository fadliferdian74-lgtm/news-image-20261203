"""Flat editorial scenes for the 3 December 2026 broadsheet.

Each scene is drawn in a 620x300 view and placed into its panel with a
slice crop, so compositions keep their masses near the centre. The
grammar is the news-image kit's: gradient sky, far shapes desaturated,
mid shapes, vivid foreground, and shadows always tinted, never grey.
No scene carries text; the words live in the panel around it.
"""

INK = "#1a2332"
PAPER = "#f7f2e7"
RED = "#b33a2b"


def _f(v):
    return f"{v:.1f}"


def rect(x, y, w, h, fill, opacity=1.0):
    return (f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" '
            f'fill="{fill}" opacity="{opacity}"/>')


def rrect(x, y, w, h, r, fill, opacity=1.0):
    return (f'<rect x="{_f(x)}" y="{_f(y)}" width="{_f(w)}" height="{_f(h)}" '
            f'rx="{_f(r)}" fill="{fill}" opacity="{opacity}"/>')


def circ(cx, cy, r, fill, opacity=1.0):
    return (f'<circle cx="{_f(cx)}" cy="{_f(cy)}" r="{_f(r)}" '
            f'fill="{fill}" opacity="{opacity}"/>')


def ell(cx, cy, rx, ry, fill, opacity=1.0):
    return (f'<ellipse cx="{_f(cx)}" cy="{_f(cy)}" rx="{_f(rx)}" ry="{_f(ry)}" '
            f'fill="{fill}" opacity="{opacity}"/>')


def poly(points, fill, opacity=1.0):
    pts = " ".join(f"{_f(x)},{_f(y)}" for x, y in points)
    return f'<polygon points="{pts}" fill="{fill}" opacity="{opacity}"/>'


def path(d, fill, stroke=None, sw=0, opacity=1.0):
    s = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{s} opacity="{opacity}"/>'


def line(x1, y1, x2, y2, stroke, sw=5, opacity=1.0):
    return (f'<line x1="{_f(x1)}" y1="{_f(y1)}" x2="{_f(x2)}" y2="{_f(y2)}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" '
            f'opacity="{opacity}"/>')


def sky(uid, top, bottom):
    return (f'<defs><linearGradient id="sky-{uid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
            + rect(0, 0, 620, 300, f"url(#sky-{uid})"))


def shadow(cx, cy, rx, ry, tint, opacity=0.28):
    return ell(cx, cy, rx, ry, tint, opacity)


def person(cx, base, h, color=INK):
    """Simple standing figure: head, torso, legs."""
    head_r = h * 0.11
    return (circ(cx, base - h + head_r, head_r, color)
            + path(f"M{cx - h * 0.16},{base - h * 0.42} Q{cx},{base - h * 0.52} "
                   f"{cx + h * 0.16},{base - h * 0.42} L{cx + h * 0.13},{base} "
                   f"L{cx + h * 0.03},{base} L{cx},{base - h * 0.3} "
                   f"L{cx - h * 0.03},{base} L{cx - h * 0.13},{base} Z", color))


def seated(cx, table_y, h, color=INK):
    """Seated figure behind a table line, head and shoulders."""
    return (circ(cx, table_y - h * 0.52, h * 0.17, color)
            + path(f"M{cx - h * 0.3},{table_y} Q{cx},{table_y - h * 0.55} "
                   f"{cx + h * 0.3},{table_y} Z", color))


def flag(x, y, w, h, bands, pole=True):
    out = line(x, y - 6, x, y + h + 26, "#5a4632", 5) if pole else ""
    band_h = h / len(bands)
    for i, c in enumerate(bands):
        out += rect(x, y + i * band_h, w, band_h + 0.5, c)
    return out


def flame(cx, base, w, h, fill):
    d = (f"M{cx},{base} C{cx - w * 0.5},{base - h * 0.35} {cx - w * 0.22},"
         f"{base - h * 0.62} {cx},{base - h} C{cx + w * 0.22},{base - h * 0.62} "
         f"{cx + w * 0.5},{base - h * 0.35} {cx},{base} Z")
    return path(d, fill)


def puffs(cx, cy, r, color, seed=3, spread=2.4, opacity=0.85):
    out, x = "", cx
    for i in range(5):
        rr = r * (1 - i * 0.11)
        out += circ(x, cy - i * r * 0.42, rr, color, opacity)
        x += ((seed * (i + 2)) % 5 - 2) * spread
    return out


def burst(cx, cy, r, fill):
    """Twelve-point explosion star."""
    import math
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    return poly(pts, fill)


def rain(x0, x1, y0, y1, color, n=16, slant=14):
    out = ""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n
        out += line(x, y0 + (i % 4) * 9, x - slant, y0 + (i % 4) * 9 + 34,
                    color, 4, 0.55)
    return out


# ------------------------------------------------------------------ scenes

def blast():
    s = sky("blast", "#e8b48f", "#f6d9a8")
    s += circ(520, 52, 30, "#f4a259")
    # far skyline, desaturated
    for x, w, h, c in [(10, 62, 120, "#a9805f"), (84, 48, 92, "#b08a63"),
                       (470, 58, 108, "#a9805f"), (540, 70, 132, "#96755a")]:
        s += rect(x, 268 - h, w, h, c)
    # mid buildings
    for x, w, h in [(150, 74, 150), (238, 60, 118), (330, 84, 168)]:
        s += rect(x, 268 - h, w, h, "#7c5a41")
        for wy in range(268 - h + 14, 250, 24):
            for wx in range(x + 10, x + w - 10, 18):
                s += rect(wx, wy, 8, 11, "#f6d9a8", 0.85)
    s += rect(0, 268, 620, 32, "#8a6844")
    s += burst(310, 120, 74, "#e4572e")
    s += burst(310, 120, 44, "#f2a03d")
    s += burst(310, 120, 22, "#f7f2e7")
    s += puffs(322, 66, 26, "#6e5138", seed=4)
    s += puffs(286, 52, 19, "#82644a", seed=7)
    return s


def missile():
    s = sky("missile", "#a8c6e0", "#e8eef2")
    s += circ(84, 48, 26, "#f2c14e")
    # skyline
    for x, w, h in [(0, 70, 84), (86, 52, 118), (150, 66, 96), (430, 60, 104),
                    (505, 84, 76), (300, 54, 64)]:
        s += rect(x, 272 - h, w, h, "#5d7186")
    s += rect(0, 272, 620, 28, "#46586a")
    # incoming arc and missile
    s += path("M60,36 Q300,4 452,120", "none", stroke="#e4572e", sw=5,
              opacity=0.75)
    s += path("M438,104 L478,140 L452,148 L428,122 Z", "#8d99ae")
    s += flame(424, 128, 26, 44, "#e4572e")
    # interceptor streak and burst
    s += path("M560,268 Q520,190 470,140", "none", stroke="#2b5ea7", sw=5,
              opacity=0.8)
    s += burst(462, 128, 40, "#f2c14e")
    s += burst(462, 128, 22, "#f7f2e7")
    return s


def tanker():
    s = sky("tanker", "#f0c297", "#f7e3bb")
    s += circ(548, 54, 28, "#e4572e")
    s += rect(0, 208, 620, 92, "#2e6f8e")
    for i in range(7):
        s += ell(50 + i * 88, 232 + (i % 3) * 18, 26, 5, "#7fb3c8", 0.7)
    # hull and deck
    s += shadow(310, 226, 240, 13, "#1d4e63")
    s += path("M70,208 L550,208 L522,244 L104,244 Z", "#37424e")
    s += rect(70, 196, 480, 13, RED)
    for i in range(5):
        s += rrect(118 + i * 82, 158, 66, 38, 3, ["#3f7d5d", "#40618e",
                                                  "#8e5a3c", "#5d7186",
                                                  "#7a4a6e"][i])
    s += rect(486, 128, 40, 68, "#d9d3c3")
    s += rect(494, 104, 24, 26, "#37424e")
    # flame and smoke at the bow, mine buoy nearby
    s += flame(120, 196, 52, 74, "#e4572e")
    s += flame(120, 196, 30, 46, "#f2a03d")
    s += puffs(128, 108, 20, "#4a4a44", seed=5)
    s += circ(566, 226, 13, INK) + circ(566, 213, 4, RED)
    return s


def chip():
    s = sky("chip", "#274058", "#3d5a76")
    # capitol dome silhouette behind
    s += ell(310, 268, 300, 120, "#1d3247")
    s += path("M210,268 Q310,168 410,268 Z", "#47617c")
    s += rect(302, 128, 16, 34, "#47617c") + circ(310, 122, 11, "#47617c")
    s += rect(196, 268, 228, 10, "#47617c")
    # the chip
    for i in range(6):
        x = 178 + i * 44
        s += rect(x, 66, 10, 26, "#c8a24a") + rect(x, 228, 10, 26, "#c8a24a")
    for i in range(3):
        y = 108 + i * 44
        s += rect(140, y, 26, 10, "#c8a24a") + rect(454, y, 26, 10, "#c8a24a")
    s += rrect(166, 92, 288, 136, 10, "#151f2b")
    s += rrect(196, 118, 228, 84, 6, "#22384f")
    # circuit traces
    for d in ["M228,160 H300 V138", "M392,160 H330 V182", "M262,138 V118",
              "M358,182 V202"]:
        s += path(d, "none", stroke="#57b6a9", sw=5, opacity=0.9)
    s += circ(300, 138, 6, "#57b6a9") + circ(330, 182, 6, "#57b6a9")
    s += circ(262, 118, 6, "#57b6a9") + circ(358, 202, 6, "#57b6a9")
    return s


def storm():
    s = sky("storm", "#e2725b", "#e8a37c")
    s += circ(112, 62, 40, "#d94836")
    s += circ(112, 62, 54, "#e4572e", 0.35)
    # sea of clouds / heat haze hills
    s += path("M0,238 Q160,196 320,232 T620,226 V300 H0 Z", "#7a4a6e")
    s += path("M0,262 Q200,232 400,258 T620,252 V300 H0 Z", "#5d3a56")
    # storm cloud mass
    for cx, cy, r in [(392, 92, 46), (448, 74, 56), (508, 94, 44),
                      (452, 110, 52)]:
        s += circ(cx, cy, r, "#3c3f4a")
    s += rect(352, 96, 210, 26, "#3c3f4a")
    # lightning and rain
    s += poly([(452, 128), (428, 188), (448, 188), (424, 244), (476, 172),
               (454, 172), (478, 128)], "#f2c14e")
    s += rain(370, 560, 150, 260, "#31435c", 12)
    # thermometer
    s += rrect(66, 120, 17, 108, 8, "#f7f2e7")
    s += rrect(70.5, 148, 8, 76, 4, RED)
    s += circ(74.5, 236, 17, RED)
    return s


def flood():
    s = sky("flood", "#8fa8ba", "#c3d2dc")
    s += rain(20, 600, 8, 120, "#54708a", 22)
    # houses, far row
    for x, c in [(36, "#7d8ea0"), (470, "#7d8ea0")]:
        s += rect(x, 132, 104, 74, c)
        s += poly([(x - 10, 132), (x + 52, 96), (x + 114, 132)], "#54687c")
    # near house
    s += shadow(310, 238, 150, 10, "#476b84")
    s += rect(228, 118, 164, 102, "#a4553f")
    s += poly([(212, 118), (310, 66), (408, 118)], "#6e3a2c")
    s += rect(292, 158, 36, 62, "#4a3226")
    s += rect(244, 138, 26, 26, "#f2c14e") + rect(350, 138, 26, 26, "#f2c14e")
    # water
    s += rect(0, 208, 620, 92, "#3d6e8f")
    for i in range(9):
        s += ell(40 + i * 72, 226 + (i % 3) * 22, 30, 5, "#8fc3dd", 0.8)
    s += rect(0, 208, 620, 5, "#d7e7ef")
    return s


def vote():
    s = sky("vote", "#a8c6e0", "#eef0e4")
    s += circ(540, 46, 25, "#f2c14e")
    # parliament: dome and columns
    s += path("M190,120 Q310,44 430,120 Z", "#8d5a3c")
    s += rect(302, 52, 16, 22, "#8d5a3c")
    s += rect(170, 120, 280, 14, "#6e452c")
    for i in range(6):
        s += rect(190 + i * 44, 134, 16, 84, "#e8ddc8")
    s += rect(170, 218, 280, 12, "#6e452c")
    # ballot box and paper in front
    s += shadow(310, 272, 120, 9, "#7d94a8")
    s += rrect(238, 226, 144, 46, 5, RED)
    s += rect(262, 220, 96, 8, INK)
    s += poly([(282, 224), (338, 224), (330, 184), (290, 184)], "#ffffff")
    s += circ(310, 202, 9, "#2e7d4f")
    return s


def summit():
    s = sky("summit", "#b84a39", "#e0a37c")
    # flags: China and North Korea, simplified bands
    s += flag(96, 58, 108, 66, ["#c8102e"])
    s += circ(122, 82, 11, "#f2c14e")
    s += flag(424, 58, 108, 66, ["#024fa2", "#ffffff", "#ed1c27",
                                 "#ffffff", "#024fa2"])
    # table and two seated figures
    s += rect(120, 218, 380, 16, "#5a4632")
    s += rect(150, 234, 18, 42, "#5a4632") + rect(452, 234, 18, 42, "#5a4632")
    s += seated(226, 218, 96, INK)
    s += seated(394, 218, 96, INK)
    s += rect(0, 276, 620, 24, "#8a4a38")
    return s


def courthouse():
    s = sky("courthouse", "#c9d6df", "#eef0e4")
    s += poly([(110, 84), (510, 84), (310, 30)], "#7d6a4f")
    s += circ(310, 62, 10, "#7d6a4f")
    s += rect(120, 84, 380, 13, "#8d7a5c")
    for i in range(5):
        s += rect(150 + i * 76, 97, 26, 118, "#e8ddc8")
        s += rect(144 + i * 76, 90, 38, 8, "#cbb894")
    s += rect(120, 215, 380, 13, "#8d7a5c")
    s += rect(96, 228, 428, 12, "#7d6a4f")
    # gavel
    s += line(392, 236, 452, 268, "#5a4632", 11)
    s += rect(428, 214, 52, 20, "#8d5a3c")
    s += rect(420, 210, 12, 28, "#a86a3c") + rect(476, 210, 12, 28, "#a86a3c")
    s += ell(452, 282, 44, 7, "#5a4632")
    return s


def patrol():
    s = sky("patrol", "#7fb0d6", "#dcebf2")
    s += circ(70, 44, 24, "#f2c14e")
    # power plant on shore
    s += rect(428, 128, 150, 92, "#8d99ae")
    s += rect(470, 88, 26, 44, "#6e7b8c") + rect(516, 100, 20, 32, "#6e7b8c")
    s += poly([(492, 148), (478, 178), (490, 178), (480, 202), (502, 168),
               (492, 168), (504, 148)], "#f2c14e")
    s += rect(0, 220, 620, 80, "#2e6f8e")
    # patrol boat
    s += shadow(210, 238, 170, 10, "#1d4e63")
    s += path("M52,232 L368,232 L336,262 L92,262 Z", "#e8e4da")
    s += rect(52, 220, 316, 12, "#37424e")
    s += rect(150, 184, 120, 36, "#f7f2e7")
    s += rect(286, 196, 44, 24, "#f7f2e7")
    s += line(120, 220, 120, 158, "#37424e", 6)
    s += flag(120, 158, 34, 22, ["#2b5ea7", "#ffffff", "#d43d2a"], pole=False)
    for i in range(6):
        s += ell(60 + i * 96, 252 + (i % 2) * 16, 24, 4, "#8fc3dd", 0.8)
    return s


def ballot():
    s = sky("ballot", "#f2d38a", "#f7ead0")
    s += circ(310, 66, 34, "#e8a33d")
    # ribbons in Ethiopia's colours
    s += path("M0,252 Q160,226 320,248 T620,240 V300 H0 Z", "#2e7d4f")
    s += path("M0,268 Q180,246 360,264 T620,258 V300 H0 Z", "#c8102e")
    # big ballot box
    s += shadow(310, 252, 130, 10, "#b98a4a")
    s += rrect(222, 158, 176, 94, 7, "#e8e4da")
    s += rect(246, 150, 128, 10, INK)
    s += poly([(272, 154), (348, 154), (338, 108), (282, 108)], "#ffffff")
    s += path("M292,128 l13,13 l24,-26", "none", stroke="#2e7d4f", sw=7)
    # raised hand beside it
    s += path("M452,252 V168 q0,-14 12,-14 q10,0 10,12 V150 q0,-12 11,-12 "
              "q10,0 10,12 v-6 q0,-11 10,-11 q10,0 10,11 v44 q0,40 -28,64 Z",
              "#a86a3c")
    return s


def tents():
    s = sky("tents", "#6d7f92", "#a8b6c2")
    s += rain(16, 604, 6, 130, "#43586e", 24)
    s += rect(0, 232, 620, 68, "#54626e")
    # tent rows
    def tent(x, y, w, c):
        h = w * 0.52
        return (poly([(x, y), (x + w / 2, y - h), (x + w, y)], c)
                + poly([(x + w * 0.38, y), (x + w / 2, y - h * 0.52),
                        (x + w * 0.62, y)], "#37424e"))
    s += tent(36, 226, 128, "#8d99ae") + tent(196, 232, 148, "#a89a7c")
    s += tent(384, 224, 122, "#7d94a8") + tent(520, 234, 92, "#96897a")
    s += tent(120, 250, 104, "#7a6a8e") + tent(300, 254, 118, "#8d99ae")
    s += tent(452, 252, 104, "#a89a7c")
    # puddles
    for i in range(7):
        s += ell(52 + i * 84, 268 + (i % 3) * 12, 30, 5, "#b9cdd9", 0.85)
    return s


def football():
    s = sky("football", "#274a2e", "#3d6e42")
    # floodlights
    for x in (52, 520):
        s += line(x + 24, 96, x + 24, 168, "#22301f", 7)
        s += rrect(x, 58, 48, 38, 4, "#22301f")
        for r in range(2):
            for c in range(3):
                s += circ(x + 12 + c * 12, 68 + r * 14, 4, "#f7f2c8")
    # pitch
    s += rect(0, 168, 620, 132, "#3f7d46")
    for i in range(6):
        s += rect(i * 104, 168, 52, 132, "#468a4d", 0.55)
    s += line(0, 168, 620, 168, "#f7f2e7", 4)
    s += path("M276,234 a34,34 0 1,0 68,0 a34,34 0 1,0 -68,0", "none",
              stroke="#f7f2e7", sw=4)
    # goal and ball
    s += path("M508,240 V182 H596 V240", "none", stroke="#f7f2e7", sw=5)
    s += circ(196, 224, 27, "#ffffff")
    s += poly([(196, 208), (212, 220), (207, 236), (185, 236), (180, 220)],
              INK)
    s += shadow(196, 256, 30, 5, "#2c5a33")
    return s


SCENES = {
    "blast": blast,
    "missile": missile,
    "tanker": tanker,
    "chip": chip,
    "storm": storm,
    "flood": flood,
    "vote": vote,
    "summit": summit,
    "courthouse": courthouse,
    "patrol": patrol,
    "ballot": ballot,
    "tents": tents,
    "football": football,
}
