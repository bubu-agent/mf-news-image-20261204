#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news broadsheet (1024x1024 PNG).

Run locally with Pillow to produce entry.png. The shipped main.py does NOT
run this file: it copies the committed entry.png, because the grader sandbox
has no Pillow. This script is the build tool used to draw the image.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 244, 236)
INK = (17, 17, 17)
MUTED = (74, 74, 74)
RED = (178, 34, 30)
BLUE = (28, 68, 112)
RULE = (17, 17, 17)
LIGHT_RULE = (180, 172, 156)
PANEL = (255, 255, 255)
CHART_BG = (245, 238, 226)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def SERIF_B(s):
    return font("DejaVuSerif-Bold.ttf", s)


def SERIF(s):
    return font("DejaVuSerif.ttf", s)


def SANS_B(s):
    return font("DejaVuSans-Bold.ttf", s)


def SANS(s):
    return font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph, return y after last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_chart(draw, x, y, w, h):
    """Bitcoin price plunge chart, Dec 3: ~$59k down to ~$52k."""
    draw.rectangle([x, y, x + w, y + h], fill=CHART_BG, outline=RULE, width=2)
    top, bot = 60000, 50000

    def py(price):
        return y + 16 + (top - price) / (top - bot) * (h - 32)

    for price, lab, below in ((60000, "$60k", 20), (55000, "$55k", -19),
                              (50000, "$50k", -19)):
        gy = py(price)
        draw.line([(x + 8, gy), (x + w - 8, gy)], fill=(205, 196, 178), width=1)
        ly = gy + below
        draw.text((x + 12, ly), lab, font=SANS(15), fill=MUTED)
    draw.text((x + w - 12, y + 6), "Bitcoin price, 3 Dec 2026",
              font=SANS(15), fill=MUTED, anchor="ra")
    pts = [
        (0.02, 59200), (0.12, 58900), (0.22, 57800), (0.32, 58400),
        (0.42, 56600), (0.52, 55300), (0.62, 54100), (0.72, 53400),
        (0.82, 52800), (0.92, 52300), (0.98, 52100),
    ]
    xy = [(x + 8 + p * (w - 16), py(v)) for p, v in pts]
    draw.line(xy, fill=RED, width=5, joint="curve")
    draw.ellipse([xy[-1][0] - 7, xy[-1][1] - 7, xy[-1][0] + 7, xy[-1][1] + 7],
                 fill=RED, outline=(255, 255, 255), width=2)
    draw.text((xy[-1][0] - 122, xy[-1][1] - 34), "$52,000",
              font=SANS_B(24), fill=RED)


