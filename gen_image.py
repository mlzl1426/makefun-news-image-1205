#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Layout: masthead with date + story count, one big headline story with a
drawn price-crash chart, then 30 story cards in a 3x10 grid, then a
markets ticker. Every card carries a region tag, a bold headline, one
line of fact and a named source.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 234)
INK = (24, 24, 28)
MUTED = (96, 92, 84)
RULE = (210, 202, 186)
CARD_BG = (255, 253, 248)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

F_MAST = font(SERIF_B, 46)
F_DATE = font(SANS_B, 21)
F_SUB = font(SANS, 16)
F_HEAD = font(SERIF_B, 40)
F_HEAD_SUB = font(SANS, 16)
F_TAG = font(SANS_B, 11)
F_CARD_T = font(SANS_B, 15)
F_CARD_B = font(SANS, 11.5)
F_SRC = font(SANS_B, 10)
F_TICK = font(SANS_B, 15)
F_TICK_L = font(SANS, 11)
F_NUM = font(SERIF_B, 30)

REGION_COLORS = {
    "EUROPE": (38, 84, 160),
    "ASIA": (190, 60, 48),
    "N. AMERICA": (30, 120, 90),
    "S. AMERICA": (210, 130, 20),
    "AFRICA": (140, 70, 160),
    "OCEANIA": (20, 140, 170),
    "WORLD": (70, 70, 78),
}

# (region, headline lines, fact line, source)
STORIES = [
    ("EUROPE", "Russian strikes kill 25\nin Ukraine", "German embassy in Kyiv damaged; Berlin summons envoy", "BBC"),
    ("EUROPE", "Five dead at Sarov\nnuclear centre", "Fire at Russia's largest weapons research site; no radiation risk stated", "Reuters"),
    ("ASIA", "Kim Jong Un's first\nstate visit to China", "Pomp in Beijing as Kim meets Xi Jinping", "Reuters"),
    ("EUROPE", "EU sends €1.79bn\nto Ukraine", "Ninth defence tranche: drones, ammunition, air defence", "European Commission"),
    ("EUROPE", "Poland: shoot down\nRussian missiles", "Warsaw plan for Ukraine airspace; NATO chief: no consensus", "Euronews"),
    ("EUROPE", "Macron 'call transcript'\nrow with Moscow", "Paris and London call document a crude forgery", "BBC"),
    ("N. AMERICA", "Cuba protests jet\nover Havana", "'Flagrant' airspace violation, Havana says", "Times of India"),
    ("N. AMERICA", "Bolton jailed\nsix months", "Ex-Trump adviser sentenced over classified information", "AP"),
    ("N. AMERICA", "Court won't halt\nFort Hood execution", "US Supreme Court declines to intervene", "BBC"),
    ("ASIA", "Iran 'ready for\ndialogue' with US", "Pezeshkian seeks peaceful resolution; Vance meets Qatar, UAE", "Al Jazeera"),
    ("ASIA", "Gaza camps flooded\nby winter rains", "Torrential rain worsens plight of displaced families", "Al Jazeera"),
    ("ASIA", "Grenade wounds 3\nsoldiers in Lebanon", "Attack amid Hezbollah protests", "Al Jazeera"),
    ("ASIA", "Papua unrest\ndeath toll hits 62", "Violence after independence anniversary", "Al Jazeera"),
    ("ASIA", "Bangladesh ambush:\nsoldier killed", "Separatist fighters leave six troops missing", "BBC"),
    ("ASIA", "Joshua Wong appeals\n10-year sentence", "Hong Kong activist challenges jail term in court", "SCMP"),
    ("ASIA", "India raises rates\n50bp to 6%", "RBI moves to tame inflation", "Reserve Bank of India"),
    ("ASIA", "India passes women's\nquota bills", "Rajya Sabha backs 33% reservation and delimitation", "PTI"),
    ("ASIA", "Four cheetah cubs\nborn at Kuno", "Botswana-born mother lifts India's cheetah count to 66", "PTI"),
    ("ASIA", "Gukesh draws Game 9\nwith Sindarov", "41-move draw; Uzbek grandmaster holds two-point lead", "The Hindu"),
    ("EUROPE", "Trump beats O'Sullivan\n6-4 at UK Champs", "Judd Trump reaches York semi-finals", "BBC Sport"),
    ("ASIA", "Ronaldo 12 goals\nfrom 1,000", "Al Nassr edge Al Qadsiah as milestone nears", "BBC Sport"),
    ("ASIA", "Andhra reach first\nSMAT final", "Face two-time winners Baroda on 6 December", "Cricbuzz"),
    ("OCEANIA", "Australia 164 beat\nEngland 131", "33-run T20I win in Canberra", "ESPNcricinfo"),
    ("OCEANIA", "NZ escape Samoa\n83-74 in Auckland", "Australia rout Fiji 131-35; U15 Oceania final today", "FIBA"),
    ("EUROPE", "King Charles unveils\nAI risk principles", "Tech leaders back existential-risk safeguards", "BBC"),
    ("N. AMERICA", "Huang grilled;\nTrump defends him", "TSMC US pledge disputed: $365bn vs $265bn", "Reuters"),
    ("ASIA", "Tesla FSD launches\nin China", "Rolls out as Level 2 driver assistance", "Reuters"),
    ("WORLD", "WMO: El Niño to\npersist into 2027", "Supersized event prolongs extreme-weather risk", "WMO"),
    ("AFRICA", "UN appeals for\n$2.8bn for Horn", "Aid sought as hunger and famine risk grow", "UN"),
    ("S. AMERICA", "Brazil ultimatum\nto Mercosur", "Tense presidential summit looms", "MercoPress"),
]

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def draw_card(d, x, y, w, h, region, title, fact, source):
    color = REGION_COLORS[region]
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=CARD_BG, outline=RULE, width=1)
    d.rounded_rectangle([x, y, x + 7, y + h], radius=3, fill=color)
    tx = x + 15
    d.text((tx, y + 5), region, font=F_TAG, fill=color)
    sw = d.textlength(source.upper(), font=F_SRC)
    d.text((x + w - 10 - sw, y + 5), source.upper(), font=F_SRC, fill=MUTED)
    ty = y + 18
    for line in title.split("\n"):
        d.text((tx, ty), line, font=F_CARD_T, fill=INK)
        ty += 16
    fact_line = wrap(d, fact, F_CARD_B, w - 25)
    txt = fact_line[0] + ("…" if len(fact_line) > 1 else "")
    d.text((tx, y + h - 14), txt, font=F_CARD_B, fill=MUTED)

