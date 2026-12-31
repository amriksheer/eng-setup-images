#!/usr/bin/env python3
"""Draws the twenty "Cooking verbs" and saves each as a 960 x 960 WebP with no words.

The food changes in every tile, because the change is the verb. One potato runs through peel, chop, boil and mash.
Run: python3 draw-cooking-verbs.py        the grid GIF: python3 ../build-grid-gif.py cooking-verbs
"""
import os
import random
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Cooking verbs"
COLS = 4
COLOURS = 80

SKIN, SKIN2, FLESH, FLESH2 = "#C9975A", "#A87840", "#F8E7A6", "#E6CC7C"
RED_, BLUE_ = (RED[0], YELLOW[0]), (NAVY[0], "#F4EFE4")
WALLS = [("#F8DDAA", "#E3B870"), ("#D3E5C2", "#A9C793"), ("#CFE4F0", "#9CC3DA"), ("#F9D9D0", "#E3A49E"), ("#E2D9F0", "#BFA9D3")]


def kitchen(k, floor=720):
    return room(WALLS[k], floor)


def potato(x, y, z=1.0, a=0, c=SKIN, d=SKIN2):
    return at(fill("M-120 10 C-130 -70 -60 -104 10 -96 C90 -92 134 -40 122 24 C112 86 40 104 -20 98 C-80 94 -114 66 -120 10 Z", c) + oval(-40, -30, 9, 6, d) + oval(40, 20, 9, 6, d) + oval(66, -36, 8, 5, d) + oval(-50, 44, 8, 5, d), x, y, z, a)


def board(x0=110, x1=850, y=700):
    return box(x0, y, x1 - x0, 46, 18, WOOD[0]) + box(x0, y + 26, x1 - x0, 24, 12, WOOD[1])


def knife(x, y, a=0, z=1.0):
    """A knife that points left; the edge is on y."""
    return at(fill("M-330 0 C-300 -60 -200 -84 0 -84 L0 0 Z", STEEL) + fill("M-330 0 C-250 -22 -120 -26 0 -26 L0 0 Z", STEEL3) + box(-6, -92, 200, 62, 26, INK), x, y, z, a)


def peel(p, m):
    t = key(p, (0, 0), (.1, 0), (.7, 1), (.85, 1), (1, 0))
    s = kitchen(0, 1000) + arm(WHEAT, RED, ((-60, 980), (150, 800), (300, 600)), 100, .8, 0)
    s += fill("M210 560 C200 480 260 420 330 430 L420 620 C360 690 240 680 210 560 Z", WHEAT[0])
    s += at(potato(0, 0, 1.9, -20), 480, 480)
    # the peeled strip grows downwards
    y1 = 330 + 330 * t
    s += line(f"M560 330 Q{640} {330 + 165 * t:.0f} {590 - 10 * t:.0f} {y1:.0f}", 96, FLESH) + line("M430 320 Q470 480 440 640", 92, FLESH)
    if t > .05:
        s += line(f"M{618} {y1 + 10:.0f} q60 {40 + 70 * t:.0f} 10 {60 + 130 * t:.0f} t{20} {40 + 70 * t:.0f}", 44, SKIN) + line(f"M{618} {y1 + 10:.0f} q60 {40 + 70 * t:.0f} 10 {60 + 130 * t:.0f}", 10, SKIN2)
    for a, b in ((330, 470), (330, 530), (340, 590)):
        s += line(f"M260 {b + 10} L{a + 50} {b}", 46, WHEAT[0]) + oval(a + 56, b - 1, 12, 14, NAIL[WHEAT])
    tool = line("M-60 -10 L60 -10", 22, STEEL2) + line("M-60 -10 C-60 -80 60 -80 60 -10 M0 -62 L0 -110", 20, STEEL2) + box(-30, -330, 60, 230, 28, GREEN[0])
    hand = fist(WHEAT, RED_, 0, -210, .78, 150)
    return s + at(tool + hand, 600, y1 - 6, 1, 24)


