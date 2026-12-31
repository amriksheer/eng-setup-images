#!/usr/bin/env python3
"""Draws the twenty "Sounds" tiles and saves each as a 960 x 960 WebP with no words.

A picture cannot sound, so every tile shows the thing at the very moment it sounds. The orange marks come and go with the sound:
arcs for a sound that rings on, a jagged star for a sudden hard one.
Run: python3 draw-sounds.py        the grid GIF: python3 ../build-grid-gif.py sounds
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Sounds"
COLS = 4
COLOURS = 60

C = ORANGE[1]


def arcs(x, y, a, t, z=1.0, c=C, n=3):
    """Sound that spreads from x y towards a; t runs 0 to 1 while it sounds, and there is nothing outside that."""
    if not 0 < t < 1:
        return ""
    s = ""
    for k in range(n):
        if t * (n + 1) > k + .4:
            r = 60 + 46 * k
            dx, dy = r * math.cos(.62), r * math.sin(.62)
            s += f'<path d="M{dx:.1f} {-dy:.1f} A{r} {r} 0 0 1 {dx:.1f} {dy:.1f}" fill="none" stroke="{c}" stroke-width="18"/>'
    return at(s, x, y, z, a)


def hard(x, y, z=1.0, inner="", c=YELLOW[0]):
    """The jagged star of a sudden sound."""
    pts = [((150 if k % 2 else 88) * (1 + .12 * (k % 3)) * math.cos(math.pi * k / 9), (150 if k % 2 else 88) * (1 + .12 * (k % 3)) * math.sin(math.pi * k / 9)) for k in range(18)]
    return at(poly([(a * 1.24, b * 1.24) for a, b in pts], ORANGE[0]) + poly(pts, c) + inner, x, y, z)


def on(p, a, b):
    return (p - a) / (b - a)


# ---------- house ----------
def ring_(p, m):
    a = 26 * sin(p)
    s = room((SKY, "#A3C6DC"), 1000) + box(180, 84, 600, 50, 10, WOOD[1])
    r = math.radians(-a)
    bell = line("M0 0 L0 60", 22, INK) + fill("M-60 90 C-70 50 70 50 60 90 C80 260 110 330 160 390 L-160 390 C-110 330 -80 260 -60 90 Z", YELLOW[0]) + fill("M20 66 C50 66 60 74 60 90 C80 260 110 330 160 390 L90 390 C60 300 40 180 20 66 Z", YELLOW[1]) + box(-178, 380, 356, 38, 19, YELLOW[1])
    s += at(line("M0 380 L0 440", 16, INK) + oval(0, 460, 40, 40, SLATE), 480 + 40 * math.sin(math.radians(a * 1.2)), 120, 1.05, -a * 1.35) + at(bell, 480, 120, 1.05, -a)
    q = p * 2 % 1
    d = 1 if .0 <= p < .5 else -1
    return s + arcs(480 + d * 300, 460, 0 if d > 0 else 180, on(q, .15, .8), 1.25) + arcs(480 - d * 250, 430, 180 if d > 0 else 0, on(q, .15, .8), .9)


def whistle(p, m):
    j = 5 * sin(p, 6)
    s = room((MINT, "#9CCBA6"), 1000) + stove(400, 700, 480, p, 6)
    k = fill("M-190 170 C-230 -20 -120 -130 0 -130 C120 -130 230 -20 190 170 Z", RED[0]) + fill("M110 -90 C200 -40 220 60 190 170 L110 170 C150 80 150 0 110 -90 Z", RED[1]) + line("M150 60 L262 -50", 50, RED[1]) + box(-196, 158, 392, 30, 12, INK) + '<path d="M-120 -110 C-120 -290 120 -290 120 -110" fill="none" stroke="%s" stroke-width="32"/>' % INK + oval(0, -134, 60, 20, RED[1]) + oval(0, -158, 20, 20, INK) + oval(-110, 0, 22, 56, "#F08A7C", 'transform="rotate(16 -110 0)"')
    s += at(k, 400 + j, 520, 1.0, j * .3)
    for i in range(4):
        q = (p * 2 + i / 4) % 1
        s += oval(690 + 190 * q + j, 450 - 260 * q, 26 + 50 * q, 22 + 44 * q, PALE, f'fill-opacity="{.95 - .7 * q:.2f}"')
    return s + arcs(690, 470, 12, on(p * 2 % 1, .05, .95), 1.0) + arcs(600, 330, -78, on(p * 2 % 1, .05, .95), .9)


def creak(p, m):
    t = key(p, (0, 0), (.62, 1), (.8, 1), (1, 0))
    s = room((LILAC, "#BFA9D3"), 830) + door(300, 180, 330, 650, .12 + .8 * t, WOOD, "#33304A")
    s += "".join(box(618, y, 30, 70, 6, STEEL2) + line(f"M622 {y + 23} h22 M622 {y + 46} h22", 5, SLATE) for y in (240, 700))
    z = 1 if .06 < p < .64 else 0
    for y in (270, 730):
        if z:
            k = 8 * sin(p, 9)
            s += line(f"M690 {y + k:.0f} l26 -30 l26 60 l26 -60 l26 60 l26 -60 l26 30", 16, C)
    return s + (arrow(250, 560, 180, 110, 26, PALE) if z else "")


def bang(p, m):
    t = key(p, (0, 1), (.2, 1), (.34, 0), (.86, 0), (1, 1))
    hit = .34 < p < .72
    j = 12 * math.sin(p * 90) * max(0, .5 - p) if hit else 0
    s = shift(room((PINK, "#E3A49E"), 830) + door(310, 180, 340, 650, .9 * t, RED, "#33304A"), j, 0)
    s = room((PINK, "#E3A49E"), 830) + s + at(box(-60, -50, 120, 100, 6, WOOD[0]) + box(-46, -36, 92, 72, 0, SKY) + fill("M-46 36 L-10 -14 L46 36 Z", GREEN[0]), 820, 300, 1.1, 14 if hit else 0)
    if hit:
        z = min(1, (p - .34) * 12)
        s += hard(290, 480, 1.05 * z) + rays(480, 480, 330, 430, (200, 330, 30, 150), 22, C)
    if .2 < p < .34:
        s += "".join(line(f"M{150} {y} l110 0", 14, PALE) for y in (330, 480, 630))
    return s


def knock(p, m):
    q = p * 3 % 1
    t = key(q, (0, 0), (.3, 1), (.45, 1), (1, 0))
    hit = .28 < q < .62
    s = room((SKY, "#A3C6DC"), 1000) + box(480, 0, 480, 1000, 0, GREEN[0]) + box(480, 0, 30, 1000, 0, GREEN[1]) + box(600, 150, 280, 300, 10, GREEN[1]) + box(600, 560, 280, 400, 10, GREEN[1]) + oval(560, 640, 28, 32, YELLOW[0])
    x = 330 + 86 * t
    a = -10 + 12 * t
    s += turn(line(f"M-120 760 L{x - 70:.0f} 460", 110, BROWN[0]) + line(f"M-120 760 L{x - 270:.0f} 636", 160, YELLOW[1], BUTT) + fill(f"M{x - 130:.0f} 400 C{x - 100:.0f} 320 {x + 20:.0f} 310 {x + 40:.0f} 350 L{x + 50:.0f} 480 C{x + 40:.0f} 540 {x - 80:.0f} 540 {x - 120:.0f} 490 Z", BROWN[0]) + "".join(box(x + 2, 330 + 46 * k, 62, 48, 22, BROWN[0]) + line(f"M{x + 6:.0f} {332 + 46 * k} l40 0", 5, BROWN[1]) for k in range(4)), a, 100, 640)
    return s + (rays(500, 420, 60, 140, (-64, -34, 34, 64), 22, C) + rays(470, 420, 90, 150, (-110, 110), 18, C) if hit else "")


def tick_(p, m):
    n = int(p * 3)
    q = p * 3 % 1
    a = 14 * (1 if n % 2 else -1) * (1 if q > .2 else (q / .2) * 2 - 1)
    s = room((CREAM, "#E3C98F"), 1000) + box(230, 110, 500, 760, 60, WOOD[1]) + box(262, 142, 436, 330, 40, WOOD[0]) + box(300, 510, 360, 340, 20, "#4A3322")
    s += clock(480, 310, 150, 300, 60, YELLOW[1]) + line(f"M480 310 L{480 + 104 * math.sin(math.radians(30 * n + 30 * min(1, q / .15) + 150)):.0f} {310 - 104 * math.cos(math.radians(30 * n + 30 * min(1, q / .15) + 150)):.0f}", 8, RED[0]) + oval(480, 310, 12, 12, RED[0])
    s += at(line("M0 0 L0 230", 14, YELLOW[1]) + oval(0, 250, 58, 58, YELLOW[0]) + oval(-14, 236, 16, 16, PALE), 480, 520, 1.0, a)
    d = 1 if n % 2 else -1
    return s + (rays(480 - d * 330, 660, 0, 60, (-30, 0, 30) if d < 0 else (150, 180, 210), 18, C) if .15 < q < .6 else "")


# ---------- machines ----------
def beep(p, m):
    q = p * 3 % 1
    b = q < .5
    s = room((MINT, "#9CCBA6"), 1000) + table(760) + box(110, 290, 740, 480, 34, SLATE) + box(150, 330, 480, 400, 20, "#F7D98A") + oval(390, 660, 170, 26, "#E3B93F") + bowl(390, 560, .7, NAVY, PALE) + box(608, 380, 22, 300, 10, STEEL)
    s += box(670, 340, 144, 90, 10, GREEN[0] if b else "#24402F") + tick(742, 385, .5) + "".join(oval(700 + 42 * (k % 3), 480 + 46 * (k // 3), 15, 15, STEEL2) for k in range(9)) + oval(742, 660, 34, 34, RED[0])
    return s + (arcs(742, 270, -90, .99, .9) + arcs(860, 385, 0, .99, .6) if b else "")


def honk(p, m):
    q = p * 2 % 1
    b = .1 < q < .7
    k = 6 * math.sin(p * 80) if b else 0
    s = room((SKY, "#B9BFC6"), 780) + marks(PALE, 0, 880, 220, 110)
    car = fill("M-300 -150 C-280 -300 -230 -340 -110 -340 L60 -340 C160 -340 200 -260 230 -150 Z", RED[1]) + fill("M-262 -156 C-250 -270 -210 -306 -100 -306 L-90 -306 L-90 -156 Z M-60 -306 L50 -306 C130 -306 160 -240 184 -156 L-60 -156 Z", "#E9F5F9") + box(-370, -170, 700, 190, 60, RED[0]) + box(-370, -60, 700, 24, 0, RED[1]) + "".join(oval(x, 20, 76, 76, INK) + oval(x, 20, 34, 34, STEEL) for x in (-210, 190)) + oval(312, -110, 24, 34, LEMON)
    drv = at(big_side(DARK, BLACK, "short", 1, brow=6 if b else 0, mouth="open" if b else "shut"), 20, -230, .66)
    s += at(car, 360, 780 + k, .95) + '<svg x="295" y="485" width="230" height="146" viewBox="295 485 230 146">' + at(drv, 360, 780 + k, .95) + line(f"M430 640 L{470} 590", 26, DARK[0]) + '</svg>' + line("M470 624 L496 576", 16, INK)
    return s + arcs(670, 670, -8, on(q, .08, .75), 1.35)


def click(p, m):
    q = p * 2 % 1
    d = .3 < q < .6
    s = room((LILAC, "#BFA9D3"), 1000) + box(80, 380, 800, 520, 50, "#D3C6E6") + line("M480 460 C480 340 300 330 300 84", 16, SLATE)
    s += fill("M330 640 C330 480 380 440 480 440 C580 440 630 480 630 640 L630 760 C630 860 560 900 480 900 C400 900 330 860 330 760 Z", PALE) + fill("M330 640 C330 480 380 440 472 440 L472 640 Z", "#B9C6D0" if d else STONE[0]) + line("M480 442 L480 640 M332 640 L628 640", 8, STEEL2) + box(462, 500, 36, 80, 18, SLATE)
    y = 490 + (26 if d else 0)
    s += line(f"M400 {y} L430 {y + 200}", 60, FAIR[0]) + line(f"M560 {y + 20} L540 {y + 210}", 60, FAIR[0]) + fill(f"M396 {y + 180} C420 {y + 130} 580 {y + 130} 606 {y + 200} L640 1000 L420 1000 Z", FAIR[0]) + line(f"M626 {y + 210} L640 {y + 330}", 58, FAIR[0]) + line(f"M392 {y + 250} L330 {y + 190}", 54, FAIR[0]) + box(384, y - 24, 34, 40, 15, "#F6D5B6")
    return s + (rays(400, 480, 70, 150, (170, 205, 240, 275), 22, C) if d else "")


# ---------- food and things that break ----------
def pop(p, m):
    s = room((SKY, "#A3C6DC"), 1000)
    corn = lambda x, y, z, a: at(oval(-22, 6, 26, 24, PALE) + oval(20, 8, 26, 24, PALE) + oval(0, -18, 28, 26, PALE) + oval(2, 26, 24, 20, "#FBF3DC") + oval(0, 2, 12, 11, YELLOW[0]), x, y, z, a)  # noqa: E731
    for k in range(9):
        t = (p * 2 + k * .37) % 1
        x0 = 330 + (k * 137) % 300
        vx = (x0 - 480) * .9
        x, y = x0 + vx * t, 560 - 1500 * t * (1 - t) * (.75 + .25 * (k % 3)) + 180 * t * t
        if t < .16:
            s += rays(x0, 530, 30, 74, (200, 235, 270, 305, 340), 12, C)
        if t > .06:
            s += corn(x, y, .95, 300 * t)
    s += "".join(corn(270 + 60 * k, 560 - 14 * (k % 2), 1.0, 40 * k) for k in range(8))
    return s + box(690, 640, 300, 56, 26, INK) + fill("M180 560 L780 560 L750 780 Q740 830 690 830 L270 830 Q220 830 210 780 Z", SLATE) + box(166, 548, 628, 30, 15, "#55616D") + "".join(flame(x, 930, .9, p + x / 300) for x in (330, 480, 630))


def crash(p, m):
    t = min(1, p / .34)
    x = -260 + 500 * t * t
    h = p > .34
    k = max(0, p - .34)
    s = room((SKY, "#B9BFC6"), 780)
    s += turn(box(720, 120, 46, 700, 8, STEEL2) + box(610, 110, 170, 40, 16, SLATE) + oval(640, 156, 34, 18, LEMON), 13 * min(1, k * 8), 743, 820)
    car = fill("M-280 -140 C-260 -280 -220 -310 -100 -310 L20 -310 C120 -310 150 -240 180 -140 Z", NAVY[1]) + fill("M-244 -146 C-230 -250 -200 -278 -100 -278 L-80 -278 L-80 -146 Z M-52 -278 L14 -278 C86 -278 112 -220 134 -146 L-52 -146 Z", "#E9F5F9")
    car += (box(-340, -160, 640, 180, 56, NAVY[0]) if not h else fill("M-340 -110 C-340 -150 -310 -160 -280 -160 L170 -160 L206 -196 L230 -140 L268 -150 L240 -90 L276 -50 L236 -20 L250 20 L-300 20 C-330 20 -340 0 -340 -40 Z", NAVY[0]))
    car += "".join(oval(a, 20, 70, 70, INK) + oval(a, 20, 32, 32, STEEL) for a in (-200, 160))
    s += at(car, x + 180 if not h else 420 - 20 * math.exp(-8 * k) * math.sin(k * 50), 780, 1.0, -3 * math.exp(-6 * k) if h else 0)
    if h:
        s += "".join(at(poly([(-22, -10), (18, -16), (6, 18)], (NAVY[0], STEEL, "#E9F5F9")[j % 3]), 690 + 420 * min(.6, k) * math.cos(j * 1.3 + 2.6), 620 + 360 * min(.6, k) * math.sin(j * 1.3 + 2.6) + 500 * k * k, 1.0, 80 * j + 300 * k) for j in range(8))
        if k < .4:
            s += hard(706, 640, 1.25 * min(1, k * 14))
    else:
        s += "".join(line(f"M{x - 330 + 180 - 90} {y} l-120 0", 14, PALE) for y in (560, 640, 720))
    return s


def sizzle(p, m):
    s = room((CREAM, "#E3C98F"), 1000) + "".join(flame(x, 900, 1.1, p + x / 300) for x in (270, 400, 530, 660))
    s += box(740, 640, 300, 56, 26, INK) + oval(460, 660, 360, 110, SLATE) + oval(460, 640, 360, 106, "#55616D") + oval(460, 644, 318, 86, "#2A3038") + oval(460, 650, 270, 66, "#8A6420")
    j = 4 * sin(p, 8)
    s += at(oval(0, 0, 170, 50, PALE) + oval(-90, 16, 70, 32, PALE) + oval(100, 14, 74, 30, PALE) + oval(6, -12, 66, 36, YELLOW[0]) + oval(-12, -24, 20, 9, "#FBE39A"), 460, 640 + j, 1.0)
    for k in range(16):
        t = (p * 3 + k * .23) % 1
        a = k * 2.4
        x0, y0 = 460 + 230 * math.cos(a), 646 + 50 * math.sin(a)
        s += oval(x0 + 60 * math.cos(a) * t, y0 - 420 * t * (1 - t) * (.6 + .4 * (k % 3) / 2), 11, 11, YELLOW[0] if k % 2 else "#FBE9B0")
    s += "".join(oval(460 + 240 * math.cos(k * .9), 650 + 54 * math.sin(k * .9), 12 + 7 * abs(sin(p + k / 9, 4)), 8 + 4 * abs(sin(p + k / 9, 4)), "none", 'stroke="#FBE9B0" stroke-width="6"') for k in range(7))
    s += steam((330, 460, 590), 430, p, w=18, h=74)
    b = 10 * sin(p, 6)
    return s + "".join(line(f"M{x} {600 + d * b:.0f} l22 -26 l22 52 l22 -52 l22 26", 14, C) for x, d in ((20, 1), (852, -1)))


def boom(p, m):
    t = min(1, p / .3)
    s = room(("#33456B", "#27344F"), 800) + "".join(star(x, y, .4, LEMON) for x, y in ((90, 140), (860, 180), (780, 420), (110, 460)))
    s += "".join(box(x, 800 - h, w, h, 0, "#1F2A4A") + "".join(box(x + 18 + 40 * i, 800 - h + 20 + 46 * j, 18, 22, 0, LEMON) for i in range(int((w - 20) / 40)) for j in range(int((h - 20) / 46)) if (i + j) % 2) for x, w, h in ((0, 150, 170), (160, 110, 110), (650, 120, 130), (780, 180, 210)))
    if p < .3:
        y = 780 - 460 * ease(t)
        s += dots([(470 + 3 * (k % 2), y + 40 + 34 * k) for k in range(5) if y + 40 + 34 * k < 800], YELLOW[0], 13) + box(458, y - 20, 26, 60, 8, RED[0]) + poly([(452, y - 18), (490, y - 18), (471, y - 60)], YELLOW[0])
    else:
        e = 1 - math.exp(-7 * (p - .3))
        f = max(0, 1 - max(0, p - .62) / .36)
        for n, r, c, w in ((16, 330, RED[0], 26), (16, 230, YELLOW[0], 22), (10, 130, PALE, 18)):
            for k in range(n):
                a = 2 * math.pi * (k + (r == 230) / 2) / n
                x, y = 471 + r * e * math.cos(a), 330 + r * .92 * e * math.sin(a) + 120 * (p - .3) ** 2
                s += line(f"M{471 + r * e * (.55 + .4 * (1 - f)) * math.cos(a):.0f} {330 + r * .92 * e * (.55 + .4 * (1 - f)) * math.sin(a) + 120 * (p - .3) ** 2:.0f} L{x:.0f} {y:.0f}", w * f + 2, c) if f > .02 else ""
        if p < .5:
            s += hard(471, 330, .9 * min(1, (p - .3) * 12), "", LEMON)
    return s


# ---------- animals and people ----------
def buzz(p, m):
    a = 2 * math.pi * p
    x, y = 540 + 170 * math.sin(a), 420 + 90 * math.sin(2 * a)
    w = 1 if int(p * 30) % 2 else .55
    s = room((SKY, GRASS), 800) + "".join(line(f"M{fx} 960 L{fx} {fy}", 14, GREEN[1]) + "".join(turn(oval(fx, fy - 52, 28, 44, c), 60 * k, fx, fy) for k in range(6)) + oval(fx, fy, 26, 26, YELLOW[0]) for fx, fy, c in ((150, 720, RED[0]), (820, 740, PURPLE[0])))
    tr = [(540 + 170 * math.sin(a - .16 * k) - 120, 420 + 90 * math.sin(2 * (a - .16 * k)) + 10) for k in range(2, 10)]
    s += dots(tr, PALE, 13)
    bee = oval(-20, -120, 60, 110 * w, PALE, 'fill-opacity=".85" transform="rotate(-24 -20 -120)"') + oval(50, -120, 52, 100 * w, "#E8F4FA", 'fill-opacity=".85" transform="rotate(18 50 -120)"')
    bee += poly([(-170, 0), (-120, -20), (-120, 24)], INK) + oval(0, 0, 140, 92, YELLOW[0]) + "".join(line(f"M{x_} {-h_} Q{x_ + 16} 0 {x_} {h_}", 32, INK) for x_, h_ in ((-70, 66), (-10, 82), (50, 74))) + oval(130, -10, 66, 62, INK) + oval(150, -20, 17, 19, PALE) + oval(155, -18, 8, 9, INK) + line("M140 -66 Q150 -110 186 -112 M160 -58 Q180 -90 210 -84", 8, INK) + line("M146 18 Q160 30 178 20", 6, PALE)
    s += at(bee, x, y, 1.0, 8 * math.cos(2 * a))
    k = 10 * (1 if int(p * 15) % 2 else -1)
    return s + "".join(line(f"M{x - 60 + 60 * j:.0f} {y + 150 + k * (1 if j % 2 else -1):.0f} l20 -24 l20 48 l20 -24", 14, C) for j in range(3))


def hiss(p, m):
    k = 14 * sin(p, 1)
    t = abs(sin(p, 3))
    s = room((SAND, "#D9B983"), 760) + oval(420, 850, 330, 50, "#C09C62")
    s += "".join('<ellipse cx="400" cy="%d" rx="%d" ry="52" fill="none" stroke="%s" stroke-width="74"/>' % (y, r, c) for y, r, c in ((820, 230, GREEN[1]), (760, 190, GREEN[0])))
    s += line(f"M560 740 C700 640 {380 + k:.0f} 560 {440 + k:.0f} 380", 84, GREEN[0]) + line(f"M556 730 C686 640 {372 + k:.0f} 560 {430 + k:.0f} 400", 14, YELLOW[0])
    x = 470 + k
    s += fill(f"M{x - 110:.0f} 330 C{x - 100:.0f} 220 {x + 60:.0f} 210 {x + 170:.0f} 300 L{x + 80:.0f} 340 Z", GREEN[0]) + fill(f"M{x - 110:.0f} 330 C{x - 80:.0f} 430 {x + 40:.0f} 430 {x + 150:.0f} {390} L{x + 60:.0f} 336 Z", GREEN[1]) + fill(f"M{x + 40:.0f} 326 L{x + 160:.0f} 304 L{x + 146:.0f} 388 Z", DEEP) + poly([(x + 118, 314), (x + 136, 311), (x + 128, 344)], PALE) + oval(x, 276, 26, 26, YELLOW[0]) + oval(x + 4, 276, 8, 22, INK)
    e = 150 + 120 * t
    s += line(f"M{x + 80:.0f} 346 L{x + e:.0f} 350 M{x + e:.0f} 350 l44 -26 M{x + e:.0f} 350 l44 22", 12, RED[0])
    return s + "".join(line(f"M{x + 300:.0f} {y} l{100 + 40 * t:.0f} {dy}", 16, C) for y, dy in ((250, -50), (350, 0), (450, 50)))


def snore(p, m):
    q = p
    up = key(q, (0, 0), (.45, 1), (.55, 1), (1, 0))
    s = room(("#56618A", "#454E72"), 1000) + oval(820, 190, 60, 60, LEMON) + oval(848, 174, 52, 52, "#56618A") + star(690, 160, .5, LEMON) + star(120, 190, .5, LEMON)
    s += box(60, 560, 480, 210, 90, PALE) + box(0, 740, 960, 260, 30, WOOD[0])
    o = q > .5
    s += at(big_side(DARK, BLACK, "short", 0, mouth="wide" if o else "small", extra="moustache"), 330, 540, 1.9, -78)
    s += fill(f"M430 700 C560 {560 - 90 * up:.0f} 800 {560 - 90 * up:.0f} 1000 640 L1000 900 L430 900 Z", NAVY[0]) + line(f"M430 700 C560 {560 - 90 * up:.0f} 800 {560 - 90 * up:.0f} 1000 640", 40, PALE)
    if o:
        t = (q - .5) * 2
        s += arcs(420, 340, -55, min(.99, t * 1.1), 1.25)
        j = 12 * sin(p, 10)
        s += line(f"M250 {300 + j:.0f} l22 -26 l22 52 l22 -52 l22 26", 14, C)
    else:
        s += arrow(520, 330, 128, 110, 22, PALE)
    return s


def bark(p, m):
    q = p * 2 % 1
    o = key(q, (0, 0), (.2, 1), (.5, 1), (.7, 0), (1, 0))
    s = room((MINT, GRASS), 800)
    b = turn(line("M150 640 Q70 560 110 470", 40, "#B9743F"), 14 * sin(p, 4), 150, 640) + "".join(line(f"M{x} 660 L{x + 6} 850", 58, c) for x, c in ((230, "#96592F"), (500, "#96592F"))) + fill("M120 560 C160 470 460 520 540 440 L620 560 C620 680 560 730 460 730 L220 730 C130 730 100 640 120 560 Z", "#B9743F") + "".join(line(f"M{x} 680 L{x} 860", 60, "#B9743F") for x in (180, 550)) + "".join(oval(x + 14, 862, 46, 22, PALE) for x in (180, 550)) + fill("M430 720 C520 700 600 640 620 560 L560 520 Q520 640 430 720 Z", "#F0D9B0")
    h = fill("M-120 -90 C-60 -150 60 -140 90 -70 L210 -40 C240 -20 230 20 190 20 L80 30 C60 70 -60 90 -110 40 C-150 0 -150 -60 -120 -90 Z", "#B9743F")
    h += turn(fill("M20 26 L180 30 C190 70 120 90 60 84 Z", "#96592F") + fill("M50 34 L170 34 L150 58 L64 62 Z", RED[0]), 24 * o, 20, 30) + (poly([(120, 18), (140, 18), (131, 44)], PALE) if o > .3 else "") + oval(214, -34, 26, 22, INK) + eye(40, -62, 1.0, (4, 0), size=1.5) + line("M20 -102 L70 -94", 10, "#6B3F25") + fill("M-110 -96 C-180 -80 -190 30 -140 70 C-90 60 -70 -30 -60 -90 Z", "#7A4526")
    s += b + at(h, 590, 430 - 14 * o, 1.1, -14 * o) + box(500, 540, 120, 26, 12, RED[0], 'transform="rotate(-36 560 550)"')
    return s + arcs(800, 380, -10, on(q, .1, .72), 1.0)


def roar(p, m):
    o = key(p, (0, 0), (.25, 1), (.75, 1), (.95, 0), (1, 0))
    j = 6 * sin(p, 12) if o > .9 else 0
    s = room((LEMON, "#E3C97A"), 1000)
    x, y = 480 + j, 500
    s += "".join(turn(fill(f"M{x - 70} {y - 210} Q{x} {y - 370 - 20 * o:.0f} {x + 70} {y - 210} Z", WOOD[1] if k % 2 else "#8A4F22"), 24 * k, x, y) for k in range(15)) + oval(x, y, 262, 262, WOOD[1])
    s += oval(x - 150, y - 170, 50, 50, "#D9963F") + oval(x + 150, y - 170, 50, 50, "#D9963F") + fill(f"M{x - 190} {y - 60} C{x - 190} {y - 230} {x + 190} {y - 230} {x + 190} {y - 60} C{x + 190} {y + 120 + 60 * o:.0f} {x + 90} {y + 200 + 60 * o:.0f} {x} {y + 200 + 60 * o:.0f} C{x - 90} {y + 200 + 60 * o:.0f} {x - 190} {y + 120 + 60 * o:.0f} {x - 190} {y - 60} Z", "#E9AE54")
    s += "".join(at(eye(0, 0, 1 - .3 * o, (0, 0), size=1.9), x + d * 84, y - 60) + line(f"M{x + d * 134} {y - 118 - 8 * o:.0f} L{x + d * 48} {y - 96 + 16 * o:.0f}", 18, "#8A4F22") for d in (-1, 1))
    s += oval(x - 48, y + 50, 72, 54, "#F7D9A0") + oval(x + 48, y + 50, 72, 54, "#F7D9A0") + fill(f"M{x - 46} {y - 14} L{x + 46} {y - 14} L{x} {y + 34} Z", INK)
    if o > .05:
        h = 130 * o
        s += fill(f"M{x - 96} {y + 74} Q{x} {y + 40} {x + 96} {y + 74} L{x + 76} {y + 74 + h:.0f} Q{x} {y + 100 + h:.0f} {x - 76} {y + 74 + h:.0f} Z", DEEP) + oval(x, y + 74 + h * .82, 50, 24 * o + 2, TONGUE)
        s += "".join(poly([(x + d * 78, y + 72), (x + d * 44, y + 62), (x + d * 58, y + 72 + 56 * o)], PALE) + poly([(x + d * 66, y + 76 + h), (x + d * 38, y + 84 + h), (x + d * 54, y + 76 + h - 36 * o)], PALE) for d in (-1, 1))
    else:
        s += line(f"M{x - 60} {y + 90} Q{x} {y + 120} {x + 60} {y + 90}", 10, "#8A4F22")
    if o > .5:
        s += "".join(arcs(480 + d * 270, 560, 0 if d > 0 else 180, .5 + .49 * abs(sin(p, 3)), 1.15) for d in (-1, 1))
    return s


def drip(p, m):
    q = p * 2 % 1
    s = room((SKY, "#A3C6DC"), 1000) + box(0, 170, 330, 84, 20, STEEL2) + fill("M250 170 L520 170 C600 170 640 220 640 300 L640 380 L540 380 L540 310 C540 270 520 254 490 254 L250 254 Z", STEEL) + box(526, 366, 128, 34, 10, STEEL2) + box(330, 110, 60, 70, 8, STEEL2) + box(270, 84, 180, 40, 20, RED[0])
    s += oval(590, 850, 300, 56, WATER) + oval(590, 846, 270, 44, WATER3)
    if q < .35:
        s += drop(590, 420 + 14 * q / .35, .5 + 1.0 * q / .35, WATER2)
    elif q < .62:
        t = (q - .35) / .27
        s += drop(590, 440 + 390 * t * t, 1.5, WATER2) + dots([(590, 420 + 390 * t * t - 60 - 40 * k) for k in range(2) if 420 + 390 * t * t - 60 - 40 * k > 420], PALE, 9)
    if q > .6:
        t = (q - .6) / .4
        s += "".join(f'<ellipse cx="590" cy="846" rx="{60 + 200 * t - 60 * k:.0f}" ry="{12 + 34 * t - 10 * k:.0f}" fill="none" stroke="{WATER2}" stroke-width="10"/>' for k in range(2) if 60 + 200 * t - 60 * k > 20 and 12 + 34 * t - 10 * k > 3)
        s += "".join(drop(590 + dx * (1 + t), 800 - 300 * t * (1 - t), .5, WATER2) for dx in (-60, 60) if t < .8) + arcs(730, 760, -30, on(t, 0, .9), .8) + arcs(450, 760, 210, on(t, 0, .9), .8)
    return s


def clap(p, m):
    q = p * 3 % 1
    t = key(q, (0, 1), (.3, 0), (.5, 0), (1, 1))
    hit = .28 < q < .66
    s = room((PINK, "#E3A49E"), 1000)

    def hand_(d, skin):
        g = line("M150 420 L40 120", 118, skin[0]) + line("M190 520 L110 310", 172, GREEN[0], BUTT) + box(-40, -100, 130, 250, 54, skin[0]) + "".join(line(f"M{-14 + 34 * k * .9:.0f} -60 L{-34 + 30 * k:.0f} {-226 - (16 if k in (1, 2) else 0)}", 40, skin[0]) for k in range(4)) + line("M-10 60 L-60 -20", 42, skin[0]) + "".join(line(f"M{4 + 31 * k} -70 L{-16 + 30 * k} -200", 4, skin[1]) for k in range(3))
        return g if d > 0 else group(g, "scale(-1 1)")
    s += at(hand_(-1, WHEAT), 440 - 150 * t, 520, 1.0, -10 - 14 * t) + at(hand_(1, WHEAT), 520 + 150 * t, 520, 1.0, 10 + 14 * t)
    return s + (rays(480, 420, 270, 380, (205, 235, 305, 335), 26, C) + rays(480, 420, 250, 350, (180, 0, 270), 22, C) if hit else "")


TILES = [
    ("ring", ring_, ALL, 2 / 3, .2), ("whistle", whistle, ALL, 1 / 3, .3), ("creak", creak, ALL, 1 / 3, .4), ("bang", bang, ALL, 1 / 3, .5),
    ("knock", knock, ALL, 1 / 3, .14), ("tick", tick_, ALL, 1 / 3, .45), ("click", click, ALL, 1 / 3, .22), ("beep", beep, ALL, 1 / 3, .1),
    ("honk", honk, ALL, 1 / 3, .3), ("crash", crash, ALL, 1 / 3, .5), ("pop", pop, ALL, 1 / 3, .2), ("sizzle", sizzle, ALL, 1 / 3, .3),
    ("bark", bark, ALL, 1 / 3, .22), ("roar", roar, ALL, 1 / 3, .5), ("hiss", hiss, ALL, 1 / 3, .15), ("buzz", buzz, ALL, 1 / 3, .1),
    ("snore", snore, ALL, 1 / 3, .85), ("clap", clap, ALL, 1 / 3, .13), ("drip", drip, ALL, 1 / 3, .4), ("boom", boom, ALL, 1 / 3, .48),
]

if __name__ == "__main__":
    save("sounds", TILES)