def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    m = 28

    # Masthead
    d.text((m, 16), "THE WORLD IN ONE DAY", font=F_MAST, fill=INK)
    d.text((m, 68), "Saturday 5 December 2026", font=F_DATE, fill=(190, 60, 48))
    d.text((m + 330, 70), "32 sourced stories  ·  6 continents  ·  war · economy · tech · sport", font=F_SUB, fill=MUTED)
    d.line([m, 100, W - m, 100], fill=INK, width=3)
    d.line([m, 105, W - m, 105], fill=INK, width=1)

    # Headline band
    hy = 114
    d.rectangle([m, hy, W - m, hy + 118], fill=(24, 24, 28))
    d.text((m + 18, hy + 10), "BITCOIN CRASHES BELOW $50,000", font=font(SERIF_B, 33), fill=(255, 220, 90))
    d.text((m + 18, hy + 52), "Quantum-encryption fears rout crypto: BTC hits $47,722, Fear & Greed at record-low 4.", font=F_HEAD_SUB, fill=(235, 232, 222))
    d.text((m + 18, hy + 72), "Gold climbs to $3,807 as Wall Street sells off.  — WSJ / Bloomberg", font=F_HEAD_SUB, fill=(235, 232, 222))
    # crash chart
    cx0, cy0, cx1, cy1 = W - m - 230, hy + 12, W - m - 16, hy + 106
    d.rectangle([cx0, cy0, cx1, cy1], fill=(38, 38, 44))
    pts = [(0.0, 0.12), (0.18, 0.2), (0.34, 0.3), (0.5, 0.42), (0.62, 0.55), (0.74, 0.78), (0.86, 0.88), (1.0, 0.95)]
    line = [(cx0 + 14 + px * (cx1 - cx0 - 28), cy0 + 10 + py * (cy1 - cy0 - 34)) for px, py in pts]
    d.line(line, fill=(255, 90, 70), width=3)
    for px, py in line[::2]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 220, 90))
    d.text((cx0 + 14, cy1 - 20), "BTC $48,435  −8.2%", font=F_TICK, fill=(255, 120, 100))

    # Grid 3 x 10
    gy = hy + 128
    gap = 8
    cw = (W - 2 * m - 2 * gap) // 3
    ch = 63
    for i, (region, title, fact, source) in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = m + col * (cw + gap)
        y = gy + row * (ch + gap)
        draw_card(d, x, y, cw, ch, region, title, fact, source)

    # Ticker
    ty = gy + 10 * (ch + gap) + 2
    d.rectangle([m, ty, W - m, ty + 58], fill=(24, 24, 28))
    d.text((m + 14, ty + 5), "MARKETS — FRIDAY CLOSE", font=F_TICK_L, fill=(255, 220, 90))
    items = [
        ("S&P 500", "7,297 −1.5%"), ("Nasdaq", "24,187 −2.4%"), ("Dow", "50,761 −0.8%"),
        ("Gold", "$3,807 +1.0%"), ("Silver", "$46.27"), ("WTI", "$83.12 −1.5%"),
        ("BTC", "$48,435 −8.2%"), ("VIX", "21.73 +17.7%"),
    ]
    f_tick = font(SANS_B, 13)
    x = m + 14
    for label, val in items:
        d.text((x, ty + 22), label, font=F_TICK_L, fill=(180, 176, 164))
        d.text((x, ty + 36), val, font=f_tick, fill=(245, 242, 232))
        x += 118

    d.text((m, ty + 60), "All 32 stories reported Saturday 5 December 2026 (any time zone) · source on every card", font=font(SANS, 11), fill=MUTED)
    img.save("entry.png", optimize=True)

if __name__ == "__main__":
    main()
