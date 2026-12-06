#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Build-time only: the shipped program (main.py) copies the rendered
entry.png to the output directory. Everything here is deterministic:
fixed layout, fixed fonts, no randomness, no clock reads.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu"
FL = "/usr/share/fonts/truetype/liberation"

PAPER = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (22, 42, 72)
NAVY2 = (31, 58, 96)
RED = (192, 45, 38)
TEAL = (13, 116, 112)
GOLD = (185, 145, 32)
CREAM = (252, 249, 240)
GREY = (96, 96, 96)
LINE = (205, 198, 180)
SKY = (168, 205, 232)
SEA = (140, 190, 220)
LAND = (222, 210, 175)
LAND2 = (198, 182, 140)

REGION_COLORS = {
    "N AMERICA": (31, 78, 140),
    "LATIN AMERICA": (176, 96, 32),
    "W EUROPE": (84, 60, 140),
    "E EUROPE": (120, 52, 110),
    "GULF": (168, 52, 44),
    "LEVANT": (190, 80, 40),
    "W AFRICA": (24, 120, 80),
    "C AFRICA": (16, 100, 96),
    "E AFRICA": (140, 110, 24),
    "S ASIA": (190, 120, 20),
    "E ASIA": (150, 40, 60),
    "SE ASIA": (40, 130, 130),
    "OCEANIA": (60, 110, 170),
    "N AFRICA": (110, 140, 40),
    "GLOBAL": (70, 70, 70),
}


def font(name, size):
    base = FD if name.startswith("DejaVu") else FL
    return ImageFont.truetype(os.path.join(base, name + ".ttf"), size)


F = {
    "mast": font("DejaVuSerif-Bold", 54),
    "mast_sub": font("DejaVuSans-Bold", 15),
    "strip": font("DejaVuSans-Bold", 14),
    "h1": font("DejaVuSans-Bold", 21),
    "h2": font("DejaVuSans-Bold", 17),
    "h3": font("DejaVuSans-Bold", 13),
    "body": font("DejaVuSans", 12),
    "body_s": font("DejaVuSans", 11),
    "tag": font("DejaVuSans-Bold", 9),
    "src": font("DejaVuSans", 9),
    "num": font("DejaVuSans-Bold", 30),
    "num_s": font("DejaVuSans-Bold", 20),
    "mono": font("DejaVuSansMono-Bold", 12),
    "mono_s": font("DejaVuSansMono-Bold", 10),
    "cal": font("DejaVuSans-Bold", 11),
    "cal_s": font("DejaVuSans", 10),
    "foot": font("DejaVuSans", 10),
}


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill=INK, leading=3, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    lh = fnt.size + leading
    for i, ln in enumerate(lines):
        draw.text((x, y + i * lh), ln, font=fnt, fill=fill)
    return y + len(lines) * lh


def panel(draw, box, fill=CREAM, outline=LINE, width=1):
    draw.rectangle(box, fill=fill, outline=outline, width=width)


def chip(draw, x, y, text, bg, fg=(255, 255, 255), fnt=None):
    fnt = fnt or F["tag"]
    w = draw.textlength(text, font=fnt) + 10
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=bg)
    draw.text((x + 5, y + 2), text, font=fnt, fill=fg)
    return x + w


def num_badge(draw, x, y, n, color):
    draw.ellipse([x, y, x + 22, y + 22], fill=color)
    t = str(n)
    tw = draw.textlength(t, font=F["cal"])
    draw.text((x + 11 - tw / 2, y + 4), t, font=F["cal"], fill=(255, 255, 255))
    return x + 22


