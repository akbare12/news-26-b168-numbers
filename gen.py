#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261126 (V164 broadsheet split).
Layout V164: masthead / DATE CHECK strip / H1+H2 row / H3 banner /
10 cards 5x2 / map (left) + ALSO 37 (right). All facts 26 Nov 2026 (Thu).
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 38, 63)
NAVY2 = (28, 52, 84)
RED = (179, 39, 30)
AMBER = (242, 201, 76)
CARD_BG = (255, 255, 255)
BORDER = (200, 192, 172)
OCEAN = (191, 217, 232)
LAND = (217, 201, 163)
LAND_EDGE = (150, 130, 95)
GREY = (90, 90, 90)
CHIP = (179, 39, 30)
CHIP2 = (20, 38, 63)

FD = "/usr/share/fonts/truetype/dejavu/"
FS = "/usr/share/fonts/truetype/liberation/"


def F(path, size):
    return ImageFont.truetype(path, size)


F_MAST = F(FD + "DejaVuSerif-Bold.ttf", 30)
F_MAST_SUB = F(FD + "DejaVuSans-Bold.ttf", 11)
F_SEC = F(FD + "DejaVuSans-Bold.ttf", 11)
F_H1T = F(FD + "DejaVuSans-Bold.ttf", 21)
F_H2T = F(FD + "DejaVuSans-Bold.ttf", 17)
F_H3T = F(FD + "DejaVuSans-Bold.ttf", 19)
F_DECK = F(FD + "DejaVuSans.ttf", 11)
F_WHY = F(FD + "DejaVuSans-Bold.ttf", 10)
F_CARD_T = F(FD + "DejaVuSans-Bold.ttf", 12)
F_CARD_D = F(FD + "DejaVuSans.ttf", 10)
F_ALSO = F(FD + "DejaVuSans.ttf", 9)
F_DATE = F(FD + "DejaVuSans-Bold.ttf", 10)
F_MAP = F(FD + "DejaVuSans.ttf", 9)
F_PIN = F(FD + "DejaVuSans-Bold.ttf", 8)
F_BADGE = F(FD + "DejaVuSans-Bold.ttf", 12)
F_TAG = F(FD + "DejaVuSans-Bold.ttf", 10)
F_FOOT = F(FD + "DejaVuSans.ttf", 9)

DATE_CHECK_LINES = [
    "DATE CHECK \u00b7 NOT 26 NOV \u2014 COP31 failed 22 Nov \u00b7 Shenzhou-24 launched 25 Nov \u00b7 Cairo tanker blast, 31 dead, 25 Nov \u00b7 Cartagena hostages freed 25 Nov",
    "Australia\u2013Solomon pact 25 Nov \u00b7 UK energy prices +26% announced 25 Nov \u00b7 Huawei convicted 24 Nov",
]
DATE_CHECK_ITEMS = [
    "COP31 failed 22 Nov",
    "Shenzhou-24 launched 25 Nov",
    "Cairo tanker blast, 31 dead, 25 Nov",
    "Cartagena hostages freed 25 Nov",
    "Australia\u2013Solomon pact 25 Nov",
    "UK energy prices +26% announced 25 Nov",
    "Huawei convicted 24 Nov",
]

