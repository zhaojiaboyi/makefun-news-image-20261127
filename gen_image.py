#!/usr/bin/env python3
"""Draw the 27 November 2026 front page: one 1024x1024 PNG, six stories.

Design rules for this entry: the date is the biggest thing on the page,
every panel carries one huge number a reader can catch at thumbnail size,
and no line of body text is longer than a short newspaper deck.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 248, 243)
INK = (18, 20, 26)
NAVY = (13, 27, 52)
RED = (178, 34, 52)
TEAL = (0, 128, 128)
GOLD = (176, 124, 18)
GREY = (96, 100, 110)
RULE = (210, 206, 196)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap returning a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead -------------------------------------------------------------
d.rectangle([0, 0, W, 196], fill=NAVY)
d.text((512, 58), "27 NOVEMBER 2026", font=font(BOLD, 86), fill=(255, 255, 255), anchor="mm")
d.text((512, 142), "FRIDAY  ·  THE WORLD IN ONE DAY", font=font(BOLD, 34), fill=(150, 190, 230), anchor="mm")
d.rectangle([0, 196, W, 204], fill=RED)

# ---- story panels: 2 columns x 3 rows --------------------------------------
stories = [
    ("MIDDLE EAST", RED, "$97",
     "US disables ship defying Iran blockade",
     "Tehran vows to break it; Hormuz attacks lift oil"),
    ("EUROPE", NAVY, "€45bn",
     "EU summit: no deal on Ukraine loan",
     "Decision pushed to December"),
    ("UKRAINE", TEAL, "155",
     "Laser downs Russian jet drone — a first",
     "155 drones overnight; 110 downed"),
    ("NEW ZEALAND", GOLD, "65/130",
     "Coalition one seat short of a majority",
     "7-seat party holds the balance"),
    ("GLOBAL", RED, "16",
     "UN: hunger worsening in 16 hotspots",
     "Famine risk: Sudan, South Sudan"),
    ("CONGO", TEAL, "12,000",
     "Ebola passes 12,000 cases",
     "5,904 dead; fastest on record"),
]

margin = 36
gap = 20
col_w = (W - 2 * margin - gap) // 2
row_h = 238
top = 224

for i, (region, accent, big, headline, deck) in enumerate(stories):
    col, row = i % 2, i // 2
    x0 = margin + col * (col_w + gap)
    y0 = top + row * (row_h + 14)
    x1, y1 = x0 + col_w, y0 + row_h

    # panel box + accent bar
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=RULE, width=2)
    d.rectangle([x0, y0, x0 + 10, y1], fill=accent)

    # region tag
    d.text((x0 + 26, y0 + 14), region, font=font(BOLD, 24), fill=accent)

    # the big number, bottom-right of the panel, sized to fit its slot
    size = 64
    while size > 30 and d.textlength(big, font=font(BOLD, size)) > 210:
        size -= 4
    big_font = font(BOLD, size)
    tw = d.textlength(big, font=big_font)
    d.text((x1 - 18 - tw, y1 - 84), big, font=big_font, fill=accent)

    # headline, wrapped, serif bold for a newspaper feel
    head_font = font(SERIF_B, 33)
    lines = wrap(d, headline, head_font, col_w - 48)
    ly = y0 + 52
    for line in lines[:3]:
        d.text((x0 + 26, ly), line, font=head_font, fill=INK)
        ly += 40

    # one-line deck under the headline, kept clear of the number's slot
    deck_font = font(REG, 23)
    for line in wrap(d, deck, deck_font, col_w - 250)[:3]:
        d.text((x0 + 26, ly + 2), line, font=deck_font, fill=GREY)
        ly += 30

# ---- footer ------------------------------------------------------------------
d.rectangle([0, H - 44, W, H], fill=NAVY)
d.text((512, H - 22), "Sources: Reuters · AP · CNN · Kyiv Post · UN News — 27 November 2026",
       font=font(REG, 21), fill=(220, 228, 240), anchor="mm")

img.save("entry.png")
print("wrote entry.png", img.size)