def chop(p, m):
    up = abs(cos(p, .5)) ** .7
    s = kitchen(1) + board()
    r = random.Random(4)
    for k in range(13):
        s += box(140 + (k * 37) % 230, 654 - 40 * (k % 3) * (k % 2), 46, 46, 8, FLESH if k % 2 else FLESH2, f'transform="rotate({r.randint(-20, 20)} {163 + (k * 37) % 230} {677 - 40 * (k % 3) * (k % 2)})"')
    s += fill("M430 700 L430 560 C500 530 640 540 680 620 C690 660 680 690 660 700 Z", FLESH) + "".join(line(f"M{x} 552 L{x} 694", 6, FLESH2) for x in (470, 512)) + line("M432 620 L540 614", 6, FLESH2)
    s += arm(BROWN, BLUE, ((1010, 880), (920, 760), (690, 620)), 92, .7, 0) + "".join(line(f"M720 {600 + 26 * k} L{600 + 10 * k} {576 + 34 * k}", 42, BROWN[0]) for k in range(3))
    y = 694 - 190 * up
    return s + knife(560, y, 14 * up, 1.1) + arm(BROWN, BLUE, ((1040, 100), (900, 200), (690, y - 60)), 92, .72, 0) + at(oval(0, 0, 66, 54, BROWN[0]) + "".join(line(f"M{-40 + 28 * k} -22 L{-46 + 28 * k} 26", 26, BROWN[0]) + line(f"M{-26 + 28 * k} -16 L{-30 + 28 * k} 22", 4, BROWN[1]) for k in range(4)), 690, y - 60, 1.1)


def grate(p, m):
    y = 330 + 190 * m
    s = kitchen(2) + oval(400, 730, 300, 34, "#8AB2CB")
    r = random.Random(2)
    s += "".join(line(f"M{400 + r.randint(-190, 190)} {712 - r.randint(0, 46)} q14 -22 34 -8", 12, ORANGE[0]) for _ in range(34))
    s += prop("kitchen-utensils", "grater", 400, 430, .92, 0)
    for k in range(4):
        t = (p * 2 + k / 4) % 1
        s += line(f"M{250 - 20 * (k % 2)} {470 + 210 * t:.0f} q10 -18 28 -6", 12, ORANGE[0])
    c = fill("M-10 -50 L230 -40 Q250 0 230 40 L-10 50 Q-30 0 -10 -50 Z", ORANGE[0]) + line("M60 -40 L70 10 M130 30 L124 -10", 7, ORANGE[1]) + "".join(line(f"M236 0 L{310} {d}", 16, GREEN[0]) for d in (-40, 0, 40))
    s += at(c, 490 + 34 * m, y, 1, -8) + arm(DARK, YELLOW, ((1020, 780), (960, 560), (700, y + 6)), 96, .72, 0)
    return s + "".join(line(f"M700 {y - 34 + 30 * k:.0f} L{588 + 6 * k} {y - 36 + 28 * k:.0f}", 40, DARK[0]) for k in range(4)) + oval(710, y + 6, 62, 66, DARK[0])


def crush(p, m):
    hop = (1 - m) ** 2
    s = kitchen(4) + oval(480, 768, 240, 26, "#A78FBE")
    s += fill("M230 420 C240 600 330 690 480 690 C630 690 720 600 730 420 Z", "#7D8B95") + oval(480, 420, 250, 62, "#97A3AA") + oval(480, 428, 214, 46, "#4A545E")
    r = random.Random(3)
    for k in range(20):
        a = r.uniform(-150, 150)
        s += oval(480 + a, 432 + r.uniform(-14, 16) - 70 * hop * (k % 4 == 0), 15, 10, r.choice(("#4E8F3A", "#D9B56A", "#C2413A", "#F2E3A6")))
    y = 420 - 170 * (1 - m)
    s += box(446, y - 300, 68, 300, 30, STEEL2) + box(446, y - 300, 20, 300, 10, STEEL) + box(424, y - 60, 112, 84, 36, "#6B7884") + fist(FAIR, (GREEN[0], YELLOW[0]), 480, y - 210, .92, -78)
    s += fill("M230 420 C240 600 330 690 480 690 C630 690 720 600 730 420 C690 500 270 500 230 420 Z", "#8C99A3") + box(350, 680, 260, 90, 24, "#7D8B95") + line("M276 520 C300 600 350 640 420 656", 14, STEEL)
    return s