HERO1 = {
    "kicker": "NEW YORK \u00b7 THANKSGIVING  [C]",
    "title": "MACY'S 100TH PARADE\nPOSTPONED BY STORM",
    "badge": "100TH",
    "deck": "The 100th Macy's Thanksgiving Parade is postponed \u2014 the first weather delay in its history \u2014 as a major East Coast storm brings 60 mph gusts. Rescheduled Sat 28 Nov, 08:30 ET.",
    "why": "WHY IT MATTERS: America's most-watched parade, on Thanksgiving itself, yields to weather for the first time in a century.",
}
HERO2 = {
    "kicker": "STRAIT OF HORMUZ  [CL]",
    "title": "IRGC: 2 TANKERS HIT\nMINES IN HORMUZ",
    "badge": "2M BARRELS",
    "deck": "Iran's IRGC claims two tankers hit sea mines in the northern Strait of Hormuz; one supertanker carried over 2M barrels. Claim unverified.",
    "why": "WHY IT MATTERS: Threat to the world's busiest oil chokepoint.",
}
HERO3 = {
    "kicker": "GLOBAL MARKETS  [C]",
    "title": "TRUMP TARIFFS: MARKETS REBOUND",
    "badge": "14 PARTNERS",
    "deck": "European and Asian markets rebound as Trump's tariff salvo looks milder than feared: no stacking on July tariffs.",
    "why": "WHY IT MATTERS: The world's biggest trade shock is repriced in a day \u2014 Wall Street shut for Thanksgiving.",
}

CARDS = [
    ("GAZA", "[C]", "Hamas education deputy killed in Gaza",
     "Abu Nada and wife killed in Deir al-Balah; 9 dead overnight."),
    ("KYIV", "[C]", "Russian ballistic missiles hit Kyiv mall",
     "Seven wounded in mall strike; 113 drones fired."),
    ("BOGOR", "[C]", "Flooded gold mine: 13 dead, 13 missing",
     "Illegal Bogor mine floods 100m underground after heavy rain."),
    ("NETANYAHU", "[R]", "Judge urges Netanyahu bribery charge dropped",
     "Court urges prosecutors to drop Case 4000, the bribery count."),
    ("N. KOREA", "[R]", "Kim tours nuclear plant, urges tactical nukes",
     "Kim pushes wider tactical nuclear arms, state media says."),
    ("SPACEX", "[C]", "FCC clears SpaceX plan for 1M satellites",
     "Starmind orbital data centres approved 25 Nov; a US first."),
    ("UK", "[C]", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS figures show."),
    ("RUSSIA", "[C]", "Russia approves record military budget",
     "Defence spending hits a post-Soviet high."),
    ("BANGKOK", "[C]", "Oil depot blast injures 7 in Bangkok",
     "Bangkok oil depot blast; evacuation alert, out in ~30 min."),
    ("GERMANY", "[R]", "2 Iraqis held over German synagogue plot",
     "Arrests in Cologne, Heidelberg over alleged March plot."),
]

ALSO = [
    "Eisenkot wins first Israel coalition deal [C]",
    "Merz warns Russia's aims go beyond Ukraine [C]",
    "UK on alert over drone threat to airbases [C]",
    "Norse Atlantic halts flights, warns bankruptcy [C]",
    "Poundland in administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Zelensky rejects Belarus offer of Moscow flight [C]",
    "Kushner calls Putin 'grandmaster of politics' [C]",
    "Estonia decides to close its border [C]",
    "Copernicus confirms longest stretch above 2\u00b0C [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "US Bitcoin ETFs: record $4.94bn Nov outflows [C]",
    "Kharkiv strike kills couple, aged 37 and 38 [C]",
    "Kryvyi Rih: 18 wounded in Russian strikes [C]",
    "Ukraine drones hit Savasleyka, 5 jets damaged [C]",
    "Subkhankulovo pump station burns, Bashkortostan [C]",
    "UN rights chief Turk warns of Gaza atrocity risk [C]",
    "OPEC+ to meet 29 Nov on 2027 output [C]",
    "UKMTO: blast 50 nm west of Dubai, crew safe [C]",
    "Philadelphia Thanksgiving parade also cancelled [C]",
    "Iranian drone kills 2 Italians in Kuwait [C]",
    "Guinea-Bissau delays elections to Nov 2028 [C]",
    "Kenya cult leader convicted of terror charges [C]",
    "Iraq closes 2 crossings in Kurdistan region [C]",
    "India police rescue 164 held in cyber-fraud racket [C]",
    "US, Qatar to help Venezuela clear bank arrears [R]",
    "De Cos chosen as next ECB president [C]",
    "Spain to hold snap elections on Sunday [C]",
    "Bank of Korea raises rate to 3.25% [C]",
    "Storm cuts power to ~900,000; 2,000+ flights late [C]",
    "Trump asks Putin to pull back in Europe [C]",
    "Qatar, Egypt leaders discuss Gaza ceasefire [C]",
    "Jazan refinery hit kills 1, halts operations [C]",
    "Five European nations buy 430 CV90 vehicles [C]",
    "Myanmar rejects parts of ICJ Rohingya ruling [C]",
    "Abrego Garcia reaches Spain after US case ends [C]",
]

# pins: (number, label, lon, lat, dx_px, dy_px) offset for close pairs
PINS = [
    (1, "New York", -74.0, 40.7, 0, 0),
    (2, "Hormuz", 56.5, 26.5, 0, 0),
    (3, "Kyiv", 30.5, 50.4, 0, 0),
    (4, "Gaza", 34.7, 31.5, 0, 0),
    (5, "Bogor", 106.8, -7.0, 0, 0),
    (6, "Bangkok", 100.5, 13.8, 0, 0),
    (7, "London", -0.1, 51.5, 0, 0),
    (8, "New Delhi", 77.2, 28.6, 0, 0),
    (9, "Pyongyang", 125.8, 39.0, 0, 0),
    (10, "Moscow", 37.6, 55.7, 14, -8),
    (11, "Nairobi", 36.8, -1.3, 0, 0),
]
PIN_R = 7

NA = [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 57),
      (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
      (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9),
      (-79, 9), (-80, 8), (-77, 4), (-77, 7), (-76, 10), (-72, 12), (-68, 11),
      (-62, 9), (-58, 6), (-53, 4), (-50, 0), (-44, -2), (-40, -3), (-35, -6),
      (-35, -9), (-39, -17), (-41, -23), (-48, -28), (-52, -32), (-58, -35),
      (-62, -40), (-65, -45), (-68, -50), (-65, -55), (-68, -55), (-70, -50),
      (-73, -44), (-72, -37), (-70, -30), (-70, -23), (-72, -18), (-77, -12),
      (-81, -6), (-81, -3), (-80, 3), (-81, 25), (-76, 35), (-75, 39),
      (-70, 42), (-68, 44), (-65, 44), (-60, 46), (-55, 47), (-60, 50),
      (-65, 50), (-68, 55), (-70, 58), (-75, 62), (-80, 66), (-85, 66),
      (-90, 68), (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71),
      (-165, 68)]
GREENLAND = [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-25, 70),
             (-20, 74), (-25, 76), (-35, 78), (-50, 80), (-58, 76), (-62, 72)]
