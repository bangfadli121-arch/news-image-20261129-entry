#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page.

Renders one 1024x1024 PNG newspaper front page from the eight stories
listed in STORIES below. No network, fully deterministic: the same code
always writes the same bytes (PNG is written with no timestamp chunks
that vary, and Pillow's encoder output is deterministic for a fixed
image).
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

CREAM = (247, 241, 227)
INK = (26, 26, 30)
NAVY = (24, 42, 74)
NAVY_LIGHT = (38, 64, 108)
RED = (178, 34, 34)
RED_DARK = (140, 22, 22)
GOLD = (212, 175, 55)
GREY = (90, 86, 78)
RULE = (60, 58, 52)
CARD_BG = (255, 252, 244)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_width, fill, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre(draw, y, text, fnt, fill, cx=W // 2):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.28)


def draw_handshake(draw, cx, cy, scale, skin=(232, 190, 150),
                   suit_a=(58, 84, 140), suit_b=(140, 58, 58)):
    """Two flat-vector figures shaking hands, centred at (cx, cy)."""
    s = scale
    # bodies
    draw.rounded_rectangle([cx - 118 * s, cy - 18 * s, cx - 62 * s,
                            cy + 62 * s], radius=10 * s, fill=suit_a)
    draw.rounded_rectangle([cx + 62 * s, cy - 18 * s, cx + 118 * s,
                            cy + 62 * s], radius=10 * s, fill=suit_b)
    # heads
    draw.ellipse([cx - 108 * s, cy - 62 * s, cx - 72 * s, cy - 26 * s],
                 fill=skin)
    draw.ellipse([cx + 72 * s, cy - 62 * s, cx + 108 * s, cy - 26 * s],
                 fill=skin)
    # hair caps
    draw.pieslice([cx - 108 * s, cy - 62 * s, cx - 72 * s, cy - 34 * s],
                  180, 360, fill=(40, 40, 40))
    draw.pieslice([cx + 72 * s, cy - 62 * s, cx + 108 * s, cy - 34 * s],
                  180, 360, fill=(70, 70, 70))
    # arms reaching to the handshake
    draw.line([cx - 66 * s, cy + 2 * s, cx - 8 * s, cy + 22 * s],
              fill=suit_a, width=int(13 * s))
    draw.line([cx + 66 * s, cy + 2 * s, cx + 8 * s, cy + 22 * s],
              fill=suit_b, width=int(13 * s))
    # clasped hands
    draw.ellipse([cx - 16 * s, cy + 12 * s, cx + 16 * s, cy + 36 * s],
                 fill=skin)
    # ground line
    draw.line([cx - 128 * s, cy + 62 * s, cx + 128 * s, cy + 62 * s],
              fill=GOLD, width=int(4 * s))


def draw_parliament(draw, x0, y0, x1, y1):
    """Flat parliament building, scaled to fit exactly inside (x0,y0,x1,y1).

    Drawn in a 300x120 unit space, then scaled to the box.
    """
    sx = (x1 - x0) / 300.0
    sy = (y1 - y0) / 120.0
    s = min(sx, sy)
    ox = x0 + ((x1 - x0) - 300 * s) / 2
    oy = y0 + ((y1 - y0) - 120 * s)

    def X(u):
        return ox + u * s

    def Y(v):
        return oy + v * s

    # steps
    for i in range(3):
        draw.rectangle([X(20 + i * 10), Y(96 + i * 8),
                        X(280 - i * 10), Y(104 + i * 8)],
                       fill=(70, 96, 140))
    # columns
    for i in range(5):
        cx = X(45 + i * 52.5)
        draw.rectangle([cx - 7 * s, Y(38), cx + 7 * s, Y(96)],
                       fill=(200, 208, 224))
    # entablature + pediment
    draw.rectangle([X(20), Y(26), X(280), Y(38)], fill=(200, 208, 224))
    draw.polygon([(X(20), Y(26)), (X(280), Y(26)), (X(150), Y(2))],
                 fill=GOLD)
    # dome
    draw.pieslice([X(122), Y(-18), X(178), Y(26)], 180, 360, fill=GOLD)
    draw.rectangle([X(147), Y(-26), X(153), Y(-18)], fill=GOLD)


def draw_icon(draw, cx, cy, kind):
    """Small flat icon inside a gold-ringed navy disc."""
    r = 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=2)
    if kind == "vote":  # ballot box
        draw.rectangle([cx - 13, cy - 6, cx + 13, cy + 12], fill=(255, 255, 255))
        draw.rectangle([cx - 9, cy - 12, cx + 9, cy - 6], fill=GOLD)
        draw.line([cx - 6, cy + 2, cx - 1, cy + 7, cx + 8, cy - 5],
                  fill=RED, width=3)
    elif kind == "quake":  # cracked ground
        draw.line([cx - 14, cy + 10, cx - 4, cy - 2, cx + 2, cy + 6,
                   cx + 12, cy - 8], fill=(255, 255, 255), width=3)
        draw.line([cx - 14, cy + 12, cx + 14, cy + 12], fill=GOLD, width=3)
    elif kind == "cloud":  # cloud with a crack
        draw.ellipse([cx - 14, cy - 6, cx - 2, cy + 8], fill=(255, 255, 255))
        draw.ellipse([cx - 6, cy - 12, cx + 8, cy + 8], fill=(255, 255, 255))
        draw.ellipse([cx + 2, cy - 4, cx + 14, cy + 8], fill=(255, 255, 255))
        draw.line([cx - 2, cy - 2, cx + 3, cy + 4, cx - 1, cy + 10],
                  fill=RED, width=2)
    elif kind == "shield":  # shield
        draw.polygon([(cx, cy - 14), (cx + 12, cy - 8), (cx + 12, cy + 2),
                      (cx, cy + 14), (cx - 12, cy + 2), (cx - 12, cy - 8)],
                     fill=(255, 255, 255))
        draw.line([cx - 5, cy, cx - 1, cy + 5, cx + 6, cy - 5],
                  fill=NAVY, width=3)


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- top red bar -------------------------------------------------
    d.rectangle([0, 0, W, 14], fill=RED)

    # --- masthead ----------------------------------------------------
    y = 24
    centre(d, y, "THE WORLD", font(SERIF_BOLD, 92), NAVY)
    y = 128
    # dateline: red rules flanking the date
    date_text = "SUNDAY  29  NOVEMBER  2026"
    df = font(SANS_BOLD, 21)
    dw = d.textlength(date_text, font=df)
    gap = 18
    rule_y = y + 13
    d.line([MARGIN, rule_y, W // 2 - dw / 2 - gap, rule_y], fill=RED, width=3)
    d.line([W // 2 + dw / 2 + gap, rule_y, W - MARGIN, rule_y], fill=RED,
           width=3)
    d.text((W // 2 - dw / 2, y), date_text, font=df, fill=RED_DARK)
    y = 168
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=3)
    d.line([MARGIN, y + 5, W - MARGIN, y + 5], fill=INK, width=1)

    # --- lead story: Israel ------------------------------------------
    y = 188
    kf = font(SANS_BOLD, 17)
    d.text((MARGIN, y), "ISRAEL  \u00b7  LEAD STORY", font=kf, fill=RED)
    y = 212
    hf = font(SERIF_BOLD, 44)
    y = draw_wrapped(d, MARGIN, y,
                     "Netanyahu Offers Rival the\nPremiership First in Unity Bid",
                     hf, CW, INK, leading=50)
    y += 6
    deck = ("Benjamin Netanyahu said on Saturday night he would let rival "
            "Gadi Eisenkot serve first as prime minister in a rotation deal, "
            "with himself as alternate prime minister. Likud is the largest "
            "party but far short of a majority; Eisenkot has until "
            "6 December to form a government, and the two men agreed to meet "
            "on Sunday morning.")
    y = draw_wrapped(d, MARGIN, y, deck, font(SERIF, 20), CW, INK,
                     leading=26)
    y += 10

    # --- lead illustration panel --------------------------------------
    panel_y0 = y
    panel_y1 = y + 140
    d.rectangle([MARGIN, panel_y0, W - MARGIN, panel_y1], fill=NAVY)
    d.rectangle([MARGIN, panel_y0, W - MARGIN, panel_y0 + 4], fill=GOLD)
    draw_parliament(d, MARGIN + 30, panel_y0 + 10, MARGIN + 330,
                    panel_y1 - 10)
    draw_handshake(d, W - MARGIN - 250, panel_y0 + 62, 0.8)
    cap = "Netanyahu and Eisenkot to meet on Sunday morning"
    cf = font(SERIF_ITALIC, 17)
    cw = d.textlength(cap, font=cf)
    d.text((W // 2 - cw / 2, panel_y1 - 30), cap, font=cf,
           fill=(220, 224, 235))
    y = panel_y1 + 14
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=2)

    # --- four story cards, 2 x 2 --------------------------------------
    y += 12
    cards = [
        ("TAIWAN", "vote",
         "Taipei Votes as China Circles the Island",
         "Chiang Wan-an was re-elected mayor of Taipei and the ruling DPP "
         "made gains. China sent 33 warplanes and 8 warships around the "
         "island ahead of the vote."),
        ("CALIFORNIA", "quake",
         "M5.0 Quake Rattles Los Angeles",
         "A magnitude 5.0 earthquake struck off Manhattan Beach at 09:30 "
         "on Saturday, with aftershocks up to M4.5. About 15.8 million "
         "people felt it; no major injuries or damage."),
        ("UNITED STATES", "cloud",
         "Hackers Breach US Air Force Cloud",
         "Intruders broke into Cloud One, the Air Force's main cloud "
         "platform, found during maintenance. US Cyber Command was called "
         "in; who did it and what was taken are unknown."),
        ("SAUDI ARABIA", "shield",
         "Saudi Air Defence Downs Houthi Missile",
         "Saudi air defences intercepted a Houthi missile. The Houthis "
         "claimed strikes on Riyadh airport and energy sites."),
    ]
    card_w = (CW - 24) // 2
    card_h = 138
    card_x = [MARGIN, MARGIN + card_w + 24]
    card_y = [y, y + card_h + 10]
    for i, (kicker, icon, headline, body) in enumerate(cards):
        x0 = card_x[i % 2]
        y0 = card_y[i // 2]
        d.rectangle([x0, y0, x0 + card_w, y0 + card_h], fill=CARD_BG,
                    outline=(200, 192, 172), width=1)
        d.rectangle([x0, y0, x0 + card_w, y0 + 4], fill=RED)
        draw_icon(d, x0 + 40, y0 + 38, icon)
        tx = x0 + 76
        tw = card_w - 76 - 14
        d.text((tx, y0 + 14), kicker, font=font(SANS_BOLD, 14), fill=RED)
        hy = draw_wrapped(d, tx, y0 + 36, headline, font(SERIF_BOLD, 21),
                          tw, INK, leading=24)
        draw_wrapped(d, tx, hy + 2, body, font(SERIF, 15), tw,
                     (50, 48, 44), leading=19)

    # --- ALSO strip ----------------------------------------------------
    y = card_y[1] + card_h + 12
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=2)
    y += 8
    d.text((MARGIN, y), "ALSO IN THE NEWS", font=font(SANS_BOLD, 16),
           fill=RED_DARK)
    y += 26
    also = [
        ("IRAN / KUWAIT",
         "Iran points to Europe's war role after an Italian was killed in "
         "an attack in Kuwait."),
        ("SPAIN",
         "Spain votes in a general election, with results counted through "
         "29 November."),
        ("SPORT",
         "Davis Cup: Alcaraz takes Spain to the final. Chess: Gukesh v "
         "Sindarov draw in Game 4, 2-2."),
    ]
    col_w = (CW - 48) // 3
    for i, (kicker, text) in enumerate(also):
        x0 = MARGIN + i * (col_w + 24)
        d.text((x0, y), kicker, font=font(SANS_BOLD, 14), fill=NAVY)
        draw_wrapped(d, x0, y + 22, text, font(SERIF, 15), col_w,
                     (50, 48, 44), leading=19)
        if i < 2:
            d.line([x0 + col_w + 12, y, x0 + col_w + 12, y + 62],
                   fill=(200, 192, 172), width=1)

    # --- footer --------------------------------------------------------
    fy = H - 34
    d.line([MARGIN, fy - 10, W - MARGIN, fy - 10], fill=RULE, width=1)
    centre(d, fy, "Sources: AP  \u00b7  Reuters  \u00b7  BBC  \u00b7  CNN  \u00b7  "
                  "The New York Times  \u00b7  Al Jazeera  \u00b7  The Economist",
           font(SANS, 13), GREY)
    return img


def main():
    img = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