# ---------------------------------------------------------------- stories
# n, region, headline, body, source, scene-key, map pin (lon, lat) or None
STORIES = [
    (1, "N AMERICA", "FIRING SQUAD AT FORT HOOD",
     "Nidal Hasan, who killed 13 soldiers in 2009, was executed by a "
     "14-soldier firing squad at 1:17 p.m. CT — the first US military "
     "execution since 1961, the first firing squad since WWII. The Supreme "
     "Court rejected his last stay under an hour before; 55 victims and "
     "families watched.",
     "AP · WSJ", "squad", (-97.7, 31.1)),
    (2, "S ASIA", "MINE CAMP SEIZED IN PAKISTAN",
     "Balochistan Liberation Front gunmen rammed an explosives-packed "
     "vehicle into Barrick's Reko Diq copper-gold camp before dawn. Eight "
     "were killed — an Australian, two South Africans, five Pakistanis — "
     "about 30 workers were taken hostage and some 950 people secured. "
     "Pakistan says all attackers are dead; the mine is shut.",
     "CNN · The Times", "mine", (62.3, 29.1)),
    (3, "E EUROPE", "RUSSIA HITS KYIV AND A DNIPRO DAM",
     "Overnight and Saturday strikes killed at least 12 across Ukraine. "
     "Ballistic missiles hit Kyiv homes (2 dead, 17 hurt) and targeted the "
     "Kaniv hydroelectric dam; Zaporizhzhia lost 6 more. Ukraine downed "
     "all 25 cruise missiles and most of 123 drones. Blackouts are "
     "planned for Sunday.",
     "Reuters", "kyiv", (30.5, 50.4)),
    (4, "W AFRICA", "GAMBIA VOTES WITH MARBLES",
     "Gambians chose a president Saturday, dropping marbles into drums. "
     "Incumbent Adama Barrow seeks a third term against six challengers, "
     "led by ex-vice-president Ousainou Darboe. Polls closed at 17:00 "
     "GMT; final results are due Sunday night. Jobs and migration "
     "dominated the campaign.",
     "Reuters", "gambia", (-16.6, 13.4)),
    (5, "GULF", "F-16 LOSS: FRIENDLY FIRE?",
     "The US is investigating whether its own fire downed the F-16 that "
     "crashed near the Strait of Hormuz on Friday. Iran says another "
     "F-16 fired the missile and claims it seized the Corsair drone boat "
     "that rescued the pilot; CENTCOM denies it. A tanker was struck off "
     "Fujairah — the third in two days.",
     "CNN · WSJ · UKMTO", "hormuz", (56.3, 26.2)),
    (6, "GLOBAL", "BITCOIN FALLS OFF A CLIFF",
     "Bitcoin dropped 13.8% to $41,399 on Saturday, below $50,000 for "
     "the first time in three years, as the NSA and Google, Apple and "
     "OpenAI warned that AI discoveries threaten today's encryption and "
     "urged a fast move to post-quantum standards.",
     "Reuters", "btc", None),
    (7, "GULF", "MI6: 1.6 MILLION RUSSIAN CASUALTIES",
     "At the Doha Forum, MI6 chief Blaise Metreweli put Russian losses "
     "at over 600,000 dead and 1.6 million casualties — 50,000 a month "
     "for 0.3% of Ukraine taken this year. She warned of AI-fuelled "
     "'cognitive warfare'. UN chief Guterres accused Israel of "
     "destabilising the region.",
     "AP · Reuters", "doha", (51.5, 25.3)),
    (8, "E ASIA", "CHINA SAMPLES A TINY ASTEROID",
     "Tianwen-2 touched asteroid Kamo'oalewa at 03:59 UTC and collected "
     "its first samples — the smallest body ever sampled, about 18 m "
     "across and spinning every 28 minutes. China is the third country "
     "to sample an asteroid; the capsule is due home in late 2027.",
     "CNSA · SpaceNews", "tianwen", (116.4, 39.9)),
    (9, "N AMERICA", "Waltz to be press secretary",
     "Trump named UN ambassador Mike Waltz — who added a journalist to "
     "a Signal war chat last year — as White House press secretary "
     "from 1 January. The post had been empty since mid-October.",
     "AP", None, (-77.0, 38.9)),
    (10, "N AMERICA", "Hegseth asks for $1.5 trillion",
     "At the Reagan Defense Forum, Defense Secretary Pete Hegseth urged "
     "Congress to fund Trump's $1.5 trillion Pentagon request for 2027, "
     "up from $901 billion approved for 2026.",
     "Reuters", None, (-118.8, 34.3)),
    (11, "N AMERICA", "Mangione: 'I am not a hero'",
     "Luigi Mangione asked a judge for no more than 25 years for "
     "killing UnitedHealthcare CEO Brian Thompson, apologising to the "
     "family. Prosecutors will seek life; sentencing is 18 December.",
     "Reuters", None, (-74.0, 40.7)),
    (12, "N AMERICA", "Tornadoes tear through Texas",
     "A tornado touched down near Snyder and another near Burkburnett "
     "at 5:03 p.m. CT; homes were damaged in Nacogdoches County and "
     "2.25-inch hail fell at Muenster. A Level 3 of 5 risk put 20 "
     "million people in the path; 14 North Texas cities moved or "
     "cancelled Christmas events.",
     "Fox Weather · NWS", "tornado", (-99.3, 32.7)),
    (13, "N AMERICA", "The last title Saturday",
     "Wake Forest edged Miami 34-31 for the ACC crown, Georgia beat "
     "Texas 34-17 in the SEC, Toledo nipped Buffalo 17-16 and Prairie "
     "View A&M won a 59-57 SWAC shootout. Indiana beat UCLA 31-21 "
     "to repeat as Big Ten champion and lock a playoff place. The "
     "Power Four scrap title games from "
     "2027; the playoff bracket lands Sunday.",
     "AP", "football", (-80.8, 35.2)),
    (14, "N AMERICA", "Congress races the shutdown clock",
     "Lawmakers hunted for a path to avert a holiday government "
     "shutdown ahead of Friday's 11:59 p.m. funding deadline, with "
     "three routes on the table and no deal yet.",
     "The Hill", None, None),
    (15, "N AMERICA", "Vance speech splits the GOP",
     "Vice-President JD Vance's speech dragged Republican faction "
     "fights into the open as the party argues over its post-Trump "
     "direction.",
     "The Hill", None, None),
    (16, "LATIN AMERICA", "Bolsonaro leaves hospital",
     "Former president Jair Bolsonaro, 71, was discharged from a "
     "Brasilia hospital to recover at home, where he is under house "
     "arrest serving a 27-year sentence for plotting a coup after "
     "losing the 2022 election.",
     "Reuters", None, (-47.9, -15.8)),
    (17, "W EUROPE", "Le Pen courts Meloni in Rome",
     "France's Marine Le Pen, leading April's presidential polls at "
     "31-38%, met Italy's Giorgia Meloni at Rome's Atreju festival. "
     "Her eligibility fight reaches France's top court on 16 December.",
     "The Times · Reuters", None, (12.5, 41.9)),
    (18, "W EUROPE", "Italian health workers march",
     "Doctors and nurses marched through Rome against chronic "
     "underfunding, low pay and staff shortages as parliament debates "
     "Prime Minister Meloni's final budget before next year's election.",
     "Reuters", None, None),
    (19, "W EUROPE", "Rome march for Palestine",
     "More than 1,000 pro-Palestine demonstrators marched in Rome, "
     "waving Palestinian flags and opposing Italy's new antisemitism "
     "law.",
     "Al Jazeera", None, None),
    (20, "GULF", "Riyadh intercepts, third night running",
     "Saudi air defences destroyed a Houthi ballistic missile aimed "
     "at the Riyadh region early Saturday, the third straight night "
     "of attacks. A second missile damaged the pier at Farasan port; "
     "no injuries were reported.",
     "Reuters", "riyadh", (46.7, 24.6)),
    (21, "LEVANT", "Hezbollah vows street protests",
     "Hezbollah leader Naim Qassem said the Iran-backed group is "
     "launching a political campaign of protests and civil action "
     "against what he called the Lebanese government's bid to "
     "undermine it.",
     "Reuters", None, (35.5, 33.9)),
    (22, "LEVANT", "Gaza's tents flood again",
     "A third storm wave flooded 11,130 more tents overnight — "
     "103,000 across three waves, hitting 220,000 people. "
     "Municipalities declared a disaster. Hospitals warn the main "
     "oxygen plant has stopped for lack of fuel.",
     "Gaza Herald · AP", "gaza", (34.3, 31.4)),
    (23, "LEVANT", "Gaza force 'in 30 to 60 days'",
     "Board of Peace head Nickolay Mladenov said an international "
     "stabilization force should enter Gaza within 30-60 days, "
     "starting with about 500 troops near Rafah, as Israel approved "
     "shelter materials and sewage and desalination repairs.",
     "AP", None, None),
    (24, "LEVANT", "Teen killed in West Bank raid",
     "Israeli forces shot dead 18-year-old Ahmad Abu Sal during a "
     "raid in Beit Fajar, south of Bethlehem, and gunfire injured "
     "five Palestinians, including children, in central Gaza.",
     "Middle East Eye", None, None),
    (25, "W AFRICA", "30 killed in Nigeria's Plateau",
     "Armed men attacked several villages in central Plateau State, "
     "killing at least 30 people and burning dozens of houses, a "
     "youth group and the state government said.",
     "Reuters", None, (9.0, 9.2)),
    (26, "E AFRICA", "Sudan: aid site struck by drone",
     "The UN condemned a drone strike on a humanitarian guesthouse "
     "as fighting intensified around Damazin in Blue Nile state. "
     "Guterres said the UN cannot stop the war, with 10 countries "
     "involved.",
     "Al Jazeera · AP", None, (34.3, 11.8)),
    (27, "C AFRICA", "Congo Ebola passes 6,200 dead",
     "WHO counts 12,550 confirmed Bundibugyo Ebola cases and 6,209 "
     "deaths in DR Congo, with 400-500 new cases a week. The first "
     "trial vaccine doses were given in Bunia this week; there is "
     "still no licensed vaccine for this strain.",
     "WHO", "ebola", (30.2, 1.6)),
    (28, "E ASIA", "Water cannon in the South China Sea",
     "China's coast guard said it used water cannon and route "
     "control against a Philippine vessel that approached its "
     "research ship Tan Suo Er Hao. Manila says the Chinese ship "
     "has worked inside Philippine waters for nine days without "
     "permission.",
     "Reuters", "scs", (115.0, 12.0)),
    (29, "E ASIA", "'Brazen' orbital weapon test",
     "China's first test of a weapon fired from an orbital satellite "
     "has 'lifted the veil on space warfare', a top US admiral said "
     "Saturday, calling Beijing's late-October test brazen.",
     "Reuters", "orbital", None),
    (30, "S ASIA", "India bets $1.8bn on green ammonia",
     "Indian Oil approved 166.49 billion rupees ($1.79bn) of "
     "projects, led by a 500,000-tonne-a-year green ammonia plant "
     "at Nagapattinam, plus petrochemical expansions at Paradip "
     "and in Gujarat.",
     "Reuters", None, (79.8, 10.8)),
    (31, "S ASIA", "Narang to lead India's Olympic bid",
     "Former marksman Gagan Narang was named president of the "
     "Indian Olympic Association, a pivotal role as India bids to "
     "host the 2036 Games in Ahmedabad.",
     "Reuters", None, (72.6, 23.0)),
    (32, "SE ASIA", "Airstrikes every day in Myanmar",
     "Reuters' Saturday podcast went inside eastern Myanmar, where "
     "daily airstrikes have become the rhythm of life for civilians "
     "caught in the civil war.",
     "Reuters", None, (97.6, 19.0)),
    (33, "SE ASIA", "Monsoon floods; volcanoes stir",
     "About 520 people sheltered in Malaysian relief centres as "
     "Kelantan braced for floods through Monday, heavy rain lingered "
     "in Thailand's far south, Mayon's lava dome grew in the "
     "Philippines and Semeru erupted in Indonesia.",
     "MetMalaysia · TMD", None, (102.2, 6.1)),
    (34, "E ASIA", "Russian helicopter near the Senkakus",
     "Japan scrambled jets after a Russian helicopter flew near "
     "the Senkaku Islands — the first such flight in over a decade. "
     "Tokyo also plans to cut ground troops by 10,000.",
     "Japan Times", "senkaku", (123.5, 25.7)),
    (35, "E ASIA", "Japan presses Russia on reporter",
     "Tokyo demanded the immediate release of Hokkaido Shimbun "
     "reporter Yuki Imai, held in Sakhalin since 13 October on "
     "espionage allegations, as its outgoing ambassador criticised "
     "slow consular access.",
     "Japan Times · Yomiuri", None, (142.7, 46.9)),
    (36, "OCEANIA", "Heatwave: Sydney on fire watch",
     "Southeast Australia endured a second day of heatwave with "
     "high bushfire danger around Sydney, which hit 40C on Friday; "
     "Marble Bar reached 47C on Wednesday. A powerful El Nino "
     "threatens a brutal fire summer.",
     "Reuters", "heat", (151.2, -33.9)),
    (37, "OCEANIA", "Albanese heads to Mar-a-Lago",
     "Prime Minister Anthony Albanese will visit Mar-a-Lago for "
     "the first time as Trump relocates the G20 dinner, Australian "
     "media reported Saturday.",
     "Guardian Australia", None, (149.1, -35.3)),
    (38, "GLOBAL", "Heat storms breed monster fires",
     "A Reuters investigation went inside the fight against "
     "pyroCb 'monster' wildfires — fires so intense they make "
     "their own weather — as heat storms push them beyond the "
     "reach of crews.",
     "Reuters Investigates", None, None),
    (39, "W EUROPE", "100 years ago today: Monet dies",
     "Claude Monet died on 5 December 1926. A century on, "
     "exhibitions mark how Japan shaped Monet — and how he shaped "
     "Japan.",
     "Japan Times", None, None),
]