def mix(p, m):
    a = 2 * math.pi * p
    s = kitchen(1, 1000) + oval(480, 500, 390, 376, NAVY[1]) + oval(480, 480, 390, 376, NAVY[0]) + oval(480, 480, 330, 318, "#F4EFE4")
    arms = ""
    for j, c in ((0, ORANGE[0]), (math.pi, ORANGE[0]), (math.pi / 2, "#F6C9A0"), (3 * math.pi / 2, "#F6C9A0")):
        q = [(480 + r * math.cos(a + j - r * .009), 480 + r * .96 * math.sin(a + j - r * .009)) for r in range(20, 300, 22)]
        arms += line(path(*q), 60, c)
    s += arms
    x, y = 480 + 170 * math.cos(a + .6), 480 + 160 * math.sin(a + .6)
    s += oval(x, y, 74, 56, WOOD[1]) + oval(x, y - 6, 62, 44, WOOD[0]) + line(f"M{x + 20:.0f} {y - 6:.0f} L{x + 230:.0f} {y - 170:.0f}", 34, WOOD[0])
    return s + arm(BROWN, RED, ((1060, y - 420), (1000, y - 300), (x + 196, y - 144)), 100, .74, 62)


def whisk(p, m):
    k = sin(p, 2)
    s = kitchen(3) + oval(440, 770, 220, 24, "#D08D86")
    s += oval(440, 440, 280, 66, STEEL2) + oval(440, 452, 256, 50, YELLOW[0])
    s += "".join(oval(440 + 170 * math.cos(1.3 * i + a), 452 + 26 * math.sin(1.3 * i + a), 13 + 4 * (i % 3), 10 + 3 * (i % 3), "#FBE49A") for i in range(9) for a in (6.28 * p,))
    w = "".join(f'<ellipse cx="0" cy="-90" rx="{r}" ry="130" fill="none" stroke="{SLATE}" stroke-width="9"/>' for r in (18, 48, 76)) + box(-22, -470, 44, 270, 20, RED[0]) + fist(WHEAT, BLUE_, 0, -350, .82, -80)
    s += at(w, 440 + 96 * k, 500, 1, 16 * k + 6)
    for x, y in ((250, 330), (330, 280), (620, 300), (660, 360)):
        s += oval(x, y - 30 * abs(sin(p, 2)), 11, 13, YELLOW[0])
    return s + fill("M160 440 C170 640 260 770 440 770 C620 770 710 640 720 440 C690 520 190 520 160 440 Z", STEEL) + line("M206 560 C230 640 280 690 340 712", 18, PALE)


def knead(p, m):
    s = kitchen(0) + oval(480, 742, 330, 26, "#C99B54")
    w, h = 250 + 60 * m, 210 - 90 * m
    s += fill(f"M{480 - w:.0f} 740 C{480 - w - 20:.0f} {740 - h:.0f} {400} {740 - h * 1.25:.0f} 480 {740 - h * (1.2 - .45 * m):.0f} C560 {740 - h * 1.25:.0f} {480 + w + 20:.0f} {740 - h:.0f} {480 + w:.0f} 740 Z", "#F6E6C4")
    s += line(f"M{420} {690 - 20 * (1 - m):.0f} q60 {24} 120 0", 9, "#E3C98F")
    y = 740 - h * 1.05
    for k in (-1, 1):
        f = fist(FAIR, (GREEN[0], YELLOW[0]), 0, 0, 1.05, 0)
        s += at(group(f, "rotate(180)"), 480 + k * 110, y - 40, 1, k * -16)
    return s + "".join(oval(x, y0, 9, 5, PALE) for x, y0 in ((130, 770), (190, 790), (780, 776), (850, 800), (700, 800)))


