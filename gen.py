#!/usr/bin/env python3
"""Render the Friday 4 December 2026 front page (1024x1024).

Geometry: vertical petrol masthead on the right edge, number strip at top,
three large lead cards, a 5x2 grid of numbered cards, a four-column ALSO
band, a pin map at bottom-left, DATE CHECK panel bottom-right, ticker last.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OAT = (233, 220, 194)
PAPER = (246, 239, 222)
PETROL = (11, 74, 92)
PETROL_D = (7, 52, 66)
BRICK = (176, 58, 46)
INK = (26, 24, 20)
MUTE = (96, 88, 72)
GOLD = (201, 148, 44)
TEAL_L = (150, 196, 200)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), OAT)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, font, fill, max_w, lh, max_lines=99):
    for i, line in enumerate(wrap(text, font, max_w)[:max_lines]):
        d.text((x, y + i * lh), line, font=font, fill=fill)
    return y + min(len(wrap(text, font, max_w)), max_lines) * lh


# ---------- right vertical masthead ----------
MX = 888
d.rectangle([MX, 0, W, H], fill=PETROL)
d.rectangle([MX, 0, MX + 6, H], fill=BRICK)
title = Image.new("RGBA", (760, 120), (0, 0, 0, 0))
td = ImageDraw.Draw(title)
td.text((0, 6), "THE DAILY LEDGER", font=F(SERIF_B, 56), fill=(246, 239, 222))
td.text((4, 74), "WORLD FRONT PAGE  ·  EST. 2026", font=F(SANS_B, 20), fill=TEAL_L)
title = title.rotate(-90, expand=True)
img.paste(title, (MX + 26, 196), title)
d = ImageDraw.Draw(img)
for i, s in enumerate(["FRIDAY", "4 DEC 2026", "41 STORIES", "13 LEADS", "No. 505"]):
    f = F(SANS_B, 19 if i < 2 else 16)
    tw = d.textlength(s, font=f)
    d.text((MX + (W - MX - tw) / 2, 24 + i * 24), s, font=f,
           fill=GOLD if i == 1 else PAPER)
d.line([MX + 16, 152, W - 16, 152], fill=TEAL_L, width=2)
for i, s in enumerate(["VERIFIED", "TWO-SOURCE", "POOL"]):
    f = F(SANS_B, 15)
    tw = d.textlength(s, font=f)
    d.text((MX + (W - MX - tw) / 2, 952 + i * 21), s, font=f, fill=TEAL_L)

# ---------- top header + number strip ----------
d.text((14, 8), "FRIDAY 4 DECEMBER 2026", font=F(SERIF_B, 34), fill=INK)
d.text((14, 46), "All developments dated Friday unless marked otherwise",
       font=F(SANS, 14), fill=MUTE)
d.rectangle([545, 10, 876, 52], fill=BRICK)
d.text((562, 20), "HORMUZ CLAIM — UNVERIFIED", font=F(SANS_B, 17), fill=PAPER)

nums = [("64", "dead, Papua+Kendari"), ("-6,000", "US Nov payrolls"),
        ("6.00%", "RBI repo rate"), ("~$51,100", "Bitcoin Friday"),
        ("8,700t", "N. Korea submarine"), ("23 yrs", "Yoon sentence cut")]
d.rectangle([8, 72, 880, 118], fill=PETROL_D)
x = 18
for big, small in nums:
    d.text((x, 78), big, font=F(SERIF_B, 24), fill=GOLD)
    d.text((x, 104), small, font=F(SANS, 10), fill=PAPER)
    x += 146

# ---------- lead cards ----------
LEADS = [
    ("1", "PAPUA, INDONESIA", "OFFICIAL",
     "Papua toll: 64 dead",
     "Police said Friday: 62 dead in Papua plus 2 in Kendari (64 in "
     "the series), 69 injured, 11,111 displaced; Wamena 39 dead. "
     "Rioting was mainly Dec 1-2. (Reuters · AP)",
     "Reuters · AP"),
    ("5", "IRAN · HORMUZ", "CLAIM",
     "3 tankers hit mines",
     "Claimed Friday: three tankers hit mines overnight, burned - two "
     "north of Khasab, one near Musandam. Unverified. (AP · Arab News)",
     "AP · Arab News"),
    ("7", "USA · JOBS", "OFFICIAL",
     "Payrolls fall 6,000",
     "Nonfarm payrolls fell 6,000 vs +90,000 forecast; jobless rate "
     "4.1% to 4.0% as the workforce shrank. October revised to "
     "+144,000. (Reuters · BLS)",
     "Reuters · BLS"),
]


def scene(kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 222))
    if kind == "1":  # mountains + sun
        d.ellipse([x + w - 52, y + 8, x + w - 20, y + 40], fill=GOLD)
        d.polygon([(x, y + h), (x + 70, y + 14), (x + 140, y + h)], fill=PETROL)
        d.polygon([(x + 90, y + h), (x + 175, y + 6), (x + w, y + h)], fill=BRICK)
        d.polygon([(x + 158, y + 24), (x + 175, y + 6), (x + 192, y + 24)],
                  fill=PAPER)
    elif kind == "5":  # tanker + mine
        d.rectangle([x, y + h - 12, x + w, y + h], fill=PETROL)
        d.polygon([(x + 30, y + h - 12), (x + 48, y + h - 26),
                   (x + 190, y + h - 26), (x + 208, y + h - 12)], fill=INK)
        d.rectangle([x + 168, y + 4, x + 190, y + h - 26], fill=BRICK)
        for dx in (70, 105, 140):
            d.rectangle([x + dx, y + 8, x + dx + 22, y + h - 26], fill=GOLD)
        cx, cy = x + w - 34, y + 20
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=INK)
        for a in range(0, 360, 45):
            import math
            d.line([cx, cy, cx + 18 * math.cos(math.radians(a)),
                    cy + 18 * math.sin(math.radians(a))], fill=INK, width=3)
    else:  # falling jobs chart
        for i, bh in enumerate([30, 26, 20, 13, 8]):
            bx = x + 26 + i * 46
            d.rectangle([bx, y + h - 10 - bh, bx + 30, y + h - 10],
                        fill=BRICK if i == 4 else PETROL)
        d.line([x + 20, y + 12, x + w - 24, y + h - 26], fill=BRICK, width=4)
        d.polygon([(x + w - 24, y + h - 26), (x + w - 44, y + h - 28),
                   (x + w - 28, y + h - 44)], fill=BRICK)


for i, (num, kicker, tag, head, body, src) in enumerate(LEADS):
    x = 8 + i * 292
    y, w, h = 126, 284, 186
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=PETROL, width=3)
    scene(num, x + 8, y + 8, w - 16, 42)
    d.ellipse([x + 10, y + 56, x + 42, y + 88], fill=BRICK)
    f = F(SANS_B, 19)
    d.text((x + 26 - d.textlength(num, font=f) / 2, y + 62), num, font=f, fill=PAPER)
    d.text((x + 50, y + 63), kicker, font=F(SANS_B, 13.5), fill=PETROL)
    tw = d.textlength(tag, font=F(SANS_B, 11.5))
    d.rectangle([x + w - tw - 18, y + 58, x + w - 8, y + 78], fill=BRICK)
    d.text((x + w - tw - 13, y + 61), tag, font=F(SANS_B, 11.5), fill=PAPER)
    yy = text_block(x + 12, y + 90, head, F(SERIF_B, 21), INK, w - 24, 25, 1)
    text_block(x + 12, yy + 3, body, F(SANS, 12), INK, w - 24, 15, 5)

# ---------- grid of ten ----------
CARDS = [
    ("2", "SAROV, RUSSIA", "5 dead at weapons research centre",
     "Died Thu night; gunpowder blast at non-nuclear ammo site. "
     "Radiation normal, no public threat.",
     "Reuters · AP · OFFICIAL"),
    ("3", "UKRAINE · WAR", "Kyiv hits Sverdlov explosives plant",
     "Hit in Dzerzhinsk overnight; GRAU Arsenal 53 targeted, two "
     "industrial sites damaged.", "Reuters · Ukraine GS"),
    ("4", "GAZA · AID", "Camps are 'disaster zones'",
     "Winter committee Friday: move higher. 22,500 tents flooded/"
     "damaged (Thu figure).", "Anadolu · ANTARA"),
    ("6", "RUSSIA · UK/FR", "Transcript is 'fake': UK envoy",
     "Nigel Casey told Moscow Friday; Paris summoned senior Russian "
     "official over Burnham-Macron call.",
     "Reuters · AP · CONFIRMED"),
    ("8", "INDIA · RATES", "RBI hikes repo 50bp to 6.00%",
     "MPC 5-1 Friday; October inflation 6.09%, above 6% ceiling. "
     "'Calibrated tightening' stance kept.", "RBI · Reuters · OFFICIAL"),
    ("9", "CRYPTO", "Bitcoin tests $50,000 Friday",
     "Near $51,100, lowest since Aug 2024; US spot BTC ETFs lost "
     "$715.6m Thursday. Snapshot, not close.", "CoinDesk · Reuters"),
    ("10", "TECH · OPENAI", "Revenue ~$50bn, flat 2 months",
     "WSJ: annualised to end-Nov, ~20% below Q4 internal target; "
     "Nvidia fell about 4% early.", "WSJ · Investopedia"),
    ("11", "S. KOREA COURT", "Yoon cut 30 to 23 years",
     "Seoul appeals court Friday, N. Korea drone case; Kim Yong-hyun "
     "23 years, Yeo In-hyung 10.", "Reuters · Yonhap"),
    ("12", "N. KOREA SUB", "Nuclear sub nearing completion",
     "Seoul intel Friday: 8,700t first nuclear-powered sub, final "
     "construction; reactor unclear.", "Reuters · Yonhap"),
    ("13", "SAUDI · HOUTHI", "Missile to Riyadh intercepted",
     "Saudi air defence downed Houthi cruise missile Friday, 2nd "
     "night. Debris injuring 4 was Thursday.", "Al Jazeera · SPA"),
]
for i, (num, kicker, head, body, src) in enumerate(CARDS):
    col, row = i % 5, i // 5
    x, y, w, h = 8 + col * 175, 318 + row * 169, 168, 161
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=(190, 175, 140), width=2)
    d.rectangle([x, y, x + w, y + 7], fill=BRICK if i % 2 else PETROL)
    d.ellipse([x + 8, y + 13, x + 38, y + 43], fill=PETROL)
    f = F(SANS_B, 16)
    d.text((x + 23 - d.textlength(num, font=f) / 2, y + 19), num, font=f, fill=PAPER)
    text_block(x + 44, y + 12, kicker, F(SANS_B, 11.5), PETROL, w - 50, 14, 2)
    d.text((x + 44, y + 34), src, font=F(SANS_B, 8.5), fill=MUTE)
    yy = text_block(x + 9, y + 49, head, F(SERIF_B, 15), INK, w - 18, 18, 3)
    text_block(x + 9, yy + 2, body, F(SANS, 10.5), INK, w - 18, 13, 4)

# ---------- ALSO band 14-41 ----------
ALSO = [
    "OECD: global growth 3.2% in 2026, 3.3% 2027-28 — OECD·Reuters",
    "EU duties: China tyres 23.89-24.01%, paper 28.8-70.5% — Reuters·MLex",
    "Mercosur in Montevideo amid Milei-Lula tension — Reuters·CNA",
    "Abby Choi ex-husband, 2 ex-in-laws: life jail, HK — AP·BBC",
    "Ethiopia amended constitution effective Dec 8 — Abay·EBC",
    "Paris: ~40 nations on Russia 'shadow fleet' — Reuters·Le Monde",
    "Estonia FM: would close Baltic to Russia if attacked — RND·DW",
    "Kyiv mourning day; 700MW of 1,600MW needed — Reuters·SRN",
    "4 Syrian officers' bodies reach Damascus, died Thu — SANA·MEE",
    "Trump: Putin not expected at Florida G20 Dec 14-15 — AP·NYP",
    "Bolton sentencing Fri; prosecutors seek 5 yrs, $2.25m — Reuters·AP",
    "Japan weighs ¥70tn ($439bn) defence budget vs ¥43tn — Reuters",
    "France backs EU Tesla assisted-driving vote Dec 15 — Reuters",
    "6 EU public banks: ≥€500m defence funds, 2027 — Reuters·Euronext",
    "Tesla ships assisted-driving upgrade in China Fri — Reuters",
    "Kioxia US listing filing; ¥2.2tn buyback up to 25% — Reuters",
    "AirAsia carbon surcharge RM2-RM15 from Jan 15 — Reuters·AFP",
    "Sensex +429.57 to 83,796.94; Nifty 25,698.90 — HBL·TradeBrains",
    "STOXX 600 -0.25% to 654.91 at 08:00 GMT — Reuters·Sharecast",
    "Brent ~$93, gold ~$3,735/oz Friday snapshot — Moneycontrol·HBL",
    "Verstappen FP1 1:26.381; Leclerc +0.254 — BBC·F1i",
    "Valverde extended at Real Madrid to 30 June 2031 — Reuters",
    "Andhra 204/5 beat Punjab 203/8, reach first final — IANS",
    "KL Rahul India ODI vice-captain vs Sri Lanka — Reuters·ESPN",
    "Amarinder Singh quits BJP, returns to Congress — HBL",
    "Esther Muthoni home in Kenya, Saudi verdict quashed — People Daily",
    "M5.3 quake 12:47 UTC, 113km NW of Lata, Solomons — USGS",
    "Baroda 167/3 beat Vidarbha; final vs Andhra Sun — Hollywoodbets",
]
d.rectangle([8, 654, 880, 848], fill=PETROL_D, outline=BRICK, width=2)
d.rectangle([8, 654, 880, 678], fill=BRICK)
d.text((16, 658), "ALSO ON FRIDAY  ·  14-41", font=F(SANS_B, 15), fill=PAPER)
d.text((560, 660), "one line each, sources shown", font=F(SANS, 12), fill=PAPER)
for i, item in enumerate(ALSO):
    col, row = i // 7, i % 7
    x, y = 14 + col * 218, 680 + row * 23.5
    d.text((x, y), str(14 + i), font=F(SANS_B, 11), fill=GOLD)
    text_block(x + 24, y, item, F(SANS, 10.5), PAPER, 188, 12, 2)

# ---------- pin map bottom-left ----------
d.rectangle([8, 854, 508, 990], fill=(96, 140, 148), outline=PETROL, width=2)
d.text((16, 858), "WHERE IT HAPPENED · PINS 1-13", font=F(SANS_B, 13), fill=PAPER)
# schematic continents
for poly in [
    [(30, 892), (95, 880), (140, 892), (128, 930), (100, 962), (78, 940), (48, 928)],
    [(112, 946), (140, 940), (152, 968), (128, 986), (112, 972)],
    [(232, 884), (300, 878), (330, 896), (306, 918), (262, 922), (238, 906)],
    [(248, 924), (292, 922), (306, 952), (282, 984), (258, 962)],
    [(318, 884), (430, 878), (486, 896), (462, 930), (404, 946), (352, 932), (322, 910)],
    [(420, 946), (478, 940), (492, 964), (448, 978), (424, 966)],
]:
    d.polygon(poly, fill=(168, 190, 168), outline=PETROL)
PINS = {"7": (82, 916), "10": (56, 932), "9": (112, 900), "6": (244, 894),
        "3": (282, 904), "2": (330, 890), "4": (296, 928), "5": (334, 936),
        "13": (308, 950), "8": (372, 932), "12": (446, 906), "11": (464, 924),
        "1": (472, 958)}
for num, (cx, cy) in PINS.items():
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=BRICK, outline=PAPER, width=2)
    f = F(SANS_B, 11)
    d.text((cx - d.textlength(num, font=f) / 2, cy - 7), num, font=f, fill=PAPER)

# ---------- DATE CHECK bottom-right ----------
d.rectangle([516, 854, 880, 990], fill=(250, 240, 226), outline=BRICK, width=3)
d.text((526, 858), "DATE CHECK — NOT FRIDAY NEWS", font=F(SANS_B, 14), fill=BRICK)
checks = [
    "Thu Dec 3: González returns to Venezuela; Carney emissions",
    "Thu Dec 3: Kyiv mall strike kills 4; Nepal 3,915 declared dead",
    "Thu Dec 3: WMO El Niño warning; Kim ends China visit",
    "Thu Dec 3: 1-tanker Hormuz claim (also Dec 1 claim)",
    "Thu Dec 3: Houthi debris injures 4; Gaza tents figure",
    "Thu Dec 3: Huang testimony; UBS 3,302 billionaires $19.7tn",
    "Wed Dec 2: Thaksin freed; S. Korea budget 825tn won",
    "Dec 1-2: Papua rioting peak; nickel quota 225-250Mt",
]
for i, c in enumerate(checks):
    text_block(526, 880 + i * 13.5, "• " + c, F(SANS, 10.5), INK, 346, 12, 1)

# ---------- ticker ----------
d.rectangle([0, 994, 888, 1024], fill=INK)
d.text((12, 1000),
       "TICKER  Brent ~$93 · Gold ~$3,735 · Sensex 83,796.94 · STOXX 654.91 · FP1 Verstappen",
       font=F(SANS_B, 13.5), fill=GOLD)

img.save("entry.png")
print("saved entry.png", img.size)