SPORTS = [
    (40, "W EUROPE", "England 3-0 Ukraine — World Cup sealed",
     "England's women completed a 7-0 aggregate playoff win at "
     "Wembley to reach a seventh World Cup; Iceland qualified for "
     "the first time, beating Portugal 3-1. Sweden, Ireland, the "
     "Netherlands and Norway also advanced.",
     "Reuters", (-0.3, 51.6)),
    (41, "N AFRICA", "Ghana 7-0, South Africa 3-0 in Morocco",
     "Ghana thrashed Papua New Guinea 7-0 (Zakaria scored five) "
     "and South Africa beat Uzbekistan 3-0 to top the "
     "inter-confederation playoff pool in Morocco, a step from "
     "the 2027 Women's World Cup.",
     "Reuters", (-7.6, 33.6)),
    (42, "GULF", "Hadjar's first pole, season finale",
     "Red Bull's Isack Hadjar took the first pole position of his "
     "Formula One career at the Abu Dhabi season finale.",
     "Reuters", (54.6, 24.5)),
    (43, "OCEANIA", "Sixers win WBBL final by one wicket",
     "Sydney Sixers chased 124 to beat Perth Scorchers by one "
     "wicket with one ball left at North Sydney Oval, taking the "
     "Women's Big Bash League title.",
     "ESPNcricinfo", (151.2, -33.8)),
    (44, "E ASIA", "Tokyo judo: Japan's five golds",
     "Japan dominated day one of the Tokyo Grand Slam with five "
     "gold medals; Uzbekistan's Diyora Keldiyorova beat Uta Abe "
     "for gold. In golf, Joaquin Niemann led the Australian Open "
     "by four at Kingston Heath.",
     "Euronews · ABC", (139.7, 35.7)),
]

FRIDAY = [
    "JOBS SHOCK: Nov payrolls -6,000 vs +90,000 expected; jobless 4.0%; claims 181k, lowest since 1969 (BLS)",
    "MARKETS: Dow 50,761 -0.8% · S&P 7,297 -1.5% · Nasdaq -2.4% · Nvidia -7.8% misses 10-Q deadline amid Huang probe",
    "NIKKEI -2.7% to 59,944.73 · yen past 160 · WEF board offers chair to Lagarde",
    "PARDONS: Trump posthumously pardons Billie Holiday (1947 case) and Joe Louis; 63 clemency grants",
    "KENNEDY CENTER: judge lets it close 2 years, still bars Trump's name and demolition",
    "TPNW: nuclear ban treaty's first review ends with victim-aid mechanism · Qwen4-35B-A3B open weights released",
    "OHIO: Lucas County certifies recount — 2,567 missed ballots flip House seat to Democrat",
    "HACKS: US officials tie CIA, FBI and USDA breaches to China-linked hackers using an AI tool (NYT)",
]


# ---------------------------------------------------------------- scenes
def _fig(d, x, y, s, color, rifle=False):
    """Simple standing figure: head, torso, legs; optional rifle."""
    d.ellipse([x - 3 * s, y, x + 3 * s, y + 6 * s], fill=color)
    d.rectangle([x - 3 * s, y + 6 * s, x + 3 * s, y + 16 * s], fill=color)
    d.line([x - 2 * s, y + 16 * s, x - 3 * s, y + 24 * s], fill=color, width=max(1, int(2 * s)))
    d.line([x + 2 * s, y + 16 * s, x + 3 * s, y + 24 * s], fill=color, width=max(1, int(2 * s)))
    if rifle:
        d.line([x + 2 * s, y + 9 * s, x + 13 * s, y + 7 * s], fill=(60, 40, 20), width=max(1, int(2 * s)))


def sc_squad(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 220, 190))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(150, 125, 90))
    px = x + w - 26
    d.line([px, y + 8, px, y + h - 12], fill=(90, 70, 50), width=3)
    d.polygon([(px, y + 8), (px + 16, y + 12), (px, y + 16)], fill=RED)
    s = max(1.0, h / 60)
    for i in range(5):
        _fig(d, x + 14 + i * 16 * s, y + h - 12 - 24 * s, s, (45, 60, 45), rifle=True)
    d.line([x + 8, y + h - 20, px - 6, y + h - 24], fill=(120, 120, 120), width=1)


def sc_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 225, 200))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.25), (x + w * 0.6, y + h)], fill=(170, 140, 100))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.75, y + h * 0.35), (x + w, y + h)], fill=(150, 120, 85))
    d.rectangle([x + w * 0.42, y + h * 0.62, x + w * 0.58, y + h * 0.85], fill=(60, 45, 30))
    d.rectangle([x + w * 0.1, y + h * 0.72, x + w * 0.3, y + h * 0.85], fill=(200, 90, 40))
    d.ellipse([x + w * 0.13, y + h * 0.82, x + w * 0.19, y + h * 0.92], fill=INK)
    d.ellipse([x + w * 0.23, y + h * 0.82, x + w * 0.29, y + h * 0.92], fill=INK)
    for i in range(3):
        cx = x + w * (0.55 + i * 0.12)
        d.ellipse([cx, y + h * 0.18 - i * 3, cx + 16, y + h * 0.34 - i * 3], fill=(110, 110, 110))
    d.polygon([(x + w * 0.62, y + h * 0.55), (x + w * 0.68, y + h * 0.4), (x + w * 0.74, y + h * 0.55)], fill=(230, 120, 30))


def sc_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 50, 80))
    for i, bh in enumerate([0.45, 0.6, 0.38, 0.55, 0.42]):
        bx = x + 6 + i * (w * 0.16)
        d.rectangle([bx, y + h * (1 - bh) - 14, bx + w * 0.12, y + h - 14], fill=(25, 30, 50))
        for wy in range(3):
            d.rectangle([bx + 3, y + h * (1 - bh) - 8 + wy * 9, bx + 7, y + h * (1 - bh) - 4 + wy * 9], fill=(240, 210, 120))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(70, 110, 150))
    d.line([x + w * 0.3, y + h - 14, x + w * 0.62, y + h - 14], fill=(180, 180, 180), width=3)
    for i in range(3):
        sx = x + w * (0.15 + i * 0.28)
        d.arc([sx, y + 4, sx + w * 0.3, y + h * 0.7], 200, 340, fill=(240, 180, 80), width=2)
        d.ellipse([sx + w * 0.28, y + h * 0.42, sx + w * 0.32, y + h * 0.5], fill=(255, 220, 120))


def sc_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 235, 210))
    dx, dy = x + w * 0.38, y + h * 0.3
    d.rectangle([dx, dy, dx + w * 0.26, dy + h * 0.55], fill=(30, 110, 60))
    d.rectangle([dx, dy, dx + w * 0.26, dy + 8], fill=(20, 80, 45))
    d.rectangle([dx + w * 0.1, dy - 2, dx + w * 0.16, dy + 2], fill=INK)
    for i, c in enumerate([(220, 60, 50), (240, 200, 60), (60, 120, 220), (220, 60, 50), (240, 200, 60)]):
        mx = x + w * 0.12 + i * 7
        d.ellipse([mx, y + h * 0.78, mx + 6, y + h * 0.78 + 6], fill=c)
    s = max(1.0, h / 70)
    for i in range(3):
        _fig(d, x + w * 0.78 + i * 10 * s, y + h - 24 * s - 4, s, (90, 60, 30))
    d.ellipse([x + w * 0.72, y + h * 0.18, x + w * 0.72 + 7, y + h * 0.18 + 7], fill=(220, 60, 50))


