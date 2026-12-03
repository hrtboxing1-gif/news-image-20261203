#!/usr/bin/env python3
"""Build-time generator for assets/entry.png.

Renders a one-page newspaper front page summing up the world news of
Thursday 3 December 2026. Run once during the build:

    python3 tools/generate_image.py

The entry program (main.py) does NOT run this script: at grade time it
simply copies assets/entry.png to /output/entry.png with the standard
library only, so the graded run needs no fonts and no network.

Headlines were researched from live news roundups of 3 December 2026
(Reuters, BBC, AP, UN News, The Times, and the day's headline digests).
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "assets", "entry.png")

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (25, 25, 25)
RED = (179, 38, 30)
GREY = (107, 101, 88)
BAND = (239, 231, 214)
TICKER_BG = (25, 25, 25)
TICKER_FG = (247, 242, 231)
RULE = (25, 25, 25)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 74)
F_KICKER = font("DejaVuSans-Bold.ttf", 20)
F_KICKER_SM = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 44)
F_HEAD_SM = font("DejaVuSans-Bold.ttf", 27)
F_HEAD_BAND = font("DejaVuSans-Bold.ttf", 30)
F_BODY = font("DejaVuSans.ttf", 21)
F_BODY_SM = font("DejaVuSans.ttf", 19)
F_DATE = font("DejaVuSans-Bold.ttf", 20)
F_TICKER = font("DejaVuSans.ttf", 18)
F_FOOT = font("DejaVuSans.ttf", 14)
F_CHIP = font("DejaVuSans-Bold.ttf", 16)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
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


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    """Draw wrapped paragraph; returns y after the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x, y, w, weight=2, color=RULE):
    draw.rectangle([x, y, x + w, y + weight], fill=color)


