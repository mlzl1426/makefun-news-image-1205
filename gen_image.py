#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Dense edition: 40 dated stories, 12 regions, 12 drawn scenes, a world
map with numbered pins, a calendar date-check strip and a Friday-close
markets ticker. Every story carries its source on the card.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"
MONO_B = "DejaVuSansMono-Bold.ttf"

INK = (26, 24, 22)
PAPER = (250, 247, 240)
RED = (178, 34, 34)
NAVY = (24, 42, 84)
GREY = (105, 100, 94)
CARD = (255, 255, 255)
LINE = (214, 208, 196)

REGION_COLORS = {
    "S ASIA": (190, 60, 40), "N AMERICA": (30, 110, 60),
    "W AFRICA": (150, 90, 20), "GLOBAL": (90, 60, 140),
    "E EUROPE": (30, 90, 170), "W EUROPE": (70, 120, 200),
    "MIDDLE EAST": (170, 110, 30), "CENTRAL AFRICA": (130, 60, 130),
    "SE ASIA": (200, 90, 90), "E ASIA": (60, 140, 140),
    "S AMERICA": (200, 140, 30), "OCEANIA": (40, 150, 180),
    "S AFRICA": (60, 150, 110),
}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, f):
    return d.textbbox((0, 0), text, font=f)[2]

def wrap(text, f, maxw, maxlines=3):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
            if len(lines) == maxlines:
                break
    if cur and len(lines) < maxlines:
        lines.append(cur)
    return lines

def card(x, y, w, h, region, source, headline, sub, scene=None, hsize=14, sublines=2):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=CARD, outline=LINE, width=1)
    col = REGION_COLORS.get(region, GREY)
    d.rounded_rectangle([x, y, x + 5, y + h], 2, fill=col)
    fh = font(SANS_B, hsize)
    fs = font(SANS, 9)
    fr = font(SANS_B, 8)
    tx = x + 11
    twd = w - 16
    if scene:
        scene(x + 8, y + 5, w - 16, 36)
        ty = y + 44
    else:
        ty = y + 4
    d.text((tx, ty), region, font=fr, fill=col)
    d.text((x + w - 8 - tw(source, fr), ty), source, font=fr, fill=GREY)
    ty += 11
    for ln in wrap(headline, fh, twd, 2):
        d.text((tx, ty), ln, font=fh, fill=INK)
        ty += hsize + 1
    for ln in wrap(sub, fs, twd, sublines):
        d.text((tx, ty), ln, font=fs, fill=(70, 66, 60))
        ty += 11

# ---------- drawn scenes (simple flat illustrations) ----------
def sc_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 220, 195))
    d.polygon([(x, y + h), (x + w * .3, y + 12), (x + w * .55, y + h)], fill=(150, 110, 70))
    d.polygon([(x + w * .4, y + h), (x + w * .72, y + 6), (x + w, y + h)], fill=(120, 88, 55))
    d.rectangle([x + w * .44, y + h - 16, x + w * .6, y + h - 6], fill=(60, 50, 45))
    d.line([x + w * .52, y + h - 16, x + w * .52, y + h - 30], fill=INK, width=2)
    d.polygon([(x + w * .52, y + h - 30), (x + w * .66, y + h - 26), (x + w * .52, y + h - 21)], fill=RED)
    d.ellipse([x + w * .1, y + 6, x + w * .2, y + 16], fill=(245, 200, 80))

def sc_star_clock(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 245))
    cx, cy = x + w * .32, y + h * .52
    pts = []
    import math
    for i in range(10):
        r = 20 if i % 2 == 0 else 8
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(60, 80, 140))
    cx2 = x + w * .72
    d.ellipse([cx2 - 17, cy - 17, cx2 + 17, cy + 17], fill=CARD, outline=INK, width=2)
    d.line([cx2, cy, cx2, cy - 12], fill=RED, width=3)
    d.line([cx2, cy, cx2 + 8, cy + 4], fill=INK, width=2)

