#!/usr/bin/env python3
"""Draw a 1024x1024 newspaper front page summing up 27 November 2026.

Winner-pattern layout: giant date masthead, numbers strip, UTC timeline,
region tabs, 13 numbered story cards with verification badges, a dot-grid
world map with pins, 28 one-line briefs, a DATE CHECK box and a badge legend.
41 dated stories, 10 regions. All content is drawn with Pillow only.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "entry.png"

# ---------- palette ----------
NAVY = (13, 27, 62)
NAVY2 = (22, 42, 92)
PAPER = (250, 248, 243)
INK = (24, 24, 28)
MUTED = (96, 100, 110)
RED = (178, 34, 34)
GOLD = (201, 150, 39)
LINE = (205, 200, 188)
CARD_BG = (255, 255, 255)
BADGE = {
    "OFFICIAL": (27, 122, 62),
    "REPORTED": (32, 86, 168),
    "CLAIM": (176, 112, 16),
}
REGION_COLOR = {
    "EUROPE": (32, 86, 168),
    "M. EAST": (178, 34, 34),
    "N. AMERICA": (90, 60, 160),
    "LATIN AM": (200, 110, 20),
    "AFRICA": (27, 122, 62),
    "E. ASIA": (190, 40, 90),
    "SE ASIA": (20, 130, 140),
    "S. ASIA": (140, 90, 30),
    "OCEANIA": (60, 140, 60),
    "GLOBAL": (70, 70, 80),
    "UKRAINE": (32, 86, 168),
}

# ---------- fonts ----------
def _font(names, size):
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except Exception:
            continue
    return ImageFont.load_default()

_BOLD = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
         "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]
_REG = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]
_SERIF_B = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"]

def FB(s): return _font(_BOLD, s)
def FR(s): return _font(_REG, s)
def FS(s): return _font(_SERIF_B, s)

# ---------- content ----------
# (num, region, kicker, headline, summary, badge, source, icon)
CARDS = [
    (1, "M. EAST", "MIDDLE EAST · ENERGY",
     "US disables ship defying Iran blockade; Brent nears $98",
     "CENTCOM said Friday it disabled the Palau-flagged Pacific Archer in the Gulf of Oman after it tried to run the blockade of Iranian ports — the sixth ship disabled since the summer. Iran's IRGC vowed to break the blockade. Brent hit $97.71, its first weekly gain in four weeks.",
     "OFFICIAL", "CENTCOM / AP", "ship"),
    (2, "EUROPE", "EUROPE · EU SUMMIT",
     "EU summit ends with no deal on €45bn Ukraine loan",
     "Leaders ended their Brussels summit in the early hours of Friday without agreeing the 2028–2034 budget or an extra €45 billion loan for Ukraine. 24 of 27 states backed the loan; Germany tied the budget to all 27 sharing it. Talks resume 17–18 December.",
     "OFFICIAL", "European Council / AP", "flag"),
    (3, "UKRAINE", "UKRAINE WAR",
     "Ukraine says laser downed Russian jet drone; 155-drone barrage",
     "Ukraine said it used a laser to bring down a Russian jet-powered attack drone for the first time. Russia launched 155 drones overnight, 83 of them jet-powered Shaheds; air defences downed 110, strikes hit 27 locations and one man was killed in Zaporizhzhia.",
     "CLAIM", "Kyiv Post", "drone"),
    (4, "OCEANIA", "OCEANIA · ELECTION",
     "NZ hung parliament: coalition 65 of 130, one seat short",
     "Final results on Friday left PM Christopher Luxon's coalition on 65 seats in the 130-seat House — one short of a majority. The new centrist Opportunity Party, with 7 seats, is kingmaker. Luxon stays on as caretaker while he seeks a deal.",
     "OFFICIAL", "NZ Electoral Commission", "ballot"),
    (5, "GLOBAL", "GLOBAL · HUMANITARIAN",
     "UN: hunger to worsen in 16 hotspots worldwide",
     "The FAO-WFP Hunger Hotspots report, published Friday, lists 16 countries where food insecurity will worsen into 2027 — up from 13 in June. Sudan, South Sudan, Somalia, northern Nigeria and Yemen are of highest concern; conflict drives 12 of the 16.",
     "OFFICIAL", "FAO-WFP / Reuters", "wheat"),
    (6, "AFRICA", "AFRICA · HEALTH",
     "Congo Ebola passes 12,000 cases",
     "Friday's situation report put confirmed cases at 12,089 with 5,943 deaths — the fastest-growing Ebola outbreak on record. North Kivu reported more cases than Ituri over a full week for the first time, and fighting in Ituri is trapping responders.",
     "REPORTED", "DRC MoH / INSP SitRep", "virus"),
    (7, "N. AMERICA", "NORTH AMERICA · WEATHER",
     "Thanksgiving nor'easter: 900k+ without power",
     "A powerful coastal storm left more than 900,000 customers without power into Friday, with 400+ flights cancelled and emergencies in New York and New Jersey. Macy's moved its 100th Thanksgiving Day Parade to Saturday — the first postponement in its history.",
     "REPORTED", "AP / NPR", "storm"),
    (8, "M. EAST", "MIDDLE EAST · GAZA",
     "Israeli strikes kill 5 in Gaza; Hamas chief's son survives",
     "Israeli strikes killed five people in Gaza on Friday, hospital officials said. Hamas said Izzeldeen al-Hayya — the last surviving son of Hamas chief Khalil al-Hayya — survived a dawn airstrike on a residential apartment; several people were wounded.",
     "REPORTED", "Reuters", "burst"),
    (9, "E. ASIA", "EAST ASIA · MARKETS",
     "China STAR 50 jumps 15% on state-fund call",
     "China's cabinet told state-backed funds to support the market after a slide to 16-month lows. The STAR 50 tech board jumped 15% — its biggest one-day rise in two years — and the Shanghai Composite closed up 3.73% at 3,606.49. Seoul rose 4.34%, Tokyo 2.11%.",
     "REPORTED", "Reuters", "chart"),
    (10, "EUROPE", "EUROPE · ECONOMY",
     "France in technical recession; inflation 3.2%",
     "INSEE revised third-quarter GDP to −0.2%, putting France in a technical recession, and said November inflation fell to 3.2% from 3.7% — well below the 3.6% forecast, three weeks before the ECB's December rate decision.",
     "OFFICIAL", "INSEE", "euro"),
    (11, "S. ASIA", "SOUTH ASIA · PAKISTAN",
     "Karachi building collapse: 7 dead, 14 still missing",
     "The death toll from the Baloch Colony building collapse in Karachi rose to seven on Friday as rescuers pulled more bodies from the rubble. Fourteen people were still missing as the search continued.",
     "REPORTED", "Wire reports", "rubble"),
    (12, "M. EAST", "MIDDLE EAST · YEMEN",
     "Taiz strike kills 11 incl. children; sides trade blame",
     "A strike on a cinema building in Turbah, Taiz province, killed 11 people including children on Friday morning. The Houthi-run health ministry blamed an airstrike; government-aligned Taiz authorities denied any air operations and blamed a Houthi bombing.",
     "CLAIM", "AP", "burst"),
    (13, "LATIN AM", "LATIN AMERICA · DIPLOMACY",
     "Brazil recalls envoy to Argentina in election row",
     "Brazil permanently withdrew its ambassador to Buenos Aires after Argentina's foreign minister questioned the legitimacy of President Lula's election. Argentina's President Javier Milei will not be invited to Lula's 5 January inauguration.",
     "REPORTED", "Briev / wire reports", "flag"),
]

# (region, text, badge)
BRIEFS = [
    ("EUROPE", "ECB names Pablo Hernández de Cos its next president", "OFFICIAL"),
    ("EUROPE", "Russian sabotage incidents in Europe up 16% in a year — IISS", "REPORTED"),
    ("EUROPE", "Spain ends election campaign; snap vote on Sunday", "REPORTED"),
    ("EUROPE", "Norse Atlantic halts all flights as jet fuel costs bite", "REPORTED"),
    ("EUROPE", "UK flu admissions up ~80% in a week — UKHSA", "REPORTED"),
    ("M. EAST", "Turkey completes Mecca defence pact with Pakistan, Saudi Arabia", "REPORTED"),
    ("M. EAST", "IRGC says a tanker hit a mine in the Strait of Hormuz", "CLAIM"),
    ("M. EAST", "Israel hits Hezbollah Radwan camp in Lebanon's Beqaa", "REPORTED"),
    ("M. EAST", "Turkey–Iran gas deal extended to 2032 despite US pressure", "REPORTED"),
    ("N. AMERICA", "US Air Force 'Cloud One' platform breached — Reuters", "REPORTED"),
    ("N. AMERICA", "Musk pledges 2 SpaceX shares per US child, ~$18bn", "REPORTED"),
    ("N. AMERICA", "US Army fields first 'Dark Eagle' hypersonic battery", "REPORTED"),
    ("LATIN AM", "Mexico arrests Sinaloa kingpin after fierce gun battle", "REPORTED"),
    ("LATIN AM", "Venezuela reveals $237.5bn public debt", "REPORTED"),
    ("LATIN AM", "Goldman sees LatAm growth stuck at 1.6% in 2027", "REPORTED"),
    ("AFRICA", "Sudan drone strikes kill 19 in Blue Nile state", "REPORTED"),
    ("AFRICA", "At least 24 civilians killed in South Sudan's Warrap", "REPORTED"),
    ("AFRICA", "Boat carrying mourners capsizes in Nigeria's Bayelsa, 24 dead", "REPORTED"),
    ("E. ASIA", "Taiwan votes in local elections on Saturday", "REPORTED"),
    ("E. ASIA", "China issues five-year defence-education plan to 2030", "REPORTED"),
    ("E. ASIA", "Tokyo core inflation 2.9% keeps BoJ hike in play", "REPORTED"),
    ("SE ASIA", "Philippines VP Sara Duterte rules out resigning", "REPORTED"),
    ("SE ASIA", "Myanmar rejects parts of ICJ Rohingya genocide ruling", "REPORTED"),
    ("SE ASIA", "Nvidia halts AI server shipments to 4 SE Asian states — FT", "REPORTED"),
    ("S. ASIA", "Bangladesh unrest shifts garment orders worth ₹2,400 crore to India", "REPORTED"),
    ("OCEANIA", "Flinders Island bushfire burns 15,320 ha, 8 structures hit", "REPORTED"),
    ("GLOBAL", "Gold bounces ~4% toward $3,700; Bitcoin back above $61,000", "REPORTED"),
    ("GLOBAL", "China October industrial profits +20.1%, best in 5 months", "REPORTED"),
]

NUMBERS = [
    ("$97.71", "BRENT CRUDE"),
    ("155", "DRONES AT UKRAINE"),
    ("65/130", "NZ COALITION SEATS"),
    ("16", "HUNGER HOTSPOTS"),
    ("12,089", "EBOLA CASES, CONGO"),
    ("+15%", "CHINA STAR 50"),
]

TIMELINE = [
    ("01:00", "NZ final count: 65–65"),
    ("~02:30", "EU summit ends, no deal"),
    ("AM", "Taiz strike kills 11"),
    ("10:08", "Ebola SitRep #50 out"),
    ("MIDDAY", "Brent $97.71; Asia rallies"),
    ("EVENING", "Gaza strikes; gas deal to 2032"),
]

DATECHECK = [
    "Huang reinstated at Nvidia, shares +30% — 23 Nov",
    "FCC clears SpaceX 1M orbital satellites — 25 Nov",
    "US proposes tariffs on 14 economies — 25 Nov",
    "Bank of Korea raises rate to 3.25% — 26 Nov",
    "Gaza strikes kill 10 incl. Hamas official — 26 Nov",
    "Trump would welcome Putin at G20 — said 26 Nov",
    "ECB October minutes released — 26 Nov",
    "Cairo tanker fire kills 31 — 25 Nov",
    "Houthi strike on Jazan refinery — 26 Nov",
    "Indonesia gold-mine collapse, 16 dead — 26 Nov",
]

REGION_TABS = [
    ("EUROPE", 8), ("MIDDLE EAST", 7), ("N. AMERICA", 4), ("LATIN AMERICA", 4),
    ("AFRICA", 4), ("EAST ASIA", 4), ("SE ASIA", 3), ("SOUTH ASIA", 2),
    ("OCEANIA", 2), ("GLOBAL", 3),
]

# ---------- helpers ----------
def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines

def fit_lines(draw, text, font, max_w, max_lines):
    lines = wrap(draw, text, font, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "…", font=font) > max_w:
            last = last[:-1]
        lines[-1] = last + "…"
    return lines

def badge(draw, x, y, level):
    f = FB(8)
    tw = draw.textlength(level, font=f)
    draw.rounded_rectangle([x, y, x + tw + 10, y + 13], 3, fill=BADGE[level])
    draw.text((x + 5, y + 2), level, font=f, fill=(255, 255, 255))
    return tw + 10

# ---------- top bands ----------
def draw_masthead(d):
    d.rectangle([0, 0, W, 86], fill=NAVY)
    d.rectangle([0, 82, W, 86], fill=GOLD)
    title = "27 NOVEMBER 2026"
    f = FS(54)
    tw = d.textlength(title, font=f)
    d.text(((W - tw) / 2, 6), title, font=f, fill=(255, 255, 255))
    sub = "THE WORLD IN ONE DAY  ·  FRIDAY  ·  41 DATED STORIES  ·  10 REGIONS"
    f2 = FB(14)
    tw2 = d.textlength(sub, font=f2)
    d.text(((W - tw2) / 2, 64), sub, font=f2, fill=(200, 210, 235))

def draw_numbers(d):
    y0, y1 = 86, 120
    d.rectangle([0, y0, W, y1], fill=RED)
    n = len(NUMBERS)
    cw = W / n
    for i, (num, lab) in enumerate(NUMBERS):
        cx = i * cw + cw / 2
        f = FB(19); tw = d.textlength(num, font=f)
        d.text((cx - tw / 2, y0 + 3), num, font=f, fill=(255, 255, 255))
        f2 = FB(8.5); tw2 = d.textlength(lab, font=f2)
        d.text((cx - tw2 / 2, y0 + 25), lab, font=f2, fill=(255, 220, 220))
        if i:
            d.line([i * cw, y0 + 5, i * cw, y1 - 5], fill=(255, 255, 255), width=1)

def draw_timeline(d):
    y0, y1 = 120, 148
    d.rectangle([0, y0, W, y1], fill=(238, 234, 222))
    d.text((10, y0 + 8), "UTC TIMELINE", font=FB(11), fill=NAVY)
    x = 112
    for t, ev in TIMELINE:
        d.ellipse([x, y0 + 11, x + 6, y0 + 17], fill=RED)
        d.text((x + 10, y0 + 3), t, font=FB(10), fill=INK)
        d.text((x + 10, y0 + 16), ev, font=FR(8.5), fill=MUTED)
        x += 148

def draw_tabs(d):
    y0, y1 = 148, 170
    d.rectangle([0, y0, W, y1], fill=NAVY2)
    x = 10
    for name, cnt in REGION_TABS:
        label = f"{name} {cnt}"
        f = FB(10)
        tw = d.textlength(label, font=f)
        d.rounded_rectangle([x, y0 + 4, x + tw + 12, y1 - 4], 3, fill=(255, 255, 255))
        d.text((x + 6, y0 + 6), label, font=f, fill=NAVY)
        x += tw + 18

# ---------- icons (simple drawn pictograms in a 26x26 box) ----------
def draw_icon(d, kind, x, y, color):
    """Draw a tiny pictogram with top-left at (x, y), box 26x26."""
    if kind == "ship":
        d.polygon([(x+2, y+16), (x+24, y+16), (x+20, y+22), (x+6, y+22)], fill=color)
        d.rectangle([x+9, y+9, x+17, y+16], fill=color)
        d.line([x+13, y+9, x+13, y+3], fill=color, width=2)
        d.polygon([(x+13, y+3), (x+19, y+6), (x+13, y+8)], fill=color)
    elif kind == "flag":
        d.line([x+5, y+3, x+5, y+23], fill=color, width=2)
        d.polygon([(x+5, y+3), (x+21, y+7), (x+5, y+11)], fill=color)
    elif kind == "drone":
        d.rectangle([x+10, y+10, x+16, y+16], fill=color)
        for dx, dy in ((2, 4), (20, 4), (2, 18), (20, 18)):
            d.ellipse([x+dx, y+dy, x+dx+5, y+dy+5], outline=color, width=2)
        d.line([x+12, y+12, x+5, y+6], fill=color, width=1)
        d.line([x+14, y+12, x+21, y+6], fill=color, width=1)
    elif kind == "ballot":
        d.rectangle([x+4, y+12, x+22, y+23], outline=color, width=2)
        d.rectangle([x+9, y+3, x+17, y+13], outline=color, width=2)
        d.line([x+11, y+8, x+13, y+10], fill=color, width=2)
        d.line([x+13, y+10, x+16, y+5], fill=color, width=2)
    elif kind == "wheat":
        d.line([x+13, y+23, x+13, y+8], fill=color, width=2)
        for i in range(3):
            yy = y + 6 + i * 5
            d.line([x+13, yy+3, x+7, yy-1], fill=color, width=2)
            d.line([x+13, yy+3, x+19, yy-1], fill=color, width=2)
    elif kind == "virus":
        d.ellipse([x+7, y+7, x+19, y+19], outline=color, width=2)
        for dx, dy in ((13, 3), (13, 21), (3, 13), (21, 13), (6, 6), (18, 18), (18, 6), (6, 18)):
            d.line([x+13, y+13, x+dx, y+dy], fill=color, width=1)
            d.ellipse([x+dx-1, y+dy-1, x+dx+2, y+dy+2], fill=color)
    elif kind == "storm":
        d.ellipse([x+4, y+5, x+16, y+14], fill=color)
        d.ellipse([x+11, y+4, x+23, y+13], fill=color)
        d.rectangle([x+5, y+10, x+22, y+14], fill=color)
        d.polygon([(x+13, y+14), (x+17, y+14), (x+12, y+23), (x+10, y+17)], fill=color)
    elif kind == "burst":
        cx, cy = x + 13, y + 13
        for ang in range(0, 360, 45):
            import math
            r1, r2 = 4, 11
            d.line([cx + r1 * math.cos(math.radians(ang)), cy + r1 * math.sin(math.radians(ang)),
                    cx + r2 * math.cos(math.radians(ang)), cy + r2 * math.sin(math.radians(ang))],
                   fill=color, width=2)
        d.ellipse([cx-3, cy-3, cx+3, cy+3], fill=color)
    elif kind == "chart":
        d.line([x+3, y+3, x+3, y+22], fill=color, width=2)
        d.line([x+3, y+22, x+23, y+22], fill=color, width=2)
        d.line([x+5, y+18, x+11, y+12, x+15, y+15, x+22, y+5], fill=color, width=2)
        d.polygon([(x+22, y+5), (x+17, y+6), (x+21, y+10)], fill=color)
    elif kind == "euro":
        f = FB(20)
        d.text((x + 5, y + 1), "€", font=f, fill=color)
    elif kind == "rubble":
        d.polygon([(x+3, y+22), (x+9, y+10), (x+14, y+22)], fill=color)
        d.polygon([(x+11, y+22), (x+17, y+14), (x+23, y+22)], fill=color)
        d.line([x+7, y+7, x+10, y+11], fill=color, width=2)
        d.line([x+19, y+6, x+16, y+10], fill=color, width=2)

# ---------- story cards ----------
def draw_card(d, card, x, y, w, h):
    num, region, kicker, headline, summary, level, source, icon = card
    rc = REGION_COLOR.get(region, INK)
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=CARD_BG, outline=LINE, width=1)
    d.rectangle([x, y, x + w, y + 4], fill=rc)
    # number circle
    d.ellipse([x + 6, y + 8, x + 26, y + 28], fill=NAVY)
    f = FB(11)
    s = str(num); tw = d.textlength(s, font=f)
    d.text((x + 16 - tw / 2, y + 11), s, font=f, fill=(255, 255, 255))
    # kicker + icon
    d.text((x + 30, y + 9), kicker, font=FB(8), fill=rc)
    draw_icon(d, icon, x + w - 32, y + 7, rc)
    # headline (up to 3 lines)
    fh = FB(11.5)
    lines = fit_lines(d, headline, fh, w - 14, 3)
    ly = y + 29
    for ln in lines:
        d.text((x + 7, ly), ln, font=fh, fill=INK)
        ly += 14
    # summary (up to 3 lines)
    fs = FR(8.4)
    slines = fit_lines(d, summary, fs, w - 14, 3)
    ly += 1
    for ln in slines:
        d.text((x + 7, ly), ln, font=fs, fill=(52, 54, 60))
        ly += 11
    # badge + source at bottom
    bw = badge(d, x + 7, y + h - 18, level)
    d.text((x + 11 + bw, y + h - 15), source, font=FR(8), fill=MUTED)

def draw_cards(d):
    x0, y0 = 8, 178
    cols, rows = 3, 5
    gap = 6
    cw = (664 - gap * (cols - 1)) // cols
    ch = (836 - y0 - gap * (rows - 1)) // rows
    for i, card in enumerate(CARDS):
        r, c = divmod(i, cols)
        draw_card(d, card, x0 + c * (cw + gap), y0 + r * (ch + gap), cw, ch)
    # two spare slots -> "how to read" box
    for j in (13, 14):
        r, c = divmod(j, cols)
        x, y = x0 + c * (cw + gap), y0 + r * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], 5, fill=(238, 234, 222), outline=LINE, width=1)
        if j == 13:
            d.text((x + 8, y + 8), "HOW TO READ", font=FB(10), fill=NAVY)
            txt = ("Numbers match the map pins. Badges: OFFICIAL = on the record; "
                   "REPORTED = named outlet; CLAIM = one side's account, unverified. "
                   "Every story happened or was first reported on 27 Nov 2026.")
            ly = y + 26
            for ln in fit_lines(d, txt, FR(8.6), cw - 16, 7):
                d.text((x + 8, ly), ln, font=FR(8.6), fill=(52, 54, 60)); ly += 11
        else:
            d.text((x + 8, y + 8), "ALSO ON 27 NOV →", font=FB(10), fill=NAVY)
            txt = ("28 more dated items in the briefs column: elections, markets, "
                   "disasters and diplomacy from all 10 regions, each region-tagged "
                   "and badged. Full list with sources in the repo README.")
            ly = y + 26
            for ln in fit_lines(d, txt, FR(8.6), cw - 16, 7):
                d.text((x + 8, ly), ln, font=FR(8.6), fill=(52, 54, 60)); ly += 11

# ---------- world map (dot grid) + pins ----------
MAP_ROWS = [
    "        oooo      ooo                                        oooo        ",
    "    oooooooooo  ooooooo      oo    oooooooooooooooo      ooooooooooo    ",
    "  oooooooooooooooooooo      oooo  ooooooooooooooooooo  oooooooooooooo   ",
    "   ooooooooooooooooo        oooooooooooooooooooooooooooooooooooooooo    ",
    "    ooooooooooooooo          ooooooooooooooooooooooooooooooooooooo     ",
    "     ooooooooooo              ooooooooooooooooooooooooooooooooooo      ",
    "      ooooooooo                oooooooooooooooooooooooooooooooo        ",
    "       ooooooo                  ooooooooooooooooooooooooooooo         ",
    "        ooooo                    ooooooooooooooooooooooooooo          ",
    "         oooo                     ooooooooooooooooooooooooo           ",
    "          ooo                      ooooooooooooooooooooooo            ",
    "          oo                        oooooooooooooooooooo              ",
    "          o                          ooooooooooooooooooo              ",
    "                                      ooooooooooooooooo               ",
    "                                       ooooooooooooooo                ",
    "                                        ooooooooooooo       ooo       ",
    "                                         ooooooooooo       ooooo      ",
    "                                          ooooooooo         ooo       ",
]
# pin positions as (col, row) on the grid above, per card number
PINS = {
    1: (31, 5),   # Gulf of Oman / Hormuz
    2: (24, 2),   # Brussels
    3: (27, 2),   # Ukraine
    4: (46, 15),  # New Zealand
    5: (26, 9),   # Sudan (hunger)
    6: (27, 11),  # Congo
    7: (13, 4),   # US East Coast
    8: (28, 7),   # Gaza
    9: (40, 5),   # China
    10: (22, 4),  # France
    11: (33, 7),  # Karachi
    12: (30, 8),  # Yemen
    13: (15, 13), # Brazil/Argentina
}

def draw_map(d, x0, y0, w, h):
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 5, fill=(222, 232, 244), outline=LINE, width=1)
    d.text((x0 + 8, y0 + 5), "WHERE IT HAPPENED", font=FB(10), fill=NAVY)
    cols = max(len(r) for r in MAP_ROWS)
    rows = len(MAP_ROWS)
    gx0, gy0 = x0 + 8, y0 + 24
    gw, gh = w - 16, h - 30
    sx, sy = gw / cols, gh / rows
    for r, row in enumerate(MAP_ROWS):
        for c, ch in enumerate(row):
            if ch == "o":
                cx, cy = gx0 + c * sx + sx / 2, gy0 + r * sy + sy / 2
                d.ellipse([cx - 2.2, cy - 2.2, cx + 2.2, cy + 2.2], fill=(90, 120, 165))
    f = FB(8)
    for num, (c, r) in PINS.items():
        cx, cy = gx0 + c * sx + sx / 2, gy0 + r * sy + sy / 2
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=RED, outline=(255, 255, 255), width=1)
        s = str(num); tw = d.textlength(s, font=f)
        d.text((cx - tw / 2, cy - 4), s, font=f, fill=(255, 255, 255))

# ---------- briefs column ----------
def draw_briefs(d, x0, y0, w, y1):
    d.text((x0, y0), "ALSO ON 27 NOVEMBER — 28 BRIEFS", font=FB(10.5), fill=NAVY)
    d.line([x0, y0 + 16, x0 + w, y0 + 16], fill=RED, width=2)
    f_tag, f_txt = FB(8), FR(8.8)
    ly = y0 + 21
    lh = (y1 - ly) / len(BRIEFS)
    for region, text, level in BRIEFS:
        rc = REGION_COLOR.get(region, INK)
        tag = region
        tw = d.textlength(tag, font=f_tag)
        d.rounded_rectangle([x0, ly, x0 + tw + 8, ly + 11], 2, fill=rc)
        d.text((x0 + 4, ly + 1), tag, font=f_tag, fill=(255, 255, 255))
        tx = x0 + tw + 12
        # badge dot
        d.ellipse([tx, ly + 3, tx + 6, ly + 9], fill=BADGE[level])
        tx += 9
        avail = x0 + w - tx
        t = text
        while t and d.textlength(t, font=f_txt) > avail:
            t = t[:-1]
        if t != text:
            t = t[:-1] + "…"
        d.text((tx, ly + 1), t, font=f_txt, fill=INK)
        ly += lh

# ---------- bottom band ----------
def draw_bottom(d):
    y0, y1 = 844, 1016
    # DATE CHECK box
    d.rounded_rectangle([8, y0, 560, y1], 5, fill=(255, 250, 235), outline=GOLD, width=2)
    d.text((18, y0 + 8), "DATE CHECK — LEFT OUT (HAPPENED BEFORE 27 NOV)", font=FB(11), fill=(140, 90, 10))
    f = FR(9)
    col_w = 262
    for i, item in enumerate(DATECHECK):
        cx = 18 + (i // 5) * col_w
        cy = y0 + 30 + (i % 5) * 26
        d.text((cx, cy), "✕", font=FB(9), fill=RED)
        lines = fit_lines(d, item, f, col_w - 18, 2)
        for j, ln in enumerate(lines):
            d.text((cx + 14, cy + j * 11), ln, font=f, fill=(52, 54, 60))
    # legend + footer
    lx = 572
    d.rounded_rectangle([lx, y0, 1016, y1], 5, fill=CARD_BG, outline=LINE, width=1)
    d.text((lx + 10, y0 + 8), "VERIFICATION BADGES", font=FB(11), fill=NAVY)
    ly = y0 + 28
    for level, desc in (("OFFICIAL", "on the record / official body"),
                        ("REPORTED", "named outlet reporting"),
                        ("CLAIM", "one side's account, unverified")):
        bw = badge(d, lx + 10, ly, level)
        d.text((lx + 16 + bw, ly + 2), desc, font=FR(9), fill=INK)
        ly += 20
    d.line([lx + 10, ly + 2, 1006, ly + 2], fill=LINE, width=1)
    foot = ("41 stories · 10 regions · all dated 27 Nov 2026 (UTC). "
            "Sources: AP, Reuters, AFP wires, European Council, INSEE, "
            "FAO-WFP, NZ Electoral Commission, DRC MoH/INSP, Kyiv Post, "
            "IISS, UKHSA, FT, NPR. Times in UTC. Compiled from reports "
            "published 27 November 2026.")
    ly += 8
    for ln in fit_lines(d, foot, FR(8.6), 424, 5):
        d.text((lx + 10, ly), ln, font=FR(8.6), fill=MUTED)
        ly += 11

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_numbers(d)
    draw_timeline(d)
    draw_tabs(d)
    draw_cards(d)
    draw_map(d, 680, 178, 336, 190)
    draw_briefs(d, 680, 378, 336, 836)
    draw_bottom(d)
    img.save(OUT, "PNG")
    print(f"wrote {OUT}: {len(CARDS) + len(BRIEFS)} stories")

if __name__ == "__main__":
    main()
