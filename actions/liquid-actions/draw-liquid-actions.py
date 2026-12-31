#!/usr/bin/env python3
"""Draws the twenty "Liquid actions" and saves each as a 960 x 960 WebP with no words.

The same blue water in every tile, so that only what it does changes.
Run: python3 draw-liquid-actions.py        the grid GIF: python3 ../build-grid-gif.py liquid-actions
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Liquid actions"
COLS = 4
COLOURS = 64

A, B, C, D = ("#FBEBC8", "#E3C98F"), ("#F9D9D0", "#E3A49E"), ("#D2EAD4", "#9CCBA6"), ("#E2D9F0", "#BFA9D3")


def tumbler(x, y, level, w=130, h=330, top_wave=0, inner=""):
    """A glass that stands on y; water up to level (0 to 1)."""
    s = oval(x, y + 10, w, 15, "#000000", 'fill-opacity=".10"') + fill(f"M{x - w} {y - h} L{x + w} {y - h} L{x + w - 26} {y} L{x - w + 26} {y} Z", PALE, 'fill-opacity=".6"')
    if level > 0:
        q = 26 * (1 - level)
        t = y - 10 - (h - 10) * level
        s += fill(f"M{x - w + 8 + q:.0f} {t:.0f} L{x + w - 8 - q:.0f} {t:.0f} L{x + w - 32} {y - 10} L{x - w + 32} {y - 10} Z", WATER) + oval(x, t, w - 8 - q, 13 + top_wave, WATER3)
    return s + inner + line(f"M{x - w} {y - h} L{x - w + 26} {y} L{x + w - 26} {y} L{x + w} {y - h}", 12, "#7FA9C0")


def puddle(x, y, w, c=WATER):
    return oval(x, y, w, w * .16, c) + oval(x - w * .3, y - w * .03, w * .3, w * .035, WATER3) if w > 4 else ""


def tap(x=480, y=120, on=True):
    """A tap whose mouth is at x, y + 180."""
    s = line(f"M-40 {y + 60} L{x - 60} {y + 60} Q{x} {y + 60} {x} {y + 130}", 66, STEEL) + line(f"M-40 {y + 42} L{x - 70} {y + 42}", 12, STEEL3) + box(x - 50, y + 130, 100, 44, 12, STEEL2)
    return s + box(x - 190, y - 30, 30, 70, 8, STEEL2) + box(x - 250, y - 60, 150, 40, 20, RED[0])


def bucket(x, y, level, z=1.0, c=RED):
    s = oval(x, y - 300 * z, 190 * z, 40 * z, c[1])
    if level > 0:
        s += oval(x, y - (20 + 270 * level) * z, (140 + 46 * level) * z, (28 + 10 * level) * z, WATER)
    s += fill(f"M{x - 190 * z:.0f} {y - 300 * z:.0f} A{190 * z:.0f} {40 * z:.0f} 0 0 0 {x + 190 * z:.0f} {y - 300 * z:.0f} L{x + 140 * z:.0f} {y:.0f} Q{x} {y + 30 * z:.0f} {x - 140 * z:.0f} {y:.0f} Z", c[0])
    return s + line(f"M{x - 178 * z:.0f} {y - 220 * z:.0f} Q{x} {y - 168 * z:.0f} {x + 178 * z:.0f} {y - 220 * z:.0f}", 12 * z, c[1])


def pour(p, m):
    f = key(p, (0, 0), (.14, 0), (.28, 1), (.74, 1), (.88, 0), (1, 0))
    v = key(p, (0, .04), (.26, .04), (.76, .8), (.93, .8), (1, .04))
    s = room(A, 740)
    top = 780 - 320 * v
    if f > .7:
        s += line(f"M366 330 C340 380 340 460 340 {top:.0f}", 36, WATER) + line(f"M360 340 C336 390 334 460 334 {top:.0f}", 8, WATER3)
    s += tumbler(340, 790, v)
    jug = fill("M-130 -170 L120 -170 L104 160 Q100 180 80 180 L-90 180 Q-110 180 -114 160 Z", PALE, 'fill-opacity=".75"') + fill(f"M-126 {-100 + 120 * v:.0f} L{114 - 10 * v:.0f} {-100 + 120 * v:.0f} L104 160 Q100 180 80 180 L-90 180 Q-110 180 -114 160 Z", WATER) + fill("M-130 -170 L-190 -196 L-110 -120 Z", PALE) + line("M-190 -196 L-130 -168 L-114 160 Q-110 180 -90 180 L80 180 Q100 180 104 160 L120 -170 Z", 11, "#7FA9C0") + line("M112 -110 C230 -120 230 90 106 90", 30, "#7FA9C0") + fist(BROWN, (GREEN[0], YELLOW[0]), 204, -10, .84, -84)
    return s + at(jug, 570 - 20 * f, 320 - 20 * f, 1.0, -56 * f)


def fill_(p, m):
    v = key(p, (0, .02), (.86, .96), (.94, .96), (1, .02))
    s = room(C, 760)
    y = 800 - 20 - 270 * v
    s += oval(480, 812, 170, 18, "#84B58E")
    b = bucket(480, 800, v)
    s += b.split("<path", 1)[0] + (box(462, 290, 36, y - 290, 8, WATER) + line(f"M474 300 L474 {y - 10:.0f}", 8, WATER3) if p < .88 else "") + "<path" + b.split("<path", 1)[1] + tap(480, 110)
    return s + arrow(800, 790, -90, 40 + 240 * v, 26, PALE)


def overflow(p, m):
    s = room(B, 740)
    q = p % 1
    s += puddle(480, 830, 420) + f'<ellipse cx="480" cy="830" rx="{300 + 120 * q:.0f}" ry="{44 + 20 * q:.0f}" fill="none" stroke="{WATER3}" stroke-width="8"/>'
    s += bucket(480, 800, 1, 1.0, GREEN) + box(456, 250, 48, 256, 8, WATER) + line("M472 270 L472 480", 9, WATER3) + tap(480, 90)
    s += oval(480, 498, 196, 42, WATER) + oval(480, 494, 120, 20, WATER3)
    w = 12 * sin(q)
    s += fill(f"M290 496 C284 580 300 {650 + w:.0f} 322 {700 + w:.0f} Q340 {730 + w:.0f} 356 {690 + w:.0f} Q372 {610 - w:.0f} 396 {640 - w:.0f} L404 824 L470 824 L472 {660 + w:.0f} Q492 {600 + w:.0f} 512 {650 + w:.0f} L520 {760 - w:.0f} Q540 {790 - w:.0f} 556 {750 - w:.0f} L562 {620 + w:.0f} Q576 {590 + w:.0f} 590 {630 + w:.0f} L592 824 L640 824 C650 700 676 600 670 496 Z", WATER)
    for k, x in enumerate((330, 436, 540, 616)):
        s += line(f"M{x} {530 + 190 * ((q * 2 + k * .3) % 1):.0f} l1 44", 9, WATER3)
    for k in range(4):
        t = (q * 2 + k / 4) % 1
        s += drop((330, 420, 560, 640)[k], 640 + 170 * t * t, .8, WATER)
    return s


def spill(p, m):
    t = key(p, (0, 0), (.16, 0), (.34, 1), (.94, 1), (1, 0))
    u = key(p, (0, 0), (.28, 0), (.7, 1), (.94, 1), (1, 0))
    s = room(D, 560) + box(0, 560, 960, 30, 0, "#A48BBE")
    s += puddle(430 - 40 * u, 700, 330 * u) + (fill(f"M330 640 C{330 - 100 * u:.0f} 640 {330 - 180 * u:.0f} 680 {330 - 160 * u:.0f} 710 L460 710 L470 650 Z", WATER) if u > .1 else "")
    g = tumbler(0, 0, .75 * (1 - u) + .12 * u if t < .5 else .2 * (1 - u), 100, 270)
    s += group(g, f"translate({620 - 60 * t:.0f} {680 - 70 * t:.0f}) rotate({-88 * t:.1f})")
    x = 880 - 110 * key(p, (0, 0), (.08, 0), (.22, 1), (.4, .6), (1, .6))
    s += line(f"M1010 420 L{x + 60:.0f} 560", 100, FAIR[0]) + line(f"M1010 420 L{x + 120:.0f} 505", 144, ORANGE[0], BUTT) + oval(x + 30, 580, 66, 58, FAIR[0]) + "".join(line(f"M{x + 20:.0f} {560 + 26 * k} L{x - 50:.0f} {560 + 28 * k}", 32, FAIR[0]) for k in range(3))
    if .24 < p < .6:
        w = (p - .24) / .3
        s += "".join(drop(400 - (90 + 40 * k) * w, 560 - 190 * math.sin(math.pi * min(1, w)) + 40 * k, .8, WATER) for k in range(3))
    return s


def drip(p, m):
    s = room(A, 780) + tap(480, 120)
    t = p * 2 % 1
    big_ = min(1, t / .4)
    if t < .4:
        s += drop(480, 316 + 16 * big_, .5 + 1.0 * big_, WATER)
    else:
        w = (t - .4) / .4
        if w < 1:
            s += drop(480, 332 + 440 * w * w, 1.5, WATER)
        else:
            w = (t - .8) / .2
            s += "".join(oval(480 + j * (30 + 60 * w), 790 - 60 * math.sin(math.pi * w), 9, 10, WATER) for j in (-1, 1))
    s += puddle(480, 822, 130)
    w = (t + .2) % 1
    return s + f'<ellipse cx="480" cy="822" rx="{40 + 130 * w:.0f}" ry="{8 + 24 * w:.0f}" fill="none" stroke="{PALE}" stroke-width="7" stroke-opacity="{1 - w:.2f}"/>'


def leak(p, m):
    s = room(B, 780)
    s += box(-20, 330, 1000, 130, 0, STEEL2) + box(-20, 346, 1000, 26, 0, STEEL) + box(180, 310, 60, 170, 10, "#7D8B95") + box(720, 310, 60, 170, 10, "#7D8B95")
    s += line("M440 350 L470 384 L452 412 L490 456", 13, INK) + line("M470 384 L506 392", 9, INK)
    for a, n in ((-150, 0), (-118, 1), (-62, 2), (-34, 3)):
        for k in range(4):
            t = (p * 2 + k / 4 + n * .11) % 1
            x, y = 476 + 330 * t * math.cos(math.radians(a)), 400 + 230 * t * math.sin(math.radians(a)) + 470 * t * t
            if y < 840:
                s += oval(x, y, 11, 13, WATER)
    s += line("M486 452 C500 540 488 640 494 800", 26, WATER) + line(f"M490 {480 + 260 * (p * 2 % 1):.0f} l2 50", 8, WATER3)
    return s + puddle(490, 836, 260 + 20 * m)


def flow(p, m):
    s = box(0, 0, 960, 960, 0, GRASS) + fill("M330 0 C180 220 760 380 560 560 C400 700 200 760 260 980 L760 980 C700 820 820 720 900 560 C980 340 560 260 640 0 Z", WATER)
    pts = [(480, 40), (440, 170), (560, 300), (700, 420), (700, 540), (600, 660), (510, 780), (500, 930)]

    def way(t):
        t = t % 1 * (len(pts) - 1)
        i = min(int(t), len(pts) - 2)
        f = t - i
        return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
    for dx in (-90, 0, 90):
        for k in range(5):
            u = (p + k / 5 + dx * .0011) % 1
            (x0, y0), (x1, y1) = way(max(0, u - .05)), way(u)
            if u > .05:
                s += line(f"M{x0 + dx:.0f} {y0:.0f} L{x1 + dx:.0f} {y1:.0f}", 13, WATER3)
    x, y = way(p)
    s += at(fill("M0 -50 C40 -20 36 30 0 54 C-36 30 -40 -20 0 -50 Z", ORANGE[0]) + line("M0 -46 L0 70", 7, ORANGE[1]), x, y, 1.0, 40 + 60 * sin(p))
    for x, y, r in ((140, 260, 60), (820, 180, 70), (110, 620, 56), (880, 800, 60)):
        s += oval(x, y, r, r * .7, GRASS2)
    return s + "".join(oval(x, y, 40, 28, STONE[1]) + oval(x - 8, y - 8, 26, 14, STONE[0]) for x, y in ((300, 330), (860, 640), (240, 830)))


def splash(p, m):
    s = room(("#CFE4F0", "#B9BFC6"), 700)
    down = key(p, (0, 0), (.1, 0), (.26, 1), (.8, 1), (1, 0))
    s += puddle(480, 800, 380)
    y = 330 + 300 * down
    for k in (-1, 1):
        s += fill(f"M{480 + k * 110 - 80} {y - 330:.0f} L{480 + k * 110 + 70} {y - 330:.0f} L{480 + k * 110 + 70} {y + 60:.0f} C{480 + k * 110 + 150} {y + 80:.0f} {480 + k * 110 + 160} {y + 150:.0f} {480 + k * 110 + 140} {y + 160:.0f} L{480 + k * 110 - 80} {y + 160:.0f} Z", YELLOW[0]) + box(480 + k * 110 - 84, y + 140, 230, 30, 10, YELLOW[1]) + box(480 + k * 110 - 90, y - 340, 170, 40, 10, YELLOW[1])
    if p > .24 and p < .82:
        w = (p - .24) / .56
        for i in range(16):
            a = math.radians(-172 + 164 * i / 15)
            r = (190 + 130 * (i * 7 % 5) / 4) * min(1, w * 2.6) + 90
            x, yy = 480 + 1.25 * r * math.cos(a), 800 + r * math.sin(a) * 1.1 + 460 * w * w
            if yy < 830:
                s += at(oval(0, 0, 17, 26, WATER), x, yy, 1.2 - .5 * w, math.degrees(a) + 90)
        s += "".join(fill(f"M{480 + k * 150} 800 Q{480 + k * (260 + 60 * w):.0f} {700 - 160 * math.sin(math.pi * min(1, w * 1.4)):.0f} {480 + k * (380 + 40 * w):.0f} 800 Z", WATER3) for k in (-1, 1)) if w < .7 else ""
    return s


def spray(p, m):
    q = p * 2 % 1
    on = q < .6
    s = room(C, 760) + plant(790, 830, 1.5)
    b = box(-90, 0, 180, 270, 30, "#8CC8EE") + box(-90, 90, 180, 180, 30, WATER) + box(-44, -50, 88, 60, 8, PALE) + fill("M-70 -130 L110 -130 L110 -80 L40 -50 L-50 -50 Z", RED[0]) + box(104, -122, 40, 32, 6, SLATE) + line(f"M60 -60 Q{70 - 20 * on} -20 {40 - 24 * on} 10", 20, RED[1])
    s += at(b, 250, 480, 1.05)
    s += line("M-40 760 L190 480", 110, DARK[0]) + line("M-60 800 L60 640", 156, PURPLE[0], BUTT) + "".join(line(f"M190 {460 + 40 * k} L{318} {470 + 40 * k}", 38, DARK[0]) for k in range(3))
    if on:
        for k in range(34):
            a = math.radians(-24 + 48 * (k * .618 % 1))
            r = 60 + 330 * ((k * .37 + q * 1.6) % 1)
            s += oval(400 + r * math.cos(a), 370 + r * math.sin(a) + .0004 * r * r, 7 + 3 * (k % 2), 7 + 3 * (k % 2), WATER if k % 3 else PALE)
    return s


def squirt(p, m):
    s = room(A, 780)
    t = min(1, p / .3) if p < .86 else 1 - (p - .86) / .14
    s += fill("M80 380 L420 380 L420 340 L470 340 L470 450 L420 450 L420 480 L270 480 L240 660 Q236 680 214 680 L150 680 Q128 680 132 656 L160 480 L80 480 Q50 480 50 440 L50 410 Q50 380 80 380 Z", GREEN[0]) + box(110, 310, 190, 90, 40, WATER) + box(110, 310, 190, 40, 20, WATER3) + box(466, 372, 44, 46, 8, ORANGE[0]) + line("M276 500 Q300 560 252 580", 18, GREEN[1])
    s += line("M-60 800 L150 600", 110, FAIR[0]) + line("M-80 830 L40 710", 156, NAVY[0], BUTT) + "".join(line(f"M130 {560 + 40 * k} L{246 - 6 * k} {550 + 40 * k}", 38, FAIR[0]) for k in range(3)) + line("M190 520 L262 512", 34, FAIR[0])
    pts = [(510 + 420 * u, 395 - 60 * u * (1 - u) * 4 + 230 * u * u) for u in [i / 14 for i in range(int(14 * t) + 1)]]
    if len(pts) > 1:
        s += line(path(*pts), 24, WATER) + line(path(*pts), 7, WATER3)
    if t > .9:
        s += "".join(oval(930 + 50 * math.cos(a + 6 * p), 620 + 50 * math.sin(a + 6 * p), 11, 11, WATER) for a in range(0, 6)) + puddle(900, 850, 130)
    return s


def tank(c, level=390):
    """A glass tank full of water; its wall is drawn by the second part."""
    s = room(c, 800) + box(90, 200, 780, 640, 20, PALE, 'fill-opacity=".55"') + box(102, level, 756, 440, 14, WATER)
    return s, line("M90 200 L90 820 Q90 840 110 840 L850 840 Q870 840 870 820 L870 200", 16, "#7FA9C0")


def ripples(p, level):
    return fill(f"M102 {level + 14} " + " ".join(f"q31.5 {-14 + 8 * sin(p + k / 4):.0f} 63 0" if k % 2 else f"q31.5 {10 - 8 * sin(p + k / 4):.0f} 63 0" for k in range(12)) + f" V{level + 30} H102 Z", WATER3)


def float_(p, m):
    a, b = tank(D)
    y = 400 + 10 * sin(p)
    boat = fill("M-190 -40 L190 -40 L120 70 L-120 70 Z", PALE) + fill("M0 -190 L-110 -40 L110 -40 Z", "#F1EDE2") + fill("M0 -190 L0 -40 L110 -40 Z", STONE[0]) + fill("M-190 -40 L0 -40 L-60 70 L-120 70 Z", "#F1EDE2") + line("M-190 -40 L-120 70 L120 70 L190 -40 L-190 -40", 6, STONE[1])
    return a + at(boat, 480, y - 10, 1.0, 5 * sin(p + .2)) + ripples(p, 392).replace("/>", ' fill-opacity=".9"/>') + b


def sink(p, m):
    a, b = tank(D)
    t = min(1, p / .7)
    y = 250 + 510 * (t ** 1.3) if p < .92 else 760
    s = a + "".join(ring(420 + 24 * math.sin(k * 2), y - 80 - 60 * k - 100 * (p * 2 % 1), 13 - 2 * k, 6, PALE) for k in range(4) if y - 80 - 60 * k - 100 * (p * 2 % 1) > 410)
    s += dots([(480, y - 90 - 46 * k) for k in range(5) if y - 90 - 46 * k > 220], "#D6EEFB", 14)
    s += at(ring(-60, 0, 46, 24, YELLOW[0]) + line("M-18 0 L120 0 M80 0 L80 42 M112 0 L112 50", 26, YELLOW[0]), 480, y, 1.05, 24 * sin(p, 1.5) * (1 - t) + 6)
    return s + ripples(p, 392) + b


def stir(p, m):
    a = 2 * math.pi * p
    s = room(C, 760)
    x = 480 + 70 * math.cos(a)
    top = 340
    s += oval(480, 810, 170, 18, "#84B58E") + fill("M280 260 L680 260 L640 800 L320 800 Z", PALE, 'fill-opacity=".6"') + fill(f"M288 {top} L672 {top} L632 786 L328 786 Z", WATER)
    for k in range(4):
        w = 150 - 26 * k
        s += f'<ellipse cx="480" cy="{430 + 90 * k}" rx="{w}" ry="{w * .2:.0f}" fill="none" stroke="{WATER3}" stroke-width="12" stroke-dasharray="{w * 1.5:.0f} {w * 1.1:.0f}" stroke-dashoffset="{-w * 2.6 * p * 2:.0f}" stroke-linecap="round"/>'
    s += line(f"M{x:.0f} 700 L{x + 90 - 40 * math.cos(a):.0f} 160", 22, STEEL2) + oval(x, 706, 34, 48, STEEL2) + oval(x - 4, 700, 24, 34, STEEL)
    s += oval(480, top, 192, 26, WATER3, 'fill-opacity=".55"') + line("M280 260 L320 800 L640 800 L680 260", 13, "#7FA9C0")
    hx = x + 96 - 43 * math.cos(a)
    return s + line(f"M1010 20 L{hx + 60:.0f} 130", 96, WHEAT[0]) + line(f"M1010 20 L{(hx + 1100) / 2:.0f} 70", 140, RED[0], BUTT) + oval(hx + 24, 150, 58, 52, WHEAT[0]) + line(f"M{hx + 10:.0f} 150 L{hx - 24:.0f} 200", 30, WHEAT[0])


def dissolve(p, m):
    t = key(p, (0, 0), (.14, 0), (.9, 1), (1, 1))
    s = room(A, 760)
    y = 250 + 440 * ease(p / .14) if p < .14 else 690
    g = 1 - t
    s += oval(480, 810, 170, 18, "#CBAE70") + fill("M280 260 L680 260 L640 800 L320 800 Z", PALE, 'fill-opacity=".6"') + fill("M288 330 L672 330 L632 786 L328 786 Z", WATER) + oval(480, 330, 190, 20, WATER3)
    if t > 0:
        for k in range(22):
            q = (p * 2 + k * .31) % 1
            s += oval(480 + (110 * math.sin(k * 2.4)) * (.4 + .6 * q), 720 - 380 * q, 7 + 6 * (k % 3), 7 + 6 * (k % 3), "#D6EEFB")
        s += "".join(oval(480 + 130 * math.cos(k * .9) * min(1, 1.6 * t), 700 - 60 * math.sin(k * 1.3) * t, 6, 6, PALE) for k in range(14))
    if g > .06:
        s += "".join(at(box(-52, -52, 104, 104, 10 + 34 * t, PALE) + box(-52, -52, 104, 30, 10 + 5 * t, "#F1EDE2"), 480 + dx * (1 - .3 * t), y + dy, g, a) for dx, dy, a in ((-60, 0, 8), (64, 6, -10)))
    return s + line("M280 260 L320 800 L640 800 L680 260", 13, "#7FA9C0")


def soak(p, m):
    t = key(p, (0, 0), (.12, 0), (.75, 1), (.94, 1), (1, 0))
    c = [round(a + (b - a) * t) for a, b in zip((0xF6, 0xC9, 0x4A), (0xC9, 0x93, 0x1E))]
    wet = "#%02X%02X%02X" % tuple(c)
    s = room(B, 700) + fill("M90 640 L870 640 L820 840 Q812 860 790 860 L170 860 Q148 860 140 840 Z", PALE) + oval(480, 640, 390, 52, "#E8E2D4") + oval(480, 650, 360 - 60 * t, 42 - 12 * t, WATER)
    h = 220 + 30 * t
    s += fill(f"M250 {680 - h:.0f} Q250 {660 - h:.0f} 280 {660 - h:.0f} L680 {660 - h:.0f} Q710 {660 - h:.0f} 710 {680 - h:.0f} L716 660 Q480 690 244 660 Z", YELLOW[0]) + fill(f"M{250 - 4 * t:.0f} {660 - h * t:.0f} Q480 {680 - h * t:.0f} {710 + 4 * t:.0f} {660 - h * t:.0f} L716 660 Q480 690 244 660 Z", wet)
    s += "".join(oval(x, y, r, r * .7, YELLOW[1] if y < 660 - h * t else "#A87A14") for x, y, r in ((310, 500, 16), (400, 550, 20), (500, 490, 15), (590, 560, 20), (650, 500, 14), (350, 610, 14), (470, 620, 17), (650, 620, 14)))
    if .1 < p < .8:
        for k, x in enumerate((330, 480, 630)):
            q = (p * 3 + k / 3) % 1
            s += arrow(x, 640 - 60 * q, -90, 60, 16, WATER2)
    return s + fill("M90 640 C180 720 780 720 870 640 L820 840 Q812 860 790 860 L170 860 Q148 860 140 840 Z", PALE) + line("M130 720 Q480 800 830 720", 14, NAVY[0])


def ice(x, y, z, a=0, c=("#BFE3F4", "#E6F5FB", "#93CDE8")):
    return at(fill("M-110 -50 L0 -110 L110 -50 L110 80 L0 140 L-110 80 Z", c[0]) + fill("M-110 -50 L0 -110 L110 -50 L0 14 Z", c[1]) + fill("M0 14 L110 -50 L110 80 L0 140 Z", c[2]) + line("M-84 -10 L-84 50", 12, PALE), x, y, z, a)


def freeze(p, m):
    t = key(p, (0, 0), (.1, 0), (.7, 1), (.94, 1), (1, 0))
    s = room(("#B9D3E6", "#93B6CF"), 760)
    flake = "".join(line(f"M0 0 L{60 * math.cos(math.radians(a)):.0f} {60 * math.sin(math.radians(a)):.0f} M{34 * math.cos(math.radians(a)):.0f} {34 * math.sin(math.radians(a)):.0f} L{50 * math.cos(math.radians(a + 24)):.0f} {50 * math.sin(math.radians(a + 24)):.0f} M{34 * math.cos(math.radians(a)):.0f} {34 * math.sin(math.radians(a)):.0f} L{50 * math.cos(math.radians(a - 24)):.0f} {50 * math.sin(math.radians(a - 24)):.0f}", 9, PALE) for a in range(0, 360, 60))
    s += "".join(at(flake, x, y, z, 90 * p) for x, y, z in ((140, 220, 1.2), (830, 240, 1.3), (110, 560, .8), (860, 560, .9)))
    s += oval(480, 812, 180, 18, "#7FA3BC") + fill("M290 300 L670 300 L640 800 L320 800 Z", PALE, 'fill-opacity=".5"')
    top = 420
    edge = top + 366 * (1 - t)
    s += fill(f"M298 {top} L662 {top} L634 786 L326 786 Z", WATER)
    if t > .02:                                                               # the ice grows down from the top
        s += fill(f"M298 {top} L662 {top} L{662 - 28 * t:.0f} {top + 366 * t:.0f} L560 {top + 366 * t + (24 if t < .95 else 0):.0f} L480 {top + 366 * t - 6:.0f} L400 {top + 366 * t + (24 if t < .95 else 0):.0f} L{298 + 28 * t:.0f} {top + 366 * t:.0f} Z", "#DDF1FA")
        s += line(f"M340 {top + 40} l60 70 l-20 60 M600 {top + 30} l-50 90 l30 50", 9, "#A9D6EC") + fill(f"M290 {top + 6} Q340 {top - 46 * t:.0f} 400 {top - 20 * t:.0f} Q480 {top - 66 * t:.0f} 560 {top - 20 * t:.0f} Q620 {top - 50 * t:.0f} 670 {top + 6} Z", "#EEF9FD")
    s += line("M290 300 L320 800 L640 800 L670 300", 13, "#7FA9C0")
    return s + (star(400, 560, 1.2, PALE) + star(580, 660, 1.0, PALE) if t > .95 else "")


def melt(p, m):
    t = key(p, (0, 0), (.08, 0), (.86, 1), (.94, 1), (1, 0))
    s = room(("#FCE3A6", "#EBC46A"), 700) + oval(150, 200, 90, 90, YELLOW[1]) + rays(150, 200, 116, 166 + 12 * m, range(0, 360, 45), 20, YELLOW[1])
    s += puddle(500, 800, 90 + 280 * t)
    z = 1.9 * (1 - .72 * t)
    s += fill(f"M{500 - 130 * z:.0f} {800 - 4} Q{500 - 120 * z:.0f} {800 - 60 * z:.0f} 500 {800 - 60 * z:.0f} Q{500 + 120 * z:.0f} {800 - 60 * z:.0f} {500 + 130 * z:.0f} 796 Z", WATER3) + ice(500, 796 - 126 * z, z)
    for k in range(3):
        q = (p * 3 + k / 3) % 1
        if .05 < p < .9:
            s += drop(500 + (-104, 104, 30)[k] * z, 796 - (60 - 60 * q) * z, .7, WATER)
    return s


def boil(p, m):
    s = room(C, 1000) + stove(480, 760, 420, p, 6)
    s += fill("M250 300 L710 300 L690 720 Q686 756 650 756 L310 756 Q274 756 270 720 Z", PALE, 'fill-opacity=".6"')
    w = " ".join(f"q28 {-30 - 16 * sin(p + k / 5, 2):.0f} 55 0" if k % 2 else f"q28 {16 + 10 * sin(p + k / 5, 2):.0f} 55 0" for k in range(8))
    s += fill(f"M258 400 {w} L682 720 Q678 744 648 744 L312 744 Q282 744 278 720 Z", WATER)
    for k in range(20):
        t = (p * 2 + k * .29) % 1
        r = 8 + 20 * t * (1 if k % 3 else .5)
        s += ring(300 + 360 * (k * .37 % 1), 724 - 300 * t, r, 6, PALE)
    return s + line("M250 300 L270 720 Q274 756 310 756 L650 756 Q686 756 690 720 L710 300", 14, "#7FA9C0") + line("M706 380 L820 380 L820 480", 30, SLATE) + steam((330, 480, 630), 270, p, h=70, w=24)


def drain(p, m):
    t = key(p, (0, 0), (.85, 1), (.93, 1), (1, 0))
    a = 360 * p * 2
    s = box(0, 0, 960, 960, 0, D[0]) + oval(480, 500, 430, 370, STEEL2) + oval(480, 490, 430, 370, PALE) + oval(480, 500, 360, 304, "#E3E8EB")
    r = 330 - 190 * t
    s += oval(480, 510, r, r * .84, WATER)
    for k in range(3):
        pts = [(480 + r * .92 * (1 - .09 * i) * math.cos(math.radians(a + 120 * k + 28 * i)), 510 + r * .92 * .84 * (1 - .09 * i) * math.sin(math.radians(a + 120 * k + 28 * i))) for i in range(10)]
        s += line(path(*pts), 15, WATER3)
    s += oval(480, 510, 62, 52, SLATE) + ring(480, 510, 66, 14, STEEL2) + line("M450 486 L510 534 M510 486 L450 534", 10, STEEL2)
    return s + box(440, 60, 80, 170, 20, STEEL) + box(456, 200, 48, 90, 14, STEEL2)


def evaporate(p, m):
    t = key(p, (0, 0), (.9, 1), (.95, 1), (1, 0))
    s = room(("#CFE8F5", "#D9C08A"), 640) + oval(790, 210, 90, 90, YELLOW[0]) + rays(790, 210, 116, 170 + 12 * m, range(0, 360, 45), 20, YELLOW[0])
    s += oval(430, 780, 370, 74, "#BFA468") + puddle(430, 780, 350 * (1 - .8 * t))
    for k in range(7):
        q = (p * 2 + k * .29) % 1
        x = 430 + (-210 + 70 * k) * (1 - .6 * t)
        s += line(f"M{x:.0f} {740 - 380 * q:.0f} q-22 -26 0 -52 t0 -52", 15, PALE, f'stroke-opacity="{(1 - q) * (1 if t < .97 else 0):.2f}"')
    return s


TILES = [
    ("pour", pour, ALL, 1 / 3, .5), ("fill", fill_, ALL, 1 / 3, .55), ("overflow", overflow, ALL, 2 / 3, .1), ("spill", spill, ALL, 1 / 3, .55),
    ("drip", drip, ALL, 2 / 3, .32), ("leak", leak, ALL, 2 / 3, .1), ("flow", flow, ALL, 1 / 3, .45), ("drain", drain, ALL, 1 / 3, .4),
    ("splash", splash, ALL, 1 / 3, .42), ("spray", spray, ALL, 2 / 3, .15), ("squirt", squirt, ALL, 1 / 3, .5), ("soak", soak, ALL, 1 / 3, .5),
    ("float", float_, ALL, 2 / 3, .2), ("sink", sink, ALL, 1 / 3, .42), ("stir", stir, ALL, 2 / 3, .1), ("dissolve", dissolve, ALL, 1 / 3, .5),
    ("freeze", freeze, ALL, 1 / 3, .5), ("melt", melt, ALL, 1 / 3, .45), ("boil", boil, ALL, 2 / 3, .1), ("evaporate", evaporate, ALL, 1 / 3, .5),
]

if __name__ == "__main__":
    save("liquid-actions", TILES)