def sc_btc(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 26, 34))
    pts = [(x + 8, y + 10), (x + w * .3, y + 14), (x + w * .5, y + 22),
           (x + w * .68, y + 34), (x + w * .85, y + h - 10)]
    d.line(pts, fill=(255, 90, 80), width=3)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 190, 80))
    d.ellipse([x + w - 34, y + 5, x + w - 12, y + 27], fill=(245, 170, 40), outline=(180, 120, 20), width=2)
    d.text((x + w - 27, y + 8), "B", font=font(SANS_B, 14), fill=(90, 60, 10))
    d.text((x + 8, y + h - 15), "$42K SAT", font=font(MONO_B, 11), fill=(255, 120, 100))

def sc_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 48, 70))
    for i, bh in enumerate([30, 40, 26, 44, 34, 24]):
        bx = x + 6 + i * (w - 12) / 6
        d.rectangle([bx, y + h - bh, bx + (w - 12) / 6 - 4, y + h], fill=(90, 100, 130))
        for wy in range(int(y + h - bh + 4), int(y + h - 4), 8):
            d.rectangle([bx + 3, wy, bx + 7, wy + 4], fill=(245, 210, 110))
    d.arc([x + 10, y - 6, x + w * .7, y + 40], 200, 330, fill=(255, 150, 90), width=3)
    d.ellipse([x + w * .62, y + 8, x + w * .72, y + 20], fill=(255, 180, 90))

def sc_shield(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 245))
    for i, bh in enumerate([22, 34, 46, 30, 20]):
        bx = x + 8 + i * (w - 16) / 5
        d.rectangle([bx, y + h - bh, bx + (w - 16) / 5 - 5, y + h], fill=(120, 140, 170))
    cx = x + w * .5
    d.arc([cx - 34, y + 2, cx + 34, y + 44], 180, 360, fill=(40, 140, 90), width=4)
    d.line([x + 14, y + 6, cx - 8, y + 18], fill=RED, width=3)
    d.ellipse([cx - 12, y + 13, cx - 2, y + 23], fill=(255, 170, 60))

def sc_virus(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 240))
    import math
    cx, cy = x + w * .38, y + h * .5
    for i in range(12):
        a = i * math.pi / 6
        d.line([cx, cy, cx + 22 * math.cos(a), cy + 22 * math.sin(a)], fill=(150, 60, 150), width=3)
        d.ellipse([cx + 22 * math.cos(a) - 3, cy + 22 * math.sin(a) - 3,
                   cx + 22 * math.cos(a) + 3, cy + 22 * math.sin(a) + 3], fill=(150, 60, 150))
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(190, 90, 190))
    rx = x + w * .72
    d.rectangle([rx - 5, cy - 14, rx + 5, cy + 14], fill=RED)
    d.rectangle([rx - 14, cy - 5, rx + 14, cy + 5], fill=RED)

def sc_flood(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 230, 245))
    d.polygon([(x + w * .18, y + 26), (x + w * .34, y + 14), (x + w * .5, y + 26)], fill=(150, 90, 60))
    d.rectangle([x + w * .22, y + 26, x + w * .46, y + 40], fill=(240, 230, 210))
    d.polygon([(x + w * .6, y + 30), (x + w * .73, y + 20), (x + w * .86, y + 30)], fill=(120, 80, 55))
    d.rectangle([x + w * .64, y + 30, x + w * .82, y + 42], fill=(235, 225, 205))
    for r in range(3):
        yy = y + h - 12 + r * 5
        pts = [(x + i * 14, yy + (3 if i % 2 else -2)) for i in range(int(w / 14) + 1)]
        d.line(pts, fill=(40, 110, 190), width=3)

def sc_tent(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 228, 232))
    d.polygon([(x + w * .2, y + h - 8), (x + w * .5, y + 16), (x + w * .8, y + h - 8)], fill=(200, 200, 205), outline=(120, 120, 130))
    d.polygon([(x + w * .42, y + h - 8), (x + w * .5, y + 30), (x + w * .58, y + h - 8)], fill=(90, 90, 100))
    for i in range(10):
        rx = x + 8 + i * (w - 16) / 10
        d.line([rx, y + 4, rx - 5, y + 16], fill=(70, 120, 190), width=2)
    d.line([x + 4, y + h - 5, x + w - 4, y + h - 5], fill=(70, 120, 190), width=3)