def globe(draw, cx, cy, r, color=INK):
    """Minimal line-art globe: circle, meridian ellipse, latitude lines."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
    draw.ellipse([cx - int(r * 0.45), cy - r, cx + int(r * 0.45), cy + r],
                 outline=color, width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=color, width=2)
    draw.arc([cx - r, cy - int(r * 0.55), cx + r, cy + int(r * 0.55)],
             200, 340, fill=color, width=2)
    draw.arc([cx - r, cy - int(r * 0.55), cx + r, cy + int(r * 0.55)],
             20, 160, fill=color, width=2)


def chip(draw, x, y, text, fg=RED):
    """Small outlined stat chip; returns width used."""
    w = int(draw.textlength(text, font=F_CHIP)) + 18
    draw.rounded_rectangle([x, y, x + w, y + 26], radius=13,
                           outline=fg, width=2)
    draw.text((x + 9, y + 4), text, font=F_CHIP, fill=fg)
    return w


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 34                      # side margin
    CW = W - 2 * M              # content width

    # ---------- Masthead ----------
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 22), title, font=F_TITLE, fill=INK)
    rule(d, M, 108, CW, 4)
    rule(d, M, 116, CW, 1)

    # Dateline bar
    d.text((M, 126), "Thursday, 3 December 2026", font=F_DATE, fill=INK)
    right = "WORLD EDITION"
    d.text((W - M - d.textlength(right, font=F_DATE), 126),
           right, font=F_DATE, fill=INK)
    mid = "THE DAY IN ONE IMAGE"
    d.text(((W - d.textlength(mid, font=F_DATE)) / 2, 126),
           mid, font=F_DATE, fill=RED)
    rule(d, M, 156, CW, 1)

    # ---------- Lead story: Kim Jong Un in Beijing ----------
    y = 172
    d.text((M, y), "CHINA  ·  NORTH KOREA", font=F_KICKER, fill=RED)
    y += 30
    y = para(d, M, y, "Kim Jong Un in Beijing for first state visit in 15 years",
             F_HEAD, CW - 150, 52)
    y += 8
    y = para(d, M, y,
             "North Korea's leader arrives by armoured train and meets Xi Jinping, "
             "pledging stronger economic and diplomatic ties between the two neighbours.",
             F_BODY, CW - 150, 28)
    globe(d, W - M - 62, 250, 58)
    rule(d, M, 408, CW, 2)

    # ---------- 2x2 story grid ----------
    stories = [
        ("OBITUARY",
         "Warren Buffett dies at 96",
         "The legendary investor and former Berkshire Hathaway chairman is "
         "mourned by world leaders and markets alike."),
        ("UNITED NATIONS · LEBANON",
         "UN: Israel may have committed war crimes",
         "A UN probe finds reasonable grounds to believe Israel committed "
         "war crimes in Lebanon."),
        ("MIGRATION",
         "224 dead as migrant boat capsizes off Mauritania",
         "A boat carrying 395 people from Senegal to Spain ran aground near "
         "Nouadhibou; 171 survived."),
        ("INDIA",
         "Lok Sabha passes Delimitation Bill, 363–166",
         "Parliament will grow to 850 seats with a 33% women's quota, in a "
         "landmark vote backed across party lines."),
    ]
    col_w = (CW - 24) // 2
    row_y = [424, 612]
    for i, (kicker, head, body) in enumerate(stories):
        x = M + (i % 2) * (col_w + 24)
        y = row_y[i // 2]
        d.text((x, y), kicker, font=F_KICKER_SM, fill=RED)
        y += 26
        y = para(d, x, y, head, F_HEAD_SM, col_w, 33)
        y += 6
        para(d, x, y, body, F_BODY_SM, col_w, 25)
        if i % 2 == 0:
            d.line([M + col_w + 12, row_y[i // 2] + 4,
                    M + col_w + 12, row_y[i // 2] + 172], fill=GREY, width=1)
    rule(d, M, 800, CW, 2)

    # ---------- Band story: Epstein files ----------
    d.rectangle([M, 816, W - M, 884], fill=BAND)
    d.rectangle([M, 816, M + 8, 884], fill=RED)
    d.text((M + 22, 826), "UNITED STATES", font=F_KICKER_SM, fill=RED)
    d.text((M + 22, 848),
           "House votes to force release of more Epstein files",
           font=F_HEAD_BAND, fill=INK)

    # ---------- Ticker ----------
    d.rectangle([M, 900, W - M, 978], fill=TICKER_BG)
    ticker = ("Brent crude tops $96 on Hormuz fears  •  M7.5 quake off Alaska "
              "triggers tsunami warning  •  M6.8 quake rattles Mexico  •  "
              "Flash-flood warnings in Southern California  •  Michael Caine "
              "dies at 93  •  Oxford Word of the Year: \u201cslopaganda\u201d  •  "
              "India–NZ Test drawn  •  Estonia shuts border with Russia")
    y = 910
    for line in wrap(d, ticker, F_TICKER, CW - 24):
        d.text((M + 12, y), line, font=F_TICKER, fill=TICKER_FG)
        y += 24

    # ---------- Footer ----------
    foot = "Reported 3 December 2026  ·  Sources: Reuters, BBC, AP, UN News, The Times"
    d.text(((W - d.textlength(foot, font=F_FOOT)) / 2, 990),
           foot, font=F_FOOT, fill=GREY)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

    # Also write the base64 text copy the entry program decodes at grade
    # time. The repository stays 100% UTF-8 text, so it can be pushed
    # through the GitHub connector (which cannot carry binary blobs).
    import base64
    b64_path = os.path.join(ROOT, "assets", "entry.png.b64")
    with open(OUT, "rb") as fh:
        raw = fh.read()
    with open(b64_path, "w", encoding="ascii") as fh:
        fh.write(base64.encodebytes(raw).decode("ascii"))
    print("wrote", b64_path, os.path.getsize(b64_path), "bytes")


if __name__ == "__main__":
    main()