def roll(p, m):
    w = 230 + 60 * p if p < .8 else 290 - 60 * (p - .8) / .2
    s = kitchen(2, 1000) + oval(480, 500, 400, 330, "#A9692F") + oval(480, 480, 400, 330, "#D29A5B") + oval(480, 486, w, w * .8, "#E2BE86") + oval(480, 480, w, w * .8, "#F6E2BC")
    y = 340 + 260 * abs(2 * ((p * 1.5) % 1) - 1)
    pin = line("M150 0 L810 0", 34, "#7A4526") + box(250, -46, 460, 92, 42, "#B9713C") + box(270, -30, 420, 20, 10, "#D08B54") + fist(DARK, RED_, 196, 4, .92, 12) + fist(DARK, RED_, 764, 4, .92, -12, True)
    return s + shift(pin, 0, y)


def pour(p, m):
    f = key(p, (0, 0), (.16, 0), (.3, 1), (.76, 1), (.9, 0), (1, 0))
    s = kitchen(3)
    lvl = key(p, (0, 0), (.25, 0), (.8, 1), (.92, 1), (1, 0))
    s += box(600, 560, 300, 40, 20, INK) + oval(400, 520, 230, 50, SLATE) + oval(400, 530, 206, 38, "#2A3038")
    s += oval(400, 556 - 26 * lvl, 180 + 26 * lvl, 30 + 8 * lvl, PALE)
    if f > .7:
        s += line(f"M400 236 C392 300 400 420 400 {556 - 26 * lvl:.0f}", 38, PALE)
    s += fill("M170 520 L200 700 Q210 726 240 726 L560 726 Q590 726 600 700 L630 520 C600 590 200 590 170 520 Z", SLATE)
    jug = fill("M-130 -150 L120 -150 L100 150 L-110 150 Z", ORANGE[0]) + fill("M-130 -150 L-196 -176 L-100 -110 Z", ORANGE[0]) + oval(-4, -150, 126, 26, PALE) + line("M110 -100 C220 -110 220 90 104 90", 34, ORANGE[1]) + fist(BROWN, BLUE_, 196, 0, .8, -86)
    return s + at(jug, 590 - 10 * f, 300 - 20 * f, 1, -58 * f)


def sprinkle(p, m):
    s = kitchen(1)
    s += oval(440, 744, 330, 26, "#8FB277") + fill("M180 660 C240 500 340 560 400 520 C460 470 560 540 600 530 C660 520 700 590 710 660 Z", "#7DB356")
    for x, y, c in ((260, 610, RED[0]), (360, 580, YELLOW[0]), (450, 570, RED[0]), (540, 590, "#F2E3A6"), (620, 610, RED[0]), (320, 640, "#F2E3A6"), (490, 636, ORANGE[0]), (410, 640, "#4E8F3A")):
        s += oval(x, y, 44, 32, c)
    r = random.Random(7)
    for k in range(30):
        x, y = r.uniform(-1, 1), (r.random() + p) % 1
        s += oval(440 + x * (40 + 130 * y), 330 + 280 * y, 9, 9, PALE)
    s += fill("M150 650 L730 650 C720 730 640 752 560 752 L320 752 C240 752 160 730 150 650 Z", NAVY[0]) + box(136, 636, 608, 36, 18, "#5B8DBD")
    x = 18 * sin(p, 2)
    h = forearm(1000, -40, 640, 180, WHEAT[0], RED, 100, .5) + fill("M700 110 C620 80 520 130 500 200 C500 260 580 290 640 270 C700 250 730 180 700 110 Z", WHEAT[0])
    for a, b, q, d in ((560, 160, 420, 296), (590, 210, 452, 310), (620, 240, 486, 318)):
        h += line(f"M{a} {b} Q{a - 90} {b + 30} {q} {d}", 44, WHEAT[0])
    return s + shift(h + line("M540 140 C450 160 400 220 404 290", 44, WHEAT[0]) + oval(404, 296, 11, 13, NAIL[WHEAT]), x, 0)


def pot(front, inside, y=430):
    """A wide pot on the stove, cut open so that the food shows."""
    s = line("M180 520 L110 520 M780 520 L850 520", 34, STEEL2) + fill(f"M180 {y} L780 {y} L764 690 Q756 740 700 740 L260 740 Q204 740 196 690 Z", STEEL)
    return s + inside + front