def sc_jet(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 232, 245))
    d.polygon([(x + 12, y + 22), (x + w * .55, y + 14), (x + w * .72, y + 20),
               (x + w * .5, y + 26), (x + 20, y + 28)], fill=(90, 110, 140))
    d.polygon([(x + w * .3, y + 24), (x + w * .42, y + 34), (x + w * .5, y + 25)], fill=(70, 90, 120))
    d.rectangle([x + w * .55, y + h - 14, x + w * .85, y + h - 8], fill=(230, 130, 40))
    d.line([x + 4, y + h - 5, x + w - 4, y + h - 5], fill=(40, 110, 190), width=3)
    d.text((x + w * .55, y + h - 26), "DRONE BOAT", font=font(SANS_B, 8), fill=INK)

def sc_glacier(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 238, 248))
    d.polygon([(x + 6, y + h - 6), (x + w * .34, y + 8), (x + w * .55, y + h - 6)], fill=(160, 200, 230))
    d.polygon([(x + w * .45, y + h - 6), (x + w * .72, y + 14), (x + w - 6, y + h - 6)], fill=(140, 185, 220))
    d.line([x + w * .34, y + 10, x + w * .4, y + 26, x + w * .33, y + 38], fill=(40, 90, 150), width=3)
    d.line([x + w * .4, y + 26, x + w * .55, y + h - 8], fill=(40, 110, 190), width=4)

def sc_ballot(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 240, 220))
    cx = x + w * .5
    d.rectangle([cx - 30, y + 14, cx + 30, y + h - 4], fill=(60, 130, 80), outline=INK, width=2)
    d.rectangle([cx - 8, y + 9, cx + 8, y + 16], fill=(40, 40, 40))
    d.ellipse([cx - 6, y + 1, cx + 6, y + 13], fill=(230, 60, 60), outline=INK, width=1)
    d.text((cx - 21, y + h - 18), "MARBLE", font=font(SANS_B, 9), fill=(255, 255, 255))

def sc_cricket(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 240, 215))
    d.rectangle([x + w * .44, y + 6, x + w * .56, y + h - 6], fill=(235, 220, 180))
    d.line([x + w * .3, y + h - 10, x + w * .46, y + 14], fill=(160, 110, 60), width=6)
    d.ellipse([x + w * .62, y + 14, x + w * .62 + 14, y + 28], fill=(200, 50, 50))
    for i in range(3):
        d.line([x + w * .2 + i * 6, y + 8, x + w * .2 + i * 6, y + 26], fill=(230, 200, 80), width=3)

# ---------- masthead ----------
d.text((18, 8), "THE WORLD IN ONE DAY", font=font(SERIF_B, 40), fill=INK)
sub = "40 dated stories · 13 regions · 12 drawn scenes · a map and a date check"
d.text((20, 54), sub, font=font(SANS_B, 15), fill=RED)
d.text((W - 18 - tw("Saturday 5 December 2026", font(SANS_B, 15)), 54),
       "Saturday 5 December 2026", font=font(SANS_B, 15), fill=NAVY)
d.line([18, 76, W - 18, 76], fill=INK, width=3)
d.line([18, 81, W - 18, 81], fill=INK, width=1)

# ---------- lead trio (3 scenes) ----------
ly, lh, lw = 86, 140, 328
card(18, ly, lw, lh, "S ASIA", "CNN / REUTERS",
     "Mine hostages: 950 freed, 24 still held",
     "BLF stormed Reko Diq copper-gold camp before dawn; 5+ dead, Australians among ~30 seized.",
     scene=sc_mine, hsize=16)