AFRICA = [(-17, 15), (-17, 20), (-15, 27), (-10, 30), (-6, 33), (-1, 35),
          (5, 37), (10, 37), (11, 34), (15, 32), (20, 32), (25, 32), (30, 31),
          (32, 31), (34, 28), (35, 24), (37, 20), (38, 18), (40, 15), (43, 12),
          (46, 11), (51, 11), (51, 6), (48, 2), (42, -2), (40, -6), (40, -10),
          (36, -18), (33, -25), (28, -32), (20, -35), (17, -32), (15, -27),
          (13, -20), (12, -15), (13, -10), (9, -2), (9, 4), (4, 6), (-2, 5),
          (-8, 5), (-13, 8), (-17, 12)]
EURASIA = [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
           (-2, 50), (0, 51), (3, 53), (5, 53), (8, 55), (8, 57), (10, 59),
           (6, 62), (5, 60), (10, 64), (13, 66), (18, 69), (25, 71), (30, 70),
           (35, 68), (40, 68), (45, 68), (50, 69), (55, 69), (60, 69),
           (66, 69), (72, 71), (75, 73), (80, 73), (85, 75), (95, 76),
           (105, 77), (110, 74), (115, 73), (120, 73), (130, 72), (140, 72),
           (150, 70), (158, 69), (162, 66), (170, 66), (178, 65), (178, 62),
           (170, 60), (162, 60), (158, 56), (156, 52), (150, 59), (142, 55),
           (142, 50), (140, 45), (135, 43), (130, 42), (127, 40), (126, 38),
           (122, 39), (120, 35), (122, 31), (120, 28), (118, 25), (112, 22),
           (109, 20), (108, 18), (106, 16), (105, 10), (104, 9), (101, 7),
           (100, 6), (98, 8), (97, 10), (95, 15), (93, 18), (91, 22),
           (89, 22), (86, 20), (84, 19), (80, 17), (80, 13), (77, 8),
           (75, 10), (73, 16), (70, 20), (67, 24), (64, 25), (61, 25),
           (58, 25), (56, 26), (54, 26), (52, 25), (50, 26), (48, 30),
           (47, 30), (44, 29), (42, 27), (40, 25), (39, 21), (39, 18),
           (38, 16), (37, 15), (35, 13), (34, 12), (33, 12), (32, 12),
           (35, 29), (34.3, 31), (35, 33), (35.5, 34), (36, 36), (33, 36), (30, 36), (27, 37),
           (26, 38), (23, 36), (22, 37), (19, 40), (15, 40), (12, 44),
           (8, 44), (6, 43), (3, 43), (0, 40), (-2, 37), (-6, 36)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-2, 51)]
