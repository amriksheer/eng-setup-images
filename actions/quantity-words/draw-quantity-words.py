#!/usr/bin/env python3
"""Draws the twenty "Quantity words" and saves each as a 960 x 960 WebP with no words.

Laddoos are what you count, milk is what you pour: only the amount changes from tile to tile.
Run: python3 draw-quantity-words.py        the grid GIF: python3 ../build-grid-gif.py quantity-words
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Quantity words"
COLS = 4
COLOURS = 64

COUNT, POUR, PIZZA = ("#D5EBD8", "#9CCBA6"), ("#D3E7F2", "#A3C6DC"), ("#FBE0C4", "#E8B888")
MILK, MILK2 = "#FFFDF6", "#E4DCC8"
R = 50


def pile(n, x, y, r=R):
    """Where n laddoos lie on a plate whose middle is x y: rows of four, three, two."""
    rows, out, left, wide = [], [], n, 4 if n > 3 else n
    while left > 0:
        k = min(left, max(1, wide))
        rows.append(k)
        left -= k
        wide -= 1
    for j, k in enumerate(rows):
        for i in range(k):
            out.append((x + (i - (k - 1) / 2) * 2 * r * .98, y - r * .8 - j * r * 1.66))
    return out


def hop(a, b, t, up=240):
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - 4 * up * t * (1 - t)


def sweets(pts, r=R):
    return "".join(laddoo(x, y, r) for x, y in pts)


def dish(x, y=740, w=210):
    return oval(x, y + 26, w * .8, 18, "#000000", 'fill-opacity=".10"') + oval(x, y + 12, w, w * .19, RED[1]) + oval(x, y, w, w * .19, PALE) + oval(x, y, w * .76, w * .13, "#EDE6D8")


def moves(total, go, p, x0=250, x1=710):
    """`go` of the `total` laddoos hop from the left plate to the right one, stay, and come back."""
    a, b = pile(total, x0, 730), pile(go, x1, 730)
    s = room(COUNT, 700) + dish(x0) + dish(x1)
    order = list(range(total))[::-1]
    for i in order[::-1]:
        k = total - 1 - i                                                     # the top ones leave first
        if k < go:
            d = .05 + .42 * k / max(1, go)
            t = ease((p - d) / .16) if p < .85 else 1 - ease((p - .85 - .02 * (k % 3)) / .1)
            s += laddoo(*hop(a[i], b[k], t), R)
        else:
            s += laddoo(*a[i], R)
    return s


def all_(p, m):
    return moves(8, 8, p)


def most(p, m):
    return moves(8, 7, p)


def some(p, m):
    return moves(8, 3, p)


def none(p, m):
    look = 8 * sin(p)
    s = room(COUNT, 700) + who(FAIR, BLACK, "short", RED, (230, 700, 180, 640), (730, 700, 780, 640), y=330, z=1.8, sleeve="short", eyes=(1.1, 1.1), look=(look, 7), mouth=lips("frown", 1), angry=-1.2, brow=3)
    s += box(0, 740, 960, 220, 0, COUNT[1]) + dish(480, 740, 280)
    return s + "".join(oval(480 + x, 742 + y, 7, 4, "#D9A05B") for x, y in ((-60, 6), (30, -6), (80, 8)))


def few(p, m):
    s = room(COUNT, 700) + dish(480, 740, 330)
    for i, x in enumerate((330, 500, 640)):
        t = min(1, max(0, (p - .1 - .16 * i) / .14)) if p < .9 else 1 - ease((p - .9) / .1)
        s += laddoo(x, 690 - (1 - t * t) * 760, R + 4) if t > 0 else ""
    return s


def many(p, m):
    s = room(COUNT, 700) + dish(480, 740, 330)
    pts = [(480 + (i - (6 - j) / 2) * 92, 700 - 74 * j) for j in range(6) for i in range(7 - j)]
    n = len(pts)
    for k, (x, y) in enumerate(pts):
        d = .02 + .6 * k / n
        t = min(1, max(0, (p - d) / .1)) if p < .92 else 1 - ease((p - .92) / .08)
        if t > 0:
            s += laddoo(x, y - (1 - t * t) * 640, 48)
    return s


def pizza(k0, k1, x=0, y=0, n=8):
    """Slices k0 to k1 of a pizza cut in eight."""
    s = ""
    for k in range(k0, k1):
        a0, a1 = 2 * math.pi * k / n - math.pi / 2, 2 * math.pi * (k + 1) / n - math.pi / 2
        am = (a0 + a1) / 2
        dx, dy = x, y
        s += fill(f"M{dx:.0f} {dy:.0f} L{dx + 270 * math.cos(a0):.0f} {dy + 270 * math.sin(a0):.0f} A270 270 0 0 1 {dx + 270 * math.cos(a1):.0f} {dy + 270 * math.sin(a1):.0f} Z", "#C98439")
        s += fill(f"M{dx:.0f} {dy:.0f} L{dx + 232 * math.cos(a0):.0f} {dy + 232 * math.sin(a0):.0f} A232 232 0 0 1 {dx + 232 * math.cos(a1):.0f} {dy + 232 * math.sin(a1):.0f} Z", YELLOW[0])
        for r, d, c in ((170, .16, RED[0]), (110, -.1, RED[0]), (200, -.24, GREEN[0])):
            s += oval(dx + r * math.cos(am + d), dy + r * math.sin(am + d), 25 if c == RED[0] else 13, 25 if c == RED[0] else 11, c)
        s += line(f"M{dx:.0f} {dy:.0f} L{dx + 264 * math.cos(a0):.0f} {dy + 264 * math.sin(a0):.0f}", 6, "#C98439")
    return s


def half(p, m):
    t = key(p, (0, 0), (.15, 0), (.45, 1), (.85, 1), (1, 0))
    s = room(PIZZA, 1000) + oval(400, 484, 310, 310, STONE[1]) + oval(400, 478, 310, 310, PALE)
    s += shift(pizza(4, 8), 400, 478) + f'<path d="M400 208 A270 270 0 0 1 400 748 Z" fill="none" stroke="{STONE[1]}" stroke-width="7" stroke-dasharray="18 16"/>'
    return s + shift(pizza(0, 4), 400 + 420 * t, 478 - 30 * t)


def whole(p, m):
    s = room(PIZZA, 1000) + oval(480, 484, 310, 310, STONE[1]) + oval(480, 478, 310, 310, PALE)
    for k in range(8):
        d = .04 + .05 * k
        t = 1 - (ease((p - d) / .16) if p < .92 else 1 - ease((p - .92) / .08))
        a = 2 * math.pi * (k + .5) / 8 - math.pi / 2
        s += shift(pizza(k, k + 1), 480 + 520 * t * math.cos(a), 478 + 520 * t * math.sin(a))
    if .62 < p < .9:
        s += f'<circle cx="480" cy="478" r="296" fill="none" stroke="{GREEN[0]}" stroke-width="16"/>'
    return s


def both(p, m):
    up = abs(sin(p))
    s = room(COUNT, 1000)
    s += who(WHEAT, BLACK, "plaits", PURPLE, (210, 610 - 90 * up, 170, 800), (750, 610 - 90 * up, 790, 800), y=360, z=1.8, sleeve="short", mouth=lips("grin", 1), brow=5)
    for x in (210, 750):
        s += laddoo(x, 540 - 90 * up, 66) + oval(x - 20, 610 - 90 * up, 24, 22, WHEAT[0]) + oval(x + 20, 610 - 90 * up, 24, 22, WHEAT[0]) + (rays(x, 540 - 90 * up, 90, 126, (200, 235, 270, 305, 340), 13, PALE) if up > .6 else "")
    return s


KIDS = ((WHEAT, "short", RED), (FAIR, "plaits", PURPLE), (DARK, "short", NAVY), (BROWN, "plaits", GREEN))


def each(p, m):
    s = room(COUNT, 1000)
    for i, (skin, hair, cloth) in enumerate(KIDS):
        x = 130 + 233 * i
        t = min(1, max(0, (p - .06 - .15 * i) / .16)) if p < .92 else 1 - (p - .92) / .08
        s += who(skin, BLACK, hair, cloth, (x - 4, 720, x - 60, 760), (x + 20, 720, x + 74, 760), x=x, y=420, z=1.12, sleeve="short", palms=52, mouth=lips("grin", .8) if t > .95 else lips("flat"), look=(0, 6) if t > .95 else (0, -7))
        if t > 0:
            s += laddoo(x + 8, 676 - 640 * (1 - t * t), 46)
    return s


def another(p, m):
    t = min(1, max(0, (p - .34) / .22)) if p < .94 else 1 - (p - .94) / .06
    s = room(COUNT, 700) + dish(480, 740, 330) + laddoo(370, 676, 70)
    x, y = hop((960, 200), (590, 676), ease(t), 0)
    if t > 0:
        s += (dots([(x + 46 + 44 * k, y - 60 - 50 * k) for k in range(4)], PALE, 17) if t < 1 else "") + laddoo(x, y, 70)
    if t >= 1:
        s += ring(590, 676, 88, 12, GREEN[0]) + at(line("M-34 0 L34 0 M0 -34 L0 34", 20, GREEN[0]), 590, 500)
    return s


def double(p, m):
    t = key(p, (0, 0), (.25, 0), (.5, 1), (.88, 1), (1, 0))
    s = room(COUNT, 700) + dish(480, 740, 360)
    a = [(330, 690 - 92 * k) for k in range(3)]
    s += sweets([(x + 300 * t, y) for x, y in a], 54) + sweets(a, 54)
    if t > .95:
        s += line("M480 760 L480 380", 8, GREEN[1], 'stroke-dasharray="4 26"') + "".join(f'<rect x="{x - 76}" y="426" width="152" height="336" rx="40" fill="none" stroke="{GREEN[0]}" stroke-width="12"/>' for x in (330, 630))
    return s


# ---------- the milk ----------
def jar(level, x=480, y=760, w=170, h=470, c=MILK, extra="", over=False):
    """A tall glass jar that stands on y; level is how full it is."""
    s = oval(x, y + 14, w * .95, 18, "#000000", 'fill-opacity=".10"') + fill(f"M{x - w} {y - h} L{x + w} {y - h} L{x + w - 22} {y - 20} Q{x + w - 26} {y} {x + w - 50} {y} L{x - w + 50} {y} Q{x - w + 26} {y} {x - w + 22} {y - 20} Z", "#F1F8FB", 'fill-opacity=".75"')
    if level > 0:
        top = y - 14 - (h - 14) * level
        q = 22 * (1 - level)
        s += fill(f"M{x - w + 12 + q:.0f} {top:.0f} L{x + w - 12 - q:.0f} {top:.0f} L{x + w - 34} {y - 26} Q{x + w - 38} {y - 14} {x + w - 54} {y - 14} L{x - w + 54} {y - 14} Q{x - w + 38} {y - 14} {x - w + 34} {y - 26} Z", c) + oval(x, top, w - 13 - q, 14, MILK2)
    s += extra
    return s + line(f"M{x - w} {y - h} L{x - w + 22} {y - 20} Q{x - w + 26} {y} {x - w + 50} {y} L{x + w - 50} {y} Q{x + w - 26} {y} {x + w - 22} {y - 20} L{x + w} {y - h}", 12, "#7FA9C0")


def mark(y, x=480, w=230):
    return line(f"M{x - w} {y} L{x + w} {y}", 10, RED[0], 'stroke-dasharray="22 20"') + poly([(x - w - 10, y), (x - w - 52, y - 26), (x - w - 52, y + 26)], RED[0]) + poly([(x + w + 10, y), (x + w + 52, y - 26), (x + w + 52, y + 26)], RED[0])


def stream(x, y0, y1, w):
    return line(f"M{x} {y0} L{x} {y1:.0f}", w, MILK, BUTT)


def much(p, m):
    v = key(p, (0, .1), (.8, .9), (.92, .9), (1, .1))
    s = room(POUR, 740) + jar(v, w=220, h=500)
    return s + (stream(480, 60, 746 - 486 * v, 130) + line(f"M450 90 L450 {700 - 486 * v:.0f}", 10, MILK2) if p < .8 else "")


def little(p, m):
    v = key(p, (0, .02), (.6, .09), (1, .09))
    s = room(POUR, 740) + jar(v if p < .95 else .02, w=220, h=500)
    for k in range(3):
        t = (p - .04 - .16 * k) / .16
        if 0 < t < 1:
            s += drop(480, 60 + 640 * t * t, .9, MILK)
    return s


def more(p, m):
    v = key(p, (0, .3), (.15, .3), (.7, .8), (.9, .8), (1, .3))
    s = room(POUR, 740) + (stream(480, 60, 740 - 456 * v, 34) if .14 < p < .7 else "") + jar(v)
    return s + mark(746 - 456 * .3) + (arrow(820, 700, -90, 60 + 330 * (v - .3) / .5, 30, GREEN[0]) if v > .34 else "")


def less(p, m):
    v = key(p, (0, .8), (.15, .8), (.7, .3), (.9, .3), (1, .8))
    s = room(POUR, 740) + jar(v)
    s += line("M500 700 L590 170 Q600 120 650 110", 24, RED[0]) + line("M590 170 Q600 120 650 110", 24, RED[1])
    return s + mark(746 - 456 * .8) + (arrow(820, 390, 90, 60 + 230 * (.8 - v) / .5, 30, RED[0]) if v < .76 else "")


def enough(p, m):
    v = key(p, (0, .1), (.5, .72), (.92, .72), (1, .1))
    s = room(POUR, 740) + (stream(330, 60, 740 - 456 * v, 34) if p < .5 else "") + jar(v, x=330) + mark(746 - 456 * .72, 330, 200)
    t = key(p, (0, 0), (.44, 0), (.54, 1), (.9, 1), (1, 0))
    return s + at(palm(WHEAT, GREEN), 760, 560 + 520 * (1 - t), 1.25) + (tick(560, 230, .9) if .56 < p < .92 else "")


def too_much(p, m):
    v = key(p, (0, .6), (.25, 1), (.94, 1), (1, .6))
    s = room(POUR, 740)
    if p > .25:
        t = min(1, (p - .25) / .4)
        s += oval(480, 790, 150 + 280 * t, 20 + 40 * t, MILK)
    s += stream(480, 60, 740 - 456 * v, 54) + jar(v)
    if p > .25 and p < .94:
        s += "".join(line(f"M{480 + k * 150} 296 Q{480 + k * 196} 290 {480 + k * 186} 400 L{480 + k * 170} 790", 44, MILK) + line(f"M{480 + k * 178} {360 + 340 * (p * 3 % 1):.0f} l0 40", 9, MILK2) for k in (-1, 1)) + cross(790, 240, 1.0)
    return s


def full(p, m):
    v = key(p, (0, .4), (.5, .97), (.92, .97), (1, .4))
    s = room(POUR, 740) + (stream(480, 60, 740 - 456 * v, 40) if p < .5 else "") + jar(v)
    return s + (rays(480, 520, 250, 310, (180, 205, 335, 0), 18, PALE) + box(300, 262, 360, 40, 14, RED[0]) if .54 < p < .92 else "")


def empty(p, m):
    t = key(p, (0, 0), (.15, 0), (.4, 1), (.86, 1), (1, 0))
    s = room(POUR, 740)
    j = fill("M-130 -200 L130 -200 L112 190 Q108 210 88 210 L-88 210 Q-108 210 -112 190 Z", "#F1F8FB", 'fill-opacity=".8"') + line("M-130 -200 L-112 190 Q-108 210 -88 210 L88 210 Q108 210 112 190 L130 -200", 12, "#7FA9C0") + oval(0, -200, 130, 18, "#DCEBF2") + line("M-130 -200 L130 -200", 12, "#7FA9C0")
    shake = 8 * sin(p, 6) if .45 < p < .8 else 0
    s += at(j, 480, 470 - 60 * t + shake, 1.1, 150 * t)
    q = (p - .5) / .16
    if 0 < q < 1:
        s += drop(400, 600 + 160 * q * q, .7, MILK)
    if p > .66 and p < .95:
        s += oval(400, 780, 34, 8, MILK)
    return s


TILES = [
    ("all", all_, ALL, 1 / 3, .75), ("most", most, ALL, 1 / 3, .7), ("some", some, ALL, 1 / 3, .7), ("none", none, ALL, 1 / 3, .1),
    ("many", many, ALL, 1 / 3, .8), ("few", few, ALL, 1 / 3, .8), ("much", much, ALL, 1 / 3, .7), ("little", little, ALL, 1 / 3, .8),
    ("more", more, ALL, 1 / 3, .6), ("less", less, ALL, 1 / 3, .7), ("enough", enough, ALL, 1 / 3, .75), ("too much", too_much, ALL, 1 / 3, .7),
    ("whole", whole, ALL, 1 / 3, .75), ("half", half, ALL, 1 / 3, .32), ("full", full, ALL, 1 / 3, .75), ("empty", empty, ALL, 1 / 3, .6),
    ("each", each, ALL, 1 / 3, .75), ("both", both, ALL, 2 / 3, .25), ("another", another, ALL, 1 / 3, .45), ("double", double, ALL, 1 / 3, .75),
]

if __name__ == "__main__":
    save("quantity-words", TILES)