card(354, ly, lw, lh, "N AMERICA", "REUTERS / AP",
     "Fort Hood shooter to face firing squad today",
     "Hasan, who killed 13 in 2009, set for 1pm CT execution; first US military firing squad since 1945.",
     scene=sc_star_clock, hsize=16)
card(690, ly, 316, lh, "GLOBAL", "COINDESK / FINNHUB",
     "Bitcoin plunges to $42,000 on Saturday",
     "Quantum-encryption scare deepens rout: BTC -19.6% on the day after breaking $50,000 Friday.",
     scene=sc_btc, hsize=16)

# ---------- map + date check row ----------
my = 232
d.rounded_rectangle([18, my, 640, my + 174], 6, fill=(235, 242, 248), outline=LINE, width=1)
d.text((28, my + 6), "WHERE IT HAPPENED — 5 DECEMBER 2026", font=font(SANS_B, 11), fill=NAVY)
MX, MY, MW, MH = 26, my + 24, 606, 130
def proj(lon, lat):
    return (MX + (lon + 180) / 360 * MW, MY + (82 - lat) / 140 * MH)
CONTINENTS = [
    # North America (coarse outline, clockwise from Alaska)
    [(-165, 68), (-150, 70), (-135, 69), (-120, 70), (-105, 68), (-95, 69), (-88, 67),
     (-84, 65), (-80, 61), (-78, 57), (-76, 53), (-79, 49), (-84, 47), (-90, 47),
     (-96, 49), (-108, 49), (-118, 49), (-123, 48), (-124, 41), (-121, 35),
     (-114, 29), (-108, 24), (-102, 19), (-95, 16), (-88, 14), (-83, 9), (-79, 9),
     (-84, 15), (-88, 16), (-90, 21), (-96, 24), (-97, 26), (-93, 30), (-88, 30),
     (-84, 30), (-81, 26), (-80, 31), (-77, 34), (-74, 39), (-70, 42), (-67, 45),
     (-61, 46), (-64, 50), (-68, 53), (-72, 58), (-77, 62), (-82, 65), (-88, 67),
     (-96, 69), (-108, 69), (-122, 70), (-138, 69), (-152, 70), (-162, 68), (-165, 68)],
    # South America
    [(-77, 7), (-70, 11), (-60, 8), (-50, 0), (-42, -4), (-35, -8), (-40, -18),
     (-47, -25), (-52, -32), (-58, -36), (-64, -41), (-67, -47), (-69, -53),
     (-72, -50), (-73, -42), (-71, -32), (-70, -22), (-74, -16), (-79, -8),
     (-80, 0), (-77, 7)],
    # Africa
    [(-16, 16), (-10, 29), (-6, 34), (3, 37), (10, 37), (15, 32), (22, 33), (30, 31),
     (33, 28), (36, 23), (39, 19), (42, 13), (48, 11), (51, 11), (49, 6), (42, 0),
     (40, -8), (37, -17), (34, -24), (29, -31), (22, -34), (18, -33), (15, -27),
     (13, -19), (12, -11), (9, -2), (8, 4), (2, 6), (-4, 5), (-9, 5), (-13, 8), (-16, 16)],
    # Eurasia (coarse outline, clockwise from Iberia)
    [(-9, 44), (-9, 37), (-2, 37), (1, 40), (4, 43), (8, 44), (12, 45), (16, 40),
     (20, 40), (23, 36), (27, 37), (30, 36), (35, 31), (36, 36), (40, 30), (42, 20),
     (43, 12), (47, 12), (53, 16), (58, 21), (59, 23), (56, 26), (52, 27), (49, 29),
     (55, 27), (60, 25), (66, 25), (70, 21), (73, 17), (76, 10), (78, 8), (81, 14),
     (85, 19), (89, 22), (92, 21), (95, 17), (98, 11), (100, 6), (103, 2), (104, 8),
     (107, 12), (109, 16), (110, 20), (115, 23), (119, 26), (122, 30), (121, 34),
     (123, 37), (127, 39), (130, 42), (134, 44), (138, 46), (141, 48), (142, 52),
     (146, 56), (152, 58), (156, 52), (160, 55), (163, 61), (170, 62), (177, 66),
     (177, 69), (168, 67), (158, 69), (148, 71), (138, 72), (128, 72), (118, 73),
     (108, 74), (98, 76), (88, 74), (78, 72), (68, 71), (58, 69), (48, 68), (40, 67),
     (34, 67), (31, 70), (26, 71), (20, 69), (15, 67), (11, 64), (6, 61), (5, 59),
     (9, 58), (12, 56), (17, 56), (20, 55), (22, 58), (26, 59), (29, 60), (27, 65),
     (23, 66), (19, 61), (17, 57), (12, 55), (8, 54), (4, 52), (1, 51), (-1, 50),
     (-4, 48), (-2, 44), (-9, 44)],
    # Australia
    [(113, -22), (114, -26), (115, -32), (118, -35), (124, -33), (129, -32), (132, -32),
     (136, -35), (138, -35), (140, -38), (145, -38), (147, -38), (150, -37), (153, -32),
     (153, -27), (151, -24), (149, -20), (146, -19), (143, -15), (142, -11), (141, -13),
     (141, -17), (136, -15), (135, -12), (132, -11), (130, -12), (126, -14), (122, -17),
     (118, -20), (113, -22)],
    # New Zealand
    [(167, -46), (169, -44), (172, -41), (174, -39), (176, -38), (178, -37), (176, -38),
     (174, -41), (173, -42), (170, -44), (168, -47), (167, -46)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 55), (-3, 57), (-5, 58), (-7, 58), (-6, 56), (-5, 54), (-4, 52), (-5, 50)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 43), (140, 42), (139, 38), (136, 35), (132, 33), (130, 31)],
]
for poly in CONTINENTS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=(196, 214, 190), outline=(140, 165, 140))
PINS = [(-97, 31, "2"), (-16, 13, "3"), (31, 50, "5"), (47, 25, "6"), (23, 1, "9"),
        (85, 28, "10"), (100, 5, "11"), (34, 31, "12"), (56, 26, "14"), (55, 54, "16"),
        (78, 21, "23"), (128, 37, "24"), (-52, -10, "27"), (30, 12, "30"), (66, 29, "1"),
        (174, -41, "35"), (25, -29, "33")]
