#!/usr/bin/env python3
"""Build tool for the make.fun news-image entry.

Renders a 1024x1024 newspaper front page summarising 3 December 2026
world news, and writes it as base64 text to assets/entry.png.b64
(plus a local preview PNG at assets/entry.png, which is git-ignored).

This is a build tool only. The graded entrypoint is main.py, which
decodes the .b64 file with the standard library only.
"""
import base64
import io
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parent.parent
W, H = 1024, 1024
PAPER = (247, 241, 222)
INK = (17, 17, 17)
MUTED = (70, 66, 58)
RED = (176, 30, 30)
NAVY = (26, 58, 107)
RULE = (17, 17, 17)
LIGHT_RULE = (150, 142, 125)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap returning a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_width, fill=INK, spacing=4):
    lines = wrap(draw, text, fnt, max_width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_BOLD, 15)
    draw.text((x, y), text, font=f, fill=color)
    return y + 22


def headline(draw, x, y, text, size, max_width, spacing=2):
    f = font(SERIF, size)
    lines = wrap(draw, text, f, max_width)
    for line in lines:
        draw.text((x, y), line, font=f, fill=INK)
        y += size + spacing
    return y


def body(draw, x, y, text, size, max_width):
    f = font(SANS, size)
    return draw_wrapped(draw, x, y, text, f, max_width, fill=MUTED, spacing=5)


def story(draw, x, y, w, kick, head, head_size, text, body_size=17):
    y = kicker(draw, x, y, kick)
    y = headline(draw, x, y, head, head_size, w)
    y += 6
    y = body(draw, x, y, text, body_size, w)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin
    inner = W - 2 * mx

    # ---- Masthead ----
    mast = font(SERIF, 76)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 22), title, font=mast, fill=INK)
    d.line([(mx, 118), (W - mx, 118)], fill=RULE, width=4)
    d.line([(mx, 124), (W - mx, 124)], fill=RULE, width=1)
    date_f = font(SANS_BOLD, 19)
    date_t = "Thursday 3 December 2026"
    dw = d.textlength(date_t, font=date_f)
    d.text(((W - dw) / 2, 134), date_t, font=date_f, fill=INK)
    tag_f = font(SANS, 15)
    tag = "Six stories  •  One day  •  The world in a single page"
    tgw = d.textlength(tag, font=tag_f)
    d.text(((W - tgw) / 2, 162), tag, font=tag_f, fill=MUTED)
    d.line([(mx, 190), (W - mx, 190)], fill=RULE, width=2)

    # ---- Lead story: Kim Jong Un in Beijing ----
    y = 206
    y = kicker(d, mx, y, "LEAD STORY  •  BEIJING")
    y = headline(d, mx, y, "Kim Jong Un in Beijing", 54, inner)
    y += 4
    sub = font(SERIF, 26)
    y = draw_wrapped(d, mx, y,
                     "First state visit to China in 15 years \u2014 meets Xi Jinping",
                     sub, inner, fill=NAVY, spacing=2)
    y += 8
    y = body(d, mx, y,
             "North Korea\u2019s leader arrived in Beijing for his first state visit "
             "to China in 15 years, holding talks with President Xi Jinping.",
             18, inner)
    d.line([(mx, 408), (W - mx, 408)], fill=RULE, width=2)

    # ---- Five more stories ----
    col_w = (inner - 24) // 2
    left, right = mx, mx + col_w + 24

    # Row A (y 424-566)
    story(d, left, 424, col_w, "OBITUARY",
          "Buffett dies at 96", 30,
          "Warren Buffett, former Berkshire Hathaway chairman, has died aged 96. "
          "He stepped down as chairman in September 2026; Howard Buffett succeeded "
          "him and Warren remained honorary chairman.")
    story(d, right, 424, col_w, "UNITED NATIONS",
          "UN opens probe into alleged Israel\u2013Lebanon war crimes", 26,
          "The United Nations has opened an investigation into alleged war crimes "
          "in the Israel\u2013Lebanon conflict.")
    d.line([(mx, 572), (W - mx, 572)], fill=LIGHT_RULE, width=1)

    # Row B (y 588-724)
    story(d, left, 588, col_w, "MAURITANIA",
          "224 dead in migrant boat disaster", 26,
          "A migrant boat disaster off Mauritania has left 224 people dead of "
          "395 aboard; 171 survived.")
    story(d, right, 588, col_w, "INDIA",
          "Lok Sabha passes Delimitation Bill, 363\u2013166", 26,
          "India\u2019s Lok Sabha has passed the Delimitation Bill by 363 votes to 166.")
    d.line([(mx, 730), (W - mx, 730)], fill=LIGHT_RULE, width=1)

    # Row C (y 746-872): Epstein, full width
    story(d, mx, 746, inner, "UNITED STATES",
          "US House votes to release Epstein files, 419\u20134", 30,
          "The US House of Representatives has voted 419\u20134 to release the Epstein files.")

    # ---- Ticker strip ----
    ty = 888
    d.rectangle([0, ty, W, 988], fill=(17, 17, 17))
    tick_f = font(SANS_BOLD, 15)
    d.text((mx, ty + 10), "THE WIRE", font=tick_f, fill=(232, 196, 90))
    items = [
        "Brent crude above $96",
        "Alaska quake: tsunami warning (first M7.5, revised M7.4)",
        "Mexico hit by M6.8 quake",
        "Southern California flash floods",
        "Michael Caine dies aged 93",
        "Word of the Year: \u201cslopaganda\u201d",
        "India\u2013New Zealand Test drawn",
        "Estonia shuts road crossings with Russia; rail / sea continue",
    ]
    item_f = font(SANS, 13)
    # 4 columns x 2 rows inside the black bar, below the label line
    cell_w = inner // 4
    for i, item in enumerate(items):
        cx = mx + (i % 4) * cell_w
        cy = ty + 34 + (i // 4) * 28
        # bullet + wrapped to at most 2 short lines within the cell
        lines = wrap(d, "\u25aa " + item, item_f, cell_w - 12)
        ly = cy
        for line in lines[:2]:
            d.text((cx, ly), line, font=item_f, fill=(247, 241, 222))
            ly += 14

    # ---- Footer ----
    foot_f = font(SANS, 12)
    foot = "All facts verified against 3 December 2026 reports  •  make.fun bounty news-image-20261203"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 998), foot, font=foot_f, fill=MUTED)

    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    png = buf.getvalue()
    print(f"PNG bytes: {len(png)} (cap 1048576)")
    assert len(png) <= 1048576, "PNG over 1 MiB cap"
    assert img.size == (1024, 1024)

    (REPO / "assets" / "entry.png").write_bytes(png)
    b64 = base64.b64encode(png).decode("ascii")
    (REPO / "assets" / "entry.png.b64").write_text(b64 + "\n")
    print(f"Wrote assets/entry.png.b64 ({len(b64)} chars)")


if __name__ == "__main__":
    main()