def boil(p, m):
    s = kitchen(4, 1000) + stove(480, 744, 460, p, 6)
    s += pot("", "")
    s += fill("M210 500 L750 500 L738 690 Q730 716 700 716 L260 716 Q230 716 222 690 Z", WATER) + fill("M210 500 " + " ".join(f"q34 {-22 - 10 * sin(p, 2) if k % 2 else -34 + 10 * sin(p, 2):.0f} 67.5 0" for k in range(8)) + " Z", WATER3)
    for k, x in enumerate((320, 480, 640)):
        s += potato(x, 600 + 12 * sin(p + k / 3, 2), .62, 30 * k, SKIN, SKIN2)
    for k in range(12):
        t = (p * 2 + k * .29) % 1
        s += oval(240 + 480 * (k * .37 % 1), 700 - 210 * t, 9 + 9 * t, 9 + 9 * t, "#D6EEFB")
    return s + line("M180 430 L780 430", 22, STEEL2) + steam((330, 480, 630), 380, p, h=80, w=22)


def fry(p, m):
    s = kitchen(0, 1000) + stove(430, 744, 420, p, 6)
    s += box(660, 500, 330, 46, 20, INK) + fill("M130 480 L730 480 C710 660 620 740 430 740 C240 740 150 660 130 480 Z", SLATE) + oval(430, 480, 300, 64, "#55616D") + oval(430, 492, 268, 48, "#E3A21F")
    for k, (x, y) in enumerate(((290, 480), (420, 510), (560, 484), (440, 462))):
        b = 6 * sin(p + k / 4, 2)
        s += oval(x, y + b, 70, 34, "#B9681F") + oval(x, y - 8 + b, 60, 26, "#E09A3A") + oval(x - 20, y - 14 + b, 10, 5, "#F6C874")
    for k in range(14):
        t = (p * 2 + k * .31) % 1
        an = 2.4 * k
        s += oval(430 + 240 * math.cos(an), 492 + 40 * math.sin(an), 6 + 9 * t, 5 + 6 * t, "#FBE08A")
    for k in range(6):
        t = (p * 2 + k / 6) % 1
        s += oval(230 + 80 * k, 470 - 380 * t * (1 - t) * (1 + .3 * (k % 3)), 9, 11, YELLOW[0])
    return s


def steam_(p, m):
    up = key(p, (0, 0), (.15, 0), (.4, 1), (.75, 1), (1, 0))
    s = kitchen(1, 1000) + stove(480, 760, 420, p, 6) + box(250, 680, 460, 80, 20, STEEL2)
    s += box(210, 500, 540, 180, 24, "#D9B06A") + "".join(box(210, y, 540, 16, 0, WOOD[1]) for y in (530, 640)) + oval(480, 500, 270, 54, WOOD[1]) + oval(480, 504, 246, 42, "#EBCF97")
    for x, y in ((340, 496), (480, 510), (620, 496), (410, 478), (550, 478)):
        s += fill(f"M{x - 58} {y + 14} C{x - 50} {y - 50} {x + 50} {y - 50} {x + 58} {y + 14} Q{x} {y + 34} {x - 58} {y + 14} Z", PALE) + line(f"M{x - 16} {y - 30} L{x} {y - 10} L{x + 16} {y - 30} M{x} {y - 36} L{x} {y - 10}", 5, STONE[0])
    if up > .3:
        for k in range(7):
            t = (p * 2 + k / 7) % 1
            s += oval(300 + 60 * k + 16 * sin(p + k / 5), 460 - 330 * t, 34 + 34 * t, 30 + 30 * t, PALE, f'fill-opacity="{.85 * (1 - t):.2f}"')
    lid = fill("M-280 0 C-250 -120 250 -120 280 0 Z", "#E3BE7E") + line("M-250 -30 Q0 -70 250 -30", 10, WOOD[1]) + box(-40, -130, 80, 46, 16, WOOD[1])
    return s + at(lid, 480 + 230 * up, 500 - 190 * up, 1, 26 * up) + arm(BROWN, RED, ((1040, 700 - 100 * up), (980, 480 - 200 * up), (480 + 280 * up, 390 - 180 * up)), 90, .7, 56)