JAPAN = [(130, 31), (132, 33), (134, 34), (137, 35), (139, 35), (140, 38),
         (141, 41), (142, 44), (144, 44), (143, 42), (141, 39), (140, 36),
         (138, 34), (135, 33), (132, 31)]
SUMATRA = [(95, 5), (98, 3), (101, 0), (104, -3), (106, -6), (104, -6),
           (101, -3), (98, 1)]
JAVA = [(105, -6), (108, -7), (111, -7), (114, -8), (114, -9), (110, -8),
        (107, -8)]
BORNEO = [(109, 1), (111, 2), (114, 4), (117, 2), (117, -2), (115, -4),
          (112, -4), (110, -2)]
NEWGUINEA = [(131, -1), (136, -2), (141, -3), (141, -8), (137, -8), (132, -4)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
             (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24),
              (44, -25), (43, -21)]
NZ = [(167, -45), (170, -43), (173, -41), (175, -38), (177, -38),
      (175, -40), (172, -43), (168, -46)]
CONTINENTS = [NA, GREENLAND, AFRICA, EURASIA, UK, JAPAN, SUMATRA, JAVA,
              BORNEO, NEWGUINEA, AUSTRALIA, MADAGASCAR, NZ]

# ---- helpers: text tracking + asserts -------------------------------------
TEXTS = []   # (bbox, parent_bbox, label)
ARTS = []    # (bbox, label) illustration rects (not chips/backgrounds)


def track(bbox, parent, label):
    TEXTS.append((tuple(bbox), tuple(parent), label))


def draw_text(d, xy, s, font, fill, parent, label, anchor="la"):
    """Draw text, record its exact bbox, assert inside parent with >=2px margin."""
    d.text(xy, s, font=font, fill=fill, anchor=anchor)
    bb = d.textbbox(xy, s, font=font, anchor=anchor)
    track(bb, parent, label)
    return bb


def wrap(d, s, font, max_w):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, s, font, fill, max_w, parent, label, lh=None):
    lines = wrap(d, s, font, max_w)
    lh = lh or int(font.size * 1.25)
    for i, ln in enumerate(lines):
        draw_text(d, (x, y + i * lh), ln, font, fill, parent, f"{label} L{i+1}")
    return lines


def rect(d, box, **kw):
    d.rectangle(box, **kw)
    return tuple(box)


def assert_all_text_inside():
    bad = []
    for bb, par, lab in TEXTS:
        if not (bb[0] >= par[0] + 2 and bb[1] >= par[1] + 2
                and bb[2] <= par[2] - 2 and bb[3] <= par[3] - 2):
            bad.append((lab, bb, par))
    assert not bad, f"text outside parent: {bad[:5]}"