def sc_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    d.polygon([(x, y + h), (x, y + h * 0.55), (x + w * 0.3, y + h * 0.7), (x + w * 0.35, y + h)], fill=(190, 165, 120))
    d.polygon([(x + w, y + h), (x + w, y + h * 0.5), (x + w * 0.72, y + h * 0.68), (x + w * 0.68, y + h)], fill=(180, 155, 115))
    jx, jy = x + w * 0.42, y + h * 0.22
    d.polygon([(jx, jy), (jx + 34, jy + 5), (jx + 10, jy + 9), (jx + 16, jy + 16), (jx + 6, jy + 12)], fill=(70, 80, 95))
    d.polygon([(jx + 12, jy + 2), (jx + 4, jy - 6), (jx + 18, jy + 3)], fill=(70, 80, 95))
    bx, by = x + w * 0.46, y + h * 0.66
    d.polygon([(bx, by), (bx + 26, by), (bx + 20, by + 8), (bx + 5, by + 8)], fill=(240, 240, 240))
    d.rectangle([bx + 9, by - 6, bx + 17, by], fill=(200, 60, 50))
    tx, ty = x + w * 0.74, y + h * 0.8
    d.polygon([(tx, ty), (tx + 30, ty), (tx + 24, ty + 7), (tx + 4, ty + 7)], fill=(120, 60, 40))
    d.rectangle([tx + 20, ty - 7, tx + 27, ty], fill=(230, 230, 230))
    d.line([x + w * 0.55, y + h * 0.55, bx + 8, by - 4], fill=(255, 255, 255), width=1)


def sc_btc(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 48))
    pts = [(0.05, 0.25), (0.2, 0.2), (0.35, 0.3), (0.5, 0.28), (0.62, 0.45), (0.72, 0.7), (0.85, 0.82)]
    xy = [(x + px * w, y + py * h) for px, py in pts]
    d.line(xy, fill=(240, 170, 40), width=3)
    for px, py in xy:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 210, 90))
    d.line([x + w * 0.08, y + h * 0.5, x + w * 0.92, y + h * 0.5], fill=(120, 130, 160), width=1)
    d.text((x + w * 0.1, y + h * 0.52), "$50k", font=F["tag"], fill=(160, 170, 200))
    lx, ly = x + w * 0.78, y + h * 0.12
    d.rectangle([lx, ly + 8, lx + 20, ly + 26], fill=(240, 170, 40))
    d.arc([lx + 3, ly - 4, lx + 17, ly + 12], 180, 360, fill=(240, 170, 40), width=3)
    d.line([lx + 4, ly + 12, lx + 16, ly + 24], fill=RED, width=3)


def sc_doha(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 205))
    d.rectangle([x + w * 0.08, y + h * 0.45, x + w * 0.34, y + h * 0.9], fill=(90, 60, 40))
    d.polygon([(x + w * 0.05, y + h * 0.45), (x + w * 0.37, y + h * 0.45), (x + w * 0.33, y + h * 0.38), (x + w * 0.09, y + h * 0.38)], fill=(110, 75, 50))
    s = max(1.0, h / 80)
    _fig(d, x + w * 0.21, y + h * 0.38 - 24 * s, s, (40, 40, 60))
    for i, bh in enumerate([0.25, 0.45, 0.7]):
        bx = x + w * (0.5 + i * 0.15)
        d.rectangle([bx, y + h * 0.9 - bh * h * 0.7, bx + w * 0.1, y + h * 0.9], fill=(170, 60, 50))
    d.text((x + w * 0.48, y + h * 0.08), "1.6M", font=F["num_s"], fill=RED)


def sc_tianwen(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 22, 40))
    for sx, sy in [(0.1, 0.2), (0.3, 0.1), (0.55, 0.3), (0.8, 0.15), (0.9, 0.5), (0.2, 0.7), (0.65, 0.8)]:
        d.ellipse([x + sx * w, y + sy * h, x + sx * w + 2, y + sy * h + 2], fill=(255, 255, 255))
    ax, ay = x + w * 0.62, y + h * 0.45
    d.ellipse([ax, ay, ax + w * 0.2, ay + h * 0.3], fill=(150, 130, 110))
    d.ellipse([ax + 5, ay + 4, ax + 11, ay + 10], fill=(120, 102, 85))
    d.ellipse([ax + w * 0.1, ay + h * 0.14, ax + w * 0.1 + 6, ay + h * 0.14 + 6], fill=(120, 102, 85))
    px, py = x + w * 0.2, y + h * 0.3
    d.rectangle([px, py, px + 16, py + 10], fill=(210, 180, 90))
    d.rectangle([px - 22, py + 2, px - 2, py + 8], fill=(60, 90, 170))
    d.rectangle([px + 18, py + 2, px + 38, py + 8], fill=(60, 90, 170))
    d.line([px + 8, py + 10, ax + 4, ay + 2], fill=(240, 220, 160), width=2)
    d.ellipse([x + w * 0.05, y + h * 0.82, x + w * 0.2, y + h * 0.97], fill=(70, 130, 200))


def sc_tornado(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 100, 115))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(80, 110, 70))
    cx = x + w * 0.5
    d.polygon([(cx - w * 0.3, y + 6), (cx + w * 0.3, y + 6), (cx + 3, y + h - 10), (cx - 3, y + h - 10)], fill=(150, 160, 175))
    for i in range(3):
        yy = y + 10 + i * (h * 0.22)
        ww = w * (0.28 - i * 0.07)
        d.arc([cx - ww, yy, cx + ww, yy + 10], 0, 180, fill=(190, 200, 215), width=2)
    d.rectangle([x + 6, y + h - 22, x + 22, y + h - 10], fill=(200, 180, 150))
    d.polygon([(x + 4, y + h - 22), (x + 14, y + h - 30), (x + 24, y + h - 22)], fill=(150, 70, 50))
    d.rectangle([x + w - 24, y + h - 20, x + w - 8, y + h - 10], fill=(210, 190, 160))
    d.polygon([(x + w - 26, y + h - 20), (x + w - 16, y + h - 27), (x + w - 6, y + h - 20)], fill=(150, 70, 50))


def sc_football(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 110, 60))
    d.line([x + w / 2, y, x + w / 2, y + h], fill=(255, 255, 255), width=2)
    d.ellipse([x + w / 2 - 12, y + h / 2 - 12, x + w / 2 + 12, y + h / 2 + 12], outline=(255, 255, 255), width=2)
    cx, cy = x + w * 0.5, y + h * 0.42
    d.polygon([(cx - 10, cy - 14), (cx + 10, cy - 14), (cx + 6, cy + 2), (cx - 6, cy + 2)], fill=(240, 200, 60))
    d.arc([cx - 16, cy - 14, cx - 4, cy], 90, 270, fill=(240, 200, 60), width=3)
    d.arc([cx + 4, cy - 14, cx + 16, cy], 270, 90, fill=(240, 200, 60), width=3)
    d.rectangle([cx - 2, cy + 2, cx + 2, cy + 8], fill=(240, 200, 60))
    d.rectangle([cx - 8, cy + 8, cx + 8, cy + 12], fill=(240, 200, 60))
    d.text((x + 6, y + h - 16), "34-31", font=F["mono_s"], fill=(255, 255, 255))
    d.text((x + w - 40, y + h - 16), "34-17", font=F["mono_s"], fill=(255, 255, 255))


def sc_riyadh(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(35, 40, 70))
    for i, bh in enumerate([0.3, 0.5, 0.38, 0.62, 0.34, 0.45]):
        bx = x + 4 + i * (w * 0.155)
        d.rectangle([bx, y + h - 10 - bh * h, bx + w * 0.11, y + h - 10], fill=(20, 24, 45))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(15, 18, 35))
    d.arc([x + w * 0.1, y + h * 0.05, x + w * 0.85, y + h * 0.95], 300, 60, fill=(240, 170, 80), width=2)
    ex, ey = x + w * 0.55, y + h * 0.3
    for ang in range(0, 360, 45):
        d.line([ex, ey, ex + 9 * math.cos(math.radians(ang)), ey + 9 * math.sin(math.radians(ang))], fill=(255, 220, 120), width=2)
    d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(255, 240, 180))


def sc_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 200, 205))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(90, 130, 160))
    for i in range(4):
        tx = x + 4 + i * (w * 0.24)
        d.polygon([(tx, y + h * 0.66), (tx + w * 0.1, y + h * 0.4), (tx + w * 0.2, y + h * 0.66)], fill=(225, 215, 190))
        d.polygon([(tx + w * 0.085, y + h * 0.66), (tx + w * 0.1, y + h * 0.52), (tx + w * 0.115, y + h * 0.66)], fill=(120, 100, 70))
    for i in range(3):
        d.arc([x + i * w * 0.3, y + h * 0.72, x + i * w * 0.3 + w * 0.25, y + h * 0.88], 0, 180, fill=(220, 235, 245), width=2)
    for i in range(5):
        rx = x + 8 + i * (w * 0.2)
        d.line([rx, y + 4, rx - 3, y + 12], fill=(120, 150, 180), width=1)