def grill(p, m):
    s = kitchen(3, 1000) + fill("M130 640 L830 640 L770 850 L190 850 Z", SLATE) + line("M250 850 L210 960 M710 850 L750 960", 26, INK)
    for k in range(9):
        s += oval(200 + 70 * k, 640, 50, 34, "#8E3A22" if k % 2 else "#5C2A1E") + oval(200 + 70 * k, 632, 26 + 6 * sin(p + k / 4), 16, ORANGE[0])
    s += line("M110 560 L850 560", 18, STEEL2) + "".join(line(f"M{150 + 60 * k} 548 L{150 + 60 * k} 572", 12, STEEL2) for k in range(12))
    for i, y in enumerate((500,)):
        s += line(f"M70 {y} L890 {y}", 14, STEEL)
        for k in range(7):
            c = ("#F3D9A0", GREEN[0], RED[0])[k % 3]
            s += box(180 + 86 * k, y - 48, 78, 96, 16, c) + "".join(line(f"M{198 + 86 * k + 22 * j} {y - 40} L{192 + 86 * k + 22 * j} {y + 40}", 9, "#6B3A1E") for j in range(3))
    s += oval(70, 500, 30, 30, STEEL2)
    for k in range(6):
        t = (p * 2 + k * .37) % 1
        s += oval(220 + 100 * k, 600 - 130 * t, 6, 8, YELLOW[0])
    return s + steam((280, 470, 660), 420, p, w=20, h=90)


def roast(p, m):
    a = 2 * math.pi * p
    s = kitchen(4, 1000) + line("M150 900 L150 430 M120 400 L150 440 L180 400 M810 900 L810 430 M780 400 L810 440 L840 400", 26, WOOD[1])
    s += at(line("M-180 0 L180 -26 M-180 -26 L180 0", 44, WOOD[1]), 480, 850) + flame(400, 830, 1.5, p) + flame(560, 830, 1.5, p + .4) + flame(480, 836, 2.0, p + .2)
    s += line("M90 430 L880 430", 18, STEEL2)
    k = math.cos(a)
    s += fill("M260 430 C260 320 360 280 480 290 C620 290 700 340 700 430 C700 520 620 560 480 560 C360 570 260 540 260 430 Z", "#B9681F") + fill("M286 420 C300 340 380 310 480 316 C590 316 670 350 676 420 C600 380 380 380 286 420 Z", "#D98A3A")
    for j in (0, math.pi):                                                    # the legs come round as it turns
        y = 430 - 100 * math.cos(a + j)
        if math.sin(a + j) > -.3:
            s += oval(610, y, 84, 48, "#A0561A") + line(f"M670 {y:.0f} L760 {y - 14 * math.cos(a + j):.0f}", 26, "#F4E6CC") + oval(768, y - 14 * math.cos(a + j), 22, 24, "#F4E6CC") + oval(390, 430 - 66 * math.cos(a + j), 70, 30, "#A0561A")
    s += line(f"M890 430 L890 {430 - 80 * k:.0f} L940 {430 - 80 * k:.0f}", 18, STEEL2) + line("M220 430 L262 430 M700 430 L740 430", 18, STEEL2)
    return s


def bake(p, m):
    t = key(p, (0, 0), (.15, 0), (.75, 1), (.92, 1), (1, 0))
    s = kitchen(2, 1000) + box(130, 110, 700, 790, 30, "#E9EDF0") + box(130, 110, 700, 130, 30, STEEL2) + "".join(oval(240 + 120 * k, 176, 32, 32, SLATE) + line(f"M{240 + 120 * k} 176 L{240 + 120 * k + 16} 154", 8, PALE) for k in range(5))
    s += box(190, 290, 580, 480, 26, SLATE) + box(220, 320, 520, 420, 14, "#F2A03A") + box(220, 320, 520, 60, 14, "#FBD06A") + line("M220 676 L740 676", 12, SLATE)
    s += line(f"M250 340 L710 340", 10 + 3 * sin(p, 2), RED[0]) + line("M250 720 L710 720", 12, RED[0])
    h = 40 + 150 * t
    s += fill(f"M330 600 C300 {600 - h:.0f} 400 {590 - h * 1.25:.0f} 480 {590 - h * 1.2:.0f} C560 {590 - h * 1.25:.0f} 660 {600 - h:.0f} 630 600 Z", "#C97B33" if t > .5 else "#F0CB8E") + fill("M320 590 L640 590 L616 670 L344 670 Z", RED[0]) + "".join(line(f"M{370 + 44 * k} 600 L{376 + 42 * k} 662", 7, RED[1]) for k in range(6))
    return s + box(250, 790, 460, 34, 16, STEEL2)