def assert_no_art_overlap():
    bad = []
    for bb, par, lab in TEXTS:
        for ab, alab in ARTS:
            # pin numbers are map annotations drawn on their own pin circles
            if lab.startswith("pin") and alab == "world map":
                continue
            if bb[0] < ab[2] and bb[2] > ab[0] and bb[1] < ab[3] and bb[3] > ab[1]:
                bad.append((lab, bb, alab, ab))
    assert not bad, f"text/art overlap: {bad[:5]}"


def point_in_poly(lon, lat, poly):
    inside, n = False, len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (
                lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def on_land(lon, lat):
    return any(point_in_poly(lon, lat, p) for p in CONTINENTS)


def project(lon, lat, x0, y0, s, lat_top=84.0):
    return (x0 + (lon + 180.0) * s, y0 + (lat_top - lat) * s)


def unproject(x, y, x0, y0, s, lat_top=84.0):
    return ((x - x0) / s - 180.0, lat_top - (y - y0) / s)

# ---- drawing ---------------------------------------------------------------
def draw_masthead(d):
    box = (0, 0, W, 58)
    rect(d, box, fill=NAVY)
    draw_text(d, (16, 12), "THE WORLD IN ONE PAGE", F_MAST, (255, 255, 255),
              box, "masthead title")
    draw_text(d, (1008, 10), "THURSDAY 26 NOVEMBER 2026", F_MAST_SUB,
              (255, 255, 255), box, "masthead date", anchor="ra")
    draw_text(d, (1008, 30), "50 STORIES \u00b7 10 REGIONS", F_MAST_SUB,
              (242, 201, 76), box, "masthead count", anchor="ra")


def draw_datecheck(d):
    box = (16, 64, 1008, 108)
    rect(d, box, fill=AMBER, outline=BORDER)
    draw_text(d, (24, 69), DATE_CHECK_LINES[0], F_DATE, INK, box, "datecheck L1")
    draw_text(d, (24, 87), DATE_CHECK_LINES[1], F_DATE, INK, box, "datecheck L2")


def chip(d, x, y, s, font, fg, bg, parent, label):
    w = int(d.textlength(s, font=font)) + 12
    h = font.size + 8
    rect(d, (x, y, x + w, y + h), fill=bg)
    draw_text(d, (x + 6, y + 4), s, font, fg, parent, label)
    return w


def draw_hero1(d):
    box = (16, 114, 620, 318)
    rect(d, box, fill=CARD_BG, outline=BORDER)
    art = (392, 124, 608, 308)
    ARTS.append((art, "hero1 balloons"))
    rect(d, art, fill=(168, 196, 222))
    # skyline
    for bx, bh in [(398, 40), (420, 62), (448, 48), (476, 70), (508, 44),
                   (536, 58), (564, 38), (588, 52)]:
        rect(d, (bx, 308 - bh, bx + 20, 308), fill=(90, 110, 140))
    # balloons: big ellipses with stripes
    for cx, cy, rx, ry, col in [(450, 175, 34, 42, (179, 39, 30)),
                                (520, 160, 28, 36, (20, 38, 63)),
                                (575, 185, 22, 28, (242, 201, 76))]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col,
                  outline=(255, 255, 255), width=2)
        d.line([cx, cy + ry, cx, cy + ry + 12], fill=INK, width=2)
    draw_text(d, (28, 122), HERO1["kicker"], F_TAG, RED, box, "h1 kicker")
    chip(d, 28, 140, HERO1["badge"], F_BADGE, (255, 255, 255), CHIP, box, "h1 badge")
    y = 172
    for ln in HERO1["title"].split("\n"):
        draw_text(d, (28, y), ln, F_H1T, INK, box, "h1 title")
        y += 25
    lines = draw_wrapped(d, 28, y + 4, HERO1["deck"], F_DECK, INK, 352, box, "h1 deck")
    assert len(lines) <= 4, f"h1 deck lines {len(lines)}"
    wy = y + 4 + len(lines) * 13 + 6
    draw_wrapped(d, 28, wy, HERO1["why"], F_WHY, NAVY2, 352, box, "h1 why")


