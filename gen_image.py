"""Front page of Thursday 26 November 2026, drawn entirely in code.

Cream paper, serif masthead, navy and red. Three code-drawn lead
stories, twelve code-drawn small stories, a numbered ALSO list and a
dotted world map with numbered pins. Every fact is dated Thursday 26
November 2026 and carries a named source; other days' news lives in
the DATE CHECK box only. Deterministic: fixed inputs, no randomness,
no network.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))

from draw_panels import LEAD_DRAW, SMALL_DRAW  # noqa: E402

W, H = 1024, 1024
MX = 24
RX = W - MX
CREAM = (250, 244, 228)
INK = (25, 25, 25)
NAVY = (13, 32, 61)
RED = (178, 34, 34)
GOLD = (232, 176, 44)
BLUE = (40, 90, 160)
TEAL = (0, 128, 128)
GREEN = (60, 140, 70)
ORANGE = (214, 120, 20)
PURPLE = (146, 84, 160)
GREY = (110, 105, 95)
RULE = (160, 150, 130)
DOT_SHADE = (96, 100, 112)


def _font(name, size):
    p = "/usr/share/fonts/truetype/dejavu/" + name
    try:
        return ImageFont.truetype(p, size)
    except Exception:
        return ImageFont.load_default()


def serif(size):
    return _font("DejaVuSerif.ttf", size)


def serif_bold(size):
    return _font("DejaVuSerif-Bold.ttf", size)


def bold(size):
    return _font("DejaVuSans-Bold.ttf", size)


def regular(size):
    return _font("DejaVuSans.ttf", size)


# ------------------------------------------------------------------ content
LEADS = [
    {"key": "storm", "banner": "STORM LASHES EAST COAST",
     "dateline": "1 NEW YORK, USA \u00b7 WEATHER",
     "headline": "Nor'easter lashes East Coast, grounds parade",
     "summary": "A nor'easter lashed the US East Coast on Thanksgiving "
                "Day, cutting power to 250,000+ by 09:00 ET. New York "
                "moved its 100th Macy's parade to Saturday, a first in "
                "100 years.",
     "src": "WSJ, Fox Weather", "tag": "CONFIRMED"},
    {"key": "bok", "banner": "BOK LIFTS RATES TO 3.25%",
     "dateline": "2 SEOUL, SOUTH KOREA \u00b7 ECONOMY",
     "headline": "Bank of Korea lifts rates as Asia rebounds",
     "summary": "The Bank of Korea raised its base rate to 3.25% in a "
                "5-2 vote and lifted its 2027 growth forecast to 4.1%. "
                "Asian markets rebounded: Nikkei +0.86%, Hang Seng "
                "+1.19%.",
     "src": "Reuters, Bank of Korea", "tag": "OFFICIAL"},
    {"key": "gaza", "banner": "GAZA STRIKE KILLS NINE",
     "dateline": "3 DEIR AL-BALAH, GAZA \u00b7 CONFLICT",
     "headline": "Gaza strike kills Hamas deputy minister, eight others",
     "summary": "Israeli strikes killed nine Palestinians overnight, "
                "including Hamas deputy education minister Khaled Abu "
                "Nada and his wife in Deir al-Balah - the third "
                "straight night of strikes.",
     "src": "Reuters, AFP", "tag": "CONFIRMED"},
]

SMALL = [
    {"key": "uk", "banner": "NET MIGRATION 77,000", "dateline": "4 LONDON",
     "headline": "UK net migration falls to 77,000",
     "summary": "Lowest since 1997 outside the pandemic; down 62%.",
     "src": "ONS, Reuters", "tag": "OFFICIAL"},
    {"key": "kyiv", "banner": "7 HURT IN KYIV STRIKE", "dateline": "5 KYIV",
     "headline": "Russia hits Kyiv mall; grain ships struck",
     "summary": "Ballistic missile wounds 7; two grain ships hit off "
                "Odesa.",
     "src": "Reuters, Fox News", "tag": "CONFIRMED"},
    {"key": "taipo", "banner": "168 KILLED, A YEAR ON",
     "dateline": "6 HONG KONG",
     "headline": "Tai Po fire: a year on",
     "summary": "Residents return to mourn; blocks to be demolished.",
     "src": "AP, RTHK", "tag": "CONFIRMED"},
    {"key": "india", "banner": "26/11, 18 YEARS ON", "dateline": "7 MUMBAI",
     "headline": "India marks Constitution Day",
     "summary": "Tributes at Gateway of India, 18 years after 26/11.",
     "src": "IANS, Nation Press", "tag": "CONFIRMED"},
    {"key": "boj", "banner": "50 BPS ON THE TABLE", "dateline": "8 KOFU",
     "headline": "BoJ hawk: hikes may come faster",
     "summary": "Tamura floats a 50 bp rise; December hike seen likely.",
     "src": "Reuters, WSJ", "tag": "CONFIRMED"},
    {"key": "europe", "banner": "STOXX +1.5% AT MIDDAY",
     "dateline": "9 FRANKFURT",
     "headline": "Europe rallies at midday on tariff relief",
     "summary": "DAX +1.66% to 25,141; CAC +1.67%; FTSE +1.3%.",
     "src": "Sharecast, WSJ", "tag": "CONFIRMED"},
    {"key": "sixers", "banner": "76ERS 111-104",
     "dateline": "10 PHILADELPHIA",
     "headline": "LeBron triple-double as 76ers beat Heat",
     "summary": "LeBron 25 pts, 12 ast, 10 reb; Maxey 30; Heat streak "
                "ends.",
     "src": "AP, Reuters", "tag": "CONFIRMED"},
    {"key": "rams", "banner": "RAMS 26-13 PACKERS",
     "dateline": "11 LOS ANGELES",
     "headline": "Rams beat Packers on Thanksgiving Eve",
     "summary": "Corum runs for a career-high 184 yards; Rams win five "
                "straight.",
     "src": "Reuters, Packers.com", "tag": "CONFIRMED"},
    {"key": "acl", "banner": "TWO 7-1 THRASHINGS", "dateline": "12 SINGAPORE",
     "headline": "Shanghai Shenhua and Adelaide win 7-1",
     "summary": "Tampines 1-7 Shenhua; Tai Po 1-7 Adelaide United.",
     "src": "AFC", "tag": "CONFIRMED"},
    {"key": "u17", "banner": "MALI 2-0, BELGIUM 6-0", "dateline": "13 DOHA",
     "headline": "Mali and Belgium win at U17 World Cup",
     "summary": "Mali beat Vietnam 2-0; Belgium thrashed New Zealand "
                "6-0.",
     "src": "Sportradar", "tag": "CONFIRMED"},
    {"key": "bogor", "banner": "DEATH TOLL NOW 13", "dateline": "14 BOGOR",
     "headline": "Bogor mine toll rises to 13; 13 trapped",
     "summary": "Rescuers keep digging at the flooded Pongkor gold "
                "mine.",
     "src": "Reuters", "tag": "CONFIRMED"},
    {"key": "germany", "banner": "2 HELD OVER BOMB PLOT",
     "dateline": "15 COLOGNE",
     "headline": "Germany arrests two over synagogue plot",
     "summary": "Raids in three states; Cologne synagogue was the "
                "target.",
     "src": "Reuters, dpa", "tag": "CONFIRMED"},
]

ALSO_ITEMS = [
    {"n": 16, "region": "N. America",
     "text": "250,000+ without power by 09:00 ET", "src": "WSJ",
     "detail": "400,000+ by late morning"},
    {"n": 17, "region": "N. America",
     "text": "Parade moved to Sat 28 Nov, 08:30 ET", "src": "WSJ",
     "detail": "First time in 100 years"},
    {"n": 18, "region": "N. America",
     "text": "NY and NJ declare emergencies", "src": "WSJ",
     "detail": "Hochul and Sherrill declare emergencies"},
    {"n": 19, "region": "E. Asia",
     "text": "BoK lifts 2027 growth forecast to 4.1%", "src": "Reuters",
     "detail": "Vote 5-2 to raise rates"},
    {"n": 20, "region": "E. Asia",
     "text": "Nikkei closes 57,499, +0.86%", "src": "AP",
     "detail": "Asian markets rebound"},
    {"n": 21, "region": "E. Asia",
     "text": "Hang Seng +1.19%, Taiex +2.50%", "src": "AP",
     "detail": "Asia rebounds after Wednesday's rout"},
    {"n": 22, "region": "Mideast",
     "text": "Third straight night of strikes in Gaza", "src": "Reuters",
     "detail": "Nine killed overnight in Deir al-Balah"},
    {"n": 23, "region": "Mideast",
     "text": "Abu Nada, third Hamas official killed", "src": "Reuters",
     "detail": "Third senior official killed since Tuesday"},
    {"n": 24, "region": "Europe",
     "text": "Kyiv: 113 drones launched, 76 jet-powered", "src": "Reuters",
     "detail": "Ballistic missile wounds 7 in Kyiv"},
    {"n": 25, "region": "Europe",
     "text": "UK: 738,000 arrivals, 661,000 departures", "src": "ONS",
     "detail": "Net migration 77,000, lowest since 1997"},
    {"n": 26, "region": "N. America",
     "text": "Knicks 121-102 Cavs; Wolves 113-106 Thunder", "src": "AP",
     "detail": "Knicks and Timberwolves win"},
    {"n": 27, "region": "Europe",
     "text": "Chess Game 3 under way in Geneva, tied 1-1",
     "src": "ChessBase", "detail": "Game 3 starts 14:00 UTC"},
    {"n": 28, "region": "S. Asia",
     "text": "India A 317/8; Sri Lanka chasing 318",
     "src": "ESPNcricinfo", "detail": "First innings done about 13:30 UTC"},
    {"n": 29, "region": "N. America",
     "text": "Bears-Lions 18:00, Eagles-Cowboys 21:30", "src": "USA Today",
     "detail": "Thanksgiving tripleheader"},
    {"n": 30, "region": "Europe",
     "text": "Europa League: 18 ties, 17:45 and 20:00 UTC", "src": "UEFA",
     "detail": "Not yet played at build time"},
    {"n": 31, "region": "N. America",
     "text": "King tides peak above 7 ft in Marin", "src": "USA Today",
     "detail": "Peak 11:38 local in Marin County"},
    {"n": 32, "region": "Mideast",
     "text": "Brent about $95.20; gold about $3,570", "src": "Morningstar",
     "detail": "Morning levels, not the close"},
    {"n": 33, "region": "N. America",
     "text": "AAA projects 81.5M Americans travelling", "src": "AAA",
     "detail": "Projection from 16 Nov, not a result"},
    {"n": 34, "region": "Europe",
     "text": "Germany: 17 searches in three states", "src": "Reuters",
     "detail": "Cologne synagogue was the target"},
]

STATS = [
    ("250,000+", "US customers without power"),
    ("3.25%", "Bank of Korea base rate"),
    ("77,000", "UK net migration to June"),
    ("57,499", "Nikkei close, +0.86%"),
    ("6\u20130", "Belgium U17 beat New Zealand"),
    ("13", "Bogor mine dead; 13 trapped"),
]

REGIONS = [
    ("N. AMERICA 10", 10, BLUE),
    ("EUROPE 9", 9, TEAL),
    ("E. ASIA 6", 6, ORANGE),
    ("MIDEAST 4", 4, PURPLE),
    ("S. ASIA 2", 2, GREEN),
    ("SE ASIA 2", 2, RED),
    ("AFRICA 1", 1, (96, 96, 96)),
]

TIMELINE = [
    ("00:30", "76ERS"), ("01:00", "BOK"), ("02:00", "BOJ"),
    ("04:30", "RAMS"), ("06:00", "NIKKEI"), ("09:30", "UK"),
    ("13:30", "CRICKET"), ("14:00", "CHESS"), ("14:45", "U17"),
    ("15:00", "NYC WIND"),
]

PINS = [
    (1, 40.71, -74.01), (2, 37.57, 126.98), (3, 31.42, 34.35),
    (4, 51.50, -0.13), (5, 50.45, 30.52), (6, 22.32, 114.17),
    (7, 19.08, 72.88), (8, 35.66, 138.57), (9, 50.11, 8.68),
    (10, 39.95, -75.16), (11, 34.05, -118.24), (12, 1.35, 103.82),
    (13, 25.29, 51.53), (14, -6.60, 106.79), (15, 50.94, 6.96),
]

# Continent blobs, hand-drawn as (lon, lat, rx_deg, ry_deg) ellipses.
# Together they sketch the world map; dots are plotted on a 4px grid
# inside them. No coastline data is used.
LAND_BLOBS = [
    (-100, 50, 28, 12), (-85, 45, 18, 10), (-150, 64, 12, 6),
    (-42, 73, 9, 5), (-95, 25, 10, 6), (-85, 15, 8, 4),
    (-75, 58, 10, 7),
    (-60, -8, 12, 12), (-55, -25, 9, 10), (-65, -38, 5, 9),
    (-70, -25, 3, 8),
    (10, 50, 12, 7), (-2, 54, 3, 4), (18, 63, 7, 6), (-4, 40, 5, 3),
    (25, 60, 8, 5), (30, 45, 8, 5),
    (18, 8, 15, 14), (25, -15, 10, 10), (10, 28, 8, 8),
    (35, 5, 6, 8), (47, -19, 3, 5),
    (60, 55, 20, 10), (100, 60, 25, 9), (130, 55, 15, 8),
    (78, 21, 7, 8), (102, 16, 7, 6), (115, -2, 12, 4),
    (138, 37, 4, 7), (45, 26, 7, 6), (105, 35, 10, 7),
    (85, 42, 10, 6), (35, 38, 6, 5),
    (134, -25, 11, 6), (172, -41, 3, 4), (150, -32, 5, 4),
]

DATE_CHECK = ("Not today: US tariffs (Wed) \u00b7 Houthis claim Ras "
              "Tanura (Wed) \u00b7 Cairo tanker fire, 31 dead (Wed) \u00b7 "
              "FedEx Miami runway (Wed) \u00b7 Kim inspects nukes (Tue) "
              "\u00b7 Shenzhou-24 launch (Wed) \u00b7 Colombia siege (Wed) "
              "\u00b7 Solomons treaty (Wed) \u00b7 UCL results (Wed) \u00b7 "
              "Pacifica Pier fell (Wed) \u00b7 Bogor flood (Mon); toll "
              "rises today \u00b7 Parade moved Wed; storm is today.")

FOOTER_SOURCES = ("Sources: Reuters, WSJ, AP, AFP, ONS, Bank of Korea, "
                  "UEFA, AFC, ChessBase, Sportradar, AAA, NWS, Fox "
                  "Weather, IANS, RTHK, USA Today, Morningstar, "
                  "ESPNcricinfo, dpa, Sharecast.")

FOOTER_LEGEND = ("CERTAINTY: CONFIRMED = 2+ outlets \u00b7 OFFICIAL = on "
                 "the record \u00b7 REPORTED = carried by the wires \u00b7 "
                 "CLAIM = one side's account \u00b7 Illustrations and map "
                 "drawn in code")

TOTAL_STORIES = 3 + len(SMALL) + len(ALSO_ITEMS)


def split_lines(d, text, font, width, cap, tag):
    """Greedy word wrap. Raises if it cannot fit in cap lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
            if len(lines) >= cap:
                raise ValueError("overflow (%s): %r" % (tag, text))
    if cur:
        lines.append(cur)
    if len(lines) > cap:
        raise ValueError("overflow (%s): %r" % (tag, text))
    return lines