def toast(p, m):
    up = key(p, (0, 0), (.45, 0), (.52, 1), (.6, .8), (.9, .8), (1, 0))
    done = p > .45
    s = kitchen(4) + oval(480, 768, 300, 24, "#A78FBE")
    c = "#C98439" if done else "#F6E0B4"
    for x in (330, 500):
        b = fill("M-90 130 L-90 -60 C-130 -120 -60 -150 0 -150 C60 -150 130 -120 90 -60 L90 130 Z", "#A8662A") + fill("M-72 130 L-72 -52 C-106 -110 -50 -130 0 -130 C50 -130 106 -110 72 -52 L72 130 Z", c)
        s += at(b, x + 66, 470 - 190 * up, 1)
        if done and up > .5:
            s += steam((x + 66,), 170, p, w=16, h=50)
    s += box(210, 440, 540, 320, 60, STEEL) + box(210, 440, 540, 60, 30, STEEL2) + box(250, 456, 460, 24, 12, "#B5401F" if not done else SLATE) + box(240, 740, 480, 30, 10, SLATE)
    s += box(750, 520 + 110 * (1 - up), 56, 34, 12, INK) + oval(660, 660, 30, 30, SLATE) + line("M280 540 L280 690", 18, STEEL3)
    return s


def mash(p, m):
    s = kitchen(3) + oval(480, 770, 260, 24, "#D08D86")
    s += oval(480, 470, 300, 66, "#2F7D4F") + oval(480, 480, 276, 52, FLESH2)
    s += fill(f"M220 480 C230 {430 + 24 * m:.0f} 300 {400 + 40 * m:.0f} 360 {420 + 20 * m:.0f} C420 {380 + 80 * m:.0f} 540 {380 + 80 * m:.0f} 600 {420 + 20 * m:.0f} C680 {400 + 40 * m:.0f} 730 440 740 480 C700 520 260 520 220 480 Z", FLESH)
    y = 470 - 150 * (1 - m)
    s += line(f"M390 {y:.0f} L390 {y - 60:.0f} Q390 {y - 110:.0f} 440 {y - 110:.0f} L480 {y - 110:.0f} M570 {y:.0f} L570 {y - 60:.0f} Q570 {y - 110:.0f} 520 {y - 110:.0f} L480 {y - 110:.0f}", 20, STEEL2) + line(f"M480 {y - 110:.0f} L480 {y - 190:.0f}", 22, STEEL2)
    s += line(f"M370 {y:.0f} q18 26 36 0 t36 0 t36 0 t36 0 t36 0 t36 0", 20, STEEL2) + box(446, y - 400, 68, 220, 30, INK) + fist(DARK, BLUE_, 480, y - 290, .9, -80)
    s += fill("M180 470 C190 660 290 770 480 770 C670 770 770 660 780 470 C740 550 220 550 180 470 Z", GREEN[0]) + line("M236 600 Q480 700 724 600", 16, "#7DC79B")
    return s