def draw_hero2(d):
    box = (628, 114, 1008, 318)
    rect(d, box, fill=CARD_BG, outline=BORDER)
    art = (638, 124, 998, 188)
    ARTS.append((art, "hero2 tanker"))
    rect(d, art, fill=(52, 84, 110))
    # sea + tanker silhouette + flame
    rect(d, (638, 164, 998, 188), fill=(30, 58, 80))
    d.polygon([(660, 164), (960, 164), (940, 146), (680, 146)], fill=(20, 20, 20))
    rect(d, (700, 128, 730, 146), fill=(20, 20, 20))
    rect(d, (760, 134, 800, 146), fill=(20, 20, 20))
    d.polygon([(850, 146), (862, 126), (874, 146)], fill=(242, 150, 40))
    d.polygon([(858, 146), (866, 132), (874, 146)], fill=(255, 220, 90))
    draw_text(d, (640, 194), HERO2["kicker"], F_TAG, RED, box, "h2 kicker")
    chip(d, 640, 208, HERO2["badge"], F_BADGE, (255, 255, 255), CHIP, box, "h2 badge")
    y = 232
    for ln in HERO2["title"].split("\n"):
        draw_text(d, (640, y), ln, F_H2T, INK, box, "h2 title")
        y += 20
    lines = draw_wrapped(d, 640, y + 2, HERO2["deck"], F_CARD_D, INK, 356, box,
                         "h2 deck", lh=12)
    assert len(lines) <= 2, f"h2 deck lines {len(lines)}"
    draw_text(d, (640, y + 2 + len(lines) * 12 + 2), HERO2["why"], F_WHY,
              NAVY2, box, "h2 why")


def draw_hero3(d):
    box = (16, 326, 1008, 436)
    rect(d, box, fill=CARD_BG, outline=BORDER)
    art = (26, 336, 216, 426)
    ARTS.append((art, "hero3 chart"))
    rect(d, art, fill=(235, 240, 244))
    # rising bars
    base = 416
    for i, bh in enumerate([18, 26, 22, 38, 52, 66]):
        x0 = 36 + i * 30
        col = (179, 39, 30) if i == 5 else (20, 38, 63)
        rect(d, (x0, base - bh, x0 + 20, base), fill=col)
    d.line([(32, 350), (206, 348)], fill=RED, width=2)
    draw_text(d, (228, 334), HERO3["kicker"], F_TAG, RED, box, "h3 kicker")
    chip(d, 228, 350, HERO3["badge"], F_BADGE, (255, 255, 255), CHIP, box, "h3 badge")
    draw_text(d, (380, 352), "CHINA 20% \u00b7 EU 15%", F_BADGE, NAVY2, box, "h3 rates")
    draw_text(d, (228, 378), HERO3["title"], F_H3T, INK, box, "h3 title")
    lines = draw_wrapped(d, 228, 400, HERO3["deck"], F_DECK, INK, 764, box, "h3 deck")
    assert len(lines) <= 1, f"h3 deck lines {len(lines)}"
    draw_text(d, (228, 420), HERO3["why"], F_WHY, NAVY2, box, "h3 why")


