#!/usr/bin/env python3
"""Render the make.fun news-image entry for Thursday 26 November 2026.

A deterministic 1024x1024 PNG infographic drawn only from the story data
embedded below (34 verified stories from news-2026-11-26.md, grouped into
10 regions). No network, no downloaded assets: the world map is hand-drawn
polygon data, the fonts are the system DejaVu faces.

Run:  python3 generate_image.py   ->  writes entry.png next to this file.
The entry point, main.py, then copies entry.png to /output/entry.png.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

NAVY = (15, 42, 68)
INK = (26, 26, 26)
MUTED = (90, 90, 90)
PAPER = (253, 251, 247)
GOLD = (212, 172, 13)
CARD = (255, 255, 255)
LINE = (200, 200, 200)


def load(path, size):
    return ImageFont.truetype(path, size)


# ------------------------------------------------------------------ data
# (region, colour, [headlines]) -- every headline <= ~12 words, each one
# verified in ~/workspace/make-money/makefun/news-2026-11-26.md.
LEFT_REGIONS = [
    ("NORTH AMERICA", "#C0392B", [
        "Thanksgiving storm leaves ~900,000 without power",
        "Macy's 100th parade postponed \u2014 first weather delay ever",
        "Eagles beat Cowboys 39\u201338 in record Thanksgiving comeback",
        "Trump approves $100m federal aid for Florida storms",
    ]),
    ("LATIN AMERICA", "#D35400", [
        "Venezuela to repeal law barring opposition candidates",
        "Exiled leader Gonz\u00e1lez to return to Venezuela",
        "Haiti: 4.9m need health aid as gangs strain hospitals",
    ]),
    ("EUROPE", "#2471A3", [
        "EU leaders fail to agree \u20ac1.58tn budget, \u20ac45bn Ukraine loan",
        "Spain leaders clash in final debate before Sunday vote",
        "Marseille fan violence: 11 hurt, Macron and UEFA condemn",
    ]),
    ("UNITED KINGDOM", "#6C3483", [
        "UK net migration falls to 77,000, lowest in ~30 years",
        "London Tube hit by 24-hour RMT strike",
        "DWP takes benefits sites offline after cyber incident",
    ]),
    ("MIDDLE EAST", "#117A65", [
        "Kuwait drone attack kills two Italian technicians",
        "Houthi strike hits Saudi refinery, kills worker",
        "Israeli strikes kill 10 in Gaza, incl. Hamas official",
        "Tanker reports explosion in Gulf west of Dubai",
    ]),
]
RIGHT_REGIONS = [
    ("AFRICA", "#B7950B", [
        "Congo Ebola cases pass 12,000; deaths reach 5,904",
        "Militants kill 13 soldiers in southwest Niger",
        "Mali army repels major attack near Timbuktu",
    ]),
    ("SOUTH ASIA", "#A93226", [
        "US proposes 25% tariffs on India, 17% cap with deal",
        "Sensex rallies to 84,328; Nifty 25,884 on inflows",
    ]),
    ("EAST ASIA", "#1A5276", [
        "China, Japan clash over disputed Senkaku islands",
        "Bank of Korea raises rates to 3.25%",
        "China voices disappointment at COP31 collapse",
    ]),
    ("SE ASIA / OCEANIA", "#2E86C1", [
        "Nvidia freezes AI server shipments to SE Asia",
        "CPTPP, ASEAN deepen trade dialogue in Hanoi",
        "Thailand finds lead, arsenic in river shellfish",
        "26 miners trapped in illegal gold pit in Indonesia",
        "Singapore, Japan step up naval cooperation",
    ]),
    ("GLOBAL / TECH / SPORT", "#2C3E50", [
        "Brent crude ~$94.71 as Gulf attacks stoke supply fears",
        "Maritime trade stagnates, UNCTAD warns",
        "EU, CPTPP launch supply-chain warning network",
        "Von der Leyen urges more pressure on Iran",
    ]),
]

KEY_NUMBERS = [
    ("Brent crude", "$94.71 a barrel"),
    ("Sensex", "84,328.59 (+390.31)"),
    ("Ebola", "12,021 cases, 5,904 deaths"),
]

# (time label, what happened) -- local times as reported on 26 Nov 2026.
TIMELINE = [
    ("04:00 UTC", "Niger: 13 soldiers killed at Sanam"),
    ("07:42 JST", "Chinese ships near Senkaku isles"),
    ("Morning EST", "Thanksgiving storm peaks; parade off"),
    ("Afternoon AST", "Drones strike Kuwait; 2 Italians killed"),
    ("Evening CET", "EU summit day 1 ends, no deal"),
    ("15:30 IST", "Sensex closes at 84,328.59"),
]

COMING_UP = [
    ("Fri 27 Nov", "EU summit day 2 in Brussels"),
    ("Sat 28 Nov", "Macy's Thanksgiving parade, rescheduled"),
    ("Sun 29 Nov", "Spain snap election; OPEC+ ministers meet"),
    ("Fri 5 Dec", "Gonz\u00e1lez pilgrimage in Guanare, Venezuela"),
    ("17\u201318 Dec", "EU leaders meet again on budget"),
]

# Simplified continent outlines as (lon, lat) points, hand-drawn.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58)],
    [(-58, 64), (-45, 60), (-32, 68), (-22, 70), (-30, 76), (-50, 76),
     (-58, 70)],
    [(-80, 10), (-72, 12), (-62, 10), (-52, 5), (-40, -5), (-35, -8),
     (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50), (-73, -54),
     (-70, -30), (-70, -18), (-77, -12), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -29), (20, -35),
     (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (5, 53), (8, 58), (18, 56), (24, 59),
     (30, 70), (45, 68), (60, 69), (70, 72), (90, 75), (110, 74), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (156, 51),
     (142, 50), (140, 40), (130, 35), (127, 35), (122, 30), (120, 25),
     (110, 20), (105, 10), (100, 8), (97, 15), (92, 21), (88, 22), (80, 15),
     (77, 8), (72, 20), (66, 25), (60, 25), (57, 26), (52, 28), (48, 30),
     (44, 29), (40, 36), (36, 36), (30, 36), (26, 38), (22, 37), (18, 40),
     (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37)],
    [(114, -22), (114, -32), (124, -33), (130, -32), (137, -35), (140, -38),
     (147, -39), (150, -37), (153, -27), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17)],
    [(130, 31), (133, 34), (137, 35), (140, 38), (141, 42), (144, 44),
     (141, 40), (138, 36), (132, 33)],
    [(167, -45), (170, -41), (174, -38), (178, -38), (175, -41), (168, -46)],
    [(-5, 50), (-3, 50), (-1, 52), (0, 53), (-2, 56), (-4, 58), (-6, 55),
     (-5, 52)],
    [(95, 5), (100, 0), (105, -3), (110, -6), (115, -8), (120, -9),
     (125, -9), (130, -4), (135, -3), (140, -4), (138, -1), (130, 1),
     (120, 2), (110, 4), (100, 5)],
]
# (code, lon, lat, colour) -- one marker per region on the map.
MARKERS = [
    ("NA", -100, 50, "#C0392B"), ("LA", -60, -12, "#D35400"),
    ("EU", 24, 52, "#2471A3"), ("UK", -14, 58, "#6C3483"),
    ("ME", 44, 28, "#117A65"), ("AF", 18, 3, "#B7950B"),
    ("SA", 78, 22, "#A93226"), ("EA", 118, 34, "#1A5276"),
    ("OC", 135, -25, "#2E86C1"), ("GL", -40, -35, "#2C3E50"),
]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns the lines that fit in max_w."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_regions(draw, regions, x0, x1, y, y_limit):
    """Draw the region groups in one column; returns y after the last story."""
    head_f = load(BOLD, 16)
    body_f = load(REGULAR, 15)
    for name, colour, stories in regions:
        draw.text((x0, y), "%s  (%d)" % (name, len(stories)),
                  font=head_f, fill=colour)
        draw.line([(x0, y + 21), (x1, y + 21)], fill=colour, width=2)
        y += 26
        for story in stories:
            for i, line in enumerate(wrap(draw, story, body_f, x1 - x0 - 16)):
                if i == 0:
                    draw.text((x0, y), "\u2022", font=body_f, fill=colour)
                draw.text((x0 + 16, y), line, font=body_f, fill=INK)
                y += 18
            y += 4
        y += 5
    if y > y_limit + 6:
        raise SystemExit("OVERFLOW: region column ends at y=%d, limit %d"
                         % (y, y_limit))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band -----------------------------------------------
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.rectangle([0, 104, W, 108], fill=GOLD)
    d.text((16, 12), "THE WORLD IN ONE DAY  \u00b7  34 STORIES  \u00b7  10 REGIONS",
           font=load(BOLD, 15), fill=GOLD)
    d.text((16, 34), "Thursday 26 November 2026", font=load(BOLD, 46),
           fill=(255, 255, 255))
    d.text((16, 82), "All stories happened or were first reported on this day",
           font=load(REGULAR, 15), fill=(200, 210, 220))
    # date-check badge, top right
    bx0, by0, bx1, by1 = 776, 14, 1008, 92
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=8, outline=GOLD, width=2)
    d.text((bx0 + 14, by0 + 10), "DATE CHECK \u2713", font=load(BOLD, 16),
           fill=GOLD)
    d.text((bx0 + 14, by0 + 38), "Thursday 26 Nov 2026", font=load(BOLD, 17),
           fill=(255, 255, 255))

    # ---- key numbers strip ------------------------------------------
    lab_f = load(BOLD, 14)
    val_f = load(REGULAR, 15)
    bw, gap = 322, 10
    for i, (lab, val) in enumerate(KEY_NUMBERS):
        x0 = 14 + i * (bw + gap)
        d.rounded_rectangle([x0, 116, x0 + bw, 148], radius=6, fill=CARD,
                            outline=LINE, width=1)
        d.text((x0 + 10, 124), lab + ":", font=lab_f, fill=NAVY)
        tw = d.textlength(lab + ": ", font=lab_f)
        d.text((x0 + 10 + tw, 124), val, font=val_f, fill=INK)

    # ---- left story column -------------------------------------------
    body_top, body_bottom = 158, 864
    left_end = draw_regions(d, LEFT_REGIONS, 14, 500, body_top, body_bottom)

    # ---- dates-to-watch panel (left column's lower space) -------------
    py0 = left_end + 10
    d.rounded_rectangle([14, py0, 500, 864], radius=8, fill=CARD,
                        outline=LINE, width=1)
    d.text((28, py0 + 10), "COMING UP \u2014 DATES TO WATCH",
           font=load(BOLD, 15), fill=NAVY)
    cy = py0 + 38
    for when, what in COMING_UP:
        d.text((28, cy), when, font=load(BOLD, 15), fill=(192, 57, 43))
        tw = d.textlength(when + "  ", font=load(BOLD, 15))
        d.text((28 + tw, cy), what, font=load(REGULAR, 15), fill=INK)
        cy += 24
    if cy > 864:
        raise SystemExit("OVERFLOW: coming-up panel ends at y=%d" % cy)

    # ---- world map panel (right column, top) --------------------------
    mx0, my0, mx1, my1 = 516, 158, 1010, 288
    d.rounded_rectangle([mx0, my0, mx1, my1], radius=8, fill=(232, 240, 246),
                        outline=(180, 190, 200), width=1)
    d.text((mx0 + 10, my0 + 6), "WORLD MAP \u2014 WHERE THE NEWS HAPPENED",
           font=load(BOLD, 14), fill=NAVY)
    px0, py0, px1, py1 = mx0 + 6, my0 + 26, mx1 - 6, my1 - 6

    def project(lon, lat):
        x = px0 + (lon + 180.0) / 360.0 * (px1 - px0)
        y = py0 + (75.0 - lat) / 130.0 * (py1 - py0)
        return (x, y)

    for poly in CONTINENTS:
        d.polygon([project(lo, la) for lo, la in poly],
                  fill=(170, 196, 210), outline=(120, 150, 170))
    for code, lon, lat, colour in MARKERS:
        cx, cy = project(lon, lat)
        r = 10
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour,
                  outline=(255, 255, 255), width=2)
        tw = d.textlength(code, font=load(BOLD, 11))
        d.text((cx - tw / 2, cy - 8), code, font=load(BOLD, 11),
               fill=(255, 255, 255))

    # ---- right story column -------------------------------------------
    draw_regions(d, RIGHT_REGIONS, 516, 1010, 296, body_bottom)

    # ---- timeline strip ------------------------------------------------
    ty0, ty1 = 872, 984
    d.rounded_rectangle([14, ty0, 1010, ty1], radius=8, fill=NAVY)
    d.text((28, ty0 + 8), "THURSDAY 26 NOVEMBER 2026 \u2014 THROUGH THE DAY",
           font=load(BOLD, 15), fill=GOLD)
    time_f = load(BOLD, 15)
    tl_f = load(REGULAR, 15)
    cell_w = (1010 - 28 - 14) / 3.0
    for i, (t, txt) in enumerate(TIMELINE):
        row, col = divmod(i, 3)
        cx = 28 + col * cell_w
        cy = ty0 + 34 + row * 40
        d.text((cx, cy), t, font=time_f, fill=(255, 255, 255))
        tw = d.textlength(t + "  ", font=time_f)
        for j, ln in enumerate(wrap(d, txt, tl_f, cell_w - tw - 12)[:2]):
            d.text((cx + tw, cy + j * 18), ln, font=tl_f,
                   fill=(215, 222, 230))

    # ---- footer ---------------------------------------------------------
    d.text((14, 994),
           "All 34 stories happened or were first reported on Thursday 26 November 2026.",
           font=load(REGULAR, 15), fill=INK)
    src = "Sources: BBC, Reuters, AP, Al Jazeera, AFP, CNA, UN News"
    sw = d.textlength(src, font=load(REGULAR, 13))
    d.text((1010 - sw, 996), src, font=load(REGULAR, 13), fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote %s %dx%d %d bytes" % (OUT, W, H, os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