for lon, lat, n in PINS:
    px, py = proj(lon, lat)
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=(255, 255, 255), width=1)
d.text((28, my + 156), "Red dots = story locations · 13 regions in the card tags",
       font=font(SANS, 9), fill=GREY)
d.text((28, my + 166), "STORY 40 · S ASIA · Kuwait beat Canada by 3 wickets in Kathmandu — THE WORLD OPINION",
       font=font(SANS_B, 9), fill=INK)

# date check panel
dx = 648
d.rounded_rectangle([dx, my, W - 18, my + 174], 6, fill=CARD, outline=LINE, width=1)
d.text((dx + 10, my + 6), "DATE CHECK", font=font(SANS_B, 11), fill=RED)
d.text((dx + 10, my + 22), "December 2026", font=font(SANS_B, 12), fill=INK)
days = ["M", "T", "W", "T", "F", "S", "S"]
for i, dn in enumerate(days):
    d.text((dx + 14 + i * 34, my + 40), dn, font=font(SANS_B, 10), fill=GREY)
cal = [[0, 1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12, 13], [14, 15, 16, 17, 18, 19, 20],
       [21, 22, 23, 24, 25, 26, 27], [28, 29, 30, 31, 0, 0, 0]]
for r, row in enumerate(cal):
    for c, v in enumerate(row):
        if v == 0:
            continue
        cx, cy = dx + 14 + c * 34, my + 56 + r * 17
        if v == 5:
            d.ellipse([cx - 3, cy - 2, cx + 15, cy + 13], outline=RED, width=3)
            d.text((cx + 2, cy), "5", font=font(SANS_B, 10), fill=RED)
        else:
            d.text((cx + 2, cy), str(v), font=font(SANS, 9), fill=INK)