def draw_cards(d):
    for i, (region, tag, title, deck) in enumerate(CARDS):
        cx = 16 + (i % 5) * 199
        cy = 444 + (i // 5) * 106
        box = (cx, cy, cx + 194, cy + 102)
        rect(d, box, fill=CARD_BG, outline=BORDER)
        draw_text(d, (cx + 8, cy + 6), f"{i+1:02d} \u00b7 {region}", F_TAG, RED,
                  box, f"card{i} region")
        chip(d, cx + 160, cy + 5, tag, F_TAG, (255, 255, 255), CHIP2, box,
             f"card{i} tag")
        tlines = draw_wrapped(d, cx + 8, cy + 24, title, F_CARD_T, INK, 178,
                              box, f"card{i} title", lh=14)
        assert len(tlines) <= 2, f"card{i} title lines {len(tlines)}"
        dlines = draw_wrapped(d, cx + 8, cy + 24 + len(tlines) * 14 + 4, deck,
                              F_CARD_D, GREY, 178, box, f"card{i} deck", lh=12)
        assert len(dlines) <= 2, f"card{i} deck lines {len(dlines)}"

def draw_map(d, img):
    box = (16, 660, 396, 1016)
    rect(d, box, fill=CARD_BG, outline=BORDER)
    draw_text(d, (24, 668), "WHERE IT HAPPENED \u2014 11 PINS", F_SEC, NAVY2,
              box, "map title")
    mx0, my0, mx1, my1 = 20, 694, 392, 846
    s = min((mx1 - mx0) / 360.0, (my1 - my0) / 142.0)
    mw, mh = 360.0 * s, 142.0 * s
    ox = mx0 + ((mx1 - mx0) - mw) / 2
    oy = my0 + ((my1 - my0) - mh) / 2
    mapbox = (ox, oy, ox + mw, oy + mh)
    ARTS.append((mapbox, "world map"))
    rect(d, (mx0, my0, mx1, my1), fill=OCEAN)
    SMALL = (UK, JAPAN, SUMATRA, JAVA, BORNEO, NEWGUINEA, MADAGASCAR, NZ)
    for poly in CONTINENTS:
        pts = [project(lon, lat, ox, oy, s) for lon, lat in poly]
        edge = LAND if poly in SMALL else LAND_EDGE
        d.polygon(pts, fill=LAND, outline=edge)
    # pixel check: pin centres must sit on land BEFORE pins are drawn
    centres = {}
    for num, label, lon, lat, dx, dy in PINS:
        cx, cy = project(lon, lat, ox, oy, s)
        assert on_land(lon, lat), f"pin {num} {label} not on land (poly)"
        px = img.getpixel((int(round(cx)), int(round(cy))))
        land_n = 0
        for ox2 in range(-2, 3):
            for oy2 in range(-2, 3):
                if img.getpixel((int(round(cx)) + ox2,
                                 int(round(cy)) + oy2)) == LAND:
                    land_n += 1
        assert land_n >= 5, (
            f"pin {num} {label} centre {px} land5x5={land_n} at "
            f"({cx:.0f},{cy:.0f})")
        centres[num] = (cx + dx, cy + dy, cx, cy)
    # pin spacing
    items = list(centres.items())
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            (x1, y1, _, _), (x2, y2, _, _) = items[i][1], items[j][1]
            dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
            assert dist >= 2 * PIN_R + 2, (
                f"pins {items[i][0]}-{items[j][0]} too close: {dist:.1f}")
    # leader lines + pins
    for num, label, lon, lat, dx, dy in PINS:
        cx, cy, tx, ty = centres[num]
        if dx or dy:
            d.line([(tx, ty), (cx, cy)], fill=INK, width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=INK)
        assert (cx - PIN_R >= box[0] + 2 and cy - PIN_R >= box[1] + 2
                and cx + PIN_R <= box[2] - 2 and cy + PIN_R <= box[3] - 2), \
            f"pin {num} circle outside panel"
        d.ellipse([cx - PIN_R, cy - PIN_R, cx + PIN_R, cy + PIN_R],
                  fill=RED, outline=(255, 255, 255), width=1)
        bb = d.textbbox((cx, cy), str(num), font=F_PIN, anchor="mm")
        track(bb, box, f"pin{num} number")
        d.text((cx, cy), str(num), font=F_PIN, fill=(255, 255, 255), anchor="mm")
    # legend
    draw_text(d, (24, 856), "PINS", F_TAG, RED, box, "map legend head")
    for i, (num, label, lon, lat, dx, dy) in enumerate(PINS):
        lx = 24 + (i % 2) * 190
        ly = 874 + (i // 2) * 16
        draw_text(d, (lx, ly), f"{num}. {label}", F_MAP, INK, box,
                  f"map legend {num}")
    draw_text(d, (24, 978), "Equirectangular \u00b7 lon \u2212180\u00b0\u2026+180\u00b0 \u00b7 lat +84\u00b0\u2026\u221258\u00b0",
              F_FOOT, GREY, box, "map note")
    draw_text(d, (24, 994), "Sources: Reuters / AP / BBC / CNN / Xinhua / NPR",
              F_FOOT, GREY, box, "map sources")


def draw_also(d):
    box = (404, 660, 1008, 1016)
    rect(d, box, fill=CARD_BG, outline=BORDER)
    draw_text(d, (416, 668), "ALSO ON 26 NOV \u2014 37 MORE STORIES", F_SEC,
              NAVY2, box, "also header")
    assert len(ALSO) == 37, f"ALSO count {len(ALSO)}"
    preps = {"in", "of", "to", "for", "on", "at", "by", "with", "from",
             "after", "before", "over", "under", "into", "per", "vs", "and",
             "or", "as", "a", "an", "the"}
    for i, item in enumerate(ALSO):
        col = i % 2
        row = i // 2
        x = 416 + col * 296
        y = 694 + row * 16
        assert any(item.endswith(t) for t in (" [C]", " [R]", " [CL]")), \
            f"ALSO {i+1} missing tag: {item}"
        body = item.rsplit(" [", 1)[0]
        assert body.split()[-1].lower().strip(",.;:") not in preps, \
            f"ALSO {i+1} ends with preposition: {item}"
        if "25 Nov" in item:
            assert item.endswith("[CL]"), f"ALSO {i+1} 25 Nov must be [CL]"
        assert "186" not in item and "161" not in item and "720" not in item, \
            f"ALSO {i+1} banned number"
        assert "Bangchak" not in item and "Ras Tanura" not in item, \
            f"ALSO {i+1} banned word"
        txt = f"{i+1:02d}. {item}"
        w = d.textlength(txt, font=F_ALSO)
        assert w <= 284, f"ALSO {i+1} too wide {w:.0f}: {item}"
        draw_text(d, (x, y), txt, F_ALSO, INK, box, f"also {i+1}")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_datecheck(d)
    draw_hero1(d)
    draw_hero2(d)
    draw_hero3(d)
    draw_cards(d)
    draw_map(d, img)
    draw_also(d)
    # ---- content asserts ----
    assert 3 + len(CARDS) + len(ALSO) == 50, "story total != 50"
    dc = " ".join(DATE_CHECK_LINES)
    for it in DATE_CHECK_ITEMS:
        assert it in dc, f"DATE CHECK missing: {it}"
    assert len(DATE_CHECK_ITEMS) == 7
    for bad in ("tariffs announced", "Ras Tanura", "Riyadh"):
        assert bad not in dc, f"DATE CHECK banned: {bad}"
    full = dc + " " + " ".join(ALSO)
    assert "186" not in full and "161" not in full and "720" not in full
    assert "Bangchak" not in full
    assert "significant figure" not in full
    assert "third senior Hamas official" not in full
    assert "NATO sends AWACS" not in full
    assert "Brazil wins WTO" not in full
    assert "Australia passes new gas law" not in full
    assert full.count("Ras Tanura") == 0 and full.count("Riyadh") == 0
    assert_all_text_inside()
    assert_no_art_overlap()
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert size <= 1024 * 1024, f"entry.png {size} > 1 MiB"
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print(f"OK entry.png sha256={sha} bytes={size} 1024x1024")
    print(f"OK stories=50 heroes=3 cards={len(CARDS)} also={len(ALSO)} pins={len(PINS)}")


if __name__ == "__main__":
    main()