def slice_(p, m):
    """The knife comes down edge on, and one thin round falls each time."""
    q = p * 2 % 1
    n = 3 + (p >= .35) + (p >= .85)
    s = kitchen(3) + board(60, 900)
    x0 = 470
    for k in range(n):
        s += at(oval(0, 0, 46, 82, "#4E8F3A") + oval(5, 0, 40, 73, "#D9EBAE") + oval(5, 0, 22, 44, "#C0DC8E") + "".join(oval(5, y, 4, 7, PALE) for y in (-24, 0, 24)), 380 - 66 * k, 622, 1, -20)
    s += box(x0, 540, 380, 164, 80, "#4E8F3A") + box(x0 + 40, 566, 310, 16, 8, "#7DB356") + oval(x0 + 20, 622, 40, 82, "#D9EBAE") + oval(x0 + 20, 622, 22, 46, "#C0DC8E")
    s += arm(FAIR, PURPLE, ((1040, 940), (1000, 740), (830, 560)), 92, .7, 0) + "".join(line(f"M840 566 L{690 + 40 * k} {536 + 10 * k}", 42, FAIR[0]) for k in range(3))
    y = key(q, (0, 470), (.6, 696), (.75, 696), (1, 470))
    s += fill(f"M{x0 - 34} {y:.0f} L{x0 - 22} {y - 6:.0f} L{x0 - 8} {y - 330:.0f} L{x0 - 52} {y - 330:.0f} Z", STEEL2) + fill(f"M{x0 - 34} {y:.0f} L{x0 - 52} {y - 330:.0f} L{x0 - 34} {y - 330:.0f} Z", STEEL3) + box(x0 - 60, y - 420, 60, 110, 20, INK)
    return s + at(group(grid.fist(*FAIR, NAIL[FAIR], PURPLE[0], YELLOW[0]), "rotate(180)"), x0 - 30, y - 380, .8, 28)


def stir(p, m):
    a = 2 * math.pi * p
    s = kitchen(2, 1000) + stove(480, 760, 420, p, 6) + line("M190 560 L110 560 M770 560 L850 560", 34, STEEL2)
    s += oval(480, 440, 300, 80, STEEL2) + oval(480, 452, 274, 64, "#B5461F") + oval(480, 456, 262, 56, "#E0692E")
    for r in (200, 110):
        s += line(path(*[(480 + r * math.cos(a - .4 - j * .3), 456 + r * .22 * math.sin(a - .4 - j * .3)) for j in range(8)]), 10, "#F6A45E")
    for i, (r, c) in enumerate(((210, GREEN[0]), (150, "#F2E3A6"), (230, "#F2E3A6"), (90, GREEN[0]), (180, YELLOW[0]))):
        s += oval(480 + r * math.cos(a + 1.3 * i), 456 + r * .22 * math.sin(a + 1.3 * i), 17, 9, c)
    x, y = 480 + 150 * math.cos(a), 456 + 32 * math.sin(a)
    s += oval(x, y + 4, 52, 16, "#B5461F") + line(f"M{x:.0f} {y:.0f} L{x + 120:.0f} {y - 330:.0f}", 28, WOOD[1]) + fist(WHEAT, RED_, x + 92, y - 250, .82, -70)
    return s + fill("M180 440 L200 700 Q210 760 270 760 L690 760 Q750 760 760 700 L780 440 C740 540 220 540 180 440 Z", STEEL) + line("M236 560 L250 700", 18, STEEL3)


TILES = [
    ("peel", peel, ALL, 1 / 3, .6), ("chop", chop, ALL, 1, .2), ("slice", slice_, ALL, 2 / 3, .1), ("grate", grate, ALL, 1, .3),
    ("crush", crush, ALL, 4 / 3, .2), ("mix", mix, ALL, 2 / 3, .1), ("whisk", whisk, ALL, 1, .1), ("knead", knead, ALL, 2 / 3, .5),
    ("roll", roll, ALL, 1 / 3, .3), ("pour", pour, ALL, 1 / 3, .55), ("sprinkle", sprinkle, ALL, 2 / 3, .1), ("stir", stir, ALL, 2 / 3, .1),
    ("boil", boil, ALL, 2 / 3, .1), ("fry", fry, ALL, 2 / 3, .1), ("steam", steam_, ALL, 1 / 3, .55), ("grill", grill, ALL, 2 / 3, .1),
    ("roast", roast, ALL, 1 / 3, .1), ("bake", bake, ALL, 1 / 3, .8), ("toast", toast, ALL, 1 / 3, .7), ("mash", mash, ALL, 1, .5),
]


if __name__ == "__main__":
    save("cooking-verbs", TILES)
