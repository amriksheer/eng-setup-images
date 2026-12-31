#!/usr/bin/env python3
"""Draws the twenty "Eating verbs" and saves each as a 960 x 960 WebP with no words: what the mouth and the hand do with the food.

Run: python3 draw-eating-verbs.py        the grid GIF: python3 ../build-grid-gif.py eating-verbs
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Eating verbs"
COLS = 4
COLOURS = 90

PEACH, AQUA, LIME, ROSE, MAUVE, STRAW = "#FBE0C4", "#CFE6EC", "#DDEBC0", "#F8DAD4", "#E0D8EE", "#FBEBC0"


def back(c):
    return box(0, 0, 960, 960, 0, c)


def holding(skin, cloth, x, y, x0=1000, y0=1060, z=1.0):
    """A hand from the lower right that holds something at x y: (behind the thing, before it)."""
    b = line(f"M{x0} {y0} L{x + 80 * z:.0f} {y + 70 * z:.0f}", 96 * z, skin[0]) + line(f"M{x0} {y0} L{x + (x0 - x) * .5:.0f} {y + (y0 - y) * .5:.0f}", 138 * z, cloth[1], BUTT) + oval(x + 62 * z, y + 40 * z, 62 * z, 66 * z, skin[0])
    return b, "".join(line(f"M{x + 60 * z:.0f} {y + (4 + 34 * k) * z:.0f} L{x - 16 * z:.0f} {y + (-6 + 34 * k) * z:.0f}", 33 * z, skin[0]) for k in range(3))


def crumbs(x, y, t, n=9, c=WOOD[0], far=120):
    return "".join(oval(x + far * t * math.cos(2.4 * k) * (.5 + .5 * (k % 3) / 2), y + far * t * math.sin(2.4 * k) * .6 + 170 * t * t, 9 - (k % 3), 8 - (k % 3), c) for k in range(n)) if 0 < t < 1 else ""


def cut(inner, d, name):
    """Only the part of the picture inside the path, so that a bite is really gone."""
    return f'<clipPath id="{name}"><path d="{d}"/></clipPath><g clip-path="url(#{name})">{inner}</g>'


def sandwich(x, y, z=1.0, bitten=0):
    s = fill("M-150 -10 C-150 -110 150 -110 150 -10 Z", "#D9963F") + fill("M-160 -12 q26 34 53 0 t53 0 t53 0 t53 0 t53 0 t53 0 V14 H-160 Z", GREEN[0]) + box(-150, 8, 300, 26, 8, RED[0]) + box(-150, 32, 300, 34, 14, "#7A4526") + box(-150, 62, 300, 44, 22, "#D9963F") + "".join(oval(-70 + 46 * k, -56 - 10 * (k % 2), 9, 6, "#F6E0B4") for k in range(4))
    if bitten:
        s = cut(s, "M200 -120 L-96 -120 q46 22 0 44 q54 24 4 48 q50 22 -2 46 q52 22 2 46 q40 24 0 60 L200 130 Z", "bitten")
    return at(s, x, y, z)


def bite(p, m):
    near = key(p, (0, 0), (.1, 0), (.34, 1), (.46, 1), (.62, 0), (1, 0))
    b, f = holding(WHEAT, GREEN, 740 - 120 * near, 640)
    s = back(PEACH) + aside(WHEAT, GREEN, 300, 500, 2.9, 2 + 5 * near, style="short", mouth="wide" if p < .4 else "shut", puff=.7 if p > .46 else 0)
    return s + b + sandwich(700 - 120 * near, 620, .95, p > .42) + f + crumbs(560, 640, (p - .42) / .3)


def chew(p, m):
    k = 1 if p * 3 % 1 < .5 else -1
    t = abs(sin(p, 1.5))
    puff = oval(44 * k, 34, 26 + 7 * t, 22 + 6 * t, FAIR[0]) + line(f"M{22 * k} 24 Q{16 * k} 36 {24 * k} 48", 4, FAIR[1])
    s = back(AQUA) + big(FAIR, RED, 480, 480, 3.2, 3 * k, style="plaits", eyes=(1, 1), look=(5 * k, 0), mouth=puff + line(f"M{-16 + 5 * k} {48 - 4 * t:.0f} Q{4 * k} {42 + 10 * t:.0f} {16 + 5 * k} {48 - 4 * t:.0f}", 7, LIP), brow=2)
    return s + "".join(line(f"M{480 + j * 270} {560 + 30 * (j == k)} q{j * 26} 34 0 68", 18, PALE) + line(f"M{480 + j * 320} {550 + 30 * (j == k)} q{j * 32} 44 0 88", 18, PALE) for j in (-1, 1))


def swallow(p, m):
    s = back(ROSE) + aside(BROWN, NAVY, 440, 400, 2.9, -12, style="short", eyes=0 if .2 < p < .85 else 1, shut="down", mouth="shut")
    t = key(p, (0, 0), (.2, 0), (.75, 1), (1, 1))
    x, y = 410 - 20 * t, 590 + 180 * t
    s += line("M420 610 L410 800", 128, BROWN[1])
    if .16 < p < .8:
        s += oval(x + 44, y, 46, 40, BROWN[1]) + oval(x + 10, y, 38, 34, YELLOW[0]) + oval(x, y - 10, 10, 7, "#FBE08A")
    s += fill("M80 980 C80 850 200 800 350 780 Q420 840 480 780 C600 800 720 850 720 980 Z", NAVY[0]) + arrow(700, 540, 90, 190, 28, PALE)
    return s


def sip(p, m):
    t = key(p, (0, 0), (.12, 0), (.36, 1), (.72, 1), (.95, 0), (1, 0))
    x, y = 670 - 106 * t, 720 - 86 * t
    s = back(STRAW) + aside(DARK, PURPLE, 300, 490, 2.9, 2 - 4 * t, hair=GREY, style="bun", eyes=0 if t > .8 else 1, shut="down", mouth="small" if t > .7 else "smile", extra="earring")
    c = DARK
    cup_ = fill("M-84 -60 L84 -60 C84 20 50 60 0 60 C-50 60 -84 20 -84 -60 Z", PALE) + oval(0, -60, 84, 16, "#B9743F") + line("M-74 -10 Q0 12 74 -10", 10, GREEN[0]) + line("M80 -36 C140 -46 136 34 62 30", 16, PALE)
    s += line("M1010 1060 L" + f"{x + 150:.0f} {y + 30:.0f}", 92, c[0]) + line(f"M1010 1060 L{(x + 1160) / 2:.0f} {(y + 1090) / 2:.0f}", 136, PURPLE[1], BUTT)
    s += at(cup_, x, y, 1.1, -14 * t) + oval(x + 146, y + 8, 46, 48, c[0]) + line(f"M{x + 140:.0f} {y - 10:.0f} L{x + 108:.0f} {y - 26:.0f} M{x + 140:.0f} {y + 20:.0f} L{x + 104:.0f} {y + 10:.0f}", 26, c[0])
    return s + (steam((x - 40, x + 30), y - 90, p, w=13, h=50) if t < .7 else "")


def gulp(p, m):
    v = key(p, (0, .95), (.1, .95), (.86, .05), (.93, .95), (1, .95))
    j = p * 4 % 1
    s = back(AQUA) + aside(WHEAT, RED, 330, 500, 2.8, -24, style="short", eyes=0, shut="down", mouth="open")
    s += oval(326, 690 + 80 * j, 40, 26, WHEAT[1]) if j < .8 else ""
    b = fill("M-64 -10 L-64 -270 Q-64 -290 -44 -290 L44 -290 Q64 -290 64 -270 L64 -10 L30 60 L30 110 L-30 110 L-30 60 Z", "#DCEFF6")
    h = 300 * v
    b += f'<clipPath id="gp"><path d="M-54 -14 L-54 -266 Q-54 -280 -40 -280 L40 -280 Q54 -280 54 -266 L54 -14 L22 56 L22 110 L-22 110 L-22 56 Z"/></clipPath><g clip-path="url(#gp)">' + turn(box(-300, 80 - h * 1.15, 600, 700, 0, ORANGE[0]), 0, 0, 0) + "</g>"
    s += at(b, 596, 452, 1.15, 52)
    c = WHEAT[0]
    s += line("M1010 760 L730 372", 92, c) + line("M1020 780 L870 576", 134, RED[1], BUTT) + oval(726, 362, 58, 54, c) + "".join(line(f"M{716 - 26 * k} {362 + 20 * k} L{656 - 28 * k} {310 + 24 * k}", 30, c) for k in range(3))
    for k in range(3):
        q = (p * 2 + k / 3) % 1
        s += oval(700 + 60 * q, 380 - 40 * q - 20 * k, 9, 9, PALE)
    return s


def lick(p, m):
    t = m
    s = back(LIME) + aside(FAIR, ORANGE, 290, 500, 2.9, 4 - 8 * t, style="braid", mouth="open", extra="earring")
    lolly = line("M0 100 L0 380", 22, PALE) + oval(0, 0, 130, 130, RED[0]) + line(path(*[((12 + 7.6 * a) * math.cos(a), (12 + 7.6 * a) * math.sin(a)) for a in [k * .3 for k in range(50)]]), 20, PALE)
    s += at(lolly, 690, 520, 1.0)
    s += line("M1000 1060 L740 800", 92, FAIR[0]) + line("M1000 1060 L880 940", 136, ORANGE[1], BUTT) + oval(716, 780, 56, 52, FAIR[0]) + "".join(line(f"M720 {760 + 24 * k} L{668 + 3 * k} {758 + 24 * k}", 26, FAIR[0]) for k in range(3))
    return s + at(line(f"M0 0 Q50 {10 - 26 * t:.0f} 104 {20 - 90 * t:.0f}", 44, TONGUE), 468, 646 - 16 * t)


def suck(p, m):
    v = key(p, (0, .9), (.1, .9), (.85, .12), (.93, .9), (1, .9))
    s = back(ROSE) + aside(WHEAT, YELLOW, 280, 470, 2.8, 10, style="braid", mouth="small", eyes=1, extra="earring")
    s += oval(400, 566, 20, 26, WHEAT[1], 'fill-opacity=".5"')
    s += glass(690, 900, 1.45, v, ORANGE[0]) + line("M700 860 L640 560 L500 584", 24, PALE) + line("M700 860 L640 560 L500 584", 13, ORANGE[0] if .08 < p < .86 else "#F6E9D8")
    for k in range(3):
        q = (p * 3 + k / 3) % 1
        if .08 < p < .86:
            x, y = (700 - 60 * q * 1.4, 860 - 300 * q * 1.4) if q < .7 else (640 - 140 * (q - .7) / .3, 560 + 24 * (q - .7) / .3)
            s += oval(x, y, 6, 6, PALE)
    return s + arrow(820, 520, -120, 100, 20, PALE)


def slurp(p, m):
    j = p * 2 % 1
    s = back(AQUA) + aside(FAIR, GREEN, 290, 420, 2.7, 14, style="short", eyes=0 if j > .5 else 1, shut="down", mouth="small", puff=.6)
    s += "".join(line(f"M{470} {538 + 6 * k} C{520 + 14 * k} {560 + 20 * math.sin(2 * math.pi * (j + k * .2)):.0f} {540 + 30 * k} {640} {560 + 40 * k + 14 * math.sin(2 * math.pi * (j + k * .3)):.0f} 760", 13, (YELLOW[0], "#F8D178")[k % 2]) for k in range(5))
    s += bowl(640, 760, 1.25, RED, ORANGE[0]) + "".join(line(f"M{520 + 50 * k} 764 q24 {-22 + 10 * (k % 2)} 48 0", 12, YELLOW[0]) for k in range(5)) + oval(720, 762, 26, 12, GREEN[0])
    s += line("M880 420 L600 700 M910 460 L624 716", 16, WOOD[1]) + line("M1010 480 L880 450", 88, FAIR[0]) + oval(870, 450, 52, 48, FAIR[0])
    for k in range(5):
        q = (j + k / 5) % 1
        s += oval(520 + 110 * q * math.cos(k * 1.7), 560 - 80 * q * abs(math.sin(k * 2.1)), 8, 9, ORANGE[0])
    return s + "".join(line(f"M{540 + 30 * k} {450 - 34 * k} q40 -10 {60} {-40}", 15, PALE) for k in range(2))


def crunch(p, m):
    q = p * 2 % 1
    hit = q < .5
    s = back(STRAW) + aside(BROWN, RED, 290, 500, 2.9, 4, style="short", eyes=0 if hit else 1, shut="tight", mouth="wide" if q > .8 else "open", extra="moustache")
    b, f = holding(BROWN, RED, 760, 640)
    c = fill("M-190 -30 l26 14 l-22 16 l24 16 l-20 22 L150 60 Q176 0 150 -60 Z", ORANGE[0]) + line("M-100 -34 L-92 6 M-10 40 L-4 0 M70 -46 L76 -10", 8, ORANGE[1]) + "".join(line(f"M150 0 L250 {d}", 18, GREEN[0]) for d in (-50, 0, 50))
    s += b + at(c, 700 - (18 if hit else 0), 616, 1.0, 3) + f
    if hit:
        s += rays(500, 560, 60 + 60 * q, 120 + 110 * q, (-80, -52, -24), 20, RED[0]) + crumbs(530, 640, q * 1.8, 10, ORANGE[0], 150)
    return s


def nibble(p, m):
    n = min(5, int(p * 6.4))
    j = abs(sin(p, 6))
    s = back(MAUVE) + big(FAIR, PURPLE, 480, 430, 2.9, 0, style="plaits", eyes=(1, 1), look=(0, 7), mouth=line("M-13 40 Q0 46 13 40", 6, LIP) + box(-9, 42, 8, 8 + 4 * j, 2, PALE) + box(1, 42, 8, 8 + 4 * j, 2, PALE), brow=3, cheeks="#E9967A")
    biscuit = oval(0, 0, 150, 150, WOOD[0]) + oval(0, 0, 126, 126, "#E2B06C") + "".join(oval(x, y, 11, 11, "#6B3F22") for x, y in ((-60, 0), (10, -20), (60, 40), (-20, 60), (30, 90), (-70, 70), (80, -20)))
    edge = []
    for i in range(0, 360, 3):                                                # the rim, pushed in where a bite is gone
        near = min([abs((i - 214 - 24 * k + 180) % 360 - 180) for k in range(n)] or [99])
        rim = 156 - (58 * math.sqrt(1 - (near / 12) ** 2) if near < 12 else 0)
        edge.append((rim * math.cos(math.radians(i)), rim * math.sin(math.radians(i))))
    biscuit = cut(biscuit, path(*edge) + " Z", "nibbled")
    s += at(biscuit, 480, 712 - 6 * j, 1.05)
    for k in (-1, 1):
        s += line(f"M{480 + k * 330} 1010 L{480 + k * 150} 800", 88, FAIR[0]) + "".join(line(f"M{480 + k * 160} {780 - 26 * i} L{480 + k * 104} {760 - 26 * i}", 28, FAIR[0]) for i in range(3))
    return s + (crumbs(480, 600, p * 6 % 1, 5, WOOD[0], 60))


def gobble(p, m):
    q = p * 3 % 1
    k = 1 if p * 1.5 % 1 < .5 else -1
    s = back(PEACH) + big(DARK, YELLOW, 480, 440, 2.9, 4 * k, style="short", eyes=(1.2, 1.2), look=(0, 6), brow=5, mouth=oval(-44, 36, 26, 22, DARK[0]) + oval(44, 36, 26, 22, DARK[0]) + lips("open", 1.0) + oval(0, 50, 14, 10, YELLOW[0]), cheeks="")
    s += box(0, 800, 960, 200, 0, WOOD[0]) + plate(480, 830, 300, "".join(samosa(-150 + 75 * i, -34 - 40 * (i % 2), .52, 8 * i - 16) for i in range(5)))
    for j in (-1, 1):
        near = (1 - q if q > .4 else 1) if j == k else (q if q > .4 else 0)
        x, y = 480 + j * (90 + 220 * (1 - near)), 600 + 130 * (1 - near)
        s += line(f"M{480 + j * 470} 1000 L{x + j * 50:.0f} {y + 40:.0f}", 90, DARK[0]) + samosa(x - j * 10, y - 20, .5, 20 * j) + oval(x + j * 40, y + 20, 48, 46, DARK[0]) + line(f"M{x + j * 30:.0f} {y:.0f} L{x:.0f} {y + 6:.0f}", 26, DARK[0])
    return s + crumbs(480, 580, q, 12, "#D9963F", 260) + crumbs(480, 580, (q + .5) % 1, 9, WOOD[1], 220)


def taste(p, m):
    t = key(p, (0, 0), (.1, 0), (.3, 1), (.5, 1), (.62, 0), (1, 0))
    good = p > .56
    s = back(LIME) + aside(FAIR, RED, 290, 470, 2.8, -4 * t, style="bun", hair=BLACK, eyes=0 if .3 < p < .7 else 1, shut="up" if good else "down", brow=5, mouth="small" if .22 < p < .52 else "smile", extra="earring", puff=0)
    s += box(520, 800, 460, 190, 14, STEEL) + oval(750, 800, 230, 40, STEEL2) + oval(750, 806, 204, 28, ORANGE[0]) + steam((690, 800), 770, p, h=50)
    x, y = 700 - 180 * t, 740 - 150 * t
    s += line(f"M{x:.0f} {y:.0f} L{x + 230:.0f} {y - 60:.0f}", 20, WOOD[1]) + oval(x, y, 52, 26, WOOD[0]) + (oval(x, y - 6, 38, 14, ORANGE[0]) if p < .46 else "") + line(f"M1010 {y + 160:.0f} L{x + 230:.0f} {y - 50:.0f}", 86, FAIR[0]) + oval(x + 220, y - 56, 50, 46, FAIR[0])
    if good:
        s += star(620, 330, 1.5 * min(1, (p - .56) * 8)) + star(720, 250, 1.0 * min(1, (p - .56) * 8)) + star(560, 220, .9 * min(1, (p - .56) * 8))
    return s


def dip(p, m):
    t = key(p, (0, 0), (.1, 0), (.35, 1), (.55, 1), (.8, 0), (1, 0))
    wet = p > .3
    s = room((ROSE, "#DFAFA6"), 760) + oval(430, 800, 300, 30, "#CF968C") + oval(430, 560, 230, 54, NAVY[1]) + oval(430, 568, 206, 42, GREEN[0])
    sam = samosa(0, 0, 1.0) + (fill("M-124 66 Q-126 90 -98 92 L98 92 Q126 90 118 64 L98 26 Q0 60 -98 26 Z", GREEN[1]) if wet else "")
    x, y = 470 + 60 * (1 - t), 480 - 210 * (1 - t)
    hand_ = line(f"M1010 {y - 260:.0f} L{x + 110:.0f} {y - 110:.0f}", 100, WHEAT[0]) + line(f"M1010 {y - 260:.0f} L{x + 330:.0f} {y - 175:.0f}", 140, YELLOW[1], BUTT) + oval(x + 80, y - 100, 66, 60, WHEAT[0])
    s += hand_ + at(sam, x, y, .95, -8) + "".join(line(f"M{x + 70:.0f} {y - 110 + 26 * k:.0f} L{x + 6 - 14 * k:.0f} {y - 80 + 26 * k:.0f}", 32, WHEAT[0]) for k in range(3))
    if .6 < p < .95:
        q = (p - .6) / .3 % 1
        s += drop(x - 20, y + 110 + 160 * q * q, .8, GREEN[1])
    s += fill("M200 560 C206 700 300 800 430 800 C560 800 654 700 660 560 C620 630 240 630 200 560 Z", NAVY[0]) + line("M240 680 Q430 750 620 680", 14, "#5B8DBD")
    return s


def scoop(p, m):
    t = key(p, (0, 0), (.45, 1), (.7, 2), (.9, 2), (1, 0))
    s = room((AQUA, "#A3C6DC"), 800)
    a = min(1, t)
    lift = max(0, t - 1)
    s += fill("M170 560 L700 560 L660 870 Q656 890 630 890 L240 890 Q214 890 210 870 Z", PINK) + oval(435, 560, 266, 60, PALE) + fill("M190 560 C230 500 340 520 435 510 C530 500 640 510 680 560 C640 600 230 600 190 560 Z", "#F4A9B8")
    s += line(path(*[(270 + 300 * a * k / 9, 552 + 26 * math.sin(math.pi * k / 9)) for k in range(10)]), 40, "#DE8699") if a > .05 else ""
    s += fill("M170 560 L700 560 L660 870 Q656 890 630 890 L240 890 Q214 890 210 870 Z", RED[0]).replace("M170 560", "M172 584").replace("L700 560", "Q435 650 698 584") + line("M206 680 Q435 740 664 680", 22, PALE)
    x, y = 270 + 330 * a + 60 * lift, 520 - 230 * lift
    r = 40 + 56 * a
    s += (oval(x, y - r * .3, r, r, "#F4A9B8") + oval(x - r * .3, y - r * .6, r * .2, r * .14, PALE)) + fill(f"M{x - 104:.0f} {y - 10:.0f} C{x - 100:.0f} {y + 90:.0f} {x + 100:.0f} {y + 90:.0f} {x + 104:.0f} {y - 10:.0f} Z", STEEL2) + line(f"M{x + 90:.0f} {y:.0f} L{x + 230:.0f} {y - 150:.0f}", 38, SLATE) + line(f"M{x + 200:.0f} {y - 120:.0f} L1040 {y - 330:.0f}", 100, BROWN[0]) + line(f"M{x + 340:.0f} {y - 190:.0f} L1040 {y - 330:.0f}", 142, GREEN[0], BUTT) + oval(x + 196, y - 118, 60, 56, BROWN[0])
    return s


def blow_on(p, m):
    t = p < .62
    s = back(MAUVE) + aside(WHEAT, NAVY, 270, 480, 2.8, 6, style="short", mouth="small" if t else "smile", puff=.8 if t else 0, eyes=1)
    k = p if t else 0
    s += line("M690 640 L960 590", 24, STEEL2) + line("M1010 760 L880 620", 90, WHEAT[0]) + oval(872, 610, 54, 50, WHEAT[0]) + fill("M560 610 C570 690 710 700 740 620 Z", STEEL2) + oval(650, 614, 90, 22, STEEL) + oval(650, 612, 74, 15, ORANGE[0])
    lean = 60 if t else 0
    for i, x in enumerate((620, 680)):
        z = 1 if p < .2 else .75 if t else .45
        s += line(f"M{x} 580 q{lean * .5 - 20 + 8 * sin(p, 2):.0f} {-40 * z:.0f} {lean:.0f} {-70 * z:.0f} t{lean} {-70 * z:.0f}", 16, PALE)
    if t:
        for i, y in enumerate((560, 592, 624)):
            q = (p * 4 + i / 3) % 1
            s += line(f"M{484 + 40 * q:.0f} {y} l56 {(i - 1) * 6}", 12, NAVY[0], 'stroke-opacity=".5"')
    return s


def feed(p, m):
    t = key(p, (0, 0), (.1, 0), (.4, 1), (.6, 1), (.85, 0), (1, 0))
    s = back(STRAW)
    s += who(FAIR, BLACK, "baby", ORANGE, (300, 860, 240, 860), None, x=310, y=470, z=2.0, sleeve="short", wide=.8, mouth=lips("open", 1.0) if p < .5 else line("M-14 48 Q0 56 14 48", 7, LIP), look=(6, 0), cheeks="#E9967A", brow=5, chest=fill("M250 640 Q310 700 370 640 L400 760 Q310 820 220 760 Z", PALE))
    x, y = 640 - 250 * t, 680 - 104 * t
    s += line(f"M{x + 20:.0f} {y:.0f} L{x + 220:.0f} {y - 10:.0f}", 18, STEEL2) + oval(x, y, 50, 22, STEEL2) + (oval(x, y - 8, 40, 17, YELLOW[0]) if p < .5 or p > .9 else "")
    s += line(f"M1010 {y + 60:.0f} L{x + 240:.0f} {y:.0f}", 92, BROWN[0]) + line(f"M1010 {y + 60:.0f} L{(x + 1250) / 2:.0f} {y + 30:.0f}", 136, RED[0], BUTT) + oval(x + 220, y - 6, 54, 50, BROWN[0])
    return s + bowl(700, 830, .8, GREEN, YELLOW[0])


def share(p, m):
    t = key(p, (0, 0), (.16, 0), (.4, 1), (.92, 1), (1, 0))
    s = back(LIME)
    s += who(WHEAT, BLACK, "short", RED, (180, 700, 90, 760), (430 + 60 * t, 660, 400, 800), x=250, y=400, z=1.5, sleeve="short", look=(7, 4), mouth=lips("smile", 1))
    s += who(DARK, BLACK, "plaits", YELLOW, (560 + 20 * t, 700, 580, 800), (790, 760, 860, 780), x=710, y=400, z=1.5, sleeve="short", look=(-7, 4), mouth=lips("grin", .8 * t) if t > .3 else lips("flat"), brow=5 * t)
    half = fill("M0 -90 A90 90 0 0 1 0 90 l-10 -30 l12 -30 l-12 -30 l12 -30 Z", "#D9A05B") + fill("M0 -66 A66 66 0 0 1 0 66 l-6 -30 l8 -36 l-8 -30 Z", "#F6E0B4") + oval(36, -10, 9, 9, "#6B3F22") + oval(24, 36, 9, 9, "#6B3F22")
    x1, x2 = 330 - 130 * t, 330 + 210 * t
    s += at(group(half, "scale(-1 1)"), x1, 660, 1.0, -10 * t) + at(half, x2, 650 - 20 * t, 1.0, 10 * t)
    s += oval(x1 - 56, 690, 40, 38, WHEAT[0]) + (oval(x2 + 40, 690, 38, 36, WHEAT[0] if t < .9 else DARK[0]))
    return s + (crumbs(330, 660, (p - .2) / .4, 8, "#D9A05B", 90)) + (heart(480, 200, 1.6 * min(1, (p - .42) * 9)) if p > .42 and p < .93 else "")


def spit_out(p, m):
    out = p > .34
    s = back(PEACH) + aside(BROWN, GREEN, 290, 480, 2.8, 12 if out else -4, style="short", eyes=0 if out else 1, shut="tight", brow=-4, mouth="open" if out and p < .8 else "shut", puff=.9 if not out else 0)
    b, f = holding(BROWN, GREEN, 760, 800, 1010, 1080, .9)
    mel = fill("M-170 -60 A180 180 0 0 0 170 -60 Z", GREEN[0]) + fill("M-150 -60 A152 152 0 0 0 150 -60 Z", PALE) + fill("M-138 -60 A140 140 0 0 0 138 -60 Z", RED[0]) + "".join(oval(x, y, 9, 13, INK) for x, y in ((-80, -30), (-30, -34), (30, -34), (80, -30), (-50, 10), (4, 20), (50, 8)))
    s += b + at(mel, 720, 800, .95, 12) + f
    for k in range(6):
        t = (p - .36 - .04 * k) / .3
        if 0 < t < 1:
            s += oval(500 + (260 + 40 * (k % 3)) * t, 600 - 90 * t + 330 * t * t + 14 * k, 15, 19, INK) + oval(484 + (240 + 40 * (k % 3)) * t, 592 - 90 * t + 310 * t * t + 14 * k, 8, 7, "#F6A08F")
    return s


def choke(p, m):
    j = 8 * sin(p, 5)
    red = ("#D9704F", "#B0503A")
    s = back(ROSE) + who(red, BLACK, "short", BLUE, (420 + j, 640, 150, 760), (540 + j, 640, 810, 760), x=480 + int(j), y=360, z=2.1, eyes=(1.4, 1.4), brow=10, angry=-1.5, mouth=lips("open", 1.1), palms=62)
    s += "".join(line(f"M{480 + k * 40 + j:.0f} {604 + 28 * i} L{480 + k * 6 + j:.0f} {588 + 30 * i}", 30, red[0]) for k in (-1, 1) for i in range(3))
    return s + "".join(line(f"M{480 + k * x} {y} l{k * 70} {d}", 20, RED[0]) for k in (-1, 1) for x, y, d in ((230, 260, -40), (250, 350, 0), (230, 440, 40))) + drop(330, 250 + 60 * p, 1, WATER) + drop(640, 240 + 60 * p, 1, WATER)


def burp(p, m):
    out = .36 < p < .78
    t = min(1, max(0, (p - .36) / .4))
    s = back(AQUA) + who(FAIR, BLACK, "short", ORANGE, None, (560, 800, 720, 800), x=430, y=380, z=2.0, eyes=(1.1, 1.1) if out else (1, 1), look=(6, 0) if out else (0, 0), brow=8 if out else 0, mouth=lips("open", .8) if out else lips("flat") if p < .36 else lips("smile", .7), cheeks="#E9967A", tilt=4)
    if out:
        for k, (x, y, r) in enumerate(((520, 500, 26), (590, 460, 40), (680, 420, 56), (770, 380, 66), (740, 300, 44))):
            if t * 5 > k:
                s += oval(x + 40 * t, y - 30 * t, r, r * .86, "#C9D98A")
    s += box(0, 850, 960, 140, 0, WOOD[0]) + "".join(oval(200, 846 - 22 * k, 130, 20, PALE) + oval(200, 850 - 22 * k, 130, 18, STONE[0] if k == 0 else STONE[1]) + oval(200, 844 - 22 * k, 128, 18, PALE) for k in range(4)) + glass(800, 860, .6, .08, ORANGE[0])
    return s


TILES = [
    ("bite", bite, ALL, 1 / 3, .33), ("chew", chew, ALL, 2 / 3, .15), ("swallow", swallow, ALL, 1 / 3, .48), ("taste", taste, ALL, 1 / 3, .4),
    ("lick", lick, ALL, 1, .3), ("suck", suck, ALL, 1 / 3, .4), ("sip", sip, ALL, 1 / 3, .55), ("gulp", gulp, ALL, 1 / 3, .4),
    ("slurp", slurp, ALL, 2 / 3, .1), ("crunch", crunch, ALL, 2 / 3, .15), ("nibble", nibble, ALL, 1 / 3, .8), ("gobble", gobble, ALL, 2 / 3, .1),
    ("scoop", scoop, ALL, 1 / 3, .55), ("dip", dip, ALL, 1 / 3, .45), ("blow on", blow_on, ALL, 1 / 3, .4), ("feed", feed, ALL, 1 / 3, .42),
    ("share", share, ALL, 1 / 3, .7), ("spit out", spit_out, ALL, 1 / 3, .54), ("choke", choke, ALL, 1 / 3, .1), ("burp", burp, ALL, 1 / 3, .68),
]

if __name__ == "__main__":
    save("eating-verbs", TILES)