def sc_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 238, 225))
    cx, cy, r = x + w * 0.5, y + h * 0.5, min(w, h) * 0.26
    for ang in range(0, 360, 30):
        ex = cx + (r + 8) * math.cos(math.radians(ang))
        ey = cy + (r + 8) * math.sin(math.radians(ang))
        d.line([cx, cy, ex, ey], fill=(180, 60, 50), width=2)
        d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=(180, 60, 50))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(205, 90, 70))
    d.ellipse([cx - r * 0.4, cy - r * 0.3, cx + r * 0.3, cy + r * 0.4], fill=(170, 60, 50))


def sc_scs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(90, 140, 180))
    bx, by = x + w * 0.08, y + h * 0.55
    d.polygon([(bx, by), (bx + w * 0.3, by), (bx + w * 0.25, by + 9), (bx + 4, by + 9)], fill=(240, 240, 240))
    d.rectangle([bx + w * 0.18, by - 9, bx + w * 0.26, by], fill=(200, 200, 200))
    d.rectangle([bx + w * 0.05, by - 4, bx + w * 0.1, by], fill=(180, 60, 50))
    px, py = x + w * 0.68, y + h * 0.6
    d.polygon([(px, py), (px + w * 0.24, py), (px + w * 0.2, py + 8), (px + 3, py + 8)], fill=(70, 110, 160))
    d.rectangle([px + w * 0.04, py - 7, px + w * 0.1, py], fill=(220, 220, 220))
    d.arc([bx + w * 0.24, by - h * 0.3, px + w * 0.1, py + 4], 270, 20, fill=(255, 255, 255), width=3)
    d.arc([bx + w * 0.24, by - h * 0.22, px + w * 0.12, py + 6], 270, 20, fill=(230, 245, 255), width=2)


def sc_orbital(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 20, 38))
    d.chord([x - w * 0.3, y + h * 0.55, x + w * 1.3, y + h * 1.9], 180, 360, fill=(60, 120, 190))
    d.arc([x + w * 0.05, y + h * 0.1, x + w * 0.95, y + h * 1.15], 180, 360, fill=(150, 160, 190), width=1)
    sx, sy = x + w * 0.55, y + h * 0.3
    d.rectangle([sx, sy, sx + 14, sy + 9], fill=(210, 180, 90))
    d.rectangle([sx - 18, sy + 2, sx - 2, sy + 7], fill=(60, 90, 170))
    d.rectangle([sx + 16, sy + 2, sx + 32, sy + 7], fill=(60, 90, 170))
    d.line([sx + 7, sy + 9, x + w * 0.62, y + h * 0.78], fill=(240, 80, 60), width=2)
    d.ellipse([x + w * 0.6, y + h * 0.76, x + w * 0.65, y + h * 0.82], fill=(255, 160, 90))


def sc_senkaku(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=SEA)
    d.polygon([(x + w * 0.15, y + h * 0.74), (x + w * 0.32, y + h * 0.6), (x + w * 0.48, y + h * 0.74)], fill=(120, 140, 90))
    d.polygon([(x + w * 0.55, y + h * 0.74), (x + w * 0.66, y + h * 0.64), (x + w * 0.78, y + h * 0.74)], fill=(110, 130, 85))
    hx, hy = x + w * 0.55, y + h * 0.28
    d.ellipse([hx, hy, hx + 26, hy + 11], fill=(90, 100, 80))
    d.line([hx + 24, hy + 5, hx + 38, hy + 2], fill=(90, 100, 80), width=3)
    d.line([hx - 4, hy - 3, hx + 30, hy - 3], fill=(60, 60, 60), width=2)
    d.line([hx + 6, hy + 11, hx + 4, hy + 15], fill=(60, 60, 60), width=2)
    d.line([hx + 20, hy + 11, hx + 22, hy + 15], fill=(60, 60, 60), width=2)


def sc_heat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 225, 190))
    sx, sy = x + w * 0.3, y + h * 0.32
    for ang in range(0, 360, 30):
        d.line([sx + 12 * math.cos(math.radians(ang)), sy + 12 * math.sin(math.radians(ang)),
                sx + 20 * math.cos(math.radians(ang)), sy + 20 * math.sin(math.radians(ang))], fill=(240, 160, 40), width=2)
    d.ellipse([sx - 11, sy - 11, sx + 11, sy + 11], fill=(245, 180, 50))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(190, 150, 90))
    for i in range(3):
        fx = x + w * (0.55 + i * 0.13)
        d.polygon([(fx, y + h - 10), (fx + 5, y + h * 0.45), (fx + 10, y + h - 10)], fill=(230, 110, 30))
        d.polygon([(fx + 3, y + h - 10), (fx + 5, y + h * 0.6), (fx + 8, y + h - 10)], fill=(245, 180, 60))
    tx = x + w * 0.86
    d.rectangle([tx, y + h * 0.2, tx + 6, y + h * 0.75], outline=(160, 60, 50), width=2)
    d.rectangle([tx + 1, y + h * 0.3, tx + 5, y + h * 0.75], fill=(220, 60, 50))
    d.ellipse([tx - 3, y + h * 0.72, tx + 9, y + h * 0.72 + 12], fill=(220, 60, 50))


SCENES = {
    "squad": sc_squad, "mine": sc_mine, "kyiv": sc_kyiv, "gambia": sc_gambia,
    "hormuz": sc_hormuz, "btc": sc_btc, "doha": sc_doha, "tianwen": sc_tianwen,
    "tornado": sc_tornado, "football": sc_football, "riyadh": sc_riyadh,
    "gaza": sc_gaza, "ebola": sc_ebola, "scs": sc_scs, "orbital": sc_orbital,
    "senkaku": sc_senkaku, "heat": sc_heat,
}


# ---------------------------------------------------------------- world map
LAND_POLYS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 73), (-75, 72), (-65, 62), (-55, 52), (-60, 46), (-70, 44), (-74, 40), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26), (-97, 22), (-94, 17), (-87, 13), (-83, 9), (-79, 9), (-83, 15), (-88, 16), (-90, 20), (-97, 16), (-102, 18), (-105, 20), (-110, 23), (-114, 29), (-117, 33), (-122, 37), (-124, 42), (-124, 48), (-130, 54), (-140, 60), (-152, 60), (-162, 58)],
    [(-45, 60), (-40, 63), (-32, 68), (-22, 70), (-20, 76), (-30, 80), (-45, 80), (-55, 76), (-53, 70), (-50, 64)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8), (-39, -13), (-40, -20), (-48, -26), (-52, -33), (-58, -35), (-62, -39), (-65, -41), (-67, -46), (-69, -50), (-68, -55), (-71, -54), (-74, -50), (-74, -44), (-72, -37), (-70, -30), (-70, -20), (-75, -15), (-79, -8), (-81, -4), (-80, 1), (-77, 4)],
    [(-6, 35), (3, 37), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (35, 24), (37, 22), (39, 20), (41, 16), (43, 12), (48, 11), (51, 12), (48, 5), (42, -2), (40, -8), (40, -15), (36, -20), (35, -24), (32, -28), (27, -33), (20, -35), (17, -32), (15, -27), (13, -20), (12, -15), (13, -10), (9, -1), (9, 4), (4, 6), (-2, 5), (-8, 5), (-13, 8), (-17, 12), (-17, 15), (-16, 20), (-13, 27), (-9, 31)],
    [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-5, 48), (0, 49), (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64), (14, 67), (18, 69), (25, 71), (31, 70), (40, 67), (45, 68), (55, 68), (60, 69), (66, 69), (68, 66), (60, 60), (50, 55), (45, 52), (40, 47), (35, 45), (28, 41), (23, 40), (22, 37), (19, 40), (15, 40), (16, 38), (18, 40), (12, 44), (7, 44), (3, 43), (3, 42), (0, 39), (-2, 37)],
    [(-5, 50), (-3, 53), (-2, 55), (-4, 58), (-7, 58), (-8, 55), (-6, 52)],
    [(40, 67), (55, 68), (66, 69), (75, 72), (90, 75), (105, 77), (120, 73), (135, 72), (150, 70), (160, 70), (170, 66), (178, 65), (178, 62), (162, 60), (158, 55), (156, 51), (142, 50), (140, 46), (138, 46), (132, 43), (130, 42), (127, 40), (122, 38), (120, 35), (122, 31), (120, 27), (118, 25), (110, 20), (108, 15), (106, 9), (103, 8), (100, 6), (98, 8), (97, 15), (92, 16), (92, 22), (88, 22), (86, 20), (80, 15), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27), (52, 26), (50, 29), (48, 30), (43, 12), (39, 20), (35, 24), (34, 28), (36, 36), (30, 36), (27, 37), (26, 40), (30, 41), (35, 45), (40, 47), (45, 52), (50, 55), (60, 60), (68, 66)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44), (140, 44), (139, 39), (136, 35), (132, 33)],
    [(95, 5), (105, 0), (110, -2), (120, -2), (130, -3), (140, -4), (145, -6), (140, -8), (130, -9), (120, -9), (110, -7), (100, -2)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (147, -38), (150, -37), (153, -32), (153, -27), (151, -24), (149, -20), (146, -19), (142, -11), (142, -14), (141, -17), (140, -18), (136, -15), (136, -12), (132, -11), (130, -12), (126, -14), (122, -17), (118, -20)],
    [(167, -45), (172, -43), (174, -41), (176, -38), (178, -37), (175, -36), (173, -39), (169, -43)],
]