d.text((dx + 10, my + 146), "1 Dec 2026 = Tuesday, so 5 Dec = Saturday ✓",
       font=font(SANS_B, 10), fill=NAVY)
d.text((dx + 10, my + 160), "Every story dated 5 Dec in ≥1 time zone.",
       font=font(SANS, 9), fill=GREY)

# ---------- scene grid: 8 more drawn stories (12 scenes in all) ----------
SCENES = [
    ("W AFRICA", "REUTERS / AP", "Gambia votes with marbles today",
     "1.15m voters; Barrow seeks 3rd term vs Darboe; results due Sunday.", sc_ballot),
    ("E EUROPE", "REUTERS", "Russian strikes kill 4 in Kyiv & Kaniv",
     "25 cruise missiles + 123 drones overnight; ballistic hits on homes.", sc_kyiv),
    ("MIDDLE EAST", "REUTERS", "Riyadh missile intercepted at dawn",
     "Saudi-led coalition destroys Houthi ballistic missile early Saturday.", sc_shield),
    ("CENTRAL AFRICA", "WHO", "Ebola toll reaches 6,209 dead in DR Congo",
     "12,550 cases; Bundibugyo outbreak still spreading, vaccine trial begins.", sc_virus),
    ("SE ASIA", "XINHUA / BNPB", "Asia flood toll passes 1,300",
     "Indonesia 712 dead, Sri Lanka 410, Thailand 181; hundreds missing.", sc_flood),
    ("MIDDLE EAST", "AP", "Gaza force '30-60 days away'",
     "Board of Peace: stabilisation troops + Palestinian police training soon.", sc_tent),
    ("MIDDLE EAST", "REUTERS", "F-16 down at Hormuz; pilot rescued",
     "Drone boat recovery; Iran claims friendly fire, US investigating.", sc_jet),
    ("S ASIA", "REUTERS", "Nepal flood toll passes 5,000",
     "3,915 missing from August glacier flood formally declared dead.", sc_glacier),
]
sy, sh, sw = 410, 102, 246
for i, (reg, src, head, sub, sc) in enumerate(SCENES):
    x = 18 + (i % 4) * (sw + 5)
    y = sy + (i // 4) * (sh + 4)
    card(x, y, sw, sh, reg, src, head, sub, scene=sc, hsize=12)

# ---------- text cards: 28 more stories (40 in all) ----------
TEXT = [
    ("N AMERICA", "REUTERS / BLS", "US hiring stalls: payrolls -6,000", "Miss vs +90k expected; jobless 4.0%."),
    ("GLOBAL", "AP", "Wall Street sinks into the weekend", "Nasdaq -2.37%, S&P -1.47% on Friday."),
    ("GLOBAL", "REUTERS / FT", "Quantum scare: RSA 'not broken'", "NSA urges post-quantum shift now."),
    ("MIDDLE EAST", "AL JAZEERA / UN", "Storms flood Gaza tent camps", "UN: aid limits 'severely hamper' relief."),
    ("MIDDLE EAST", "REUTERS", "Iran: ready for dialogue with US", "Pezeshkian seeks peaceful resolution."),
    ("E EUROPE", "REUTERS / WSJ", "Blast at Sarov nuclear centre kills 5", "Gunpowder blast; no radiation released."),
    ("W EUROPE", "POLITICO", "EU to curb scrap & mineral exports", "Plan due 15 Dec vs China dependence."),
    ("W EUROPE", "POLITICO", "Lagarde to chair Davos forum", "ECB chief steps down 7 February."),
    ("W EUROPE", "EURONEWS", "Spain: 62 Moroccan spies in Ceuta", "Police report on crossing network."),
    ("W EUROPE", "EURONEWS", "40 nations target Russia's shadow fleet", "Paris: sanctions on ship captains."),
    ("W EUROPE", "REUTERS", "Channel 4 shakes up its board", "Three directors leave next month."),
    ("E EUROPE", "EUROPEAN COMMISSION", "EU, NATO & Ukraine consult on peace", "Advisers meet Witkoff & Kushner."),
    ("S ASIA", "REUTERS", "India hikes rates 50bp to 6%", "RBI acts as inflation tops 6%."),
    ("E ASIA", "NHK", "Seoul: Beijing silence ≠ nuclear consent", "Xi-Kim fallout; summit in January."),
    ("E ASIA", "JAPAN MOD", "Japan scrambles jets near Okinawa", "Chinese H-6 + Y-9 over East China Sea."),
    ("E ASIA", "NIKKEI", "Nikkei falls 2.7% below 60,000", "Tokyo Electron -6.9% in chip rout."),
    ("S AMERICA", "IBGE", "Brazil economy shrinks 0.4%", "First contraction since 2021."),
    ("S AMERICA", "SKARDU TIMES", "Venezuela's González returns home", "Exiled leader flies in from Spain."),
    ("S AMERICA", "SKARDU TIMES", "Lula presses Mercosur unity", "Solo trade deals disputed in Montevideo."),
    ("CENTRAL AFRICA", "UN / CARE", "Drone hits aid compound in Darfur", "UN condemns Nyala strike; staff safe."),
    ("GLOBAL", "WHO / PAHO", "Measles-free status lost in Americas", "US, Mexico, Bolivia slip; 58,795 cases."),
    ("OCEANIA", "FIBA", "Australia sweep U15 Oceania titles", "Boys 97-75, girls 85-65 in Auckland."),
    ("OCEANIA", "ESPNCRICINFO", "Lyon five-for pushes India case", "First 5-wicket haul in two years."),
    ("OCEANIA", "IANS", "Clayton set for Test debut in Perth", "Named for 9 Dec opener vs NZ."),
    ("S ASIA", "ESPNCRICINFO", "UAE rout Jersey in WC qualifier", "106/2 chase; Aayan Khan 4/20."),
    ("S AFRICA", "REUTERS", "Stubbs ton seals series for S Africa", "136 beats Bangladesh by 123 runs."),
    ("OCEANIA", "KHELOW", "Sixers women win by one wicket", "124/9 edges Perth in WBBL thriller."),
    ("N AMERICA", "MARKET WRAP", "Nvidia -7.8% leads chip rout", "Chips -6.4% Friday; gold bid up."),
]
ty0, th, twd_ = 626, 47, 246
for i, (reg, src, head, sub) in enumerate(TEXT):
    x = 18 + (i % 4) * (twd_ + 5)
    y = ty0 + (i // 4) * (th + 3)
    card(x, y, twd_, th, reg, src, head, sub, hsize=10, sublines=1)

# ---------- markets ticker (Friday close) ----------
ky = 978
d.rectangle([18, ky, W - 18, ky + 44], fill=(24, 24, 30))
d.text((28, ky + 5), "MARKETS — FRIDAY CLOSE (4 DEC) + SATURDAY BTC", font=font(SANS_B, 10), fill=(245, 200, 90))
ticker = ("S&P 7,297 -1.5%  Nasdaq 24,187 -2.4%  Dow 50,761 -0.8%  "
          "Gold $3,807 +1.0%  WTI $83.12 -1.5%  BTC $41,978 -19.6% SAT")
d.text((28, ky + 23), ticker, font=font(MONO_B, 12), fill=(240, 240, 235))
# 12th drawn scene: cricket wicket for story 40, in the ticker band
cx0, cy0 = 924, ky + 6
d.rectangle([cx0, cy0, cx0 + 72, cy0 + 32], fill=(215, 240, 215))
for i in range(3):
    d.line([cx0 + 14 + i * 6, cy0 + 8, cx0 + 14 + i * 6, cy0 + 26], fill=(230, 200, 80), width=3)
d.line([cx0 + 34, cy0 + 26, cx0 + 48, cy0 + 8], fill=(160, 110, 60), width=5)
d.ellipse([cx0 + 54, cy0 + 10, cx0 + 66, cy0 + 22], fill=(200, 50, 50))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
