#!/usr/bin/env python3
"""Draw the 5 December 2026 front page: THE WORLD IN ONE DAY.

Deterministic: fixed palette, fixed geometry, fixed fonts, no network,
no timestamps, no randomness. Output is entry.png, 1024x1024.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (31, 58, 95)
GOLD = (176, 141, 60)
GREY = (90, 88, 82)
LIGHT = (233, 228, 214)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, f, color, max_w, leading):
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y


def rule(d, x0, x1, y, color=INK, width=2):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


def draw_jet(d, x0, y0, x1, y1):
    """F-16 over the sea at dusk."""
    d.rectangle([x0, y0, x1, y1], fill=(214, 176, 128))
    d.rectangle([x0, y0, x1, y0 + (y1 - y0) // 2], fill=(246, 205, 140))
    d.ellipse([x1 - 78, y0 + 14, x1 - 38, y0 + 54], fill=(250, 238, 200))
    sea_y = y0 + (y1 - y0) * 2 // 3
    d.rectangle([x0, sea_y, x1, y1], fill=(38, 84, 122))
    for i in range(5):
        wy = sea_y + 12 + i * 14
        d.arc([x0 + 8, wy - 8, x0 + 70, wy + 8], 180, 360, fill=(150, 200, 225), width=3)
        d.arc([x0 + 150, wy - 6, x0 + 230, wy + 6], 180, 360, fill=(150, 200, 225), width=3)
        d.arc([x0 + 300, wy - 8, x0 + 370, wy + 8], 180, 360, fill=(150, 200, 225), width=3)
    cx, cy = (x0 + x1) // 2, y0 + 62
    d.polygon([(cx - 95, cy + 8), (cx - 30, cy - 4), (cx + 55, cy - 16),
               (cx + 95, cy - 2), (cx + 55, cy + 6), (cx - 20, cy + 16)],
              fill=(52, 52, 58))
    d.polygon([(cx - 78, cy - 24), (cx - 48, cy - 4), (cx - 64, cy - 2)],
              fill=(52, 52, 58))
    d.polygon([(cx - 40, cy + 14), (cx - 28, cy + 34), (cx - 14, cy + 14)],
              fill=(52, 52, 58))
    bx, by = x0 + 300, y1 - 34
    d.polygon([(bx, by), (bx + 84, by), (bx + 72, by + 18), (bx + 12, by + 18)],
              fill=(240, 240, 235))
    d.rectangle([bx + 34, by - 14, bx + 50, by], fill=(200, 60, 50))


def draw_asteroid(d, x0, y0, x1, y1):
    """Tianwen-2 sampling an asteroid."""
    d.rectangle([x0, y0, x1, y1], fill=(16, 20, 38))
    for sx, sy, r in [(x0 + 30, y0 + 22, 2), (x0 + 90, y0 + 48, 1), (x0 + 150, y0 + 16, 2),
                      (x0 + 210, y0 + 40, 1), (x0 + 260, y0 + 18, 2), (x0 + 330, y0 + 52, 1),
                      (x0 + 380, y0 + 26, 2), (x0 + 420, y0 + 60, 1), (x0 + 60, y0 + 70, 1),
                      (x0 + 300, y0 + 70, 2)]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    cx, cy = x0 + 150, y0 + 88
    d.ellipse([cx - 88, cy - 48, cx + 88, cy + 48], fill=(168, 152, 128))
    for ox, oy, r in [(-48, -14, 14), (18, 12, 18), (52, -22, 10), (-8, 26, 9), (62, 18, 7)]:
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r], fill=(128, 112, 90))
    px, py = x0 + 330, y0 + 42
    d.rectangle([px - 8, py - 8, px + 8, py + 8], fill=(220, 220, 220))
    d.rectangle([px - 34, py - 4, px - 10, py + 4], fill=(80, 140, 220))
    d.rectangle([px + 10, py - 4, px + 34, py + 4], fill=(80, 140, 220))
    d.line([(px - 4, py + 8), (cx + 40, cy - 30)], fill=(255, 255, 255), width=2)
    d.ellipse([cx + 34, cy - 36, cx + 46, cy - 24], fill=(255, 220, 120))


def draw_chip(d, x0, y0, x1, y1):
    """A chip and a falling market line."""
    d.rectangle([x0, y0, x1, y1], fill=(24, 32, 48))
    cx, cy = (x0 + x1) // 2 - 60, (y0 + y1) // 2
    for i in range(5):
        d.line([(cx - 52, cy - 40 + i * 20), (cx - 66, cy - 40 + i * 20)], fill=(190, 190, 190), width=3)
        d.line([(cx + 52, cy - 40 + i * 20), (cx + 66, cy - 40 + i * 20)], fill=(190, 190, 190), width=3)
    d.rectangle([cx - 52, cy - 52, cx + 52, cy + 52], fill=(52, 66, 92), outline=(150, 160, 180), width=2)
    d.rectangle([cx - 30, cy - 30, cx + 30, cy + 30], fill=(24, 32, 48), outline=(150, 160, 180), width=2)
    d.text((cx - 22, cy - 12), "AI", font=font(SANS_B, 24), fill=(220, 220, 220))
    pts = [(x0 + 300, y0 + 30), (x0 + 330, y0 + 52), (x0 + 360, y0 + 44),
           (x0 + 390, y0 + 78), (x0 + 420, y0 + 96)]
    d.line(pts, fill=(220, 60, 60), width=5)
    d.polygon([(x0 + 420, y0 + 96), (x0 + 404, y0 + 92), (x0 + 416, y0 + 112)], fill=(220, 60, 60))


def draw_kyiv(d, x0, y0, x1, y1):
    """City skyline under a blast of light."""
    d.rectangle([x0, y0, x1, y1], fill=(70, 84, 110))
    d.rectangle([x0, y0, x1, y0 + 46], fill=(52, 62, 88))
    bx, by = (x0 + x1) // 2, y0 + 30
    for ang in range(0, 360, 30):
        r1, r2 = 26, 62
        a = math.radians(ang)
        d.line([(bx, by), (bx + r2 * math.cos(a), by + r2 * math.sin(a))],
               fill=(250, 190, 80), width=5)
    d.ellipse([bx - 24, by - 24, bx + 24, by + 24], fill=(250, 210, 110))
    base = y1 - 8
    for wx, ww, wh in [(x0 + 12, 52, 58), (x0 + 76, 40, 84), (x0 + 128, 58, 66),
                       (x0 + 198, 44, 92), (x0 + 254, 52, 70), (x0 + 318, 46, 80),
                       (x0 + 376, 54, 60)]:
        d.rectangle([wx, base - wh, wx + ww, base], fill=(30, 34, 48))
        for wy in range(base - wh + 10, base - 8, 18):
            for wxx in range(wx + 8, wx + ww - 6, 14):
                d.rectangle([wxx, wy, wxx + 5, wy + 7], fill=(250, 210, 110))
    d.ellipse([(x0 + x1) // 2 - 16, base - 108, (x0 + x1) // 2 + 16, base - 76],
              fill=(30, 34, 48))


def draw_ballot(d, x0, y0, x1, y1):
    """A ballot box and a raised hand of voters."""
    d.rectangle([x0, y0, x1, y1], fill=(232, 222, 196))
    bx, by = x0 + 120, y0 + 78
    d.rectangle([bx, by, bx + 190, by + 62], fill=(31, 58, 95))
    d.rectangle([bx - 12, by - 16, bx + 202, by + 6], fill=(31, 58, 95))
    d.rectangle([bx + 70, by - 12, bx + 120, by - 4], fill=(232, 222, 196))
    d.polygon([(bx + 150, by - 44), (bx + 176, by - 44), (bx + 168, by - 8),
               (bx + 142, by - 8)], fill=(255, 255, 255), outline=(26, 26, 26))
    d.line([(bx + 152, by - 30), (bx + 160, by - 20), (bx + 172, by - 40)],
           fill=(34, 139, 34), width=4)
    for hx in (x0 + 30, x0 + 340, x0 + 390):
        d.ellipse([hx, y0 + 96, hx + 26, y0 + 122], fill=(196, 150, 110))
        d.rectangle([hx + 4, y0 + 120, hx + 22, y1 - 8], fill=(196, 150, 110))


def paste_art(img, art_fn, x0, y0, x1, y1):
    """Draw art on a fixed 128px-tall canvas, then scale to the panel."""
    w = x1 - x0
    tmp = Image.new("RGB", (w, 128), PAPER)
    td = ImageDraw.Draw(tmp)
    art_fn(td, 0, 0, w, 128)
    img.paste(tmp.resize((w, y1 - y0), Image.LANCZOS), (x0, y0))


def story_panel(img, d, x0, y0, x1, kicker, headline, body, art):
    """One story: art 88px, kicker, two-line headline, two-line body."""
    paste_art(img, art, x0, y0, x1, y0 + 88)
    y = y0 + 96
    d.text((x0, y), kicker, font=font(SANS_B, 17), fill=RED)
    y += 26
    y = text_block(d, x0, y, headline, font(SERIF_B, 26), INK, x1 - x0, 32)
    y += 6
    text_block(d, x0, y, body, font(SANS, 17), GREY, x1 - x0, 21)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36

    # Masthead
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 62)
    d.text(((W - d.textlength(title, font=tf)) / 2, 22), title, font=tf, fill=INK)
    rule(d, mx, W - mx, 100, INK, 3)
    sub = "S A T U R D A Y   5   D E C E M B E R   2 0 2 6"
    sf = font(SANS_B, 28)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 112), sub, font=sf, fill=RED)
    rule(d, mx, W - mx, 152, INK, 3)

    # Lead story: F-16
    y = 164
    d.text((mx, y), "MIDDLE EAST", font=font(SANS_B, 18), fill=RED)
    y += 28
    y = text_block(d, mx, y,
                   "US F-16 goes down near the Strait of Hormuz; pilot rescued",
                   font(SERIF_B, 36), INK, W - 2 * mx, 44)
    y += 10
    img_y0, img_y1 = y, y + 120
    paste_art(img, draw_jet, mx, img_y0, 470, img_y1)
    body = ("A United States fighter jet went down near Iran, close to the "
            "Strait of Hormuz. The pilot was rescued with the help of a "
            "drone boat, reports said. It was not clear what brought the "
            "jet down, as tensions with Tehran stayed high.")
    text_block(d, 492, img_y0, body, font(SANS, 20), INK, W - mx - 492, 28)
    rule(d, mx, W - mx, 424, INK, 2)

    # Row 2: science and markets
    story_panel(img, d, mx, 436, 492, "SPACE  ·  SCIENCE",
                "China's Tianwen-2 samples its first asteroid",
                "Tianwen-2 sampled the near-Earth asteroid Kamo'oalewa. "
                "Samples return to Earth in 2027.", draw_asteroid)
    story_panel(img, d, 532, 436, W - mx, "TECHNOLOGY  ·  MARKETS",
                "Nvidia misses its SEC filing deadline amid an inquiry",
                "The chip maker cited weak controls as an inquiry involving "
                "chief Jensen Huang continued.",
                draw_chip)
    rule(d, mx, W - mx, 682, INK, 2)

    # Row 3: war and Africa
    story_panel(img, d, mx, 694, 492, "EUROPE  ·  WAR",
                "Russian strikes kill at least 12 in Ukraine",
                "Missiles and drones hit Kyiv and a dam across the Dnipro "
                "river, Ukrainian officials said.", draw_kyiv)
    story_panel(img, d, 532, 694, W - mx, "AFRICA  ·  POLITICS",
                "Gambia votes as Barrow seeks a third term",
                "Voters went to the polls after job protests pushed many "
                "to risk small-boat crossings.",
                draw_ballot)
    rule(d, mx, W - mx, 940, INK, 2)

    # Also today strip
    d.text((mx, 952), "ALSO TODAY", font=font(SANS_B, 16), fill=RED)
    strip = ("Ex-Trump adviser John Bolton is sentenced to six months in prison.   "
             "Trump names UN ambassador Mike Waltz as White House press secretary.   "
             "Bitcoin falls 13.8% to $41,399.   "
             "England, Ireland and Iceland reach the 2027 Women's World Cup.")
    text_block(d, 170, 950, strip, font(SANS, 16), INK, W - mx - 170, 20)
    return img


if __name__ == "__main__":
    img = build()
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)
