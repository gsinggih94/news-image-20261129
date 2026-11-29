#!/usr/bin/env python3
"""Render entry.png for the news-image-20261129 bounty.

Draws a one-page newspaper front page summing up Sunday 29 November 2026,
from the day's reported news (Spain snap election, Taiwan local elections and
nuclear referendum, Kunar school blast, Strait of Hormuz tanker mines,
Trump urging Putin to halt action in Europe, SpaceX Starmind approval).

Run:  python3 tools/render_image.py   (writes entry.png, 1024x1024, < 1 MiB)
Only Pillow + DejaVu fonts are needed at build time; the entry itself
(main.py) only copies the finished PNG, so the grader needs no Pillow.
"""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (24, 24, 28)
NAVY = (18, 42, 84)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (90, 90, 96)
LINE = (180, 175, 160)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, width, fill=INK, spacing=4):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def panel(draw, box, accent):
    """A story panel: white card, accent top bar, thin border."""
    x0, y0, x1, y1 = box
    draw.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=LINE, width=2)
    draw.rectangle([x0, y0, x1, y0 + 10], fill=accent)


def badge(draw, cx, cy, r, fill, glyph):
    """Coloured circle badge with a simple drawn glyph (a letter)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    f = font(SANS_BOLD, int(r * 1.05))
    w = draw.textlength(glyph, font=f)
    draw.text((cx - w / 2, cy - r * 0.52), glyph, font=f, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=4)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([24, 24, W - 25, 168], fill=NAVY)
    title = font(SERIF, 58)
    d.text((512, 44), "THE WORLD IN ONE IMAGE", font=title, fill=(255, 255, 255),
           anchor="ma")
    sub = font(SANS_BOLD, 30)
    d.text((512, 116), "SUNDAY 29 NOVEMBER 2026", font=sub, fill=GOLD, anchor="ma")
    d.line([60, 158, W - 60, 158], fill=GOLD, width=2)
    d.text((512, 168), "", font=sub, fill=(255, 255, 255), anchor="ma")

    y = 186
    d.text((512, y), "THE DAY'S WORLD NEWS  •  SIX STORIES THAT DEFINED THE DAY",
           font=font(SANS_BOLD, 19), fill=GREY, anchor="ma")

    # ---- Lead story: Spain votes ---------------------------------------
    y0 = 222
    panel(d, (24, y0, W - 25, y0 + 168), RED)
    badge(d, 920, y0 + 84, 52, RED, "✓")
    d.text((48, y0 + 22), "SPAIN VOTES TODAY", font=font(SANS_BOLD, 36), fill=RED)
    draw_wrapped(
        d, (48, y0 + 70),
        "Snap election: 38.7m voters choose 350 Congress seats — 176 for "
        "a majority — after housing measures failed in parliament.",
        font(SANS, 22), 800, spacing=3)
    d.text((48, y0 + 140), "Polls open 09:00–20:00 CET  •  Conservatives lead in the polls",
           font=font(SANS_BOLD, 19), fill=GREY)

    # ---- Two-column stories --------------------------------------------
    col_w = 476
    xs = [24, 524]
    rows = [
        (404, [
            ("TAIWAN", NAVY, "KMT wins local elections",
             "The opposition KMT takes 11 of 22 mayor and county posts "
             "against 10 for the ruling DPP. Voters also back nuclear power: "
             "the referendum passes with 62% voting yes."),
            ("KUNAR, AFGHANISTAN", RED, "Blast beside a school kills 10",
             "An explosion at a mining-explosives depot beside a school in "
             "Asadabad kills 10 people and wounds 110 — most of them "
             "children, officials say."),
        ]),
        (640, [
            ("STRAIT OF HORMUZ", NAVY, "Tankers hit mines; strait shut",
             "Two more tankers explode after hitting mines near the Strait "
             "of Hormuz. Iran's army chief says the waterway stays closed "
             "until Tehran's conditions are met."),
            ("TRUMP  •  PUTIN", RED, "Trump: halt action in Europe",
             "President Trump says he urged President Putin, during talks in "
             "China last week, to pull back military action against "
             "territories across Europe."),
        ]),
    ]
    for y0, stories in rows:
        for x0, (kicker, accent, head, body) in zip(xs, stories):
            panel(d, (x0, y0, x0 + col_w, y0 + 218), accent)
            d.text((x0 + 20, y0 + 22), kicker, font=font(SANS_BOLD, 19), fill=accent)
            draw_wrapped(d, (x0 + 20, y0 + 52), head, font(SANS_BOLD, 27),
                         col_w - 40, spacing=2)
            draw_wrapped(d, (x0 + 20, y0 + 118), body, font(SANS, 20),
                         col_w - 40, spacing=3)

    # ---- Bottom strip: space + culture ----------------------------------
    y0 = 876
    panel(d, (24, y0, W - 25, y0 + 124), GOLD)
    d.text((48, y0 + 16), "ALSO TODAY", font=font(SANS_BOLD, 19), fill=(120, 90, 10))
    draw_wrapped(
        d, (48, y0 + 44),
        "SPACE: US regulator clears SpaceX plan for up to a million "
        "satellites for orbital AI data centres.  •  CULTURE: Macy's 100th "
        "Thanksgiving Parade marches a day late after a storm; Spain reach "
        "the Davis Cup final.",
        font(SANS, 20), 928, spacing=3)

    out = os.path.join(ROOT, "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}: {os.path.getsize(out)} bytes, {img.size[0]}x{img.size[1]}")


if __name__ == "__main__":
    main()
