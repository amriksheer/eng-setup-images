#!/usr/bin/env python3
"""Draws the twenty "Baby animals", one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-baby-animals.py        the grid: python3 ../build-grid-gif.py baby-animals
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Baby animals"
COLS = 4
STILL = True

CREAM, SKY, MINT, PINK, LILAC = "#FBEFD2", "#D3E7F2", "#D9EDD3", "#FBE0DA", "#E6DEF3"
BLUSH_, NOSE = "#F2A298", "#4A2E28"


def on(c, inner, y=812, w=230):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 28, "#000000", 'fill-opacity=".10"') if w else "") + inner


def eyes(gap=74, y=0, q=24, c=INK):
    return "".join(oval(k * gap, y, q, q * 1.18, c) + oval(k * gap - q * .3, y - q * .4, q * .36, q * .4, PALE) for k in (-1, 1))


def muzzle(y, c, nose=NOSE, rx=74, ry=54, w=26):
    return oval(0, y, rx, ry, c) + oval(0, y - ry * .42, w, w * .7, nose) + line(f"M0 {y - ry * .2:.0f} L0 {y + ry * .22:.0f} M-24 {y + ry * .22:.0f} Q-12 {y + ry * .5:.0f} 0 {y + ry * .22:.0f} Q12 {y + ry * .5:.0f} 24 {y + ry * .22:.0f}", 7, NOSE)


def cheeks(gap=110, y=50, c=BLUSH_):
    return oval(-gap, y, 24, 16, c) + oval(gap, y, 24, 16, c)


def sitting(c, c2, belly, head, tail="", feet=None):
    """An animal that sits and looks at us; the head is drawn on 0 0, about 300 wide."""
    s = tail + fill("M340 560 C300 660 300 800 380 812 L580 812 C660 800 660 660 620 560 Z", c) + oval(330, 760, 74, 56, c2) + oval(630, 760, 74, 56, c2) + oval(480, 690, 84, 100, belly)
    s += "".join(line(f"M{x} 640 L{x} 790", 62, c) + oval(x, 800, 42, 26, feet or belly) for x in (424, 536))
    return s + at(head, 480, 400, 1.12)


def standing(c, c2, head, hoof=INK, patch="", tail="", leg=170, x=600, y=330, z=.86, body=(230, 128)):
    """An animal that stands sideways, with its face turned to us."""
    top = 800 - leg
    s = "".join(line(f"M{k} {top - 40} L{k} 780", 50, c2) + line(f"M{k} 786 L{k} 800", 50, hoof) for k in (300, 560))
    s += tail + oval(430, top - 70, body[0], body[1], c) + patch
    s += "".join(line(f"M{k} {top - 40} L{k} 780", 54, c) + line(f"M{k} 786 L{k} 800", 54, hoof) for k in (246, 500))
    return s + line(f"M560 {top - 110} L{x} {y + 60}", 120, c) + at(head, x, y, z)


def puppy():
    h = fill("M-120 -130 C-230 -130 -230 60 -170 90 C-120 100 -110 0 -90 -60 Z M120 -130 C230 -130 230 60 170 90 C120 100 110 0 90 -60 Z", WOOD[1]) + oval(0, 0, 152, 146, WOOD[0]) + fill("M20 -140 C120 -140 160 -60 146 20 C120 60 60 60 30 10 C10 -40 0 -100 20 -140 Z", "#E8C496") + eyes(66, -14) + muzzle(66, PALE) + fill("M-14 100 L14 100 L12 136 Q0 150 -12 136 Z", TONGUE)
    return on(MINT, sitting(WOOD[0], WOOD[1], PALE, h, tail=line("M610 760 Q740 740 730 620", 40, WOOD[0])))


def kitten():
    c, d = "#F0A050", "#D67F2C"
    h = "".join(fill(f"M{k * 140} -40 L{k * 150} -210 L{k * 30} -130 Z", c) + fill(f"M{k * 122} -80 L{k * 130} -170 L{k * 66} -126 Z", "#F9C9C0") for k in (-1, 1)) + oval(0, 0, 158, 140, c)
    h += line("M0 -138 L0 -84 M-40 -132 L-34 -88 M40 -132 L34 -88", 15, d) + line("M-154 10 L-110 14 M-150 44 L-108 38 M154 10 L110 14 M150 44 L108 38", 12, d) + eyes(66, -6, 27) + muzzle(58, PALE, "#E27D7D", 62, 42, 16) + line("M-70 56 L-190 40 M-70 70 L-186 84 M70 56 L190 40 M70 70 L186 84", 5, PALE)
    return on(LILAC, sitting(c, d, PALE, h, tail=line("M620 770 Q780 760 740 620 Q720 560 770 530", 38, d)))


def beast(c, c2, head, hx, hy, z, w, h, leg, hoof=INK, over="", under="", thick=46, neck=100):
    """An animal side on, its face to us: feet on y = 0, its middle on x = 0. w and h are half the body; the head goes to hx, hy at size z."""
    top = -leg - h * .72
    s = under + "".join(line(f"M{x:.0f} {top:.0f} L{x:.0f} -26", thick * .94, c2) + line(f"M{x:.0f} -20 L{x:.0f} -8", thick * .94, hoof) for x in (-w * .44, w * .7))
    s += oval(0, round(top), w, h, c) + "".join(line(f"M{x:.0f} {top:.0f} L{x:.0f} -26", thick, c) + line(f"M{x:.0f} -20 L{x:.0f} -8", thick, hoof) for x in (-w * .7, w * .44))
    return s + line(f"M{w * .66:.0f} {top - h * .1:.0f} L{hx} {hy + 40}", neck, c) + over + at(head, hx, hy, z)


def faded(grown):
    """The grown animal is paler than the young one, so the eye knows which of the two is the word."""
    return f'<g opacity=".6">{grown}</g>'


def family(back, grown, young, x=300, yx=700, z=1.0, yz=1.0, y=806):
    """The young one in front on the right, the grown animal behind it on the left: only the two sizes together say "young"."""
    return on(back, oval(x + 10, y, 270 * z, 26, "#000000", 'fill-opacity=".10"') + faded(at(grown, x, y, z)) + oval(yx, y + 22, 170 * yz, 20, "#000000", 'fill-opacity=".12"') + at(young, yx, y + 22, yz), 0, 0)


def calf():
    c, d, b, pink = "#F4EDE2", "#D9CDBB", "#8A5636", "#F2B7AE"
    ear = "".join(fill(f"M{k * 110} -60 C{k * 180} -120 {k * 250} -70 {k * 220} -20 C{k * 190} 10 {k * 140} 0 {k * 110} -20 Z", b) for k in (-1, 1))
    skull = fill("M-124 -90 C-120 -160 120 -160 124 -90 L104 90 C90 150 -90 150 -104 90 Z", c) + fill("M20 -140 C110 -150 130 -80 118 0 C80 30 40 10 30 -30 C10 -80 0 -120 20 -140 Z", b)
    nose = oval(0, 96, 104, 70, pink) + oval(-40, 86, 13, 18, "#A8625C") + oval(40, 86, 13, 18, "#A8625C") + line("M-30 130 Q0 146 30 130", 7, "#A8625C")
    horns = "".join(fill(f"M{k * 50} -130 C{k * 120} -150 {k * 160} -190 {k * 150} -260 C{k * 220} -190 {k * 180} -100 {k * 90} -90 Z", "#E3D3B0") for k in (-1, 1))
    long = fill("M-112 -100 C-108 -160 108 -160 112 -100 L92 150 C80 200 -80 200 -92 150 Z", c) + fill("M10 -146 C100 -156 120 -80 104 30 C70 40 40 10 30 -30 C10 -80 0 -120 10 -146 Z", b)
    cow = horns + ear + long + at(nose, 0, 54, 1.02) + eyes(66, -14, 15)
    spots = fill("M-190 -390 C-110 -420 -70 -330 -110 -270 C-180 -240 -230 -300 -190 -390 Z", b) + fill("M-20 -420 C60 -430 110 -400 90 -330 C40 -290 -30 -310 -20 -420 Z", b)
    udder = oval(-50, -186, 62, 48, pink) + line("M-76 -150 v28 M-28 -150 v28", 18, pink)
    tail = line("M-240 -350 Q-292 -280 -276 -190", 16, d) + oval(-276, -170, 18, 34, b)
    old = beast(c, d, cow, 236, -520, .66, 254, 128, 210, NOSE, spots, tail + udder, 58, 130)
    kid_spot = fill("M-110 -240 C-60 -270 -10 -230 -30 -180 C-70 -150 -120 -170 -110 -240 Z", b)
    small = beast(c, d, ear + skull + nose + eyes(62, -24, 26), 84, -330, .78, 122, 70, 140, NOSE, kid_spot, line("M-112 -200 Q-150 -150 -136 -110", 12, d) + oval(-136, -96, 12, 20, b), 36, 84)
    return family(SKY, old, small, 312, 716, .94, .92)


def kid():
    c, d, horn = "#B9784A", "#8A5636", "#D9CDBB"
    ear = lambda q: "".join(fill(f"M{k * 100} -40 C{k * 170} -30 {k * 220} {60 * q:.0f} {k * 180} {130 * q:.0f} C{k * 130} {110 * q:.0f} {k * 100} 40 {k * 90} 0 Z", d) for k in (-1, 1))
    nose = lambda y: oval(0, y, 62, 46, PALE) + oval(-20, y - 12, 8, 12, NOSE) + oval(20, y - 12, 8, 12, NOSE) + line(f"M-20 {y + 18} Q0 {y + 30} 20 {y + 18}", 6, NOSE)
    horns = "".join(fill(f"M{k * 14} -120 C{k * 20} -230 {k * 90} -330 {k * 210} -330 C{k * 140} -290 {k * 90} -210 {k * 80} -110 Z", horn) for k in (-1, 1))
    goat = horns + ear(1.1) + fill("M-104 -80 C-100 -150 100 -150 104 -80 L66 140 C50 180 -50 180 -66 140 Z", c) + fill("M-24 -134 L24 -134 L40 90 L-40 90 Z", PALE) + nose(130) + eyes(64, -20, 14) + fill("M-34 170 L0 300 L34 170 Z", d)
    face = "".join(line(f"M{k * 40} -128 L{k * 44} -150", 26, horn) for k in (-1, 1)) + ear(.8) + fill("M-116 -70 C-112 -150 112 -150 116 -70 L78 90 C60 136 -60 136 -78 90 Z", c) + fill("M-24 -130 L24 -130 L40 50 L-40 50 Z", PALE) + nose(82) + eyes(66, -26, 26)
    patch = fill("M-110 -390 C-20 -420 50 -360 30 -300 C-30 -260 -120 -300 -110 -390 Z", PALE)
    old = beast(c, d, goat, 226, -490, .66, 226, 108, 210, INK, patch, fill("M-200 -340 L-268 -410 L-216 -290 Z", d) + oval(-44, -196, 48, 44, "#E8B9A6") + line("M-62 -160 v24 M-26 -160 v24", 15, "#E8B9A6"), 46, 110)
    small = beast(c, d, face, 74, -310, .74, 106, 60, 140, INK, fill("M-60 -220 C-20 -240 20 -210 0 -180 C-30 -160 -70 -180 -60 -220 Z", PALE), fill("M-90 -196 L-130 -240 L-104 -170 Z", d), 32, 74)
    return family(CREAM, old, small, 296, 706, .94, 1.02)


def lamb():
    w, wool, dark = "#F7F2E8", "#E4DACA", "#3A2C2A"
    puffs = lambda c, k, *q: "".join(oval(round(x * k), round(y * k), round(r * k), round(r * k), c) for x, y, r in q)
    ear = "".join(fill(f"M{k * 80} -20 C{k * 150} -50 {k * 200} -10 {k * 190} 30 C{k * 150} 40 {k * 100} 30 {k * 80} 10 Z", INK) for k in (-1, 1))
    mouth = lambda y: line(f"M-14 {y} L0 {y + 10} L14 {y} M0 {y + 10} L0 {y + 24}", 7, "#F2B7AE")
    look = lambda q, y: "".join(oval(k * 42, y, q, q * 1.15, PALE) + oval(k * 42, y + 2, q * .6, q * .72, INK) for k in (-1, 1))
    curls = "".join(f'<path d="M{k * 70} -70 c{k * 70} -70 {k * 170} 0 {k * 130} 80 c{k * -20} 50 {k * -90} 50 {k * -90} 0" fill="none" stroke="#C9AE84" stroke-width="40" stroke-linecap="round"/>' for k in (-1, 1))
    sheep = ear + fill("M-90 -60 C-90 -120 90 -120 90 -60 L58 150 C42 186 -42 186 -58 150 Z", dark) + puffs(w, 1, (-60, -100, 46), (0, -122, 54), (60, -100, 46), (-20, -80, 40), (30, -80, 40)) + look(14, 6) + mouth(120) + curls
    face = ear + fill("M-96 -60 C-96 -130 96 -130 96 -60 L68 80 C50 124 -50 124 -68 80 Z", dark) + puffs(w, 1, (-34, -112, 34), (0, -126, 38), (34, -112, 34)) + look(24, 0) + mouth(68)
    legs = lambda xs, top, q: "".join(line(f"M{x} {top} L{x} -10", q, INK) for x in xs)
    old = legs((-150, -90, 90, 150), -170, 44) + puffs(wool, 1, (-210, -250, 80), (-140, -180, 76), (-40, -170, 84), (70, -176, 80), (170, -200, 74)) + puffs(w, 1, (-200, -300, 88), (-120, -370, 96), (0, -390, 100), (110, -360, 96), (190, -290, 80), (-60, -270, 130), (70, -270, 110)) + at(sheep, 230, -400, .8)
    small = legs((-76, -42, 42, 76), -120, 26) + oval(-112, -170, 26, 22, w) + puffs(w, 1, (-70, -170, 48), (-30, -200, 48), (20, -200, 48), (62, -176, 46), (0, -160, 62)) + at(face, 76, -270, .72)
    return family(MINT, old, small, 300, 720, .9, 1.04)


def foal():
    c, d = "#A8683C", "#7E4A28"
    ear = "".join(fill(f"M{k * 40} -120 L{k * 90} -210 L{k * 96} -100 Z", c) for k in (-1, 1))
    nose = lambda y: oval(0, y, 66, 50, "#E8C9AE") + oval(-24, y - 8, 9, 13, NOSE) + oval(24, y - 8, 9, 13, NOSE) + line(f"M-20 {y + 22} Q0 {y + 32} 20 {y + 22}", 6, NOSE)
    fringe = fill("M-40 -140 C-30 -200 30 -200 44 -140 C30 -90 0 -60 -10 -30 C-30 -70 -44 -110 -40 -140 Z", INK)
    horse = ear + fill("M-88 -100 C-86 -160 86 -160 88 -100 L58 170 C48 220 -48 220 -58 170 Z", c) + fill("M-20 -130 L20 -130 L14 120 L-14 120 Z", PALE) + nose(180) + eyes(62, -26, 14) + fringe
    face = ear + fill("M-100 -90 C-98 -154 98 -154 100 -90 L70 90 C58 146 -58 146 -70 90 Z", c) + fill("M-22 -130 L22 -130 L16 50 L-16 50 Z", PALE) + nose(94) + eyes(64, -30, 25) + fill("M-26 -140 C-20 -176 20 -176 28 -140 C16 -116 -10 -116 -26 -140 Z", INK)
    mane = fill("M190 -690 C110 -640 60 -520 70 -400 C100 -380 130 -400 150 -430 C160 -520 200 -600 250 -640 Z", INK)
    old = beast(c, d, horse, 236, -596, .62, 234, 112, 280, INK, mane, line("M-216 -390 Q-300 -330 -270 -130", 56, INK), 50, 124)
    small = beast(c, d, face, 76, -400, .66, 104, 56, 236, INK, line("M44 -350 Q26 -320 30 -300", 26, INK), line("M-96 -270 Q-140 -240 -132 -180", 24, INK), 28, 70)
    return family(SKY, old, small, 296, 716, .87, .98)


def piglet():
    c, d = "#F5B3AE", "#E58E8A"
    h = "".join(fill(f"M{k * 60} -110 L{k * 150} -170 L{k * 136} -50 Z", d) for k in (-1, 1)) + oval(0, 0, 146, 134, c) + oval(0, 40, 66, 50, d) + oval(-24, 40, 11, 17, "#A8504E") + oval(24, 40, 11, 17, "#A8504E") + eyes(76, -30, 20) + line("M-30 104 Q0 122 30 104", 7, "#A8504E")
    return on(CREAM, standing(c, d, h, "#A8504E", "", f'<path d="M206 540 q-50 -10 -46 -46 q10 -30 36 -10 q10 30 -30 36" fill="none" stroke="{d}" stroke-width="15" stroke-linecap="round"/>', leg=120, x=610, y=480, z=1.0, body=(230, 146)), 816, 260)


def bunny():
    c = "#F3EDE6"
    h = "".join(at(oval(0, 0, 46, 140, c) + oval(0, 10, 24, 104, "#F6BDB8"), k * 66, -210, 1, k * 9) for k in (-1, 1)) + oval(0, 0, 140, 124, c) + eyes(62, -14, 23) + cheeks(96, 40, "#F6BDB8") + fill("M-18 26 L18 26 L0 46 Z", "#E27D7D") + line("M0 46 L0 60 M-22 60 Q-10 76 0 60 Q10 76 22 60", 7, NOSE) + box(-15, 70, 30, 26, 5, PALE)
    s = oval(480, 680, 160, 130, c) + oval(650, 740, 46, 44, PALE) + oval(480, 700, 92, 90, PALE) + oval(390, 800, 70, 32, c) + oval(570, 800, 70, 32, c)
    return on(PINK, s + at(h, 480, 480, 1.05) + line("M436 640 L460 700 M524 640 L500 700", 44, "#E9E0D6"), 820)


def fluffy(c, c2, beak, feet, x=480, y=0):
    s = "".join(line(f"M{k} 740 L{k} 812 M{k} 812 l-30 14 M{k} 812 l30 14 M{k} 812 l0 18", 14, feet) for k in (430, 530))
    s += oval(480, 600, 200, 180, c) + oval(480, 330, 146, 138, c) + fill("M288 560 C230 600 240 700 320 710 C360 680 350 600 330 560 Z", c2) + fill("M672 560 C730 600 720 700 640 710 C600 680 610 600 630 560 Z", c2)
    return s + "".join(oval(480 + k * 62, 316, 20, 24, INK) + oval(480 + k * 62 - 6, 307, 7, 9, PALE) for k in (-1, 1))


def chick():
    s = line("M470 200 q-10 -40 -30 -46 M484 196 q4 -40 20 -54", 12, YELLOW[1]) + fluffy(YELLOW[0], YELLOW[1], ORANGE[0], ORANGE[0]) + fill("M448 350 L512 350 L480 396 Z", ORANGE[0]) + oval(390, 366, 22, 15, "#F4A56B") + oval(570, 366, 22, 15, "#F4A56B")
    egg = fill("M220 700 L280 660 L330 720 L390 664 L450 724 L510 664 L570 720 L630 660 L690 716 L740 680 C740 780 640 850 480 850 C320 850 220 780 220 700 Z", PALE) + fill("M690 716 L740 680 C740 780 640 850 480 850 C600 830 680 780 690 716 Z", STONE[0])
    return on(SKY, s + egg, 846, 250)


def side_bird(c, c2, beak, feet=True):
    """A grown water bird side on, standing on y = 0, still without its neck and head."""
    s = "".join(line(f"M{x} -90 L{x} -8 M{x} -8 L{x + 46} -4", 18, beak) for x in (-40, 40)) if feet else ""
    s += fill("M-280 -260 C-290 -300 -310 -320 -320 -350 C-250 -330 -210 -320 -150 -330 C-60 -380 80 -380 160 -300 C220 -220 180 -80 20 -70 C-150 -60 -260 -130 -280 -260 Z", c)
    return s + fill("M-150 -250 C-60 -300 40 -280 80 -210 C30 -130 -100 -120 -150 -180 C-134 -200 -150 -220 -150 -250 Z", c2)


def downy(c, c2, beak, feet=True):
    """A chick of a water bird side on: a round ball of down, a big head, no neck."""
    s = "".join(line(f"M{x} -50 L{x} -8 M{x} -8 l30 4", 13, beak) for x in (-24, 28)) if feet else ""
    s += oval(-10, -120, 118, 86, c) + fill("M-90 -170 L-160 -200 L-118 -110 Z", c) + "".join(line(f"M{x} {y} l{a} {b}", 11, c) for x, y, a, b in ((-60, -196, -14, -16), (-30, -204, -8, -18), (-112, -90, -20, 6), (-96, -60, -16, 12)))
    s += fill("M-70 -140 C-20 -170 30 -150 40 -110 C10 -80 -50 -80 -76 -110 Z", c2) + oval(60, -246, 92, 88, c) + line("M40 -330 q-10 -24 -26 -28 M56 -332 q0 -26 14 -34", 10, c)
    return s + fill("M136 -262 C170 -266 196 -250 198 -236 C176 -222 150 -222 134 -230 Z", beak) + oval(88, -262, 19, 23, INK) + oval(82, -270, 7, 8, PALE)


def duckling():
    duck = side_bird(PALE, "#DDE4E6", ORANGE[0]) + line("M130 -290 Q170 -350 140 -440", 104, PALE) + oval(156, -478, 92, 84, PALE) + fill("M226 -500 C280 -510 330 -486 334 -466 C300 -446 250 -444 222 -452 Z", ORANGE[0]) + oval(184, -496, 12, 14, INK)
    return family(MINT, duck, downy(YELLOW[0], YELLOW[1], ORANGE[0]), 330, 700, 1.0, 1.0)


def cygnet():
    swan = side_bird(PALE, "#DDE4E6", ORANGE[0], feet=False) + f'<path d="M140 -240 C230 -330 60 -420 90 -540 C104 -600 170 -610 196 -570" fill="none" stroke="{PALE}" stroke-width="64" stroke-linecap="round"/>' + oval(176, -580, 58, 48, PALE) + fill("M214 -604 C250 -600 300 -560 306 -540 C276 -530 232 -540 210 -556 Z", ORANGE[0]) + fill("M206 -612 L232 -602 L222 -556 L200 -560 Z", INK) + oval(190, -588, 9, 10, INK)
    s = box(0, 0, 960, 960, 0, LILAC) + faded(at(swan, 340, 830, 1.0)) + waves(716, "#9CD3E8", .15, 10)
    return s + at(downy("#A8A5A6", "#8B888C", "#4A4650", feet=False), 690, 850, 1.0) + waves(790, "#7CBFDB", .4, 10)


def owlet():
    c, d, pale = "#A9805A", "#7E5B3C", "#EDDCC2"
    face = lambda q, r: "".join(oval(k * 80, 0, 92, 92, r) + oval(k * 74, 0, q, q, YELLOW[0]) + oval(k * 74, 0, q * .6, q * .62, INK) + oval(k * 74 - 12, -14, 11, 12, PALE) for k in (-1, 1)) + fill("M-24 40 L24 40 L0 92 Z", ORANGE[1])
    old = oval(0, -270, 200, 276, c) + "".join(fill(f"M{k * 170} -400 C{k * 260} -300 {k * 240} -90 {k * 120} 60 C{k * 110} -100 {k * 120} -250 {k * 170} -400 Z", d) for k in (-1, 1)) + oval(0, -210, 118, 190, pale) + "".join(line(f"M{x} {y} q14 20 28 0", 11, d) for y in (-300, -240, -180, -120) for x in (-70, -14, 42))
    old += oval(0, -530, 206, 166, c) + "".join(fill(f"M{k * 60} -670 L{k * 190} -770 L{k * 190} -590 Z", d) for k in (-1, 1)) + at(face(56, pale), 0, -530)
    w, w2 = "#F3EEE8", "#D8CFC6"
    fluff = "".join(oval(round(150 * math.cos(a)), round(-150 + 140 * math.sin(a)), 34, 34, w) for a in (2 * math.pi * k / 14 for k in range(14)))
    small = fluff + oval(0, -150, 160, 150, w) + "".join(fill(f"M{k * 130} -210 C{k * 190} -170 {k * 180} -80 {k * 120} -50 C{k * 104} -100 {k * 104} -160 {k * 130} -210 Z", w2) for k in (-1, 1)) + "".join(oval(x, y, 10, 14, w2) for x, y in ((-40, -90), (0, -70), (40, -90), (-20, -40), (22, -40)))
    small += "".join(oval(round(156 * math.cos(a)), round(-330 + 128 * math.sin(a)), 30, 30, w) for a in (2 * math.pi * k / 14 for k in range(14))) + oval(0, -330, 164, 134, w) + at(face(58, w2), 0, -324, .92)
    feet = lambda x, q: "".join(line(f"M{x + k * q + j} 800 v26", 14, ORANGE[1]) for k in (-1, 1) for j in (-18, 0, 18))
    return on(CREAM, line("M-20 822 L980 822", 40, WOOD[1]) + faded(at(old, 310, 806, .86) + feet(310, 50)) + at(small, 690, 806, .84) + feet(690, 44), 0, 0)


def fawn():
    c, d = "#C98A4B", "#A66C34"
    h = "".join(fill(f"M{k * 80} -70 C{k * 150} -160 {k * 230} -130 {k * 220} -70 C{k * 180} -30 {k * 120} -30 {k * 86} -40 Z", c) + fill(f"M{k * 110} -74 C{k * 150} -124 {k * 200} -110 {k * 196} -76 C{k * 170} -52 {k * 130} -52 {k * 110} -74 Z", "#F6D9C0") for k in (-1, 1)) + fill("M-104 -70 C-100 -140 100 -140 104 -70 L62 100 C46 142 -46 142 -62 100 Z", c) + oval(0, 90, 52, 42, "#F9EBDA") + oval(0, 72, 22, 16, INK) + line("M0 86 L0 100 M-16 104 Q0 114 16 104", 6, NOSE) + eyes(64, -20, 24)
    spots = "".join(oval(x, y, 15, 13, "#F9EBDA") for x, y in ((300, 420), (360, 390), (430, 400), (330, 470), (400, 450), (470, 440), (270, 480)))
    return on(MINT, standing(c, d, h, INK, spots, fill("M230 420 L170 360 L170 440 Z", PALE), leg=300, x=620, y=290, z=.8, body=(200, 96)), 816, 250)


def cub():
    c, d = "#E9B25A", "#C98A3B"
    h = "".join(oval(k * 118, -100, 56, 54, c) + oval(k * 118, -96, 32, 30, "#F9DDB0") for k in (-1, 1)) + oval(0, 0, 152, 142, c) + eyes(66, -16, 24) + muzzle(62, "#FBEBD0", NOSE, 72, 52, 26) + line("M-30 -130 L-24 -100 M0 -138 L0 -104 M30 -130 L24 -100", 12, d)
    return on(SAND_, sitting(c, d, "#F9DDB0", h, tail=line("M620 780 Q760 780 760 660", 26, c) + oval(760, 640, 34, 42, "#8A5636")))


SAND_ = "#F6E8C8"


def joey():
    c, d = "#C08A5C", "#9A683E"
    s = fill("M200 250 C260 200 700 200 760 250 L800 970 L160 970 Z", c) + oval(480, 640, 260, 250, "#E3BE97") + fill("M250 590 C330 660 630 660 710 590 C730 760 640 860 480 860 C320 860 230 760 250 590 Z", d) + line("M250 590 C330 660 630 660 710 590", 26, "#7E5230")
    h = "".join(at(oval(0, 0, 44, 110, c) + oval(0, 8, 24, 80, "#F6C9B4"), k * 78, -160, 1, k * 16) for k in (-1, 1)) + fill("M-104 -40 C-100 -120 100 -120 104 -40 C100 40 60 110 0 110 C-60 110 -100 40 -104 -40 Z", c) + oval(0, 64, 40, 30, "#F3DCC4") + oval(0, 50, 22, 15, INK) + eyes(56, -20, 20)
    paws = "".join(oval(480 + k * 90, 632, 34, 28, d) for k in (-1, 1))
    mask = fill("M250 590 C330 660 630 660 710 590 C730 760 640 860 480 860 C320 860 230 760 250 590 Z", d)
    return on(PINK, s + at(h, 480, 500, 1.15) + mask + line("M250 590 C330 660 630 660 710 590", 26, "#7E5230") + paws, 0, 0)


def tadpole():
    s = waves(84, "#9CD3E8", .3, 0) + line("M60 700 Q120 560 90 430 M860 860 Q820 700 880 560 M800 860 Q780 760 740 700", 20, "#6FB08A")
    t = lambda z, c, c2: fill("M60 -20 C-80 -10 -150 -80 -240 -40 C-330 0 -340 60 -420 30 C-350 100 -290 70 -230 50 C-150 30 -80 60 60 60 Z", c2) + line("M20 14 C-80 20 -160 -20 -240 6 C-300 30 -330 50 -370 50", 24, c) + oval(130, 20, 130, 106, c) + oval(180, -20, 26, 28, PALE) + oval(188, -20, 14, 16, INK) + line("M206 50 Q230 60 246 40", 8, PALE)
    return s + at(t(1, "#4F5B3A", "#7E8F5A"), 560, 420, 1.0, -8) + at(t(1, "#4F5B3A", "#7E8F5A"), 380, 720, .55, 10) + "".join(ring(x, y, q, 7, PALE) for x, y, q in ((760, 220, 18), (800, 170, 12), (250, 250, 16)))


def caterpillar():
    lf = fill("M40 760 C200 560 700 540 930 700 C760 880 240 900 40 760 Z", GREEN[0]) + line("M60 760 Q480 720 900 704", 12, GREEN[1])
    s = "".join(line(f"M{x} {y + 60} v44", 16, INK) for x, y in ((220, 610), (330, 570), (440, 590), (550, 610)))
    for k, (x, y) in enumerate(((210, 620), (320, 570), (430, 590), (540, 620), )):
        s += oval(x, y, 82, 82, "#A9CF4A" if k % 2 else "#C9DE5E") + oval(x, y - 34, 20, 14, YELLOW[1])
    h = line("M-30 -90 Q-50 -150 -90 -170 M30 -90 Q50 -150 90 -170", 11, INK) + oval(-92, -172, 15, 15, RED[0]) + oval(92, -172, 15, 15, RED[0]) + oval(0, 0, 112, 108, "#A9CF4A") + eyes(42, -14, 21) + line("M-30 40 Q0 66 30 40", 9, INK) + cheeks(76, 26, "#F4C56B")
    return on(SKY, lf + s + at(h, 680, 520, 1.12), 0, 0)


def baby_elephant():
    c, d = "#A9B4C2", "#8794A5"
    s = "".join(line(f"M{x} 640 L{x} 780", 84, d if k % 2 else c) for k, x in enumerate((330, 420, 540, 620))) + oval(470, 590, 240, 170, c) + line("M236 560 Q190 600 196 670", 16, d) + "".join(oval(x + a, 806, 11, 9, "#EDE7DA") for x in (330, 620) for a in (-24, 0, 24))
    h = "".join(fill(f"M{k * 90} -110 C{k * 260} -190 {k * 310} 0 {k * 230} 90 C{k * 170} 120 {k * 110} 80 {k * 90} 40 Z", d) + fill(f"M{k * 120} -80 C{k * 230} -130 {k * 264} 0 {k * 208} 60 C{k * 160} 80 {k * 130} 50 {k * 116} 10 Z", "#E9B9BC") for k in (-1, 1)) + oval(0, -20, 140, 134, c)
    h += line("M0 40 C0 140 10 200 60 210 C110 214 120 170 110 150", 82, d) + line("M0 40 C0 140 10 200 60 210 C110 214 120 170 110 150", 62, "#BCC6D2") + "".join(line(f"M{-24 + 4 * k} {90 + 34 * k} h{44}", 6, d) for k in range(3)) + eyes(66, -26, 21) + line("M-22 -140 Q-30 -180 -46 -186 M6 -150 Q8 -184 22 -190", 8, d) + cheeks(92, 26, "#E9B9BC")
    return on(CREAM, s + at(h, 560, 400, .95), 820, 250)


def baby_monkey():
    c, d, f = "#8E5F37", "#6E4626", "#F0CBA2"
    h = "".join(oval(k * 150, -6, 56, 58, c) + oval(k * 150, -6, 34, 36, f) for k in (-1, 1)) + oval(0, 0, 146, 140, c) + fill("M0 -50 C40 -96 120 -80 112 -10 C108 40 96 100 0 104 C-96 100 -108 40 -112 -10 C-120 -80 -40 -96 0 -50 Z", f) + eyes(52, -10, 22) + oval(-10, 34, 6, 5, NOSE) + oval(10, 34, 6, 5, NOSE) + line("M-34 58 Q0 86 34 58", 8, NOSE) + line("M-20 -136 Q-10 -180 20 -180", 14, c)
    s = line("M600 760 C760 780 800 660 730 600 C690 570 660 610 690 640", 26, c)
    s += oval(480, 680, 130, 140, c) + oval(480, 700, 84, 100, f) + line("M400 620 L300 720 L330 800 M560 620 L660 540 L690 460", 48, c) + oval(330, 806, 32, 26, f) + oval(694, 446, 32, 30, f) + oval(410, 806, 68, 32, d) + oval(550, 806, 68, 32, d)
    banana = at(fill("M-70 -30 C-40 40 50 50 90 -20 L100 -8 C70 90 -60 80 -88 -20 Z", YELLOW[0]) + box(84, -34, 22, 28, 6, WOOD[1]), 720, 410, 1.1, -30)
    return on(MINT, s + banana + at(h, 470, 430, 1.05), 826)


def baby_turtle():
    c, d = "#9CC76A", "#7BA84C"
    s = "".join(fill(p, c) for p in ("M300 700 C200 720 140 790 200 810 C280 820 340 780 360 730 Z", "M560 720 C600 800 700 830 730 790 C720 730 640 690 580 680 Z")) + fill("M250 650 L180 690 L250 700 Z", c)
    s += fill("M230 690 C230 500 340 400 470 400 C600 400 700 500 690 690 Z", "#6B8F3F") + box(210, 672, 500, 54, 27, "#D9C27A") + "".join(fill(p, "#89AE55") for p in ("M400 440 L540 440 L580 540 L470 590 L360 540 Z", "M340 470 L372 456 L330 560 L262 590 C270 540 300 500 340 470 Z", "M600 470 L568 456 L610 560 L676 590 C668 540 640 500 600 470 Z", "M350 580 L450 620 L450 672 L300 672 Z", "M590 580 L490 620 L490 672 L640 672 Z"))
    s += line("M680 660 L740 560", 90, c) + oval(760, 500, 108, 100, c) + "".join(oval(760 + k * 40 + 10, 490, 21, 25, INK) + oval(754 + k * 40 + 10, 480, 7, 9, PALE) for k in (-1, 1)) + line("M740 546 Q770 566 800 546", 8, NOSE) + oval(690, 530, 16, 11, BLUSH_) + oval(850, 530, 16, 11, BLUSH_)
    egg = fill("M60 830 C60 740 110 690 140 720 L170 690 L200 740 L240 700 L260 760 C270 800 260 830 250 850 L80 850 Z", PALE)
    return on(SAND_, box(0, 820, 960, 140, 0, "#E9CF97") + egg + s, 0, 0)


TILES = things(
    ("puppy", puppy), ("kitten", kitten), ("bunny", bunny), ("chick", chick), ("calf", calf), ("kid", kid), ("lamb", lamb), ("foal", foal),
    ("piglet", piglet), ("duckling", duckling), ("cygnet", cygnet), ("owlet", owlet), ("cub", cub), ("fawn", fawn), ("joey", joey), ("tadpole", tadpole),
    ("caterpillar", caterpillar), ("baby elephant", baby_elephant), ("baby monkey", baby_monkey), ("baby turtle", baby_turtle))

if __name__ == "__main__":
    save("baby-animals", TILES)
