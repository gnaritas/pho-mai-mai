#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Phở Mãi Mãi demo host (t_fa72596f, 2026-12-01).
Lane painter pattern (awe-so-sweet lineage): hard text column (measured lines end
<= TEXT_RIGHT), art geometry >= ART_LEFT, asserted before save."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 742
ART_LEFT = 780
fails = []

BASE_HI = (46, 34, 24)
BASE_LO = (15, 11, 9)
CREAM = (243, 234, 217)
AMBER = (232, 178, 95)
CHILI = (217, 142, 50)
CHILI_LO = (140, 63, 26)
MUTED = (201, 187, 164)
HERB = (138, 160, 107)

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Avenir Next Heavy.ttc" if bold else "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=(2 if bold else 0) if "Avenir" in cand else 0)
            except Exception:
                continue
    return ImageFont.load_default()

def SERIF(size):
    # Vietnamese diacritics required: Times New Roman carries Latin Extended
    # Additional (ơ, ả, ã); Didot was dropped from the chain for glyph coverage.
    for cand in (
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf" if size >= 40 else "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
        "/System/Library/Fonts/Times.ttc",
    ):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    r = int(BASE_HI[0] + (BASE_LO[0] - BASE_HI[0]) * t)
    g = int(BASE_HI[1] + (BASE_LO[1] - BASE_HI[1]) * t)
    b = int(BASE_HI[2] + (BASE_LO[2] - BASE_HI[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# chili rules top + bottom
d.rectangle([0, 0, W, 10], fill=CHILI)
d.rectangle([0, H - 10, W, H], fill=CHILI)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=font) <= maxw:
            cur = trial
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

X0 = 64
y = 64
k = F(21, True)
kick = "NOW OPEN  \u00b7  WEST VALLEY CITY, UTAH"
if X0 + d.textlength(kick, font=k) > TEXT_RIGHT: fails.append("kick too wide")
d.text((X0, y), kick, font=k, fill=CHILI)
y += 46

h1 = SERIF(60)
NAME = "Ph\u1edf M\u00e3i M\u00e3i"  # Phở Mãi Mãi
w_ = d.textlength(NAME, font=h1)
if X0 + w_ > TEXT_RIGHT: fails.append(f"h1 line too wide: {NAME!r} ends {X0+w_:.0f} > {TEXT_RIGHT}")
d.text((X0, y), NAME, font=h1, fill=CREAM)
y += 76

h2 = SERIF(34)
for ln in ["Pho, cooked the northern way."]:
    w_ = d.textlength(ln, font=h2)
    if X0 + w_ > TEXT_RIGHT: fails.append(f"h2 line too wide: {ln!r}")
    d.text((X0, y), ln, font=h2, fill=AMBER)
    y += 48

sub = F(22)
y += 2
for ln in wrap("A new pho-focused Vietnamese kitchen on 35th South. The specialty of the house is pho — savory, simple, rustic, with a deeply beefy broth. Everything house-made.", sub, TEXT_RIGHT - X0):
    w_ = d.textlength(ln, font=sub)
    if X0 + w_ > TEXT_RIGHT: fails.append(f"sub line too wide: {ln!r}")
    d.text((X0, y), ln, font=sub, fill=MUTED)
    y += 32

strip = F(19, True)
sy = H - 76
for ln in ["1898 W 3500 S, STE 10  \u00b7  WEST VALLEY CITY, UT 84119",
           "(801) 739-3449  \u00b7  TAKEOUT  \u00b7  CONTACTLESS DELIVERY"]:
    w_ = d.textlength(ln, font=strip)
    if X0 + w_ > TEXT_RIGHT: fails.append(f"strip line too wide: {ln!r} ends {X0+w_:.0f}")
    d.text((X0, sy), ln, font=strip, fill=AMBER if "739" in ln else MUTED)
    sy += 28

# ---- art: overhead pho bowl, right column ----
cx, cy, R = 1000, 312, 168
if cx - R < ART_LEFT: fails.append(f"bowl left edge {cx-R} < ART_LEFT")
# shadow
d.ellipse([cx - R - 14, cy - R + 26, cx + R + 14, cy + R + 30], fill=(10, 7, 5))
# outer rim + broth
d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=CREAM, outline=CHILI, width=9)
r2 = 138
d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=(140, 63, 26), outline=(92, 40, 16), width=5)
# noodle arcs
def arc(x0, y0, x1, y1, box, stroke, wdt):
    d.line([(x0, y0)] + [( (x0+x1)/2 + 14, (y0+y1)/2 - 16 ), (x1, y1)], fill=stroke, width=wdt)
d.arc([cx - 118, cy - 46, cx - 12, cy + 30], start=200, end=340, fill=CREAM, width=7)
d.arc([cx - 70, cy - 10, cx + 80, cy + 74], start=180, end=330, fill=AMBER, width=6)
d.arc([cx + 10, cy - 60, cx + 118, cy + 18], start=210, end=345, fill=CREAM, width=6)
# meat discs
for (mx, my, mr) in [(-52, 52, 13), (60, 60, 12), (8, 88, 10)]:
    d.ellipse([cx + mx - mr, cy + my - mr, cx + mx + mr, cy + my + mr], fill=(107, 58, 32), outline=(92, 40, 16), width=3)
# herb dots
for (hx, hy, hr) in [(-84, -44, 7), (96, -48, 7), (-40, 90, 6), (55, 92, 6), (120, 28, 7), (-118, 20, 6)]:
    d.ellipse([cx + hx - hr, cy + hy - hr, cx + hx + hr, cy + hy + hr], fill=HERB)
# star anise center
for ang in range(0, 180, 22):
    import math
    a = math.radians(ang)
    px, py = cx + 44 * math.cos(a), cy - 30 + 44 * math.sin(a) * 0.35
    petal_w, petal_h = 11, 3.2
    d.ellipse([px - petal_w * abs(math.cos(a)) - 4, py - petal_h, px + petal_w * abs(math.cos(a)) + 4, py + petal_h], fill=(185, 119, 47), outline=(92, 40, 16), width=2)
    a2 = a + math.radians(90)
    px2, py2 = cx + 44 * math.cos(a2), cy - 30 + 44 * math.sin(a2) * 0.35
    d.ellipse([px2 - petal_w * abs(math.cos(a2)) - 4, py2 - petal_h, px2 + petal_w * abs(math.cos(a2)) + 4, py2 + petal_h], fill=(185, 119, 47), outline=(92, 40, 16), width=2)
d.ellipse([cx - 14, cy - 44, cx + 14, cy - 16], fill=(92, 40, 16))
# chopsticks upper-right across rim
d.line([(cx + 46, cy - R - 52), (cx + 176, cy - 12)], fill=(23, 18, 15), width=10)
d.line([(cx + 64, cy - R - 66), (cx + 190, cy - 26)], fill=(23, 18, 15), width=10)
# steam squiggles left of chopsticks
def squiggle(xb, yb, n):
    pts = [(xb, yb)]
    for i in range(n):
        pts.append((xb + 12 if i % 2 == 0 else xb - 12, yb - 22 * (i + 1)))
    d.line(pts, fill=AMBER, width=7, joint="curve")
squiggle(cx - 132, cy - R + 6, 4)
squiggle(cx - 168, cy - R + 26, 3)
img.save(OUT, "PNG")
if fails:
    print("OG FAILS:", fails); sys.exit(1)
print("og.png written", os.path.getsize(OUT), "bytes")