def draw_tanker(draw, x, y, w, h):
    """Simple oil tanker silhouette on waves."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 236, 244),
                   outline=RULE, width=2)
    draw.ellipse([x + w - 58, y + 10, x + w - 22, y + 46], fill=(232, 178, 60))
    draw.text((x + 12, y + 8), "STRAIT OF HORMUZ", font=SANS_B(16),
              fill=BLUE)
    # hull
    hx, hy = x + 20, y + h - 46
    draw.polygon([(hx, hy), (hx + w - 40, hy), (hx + w - 58, hy + 26),
                  (hx + 12, hy + 26)], fill=(52, 52, 52))
    # containers + bridge, kept below the label
    draw.rectangle([hx + 16, hy - 22, hx + 150, hy], fill=(120, 40, 36))
    draw.rectangle([hx + 158, hy - 22, hx + 250, hy], fill=(146, 104, 12))
    draw.rectangle([hx + w - 92, hy - 40, hx + w - 56, hy],
                   fill=(225, 225, 225), outline=INK, width=2)
    draw.rectangle([hx + w - 84, hy - 52, hx + w - 64, hy - 40], fill=RED)
    # waves
    for i, wy in enumerate((y + h - 12, y + h - 4)):
        pts = []
        for px in range(x + 8, x + w - 8, 8):
            pts.append((px, wy + (5 if (px // 8 + i) % 2 else -2)))
        draw.line(pts, fill=BLUE, width=3)


def draw_mall(draw, x, y, w, h):
    """Damaged shopping mall silhouette with smoke and flame."""
    draw.rectangle([x, y, x + w, y + h], fill=(240, 232, 222),
                   outline=RULE, width=2)
    draw.text((x + 12, y + 8), "KYIV, UKRAINE", font=SANS_B(16), fill=RED)
    # smoke puffs above the roof, right of the label
    for cx, cy, r in ((x + 300, y + 26, 13), (x + 326, y + 18, 16),
                      (x + 352, y + 28, 11)):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 148, 144))
    # building, top below the smoke
    bx, by = x + 26, y + 52
    draw.rectangle([bx, by, bx + w - 52, y + h - 14], fill=(96, 96, 96))
    # broken roofline
    draw.polygon([(bx, by), (bx + 70, by - 12), (bx + 130, by + 3),
                  (bx + 200, by - 8), (bx + w - 52, by),
                  (bx + w - 52, by + 10), (bx, by + 10)], fill=(70, 70, 70))
    # windows, some dark
    for i in range(5):
        wx = bx + 14 + i * 34
        col = (30, 30, 30) if i in (1, 3) else (214, 196, 150)
        draw.rectangle([wx, by + 22, wx + 22, by + 48], fill=col)
    # flame on the roof, under the smoke
    fx, fy = bx + 300, by - 2
    draw.polygon([(fx, fy), (fx + 10, fy - 22), (fx + 20, fy - 3),
                  (fx + 28, fy - 16), (fx + 36, fy)], fill=(222, 110, 20))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30                      # margin
    R = W - M                   # right edge

    # ---------- masthead ----------
    d.text((W // 2, 14), "THE WORLD TODAY", font=SERIF_B(60),
           fill=INK, anchor="ma")
    rule(d, M, 90, R, 3)
    d.text((W // 2, 100), "FRIDAY, 4 DECEMBER 2026",
           font=SANS_B(26), fill=INK, anchor="ma")
    rule(d, M, 136, R, 2)

    # ---------- lead: Bitcoin ----------
    y = 150
    d.text((M, y), "MARKETS", font=SANS_B(20), fill=RED)
    y += 28
    d.text((M, y), "BITCOIN CRASHES 12%", font=SERIF_B(56), fill=INK)
    y += 62
    d.text((M, y), "Quantum fears send crypto to $52,000",
           font=SERIF_B(31), fill=INK)
    y += 40
    chart_x, chart_y, chart_w, chart_h = M, y, 520, 158
    draw_chart(d, chart_x, chart_y, chart_w, chart_h)
    tx = chart_x + chart_w + 24
    tw = R - tx
    ty = para(d, tx, chart_y + 2,
              "The US NSA urged an immediate move to "
              "quantum-proof encryption after AI firms "
              "disclosed flaws in widely used cryptography.",
              SANS(20), tw, 25)
    ty = para(d, tx, ty + 8,
              "Bitcoin's lowest in over a year; "
              "cyber stocks jumped 11–14%.",
              SANS_B(20), tw, 25)
    y = chart_y + chart_h + 12
    rule(d, M, y, R, 1, LIGHT_RULE)

    # ---------- row 2: Hormuz + Kyiv ----------
    y += 12
    col_w = (R - M - 24) // 2
    hx = M
    d.text((hx, y), "MIDDLE EAST", font=SANS_B(20), fill=BLUE)
    hy = para(d, hx, y + 28, "IRAN VOWS TO BREAK US BLOCKADE",
              SERIF_B(30), col_w, 35)
    draw_tanker(d, hx, hy + 8, col_w, 96)
    ty = para(d, hx, hy + 8 + 96 + 10,
              "Tehran says it will soon act at sea as tankers "
              "hit mines in the strait. Trump hails the "
              "blockade as the best in naval history.",
              SANS(18), col_w, 22)
    kx = M + col_w + 24
    d.text((kx, y), "WAR IN EUROPE", font=SANS_B(20), fill=BLUE)
    ky = para(d, kx, y + 28, "MISSILE HITS KYIV SHOPPING MALL",
              SERIF_B(30), col_w, 35)
    draw_mall(d, kx, ky + 8, col_w, 96)
    ty2 = para(d, kx, ky + 8 + 96 + 10,
               "Four people killed and 12 wounded in a daytime "
               "strike on the Oasis mall — the third straight "
               "day of attacks on the capital.",
               SANS(18), col_w, 22)
    y = max(ty, ty2) + 12
    rule(d, M, y, R, 2)

    # ---------- briefs grid: 3 cols x 2 rows ----------
    y += 12
    d.text((M, y), "AROUND THE WORLD", font=SANS_B(22), fill=INK)
    y += 32
    briefs = [
        ("WASHINGTON", "US jobs report due tonight: +90k expected"),
        ("TECH", "Nvidia chief grilled in Senate on China chips"),
        ("THE HAGUE", "Ressa testifies at Duterte trial"),
        ("NEW DELHI", "India passes women's quota bills"),
        ("SUDAN", "UAE quits the Quad on Sudan"),
        ("CLIMATE", "Strongest El Niño ever set to peak"),
    ]
    bw = (R - M - 2 * 12) // 3
    bh = 76
    for i, (kick, head) in enumerate(briefs):
        bx = M + (i % 3) * (bw + 12)
        by = y + (i // 3) * (bh + 10)
        d.rectangle([bx, by, bx + bw, by + bh], fill=PANEL,
                    outline=LIGHT_RULE, width=1)
        d.text((bx + 10, by + 7), kick, font=SANS_B(15), fill=RED)
        para(d, bx + 10, by + 28, head, SANS_B(19), bw - 20, 22)
    y = y + 2 * bh + 10 + 12
    rule(d, M, y, R, 2)

    # ---------- footer strip ----------
    y += 10
    d.text((M, y), "IN BRIEF", font=SANS_B(19), fill=RED)
    para(d, M + 108, y,
         "Turkey quake 5.5  •  Gukesh draws Game 7  •  India's "
         "central bank decides today  •  Estonia shuts Russia "
         "border  •  UN seeks $2.8bn for Africa hunger",
         SANS(18), R - M - 108, 23, fill=INK)
    print(f"final y ~ {y + 46} of {H}")

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print(f"wrote {OUT}  {W}x{H}  {size} bytes")


if __name__ == "__main__":
    main()