PIN_OFFSET = {
    11: (8, -7), 12: (-10, -8), 13: (3, 9), 22: (-9, 7), 42: (7, 8),
    7: (5, -7), 43: (9, -6), 37: (-9, 7), 35: (8, -6), 44: (9, 7),
}


def draw_map(d, x, y, w, h, stories):
    d.rectangle([x, y, x + w, y + h], fill=SEA)
    for poly in LAND_POLYS:
        pts = [(x + (lon + 180) / 360 * w, y + (78 - lat) / 133 * h) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND2)
    for lon in range(-150, 181, 30):
        gx = x + (lon + 180) / 360 * w
        d.line([gx, y, gx, y + h], fill=(170, 200, 225), width=1)
    for lat in range(-30, 76, 30):
        gy = y + (78 - lat) / 133 * h
        d.line([x, gy, x + w, gy], fill=(170, 200, 225), width=1)
    pin_font = font("DejaVuSans-Bold", 8)
    for (n, region, head, body, src, scene, pin) in stories:
        if not pin:
            continue
        px = x + (pin[0] + 180) / 360 * w
        py = y + (78 - pin[1]) / 133 * h
        dx, dy = PIN_OFFSET.get(n, (0, 0))
        cx, cy = px + dx, py + dy
        if dx or dy:
            d.line([px, py, cx, cy], fill=(255, 255, 255), width=1)
            d.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5], fill=(255, 255, 255))
        color = REGION_COLORS.get(region, INK)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=color, outline=(255, 255, 255), width=1)
        t = str(n)
        tw = d.textlength(t, font=pin_font)
        d.text((cx - tw / 2, cy - 5), t, font=pin_font, fill=(255, 255, 255))


# ------------------------------------------------- short copy for grid cards
SHORT_HEAD = {
    14: "Congress races shutdown clock",
    20: "Riyadh intercepts, 3rd night",
    28: "Water cannon, South China Sea",
    30: "India: $1.8bn green ammonia",
    31: "Narang leads India's Olympic bid",
    34: "Russian helicopter at Senkakus",
}

SHORT_BODY = {
    9: "Trump names UN envoy Mike Waltz, of Signal-chat fame, as press secretary from 1 Jan. (AP)",
    10: "Hegseth urges Congress to fund a $1.5tn Pentagon budget for 2027, up from $901bn. (Reuters)",
    11: "Mangione asks for 25 years max, apologises: 'not a hero'. Prosecutors seek life. (Reuters)",
    12: "Touchdowns at Snyder & Burkburnett; 20m at risk. (Fox/NWS)",
    13: "Wake 34-31 Miami · Georgia 34-17 Texas · Toledo 17-16. (AP)",
    14: "Lawmakers hunt a deal to avert a holiday shutdown before Friday 11:59 p.m. (The Hill)",
    15: "Vance's speech drags GOP faction fights into the open over the post-Trump path. (The Hill)",
    16: "Bolsonaro, 71, discharged to house arrest; serving 27 years for coup plot. (Reuters)",
    17: "Le Pen, leading April polls at 31-38%, meets Meloni in Rome; court date 16 Dec. (Times)",
    18: "Doctors and nurses march in Rome against underfunding and staff shortages. (Reuters)",
    19: "1,000+ march in Rome for Palestine, opposing Italy's new antisemitism law. (Al Jazeera)",
    20: "Houthi missile downed, 3rd night running. (Reuters)",
    21: "Qassem vows protests and civil action against Lebanon's government. (Reuters)",
    22: "11,130 more tents flooded; 220,000 hit. (AP)",
    23: "Mladenov: Gaza force in 30-60 days, ~500 troops from Rafah; aid repairs approved. (AP)",
    24: "Israeli raid kills 18-year-old Ahmad Abu Sal in Beit Fajar; 5 hurt in Gaza. (MEE)",
    25: "Village attacks in Plateau State kill at least 30, burn dozens of houses. (Reuters)",
    26: "UN condemns drone strike on aid guesthouse; Blue Nile fighting intensifies. (AJ/AP)",
    27: "12,550 cases, 6,209 dead; trial vaccines begin. (WHO)",
    28: "Water cannon vs Philippine vessel, day 9 in EEZ. (Reuters)",
    29: "Admiral: test 'lifted veil on space warfare'. (Reuters)",
    30: "Indian Oil approves $1.79bn: green ammonia plant plus petrochemicals. (Reuters)",
    31: "Marksman Gagan Narang named IOA president ahead of 2036 Ahmedabad bid. (Reuters)",
    32: "Reuters podcast: daily airstrikes shape life in eastern Myanmar. (Reuters)",
    33: "520 shelter in Malaysia; Kelantan flood watch; Mayon dome grows, Semeru erupts. (Met/TMD)",
    34: "Jets scrambled; first such flight in 10+ years. (JT)",
    35: "Tokyo demands release of reporter Yuki Imai, held in Sakhalin since 13 Oct. (JT)",
    36: "Sydney 40C; Marble Bar 47C; fire danger high. (Reuters)",
    37: "Albanese to visit Mar-a-Lago as Trump relocates the G20 dinner. (Guardian AU)",
    38: "Reuters investigates pyroCb 'monster' fires that make their own weather. (Reuters)",
    39: "Monet died 5 Dec 1926. Centenary shows trace Japan's mark on his art. (Japan Times)",
}

MED_BODY = {
    3: "Strikes kill at least 12. Kyiv homes hit (2 dead, 17 hurt); the Kaniv dam targeted; Zaporizhzhia loses 6. All 25 cruise missiles downed. Sunday blackouts planned.",
    4: "Marble ballots choose a president. Barrow seeks a third term against six challengers led by Darboe. Polls closed 17:00 GMT; results due Sunday.",
    5: "The US probes friendly fire in Friday's F-16 loss. Iran claims the missile and the rescue drone boat; CENTCOM denies it. A tanker was hit off Fujairah.",
    6: "BTC -13.8% to $41,399, below $50k for the first time in 3 years. The NSA and tech giants warn AI threatens encryption; a post-quantum push is urged.",
    7: "MI6 chief: 600k+ Russian dead, 1.6M casualties, 50k a month for 0.3% of Ukraine this year. Warns of AI 'cognitive warfare'. Guterres slams Israel.",
    8: "Tianwen-2 sampled 18m asteroid Kamo'oalewa at 03:59 UTC — the smallest body ever sampled. China is the 3rd country to do it; return due late 2027.",
}

SPORT_SHORT = {
    40: ("England 3-0 Ukraine — WC sealed", "7-0 agg; Iceland first time (Reuters)"),
    41: ("Ghana 7-0, South Africa 3-0", "Zakaria scores five (Reuters)"),
    42: ("Hadjar's first F1 pole", "Abu Dhabi finale (Reuters)"),
    43: ("Sixers win WBBL by 1 wicket", "124/9, 1 ball left (Cricinfo)"),
    44: ("Tokyo judo: Japan 5 golds", "Keldiyorova beats Abe (Euronews)"),
}

FRIDAY_SHORT = [
    "JOBS: Nov payrolls -6k vs +90k exp.; jobless 4.0%; claims 181k (BLS)",
    "MARKETS: Dow -0.8% · S&P -1.5% · Nasdaq -2.4% · Nvidia -7.8% (WSJ)",
    "NIKKEI -2.7% to 59,944.73 · yen past 160 · Lagarde offered WEF chair",
    "PARDONS: Billie Holiday + Joe Louis pardoned posthumously (AP)",
    "KENNEDY CENTER: 2-yr closure OK'd; Trump name still barred (AP)",
    "TPNW review ends: victim-aid deal · Qwen4 open weights released",
    "OHIO: recount flips House seat to Democrat (+312) (AP)",
    "HACKS: CIA/FBI/USDA breaches tied to China-linked AI tool (NYT)",
]