def must_fit(d, text, font, width, tag):
    if d.textlength(text, font=font) > width:
        raise ValueError("does not fit (%s): %r" % (tag, text))


def paint_cert_chip(d, right_x, y, tag, size):
    """Checkmark box + certainty tag, right-aligned at right_x."""
    f = bold(size)
    tw = d.textlength(tag, font=f)
    bx0 = right_x - tw - 15
    d.rectangle([bx0, y + 1, bx0 + 8, y + 9], outline=RED, width=1)
    d.line([bx0 + 1, y + 5, bx0 + 3, y + 8], fill=RED, width=1)
    d.line([bx0 + 3, y + 8, bx0 + 7, y + 3], fill=RED, width=1)
    d.text((right_x, y), tag, font=f, fill=RED, anchor="ra")


def build_page():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- top navy banner ----
    d.rectangle([0, 0, W, 20], fill=NAVY)
    d.text((MX, 4), "THE WORLD IN ONE DAY", font=bold(11),
           fill=(255, 255, 255))
    banner_r = ("34 STORIES  \u00b7  7 REGIONS  \u00b7  EVERY ONE DATED "
                "THURSDAY 26 NOVEMBER 2026")
    must_fit(d, banner_r, bold(10), RX - 200, "top banner right")
    d.text((RX, 5), banner_r, font=bold(10), fill=(180, 200, 220),
           anchor="ra")

    # ---- masthead ----
    title = "Thursday 26 November 2026"
    must_fit(d, title, serif_bold(44), W - 48, "masthead title")
    d.text((W // 2, 24), title, font=serif_bold(44), fill=NAVY,
           anchor="ma")
    stand = ("Nor'easter lashes New York  \u00b7  Bank of Korea lifts "
             "rates  \u00b7  Gaza strike kills nine")
    must_fit(d, stand, serif(13), W - 48, "standfirst")
    d.text((W // 2, 72), stand, font=serif(13), fill=RED, anchor="ma")
    d.line([MX, 88, RX, 88], fill=NAVY, width=1)

    # ---- THE DAY IN NUMBERS ----
    d.text((MX, 102), "THE DAY", font=bold(9), fill=NAVY)
    d.text((MX, 114), "IN NUMBERS", font=bold(9), fill=NAVY)
    stats_x0 = MX + 64
    cell_w = (RX - stats_x0) / 6
    for i, (num, label) in enumerate(STATS):
        cx = stats_x0 + cell_w * i + cell_w / 2
        must_fit(d, num, serif_bold(26), cell_w - 8, "stat number")
        d.text((cx, 92), num, font=serif_bold(26), fill=RED, anchor="ma")
        lines = split_lines(d, label, regular(9), cell_w - 8, 1,
                            "stat label")
        d.text((cx, 122), lines[0], font=regular(9), fill=GREY,
               anchor="ma")
    d.line([MX, 136, RX, 136], fill=RULE, width=1)

    # ---- region bar, 7 regions with counts ----
    total = sum(n for _, n, _ in REGIONS)
    widths = [max(int(n / total * (RX - MX)), 70) for _, n, _ in REGIONS]
    widths[0] -= sum(widths) - (RX - MX)
    x = MX
    for (label, _n, color), wseg in zip(REGIONS, widths):
        d.rectangle([x, 140, x + wseg, 156], fill=color)
        must_fit(d, label, bold(9), wseg - 8, "region label")
        d.text((x + wseg / 2, 145), label, font=bold(9),
               fill=(255, 255, 255), anchor="ma")
        x += wseg

    # ---- UTC timeline ----
    d.rectangle([MX, 160, RX, 180], fill=NAVY)
    d.text((MX + 8, 166), "THE DAY IN UTC", font=bold(10),
           fill=(255, 210, 90))
    seg = (RX - MX - 150) / len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = MX + 150 + seg * i + seg / 2
        tw = d.textlength(t, font=bold(10))
        lw = d.textlength(label, font=regular(9))
        gx = cx - (tw + 4 + lw) / 2
        d.text((gx, 166), t, font=bold(10), fill=(255, 170, 110))
        d.text((gx + tw + 4, 166), label, font=regular(9),
               fill=(255, 255, 255))

    # ---- 3 lead stories ----
    lead_w = 317
    lead_x = [MX, MX + lead_w + 12, MX + 2 * (lead_w + 12)]
    lead_y, photo_h = 188, 148
    for i, lead in enumerate(LEADS):
        x = lead_x[i]
        img.paste(LEAD_DRAW[lead["key"]](), (x, lead_y))
        bw = d.textlength(lead["banner"], font=bold(10)) + 14
        d.rectangle([x, lead_y, x + bw, lead_y + 18], fill=RED)
        d.text((x + 7, lead_y + 4), lead["banner"], font=bold(10),
               fill=(255, 255, 255))
        dy = lead_y + photo_h + 8
        d.text((x, dy), lead["dateline"], font=bold(10), fill=RED)
        paint_cert_chip(d, x + lead_w, dy, lead["tag"], 9)
        hy = dy + 16
        for ln in split_lines(d, lead["headline"], serif_bold(19),
                              lead_w, 2, "lead headline"):
            d.text((x, hy), ln, font=serif_bold(19), fill=INK)
            hy += 22
        sy = hy + 4
        for ln in split_lines(d, lead["summary"], regular(11), lead_w,
                              4, "lead summary"):
            d.text((x, sy), ln, font=regular(11), fill=INK)
            sy += 14
        d.text((x, sy + 2), "(" + lead["src"] + ")", font=regular(10),
               fill=GREY)

    # ---- 12 small stories ----
    small_w = 156
    small_x = [MX + i * (small_w + 8) for i in range(6)]
    row_y = [480, 592]
    for r, row in enumerate((SMALL[:6], SMALL[6:])):
        y0 = row_y[r]
        for c, item in enumerate(row):
            x = small_x[c]
            img.paste(SMALL_DRAW[item["key"]](), (x, y0))
            bw = d.textlength(item["banner"], font=bold(9)) + 10
            if bw > small_w:
                raise ValueError("OVERFLOW small banner: %r"
                                 % item["banner"])
            d.rectangle([x, y0, x + bw, y0 + 14], fill=RED)
            d.text((x + 5, y0 + 3), item["banner"], font=bold(9),
                   fill=(255, 255, 255))
            dy = y0 + 43
            d.text((x, dy), item["dateline"], font=bold(9), fill=RED)
            paint_cert_chip(d, x + small_w, dy, item["tag"], 8)
            hy = dy + 12
            for ln in split_lines(d, item["headline"], bold(11),
                                  small_w, 2, "small headline"):
                d.text((x, hy), ln, font=bold(11), fill=INK)
                hy += 13
            sy = hy + 1
            for ln in split_lines(d, item["summary"], regular(9),
                                  small_w, 2, "small summary"):
                d.text((x, sy), ln, font=regular(9), fill=INK)
                sy += 10
            d.text((x, sy + 1), "(" + item["src"] + ")",
                   font=regular(8), fill=GREY)
    small_bottom = row_y[1] + 40 + 3 + 12 + 2 * 13 + 1 + 2 * 10 + 1 + 8
    if small_bottom > 712:
        raise ValueError("SMALL ROWS OVERFLOW: bottom %d" % small_bottom)

    # ---- bottom: ALSO list (left) + small light map (right) ----
    bot_y = 716
    map_x, map_w, map_h = 720, 280, 232
    d.rectangle([map_x, bot_y, map_x + map_w, bot_y + map_h],
                outline=RULE, width=1)
    d.text((map_x + 8, bot_y + 8), "WHERE IT HAPPENED",
           font=bold(11), fill=NAVY)
    d.text((map_x + 8, bot_y + 24), "pins match story numbers",
           font=regular(9), fill=GREY)
    dot_x0, dot_y0 = map_x + 8, bot_y + 46
    dot_w, dot_h = map_w - 16, 120
    lat_top, lat_bot = 78.0, -58.0

    def to_xy(lat, lon):
        px = dot_x0 + (lon + 180.0) / 360.0 * dot_w
        py = dot_y0 + (lat_top - lat) / (lat_top - lat_bot) * dot_h
        return px, py

    # dotted land from the hand-drawn continent blobs
    blobs = []
    for lon, lat, rx, ry in LAND_BLOBS:
        cx, cy = to_xy(lat, lon)
        blobs.append((cx, cy, rx / 360.0 * dot_w, ry / 136.0 * dot_h))
    for gy in range(0, dot_h + 1, 4):
        for gx in range(0, dot_w + 1, 4):
            px, py = dot_x0 + gx, dot_y0 + gy
            for cx, cy, rx, ry in blobs:
                if ((px - cx) / rx) ** 2 + ((py - cy) / ry) ** 2 <= 1:
                    d.rectangle([px, py, px + 1, py + 1], fill=DOT_SHADE)
                    break
    placed = []
    for num, lat, lon in PINS:
        tx, ty = to_xy(lat, lon)
        cx, cy = tx, ty
        for ox, oy in [(0, -15), (15, 0), (0, 15), (-15, 0), (15, -15),
                       (-15, -15), (15, 15), (-15, 15), (0, -30),
                       (30, 0), (0, 30), (-30, 0), (30, -30), (-30, -30),
                       (30, 30), (-30, 30), (0, -45), (45, 0), (-45, 0),
                       (0, 45)]:
            nx, ny = tx + ox, ty + oy
            if not (dot_x0 + 8 <= nx <= dot_x0 + dot_w - 8
                    and dot_y0 + 8 <= ny <= dot_y0 + dot_h - 8):
                continue
            ok = True
            for px, py in placed:
                if math.hypot(nx - px, ny - py) < 15:
                    ok = False
                    break
            if ok:
                cx, cy = nx, ny
                break
        if (cx, cy) != (tx, ty):
            d.line([tx, ty, cx, cy], fill=NAVY, width=1)
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6],
                  fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx, cy - 4), str(num), font=bold(8),
               fill=(255, 255, 255), anchor="ma")
        placed.append((cx, cy))
    d.text((map_x + 8, bot_y + map_h - 58),
           "1 New York \u00b7 2 Seoul \u00b7 9 Frankfurt \u00b7 15 Cologne",
           font=regular(9), fill=GREY)
    # region legend, two columns (same labels as the region bar)
    for i, (label, _n, color) in enumerate(REGIONS):
        lx = map_x + 8 + (i % 2) * 132
        ly = bot_y + map_h - 44 + (i // 2) * 12
        d.ellipse([lx, ly, lx + 5, ly + 5], fill=color)
        d.text((lx + 9, ly - 1), label, font=regular(8), fill=INK)

    # ALSO list, two columns; each item is a headline plus a grey
    # detail line, so the block fills down to the DATE CHECK box
    col_xs = [MX, 371]
    col_w = 331
    d.text((col_xs[0], bot_y),
           "ALSO ON THURSDAY 26 NOVEMBER \u2014 19 MORE STORIES",
           font=bold(12), fill=NAVY)
    d.line([col_xs[0], bot_y + 18, 702, bot_y + 18], fill=NAVY, width=1)
    list_y = bot_y + 22
    for ci, chunk in enumerate((ALSO_ITEMS[:10], ALSO_ITEMS[10:])):
        x = col_xs[ci]
        y = list_y
        for item in chunk:
            head = "%d %s: " % (item["n"], item["region"])
            full = head + item["text"] + " (" + item["src"] + ")"
            hl = split_lines(d, full, regular(9), col_w, 1,
                             "also headline")
            hw = d.textlength(head, font=bold(9))
            d.text((x, y), head, font=bold(9), fill=NAVY)
            d.text((x + hw, y), hl[0][len(head):], font=regular(9),
                   fill=INK)
            dl = split_lines(d, item["detail"], regular(9), col_w - 14,
                             1, "also detail")
            d.text((x + 14, y + 11), dl[0], font=regular(9), fill=GREY)
            y += 21
        if y > bot_y + map_h + 2:
            raise ValueError("ALSO column %d too tall: %d" % (ci, y))

    # ---- DATE CHECK box ----
    dc_lines = split_lines(d, DATE_CHECK, regular(10), RX - MX - 8 - 96,
                           2, "date check")
    dc_y = 950
    dc_h = 8 + len(dc_lines) * 11 + 8
    d.rectangle([MX, dc_y, RX, dc_y + dc_h], outline=RED, width=2)
    d.text((MX + 8, dc_y + 8), "DATE CHECK", font=bold(10), fill=RED)
    ly = dc_y + 8
    for ln in dc_lines:
        d.text((MX + 96, ly), ln, font=regular(10), fill=INK)
        ly += 11

    # ---- footer ----
    must_fit(d, FOOTER_SOURCES, regular(9), W - 48, "footer sources")
    d.text((W // 2, 990), FOOTER_SOURCES, font=regular(9), fill=GREY,
           anchor="ma")
    must_fit(d, FOOTER_LEGEND, regular(9), W - 48, "footer legend")
    d.text((W // 2, 1002), FOOTER_LEGEND, font=regular(9), fill=GREY,
           anchor="ma")
    d.rectangle([0, 1014, W, 1024], fill=NAVY)
    d.text((MX, 1016), "THE WORLD IN ONE DAY", font=bold(9),
           fill=(255, 255, 255))
    d.text((RX, 1016), "THURSDAY 26 NOVEMBER 2026 \u00b7 ONE PAGE",
           font=bold(9), fill=(180, 200, 220), anchor="ra")
    return img


if __name__ == "__main__":
    out = build_page()
    out_path = os.environ.get("GEN_OUT", os.path.join(HERE, "entry.png"))
    out.save(out_path, optimize=True)
    print("saved", out_path, out.size, "stories:", TOTAL_STORIES)