SHORT_BODY.update({
    9: "Trump names UN envoy Mike Waltz press secretary from 1 Jan. (AP)",
    10: "Hegseth urges $1.5tn Pentagon budget for 2027, up from $901bn. (Reuters)",
    11: "Mangione asks 25 years max, apologises: 'not a hero'. (Reuters)",
    12: "Touchdowns at Snyder & Burkburnett 5:03 p.m.; 20m at risk. (Fox/NWS)",
    13: "Indiana 31-21 UCLA · Wake 34-31 · Georgia 34-17 · Toledo 17-16 (AP)",
    14: "Lawmakers hunt a deal before Friday 11:59 p.m. deadline. (The Hill)",
    15: "Vance speech drags GOP faction fights into the open. (The Hill)",
    16: "Bolsonaro, 71, home under house arrest; 27-year coup sentence. (Reuters)",
    17: "Le Pen (31-38% in polls) meets Meloni in Rome; court 16 Dec. (Times)",
    18: "Doctors and nurses march in Rome over underfunding, shortages. (Reuters)",
    19: "1,000+ march in Rome for Palestine vs new antisemitism law. (Al Jazeera)",
    20: "Houthi missile downed over Riyadh region, 3rd night running. (Reuters)",
    21: "Qassem vows protests, civil action vs Lebanon's government. (Reuters)",
    22: "3rd storm floods 11,130 more tents; 220,000 people hit. (AP)",
    23: "Mladenov: Gaza force in 30-60 days, ~500 troops from Rafah. (AP)",
    24: "Raid kills 18-year-old Ahmad Abu Sal; 5 hurt in central Gaza. (MEE)",
    25: "Plateau State village attacks kill at least 30, burn houses. (Reuters)",
    26: "UN condemns drone strike on aid guesthouse; Blue Nile fighting. (AJ/AP)",
    27: "WHO: 12,550 cases, 6,209 dead; trial vaccines begin in Bunia. (WHO)",
    28: "Water cannon vs Philippine vessel, day 9 inside its EEZ. (Reuters)",
    29: "Admiral: orbital weapon test 'lifted veil on space warfare'. (Reuters)",
    30: "Indian Oil approves $1.79bn green ammonia + petrochemicals. (Reuters)",
    31: "Gagan Narang named IOA president; 2036 Ahmedabad bid. (Reuters)",
    32: "Reuters podcast: daily airstrikes shape eastern Myanmar life. (Reuters)",
    33: "520 shelter in Malaysia; Mayon dome grows, Semeru erupts. (Met/TMD)",
    34: "Jets scrambled; first Russian helicopter flight in 10+ years. (JT)",
    35: "Tokyo demands release of reporter Yuki Imai, held since 13 Oct. (JT)",
    36: "Sydney 40C Fri, Marble Bar 47C Wed; high fire danger. (Reuters)",
    37: "Albanese to visit Mar-a-Lago as G20 dinner relocates. (Guardian AU)",
    38: "Reuters probes pyroCb 'monster' fires making their own weather. (Reuters)",
    39: "Monet died 5 Dec 1926; centenary shows trace Japan's influence. (JT)",
})

MED_BODY.update({
    3: "Strikes kill at least 12; Kyiv homes hit, Kaniv dam targeted. All 25 cruise missiles downed.",
    4: "Marble ballots choose a president: Barrow vs six challengers. Results Sunday.",
    5: "US probes friendly fire in Friday's F-16 loss. Tanker hit off Fujairah.",
    6: "BTC -13.8% to $41,399, below $50k first time in 3 years.",
    7: "MI6 chief: 600k+ Russian dead, 1.6M casualties — 50k a month for 0.3% of Ukraine this year. Warns of AI 'cognitive warfare'.",
    8: "Tianwen-2 sampled 18m asteroid Kamo'oalewa at 03:59 UTC — smallest body ever sampled. Return due late 2027.",
})

SHORT_HEAD.update({
    3: "RUSSIA HITS KYIV AND A DAM",
    10: "Hegseth: $1.5 trillion ask",
    14: "Congress vs shutdown clock",
    21: "Hezbollah vows protests",
    24: "Teen killed in W. Bank raid",
    25: "30 dead in Plateau attacks",
    26: "Sudan: drone hits aid site",
    27: "Congo Ebola: 6,200+ dead",
    28: "Water cannon, S. China Sea",
    31: "Narang to lead Olympic bid",
    32: "Daily airstrikes in Myanmar",
    33: "Monsoon floods, volcanoes",
    34: "Russian helicopter, Senkakus",
    35: "Japan: free our reporter",
    36: "Heatwave: Sydney fire watch",
    38: "Heat storms, monster fires",
    39: "100 years ago: Monet dies",
})

LEAD_BODY = {
    1: "Nidal Hasan, who killed 13 soldiers in 2009, was executed by a "
       "14-soldier firing squad — the first US military execution since "
       "1961. The Supreme Court rejected his last stay under an hour "
       "before; 55 victims and families watched.",
    2: "Balochistan Liberation Front gunmen rammed an explosives-packed "
       "vehicle into Barrick's Reko Diq camp before dawn. An Australian, "
       "two South Africans and five Pakistanis died; about 30 workers "
       "were taken hostage, some 950 secured.",
}
LEAD_CALLOUT = {
    1: "1:17 P.M. CT · FIRST FIRING SQUAD SINCE WWII",
    2: "8 DEAD · ~30 HOSTAGES · 950 SECURED",
}

ALL = {s[0]: s for s in STORIES}
ALL.update({s[0]: (s[0], s[1], s[2], s[3], s[4], None, s[5]) for s in SPORTS})


# ---------------------------------------------------------------- layout
def draw_calendar(d, x, y):
    d.text((x, y), "DECEMBER 2026 — DATE CHECK", font=F["cal"], fill=(240, 210, 120))
    days = ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]
    cw, ch = 24, 13
    gy = y + 16
    for i, dn in enumerate(days):
        bg = GOLD if dn == "Sa" else None
        if bg:
            d.rectangle([x + i * cw, gy, x + i * cw + cw, gy + ch], fill=bg)
        d.text((x + i * cw + 5, gy + 1), dn, font=F["cal_s"], fill=NAVY if bg else (200, 210, 230))
    first = 2  # 1 Dec 2026 is a Tuesday (column index 2)
    for day in range(1, 32):
        idx = first + day - 1
        cx = x + (idx % 7) * cw
        cy = gy + ch + (idx // 7) * ch
        if idx % 7 == 6:
            d.rectangle([cx, cy, cx + cw, cy + ch], fill=(120, 100, 40))
        d.text((cx + 6, cy + 1), str(day), font=F["cal_s"], fill=(255, 255, 255))
        if day == 5:
            d.ellipse([cx + 2, cy - 1, cx + cw - 2, cy + ch + 1], outline=RED, width=2)
    tx = x + 7 * cw + 8
    d.text((tx, gy + 2), "1 Dec = Tuesday", font=F["cal_s"], fill=(220, 228, 245))
    d.text((tx, gy + 20), "5 Dec = SATURDAY", font=F["cal"], fill=(255, 255, 255))
    d.text((tx, gy + 38), "Monet d. 5 Dec 1926:", font=F["cal_s"], fill=(220, 228, 245))
    d.text((tx, gy + 52), "100 years ago today", font=F["cal_s"], fill=(220, 228, 245))


def draw_masthead(d):
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.rectangle([0, 100, W, 104], fill=GOLD)
    d.text((14, 8), "THE WORLD ON SATURDAY", font=F["mast_sub"], fill=(240, 210, 120))
    d.text((12, 26), "5 DECEMBER 2026", font=F["mast"], fill=(255, 255, 255))
    d.text((14, 84), "One day of world news, drawn from wire reports — every story below happened on this Saturday",
           font=F["src"], fill=(200, 210, 230))
    draw_calendar(d, 714, 8)
    d.rectangle([0, 104, W, 126], fill=RED)
    strip = "44 STORIES · 15 REGIONS · 6 CONTINENTS · 17 DRAWN SCENES · WORLD MAP · DATE CHECKED"
    tw = d.textlength(strip, font=F["strip"])
    d.text(((W - tw) / 2, 108), strip, font=F["strip"], fill=(255, 255, 255))


def story_header(d, x, y, story, head_font, head_w, max_lines=1):
    n, region, head, body, src, scene, pin = story
    color = REGION_COLORS[region]
    num_badge(d, x, y, n, color)
    cx = chip(d, x + 26, y + 3, region, color)
    d.text((cx + 6, y + 5), src, font=F["src"], fill=GREY)
    return text_block(d, x, y + 24, head, head_font, head_w, max_lines=max_lines)


def lead_panel(d, x, y, w, h, story):
    n, region, head, body, src, scene, pin = story
    color = REGION_COLORS[region]
    panel(d, [x, y, x + w, y + h])
    d.rectangle([x, y, x + w, y + 4], fill=color)
    story_header(d, x + 8, y + 7, story, font("DejaVuSans-Bold", 19), w - 16)
    SCENES[scene](d, x + 8, y + 58, 150, h - 66)
    text_block(d, x + 166, y + 60, LEAD_BODY[n], font("DejaVuSans", 10), w - 174, leading=2, max_lines=4)
    d.text((x + 166, y + h - 20), LEAD_CALLOUT[n], font=font("DejaVuSans-Bold", 12), fill=RED)


def medium_panel(d, x, y, w, h, story):
    n, region, head, body, src, scene, pin = story
    color = REGION_COLORS[region]
    panel(d, [x, y, x + w, y + h])
    d.rectangle([x, y, x + w, y + 3], fill=color)
    SCENES[scene](d, x + w - 78, y + 6, 72, h - 12)
    story_header(d, x + 6, y + 6, story, font("DejaVuSans-Bold", 13), w - 90, max_lines=2)
    text_block(d, x + 6, y + 64, MED_BODY[n], font("DejaVuSans", 10), w - 90, leading=1, max_lines=3)


def side_panel(d, x, y, w, h, story):
    n, region, head, body, src, scene, pin = story
    color = REGION_COLORS[region]
    panel(d, [x, y, x + w, y + h])
    d.rectangle([x, y, x + w, y + 3], fill=color)
    SCENES[scene](d, x + 6, y + 6, 96, h - 12)
    story_header(d, x + 110, y + 5, story, font("DejaVuSans-Bold", 14), w - 118, max_lines=1)
    text_block(d, x + 110, y + 46, MED_BODY[n], font("DejaVuSans", 10), w - 118, leading=1, max_lines=2)


def region_header(d, x, y, w, text, color):
    d.rectangle([x, y, x + w, y + 13], fill=color)
    d.text((x + 6, y + 1), text, font=F["tag"], fill=(255, 255, 255))
    return y + 13


def grid_card(d, x, y, w, h, story):
    n, region, head, body, src, scene, pin = story
    color = REGION_COLORS[region]
    panel(d, [x, y, x + w, y + h], fill=(255, 255, 255))
    d.rectangle([x, y, x + 3, y + h], fill=color)
    d.ellipse([x + 6, y + 3, x + 24, y + 21], fill=color)
    t = str(n)
    tw = d.textlength(t, font=F["cal_s"])
    d.text((x + 15 - tw / 2, y + 5), t, font=F["cal_s"], fill=(255, 255, 255))
    text_block(d, x + 28, y + 2, SHORT_HEAD.get(n, head), font("DejaVuSans-Bold", 12), w - 34, max_lines=1)
    text_block(d, x + 28, y + 16, SHORT_BODY[n], font("DejaVuSans", 10), w - 34, leading=1, max_lines=2)


def scene_strip(d, x, y, w, h, items):
    panel(d, [x, y, x + w, y + h], fill=(255, 255, 255))
    d.text((x + 6, y + 3), "DRAWN SCENES — MORE OF SATURDAY, IN PICTURES", font=F["tag"], fill=NAVY)
    cell_w = (w - 12) / len(items)
    for i, (n, label) in enumerate(items):
        cx = x + 6 + i * cell_w
        story = ALL[n]
        SCENES[story[5]](d, cx, y + 16, cell_w - 4, h - 30)
        d.text((cx, y + h - 13), f"#{n} {label}", font=F["tag"], fill=INK)


def sports_box(d, x, y, w, h, story):
    n, region, head, body, src, scene, pin = story
    color = REGION_COLORS[region]
    panel(d, [x, y, x + w, y + h], fill=(255, 255, 255))
    d.rectangle([x, y, x + w, y + 3], fill=color)
    d.ellipse([x + 5, y + 6, x + 23, y + 24], fill=color)
    t = str(n)
    tw = d.textlength(t, font=F["cal_s"])
    d.text((x + 14 - tw / 2, y + 8), t, font=F["cal_s"], fill=(255, 255, 255))
    sh, sb = SPORT_SHORT[n]
    text_block(d, x + 27, y + 5, sh, font("DejaVuSans-Bold", 10), w - 32, max_lines=2)
    text_block(d, x + 27, y + 31, sb, F["src"], w - 32, max_lines=1)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)

    lead_panel(d, 8, 132, 500, 136, ALL[1])
    lead_panel(d, 516, 132, 500, 136, ALL[2])

    for i, n in enumerate([3, 4, 5, 6]):
        medium_panel(d, 8 + i * 254, 274, 246, 100, ALL[n])

    panel(d, [8, 380, 556, 524], fill=(255, 255, 255))
    d.text((14, 384), "WHERE IT HAPPENED — PINS MATCH STORY NUMBERS", font=F["tag"], fill=NAVY)
    all_stories = [ALL[n] for n in sorted(ALL)]
    draw_map(d, 12, 400, 540, 120, all_stories)
    side_panel(d, 564, 380, 452, 69, ALL[7])
    side_panel(d, 564, 455, 452, 69, ALL[8])

    scene_strip(d, 8, 530, 1008, 56, [
        (12, "TORNADO"), (13, "FOOTBALL"), (20, "RIYADH"),
        (22, "GAZA FLOODS"), (27, "EBOLA"), (28, "WATER CANNON"),
        (29, "ORBITAL"), (34, "SENKAKUS"), (36, "HEATWAVE"),
    ])

    gy = 592
    cols = [
        (8, [("AMERICAS", REGION_COLORS["N AMERICA"], [9, 10, 11, 12, 13, 14, 15, 16])], 38),
        (264, [("EUROPE", REGION_COLORS["W EUROPE"], [17, 18, 19]),
               ("GULF & LEVANT", REGION_COLORS["LEVANT"], [20, 21, 22, 23, 24])], 38),
        (520, [("AFRICA", REGION_COLORS["W AFRICA"], [25, 26, 27]),
               ("ASIA", REGION_COLORS["E ASIA"], [28, 29, 30, 31, 32])], 38),
        (776, [("ASIA-PACIFIC & GLOBAL", REGION_COLORS["OCEANIA"], [33, 34, 35, 36, 37, 38, 39])], 38),
    ]
    for cx, groups, ch in cols:
        yy = gy
        for gname, gcolor, nums in groups:
            yy = region_header(d, cx, yy, 240, gname, gcolor)
            for n in nums:
                grid_card(d, cx, yy, 240, ch, ALL[n])
                yy += ch
    # numbers box fills column D
    ny = gy + 13 + 7 * 38
    panel(d, [776, ny, 1016, ny + 51], fill=NAVY)
    d.text((782, ny + 4), "SATURDAY IN NUMBERS", font=F["tag"], fill=(240, 210, 120))
    d.text((782, ny + 19), "1.6M casualties · $41,399 BTC", font=F["cal_s"], fill=(255, 255, 255))
    d.text((782, ny + 33), "6,209 Ebola dead · 47C Marble Bar", font=F["cal_s"], fill=(255, 255, 255))

    d.text((8, 928), "SPORT — SATURDAY'S RESULTS", font=F["tag"], fill=NAVY)
    for i, n in enumerate([40, 41, 42, 43, 44]):
        sports_box(d, 8 + i * 203, 934, 196, 44, ALL[n])

    fy = 980
    panel(d, [8, fy, 1016, fy + 34], fill=(238, 234,222))
    d.text((14, fy + 2), "FRI 4 DEC — THE SET-UP (Friday's news, not Saturday's)", font=F["tag"], fill=GREY)
    short_fri = [
        "JOBS -6k vs +90k exp. · jobless 4.0% (BLS)",
        "Dow -0.8% · S&P -1.5% · Nvidia -7.8% (WSJ)",
        "Nikkei -2.7% · yen past 160 · Lagarde/WEF",
        "Billie Holiday + Joe Louis pardoned (AP)",
        "Kennedy Center closes 2 yrs, name barred",
        "TPNW deal · Qwen4 open weights released",
        "Ohio recount flips House seat (AP)",
        "CIA/FBI hacks tied to China AI tool (NYT)",
    ]
    for i, item in enumerate(short_fri):
        fx = 14 + (i % 4) * 252
        fyy = fy + 14 + (i // 4) * 10
        d.text((fx, fyy), item, font=F["src"], fill=(70, 70, 70))

    d.text((8, 1015), "Sources: Reuters · AP · CNN · WSJ · WHO · CNSA · Al Jazeera · Japan Times · Fox Weather · ESPNcricinfo — full list in README",
           font=F["src"], fill=GREY)
    rt = "44 stories · drawn in code"
    d.text((W - 8 - d.textlength(rt, font=F["src"]), 1015), rt, font=F["src"], fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=False)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    render()
