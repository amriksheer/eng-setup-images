#!/usr/bin/env python3
"""Draws the twenty "Action and result" tiles and saves each as a 960 x 960 WebP with no words.

Ten pairs, side by side: first what someone does, then what has become of the same thing. The thing, the place and the colours stay the same.
Run: python3 draw-action-and-result.py        the grid GIF: python3 ../build-grid-gif.py action-and-result
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Action and result"
COLS = 4
COLOURS = 76

R1, R2, R3, R4, R5 = (SKY, "#A3C6DC"), (CREAM, "#E3C98F"), (MINT, "#9CCBA6"), (PINK, "#E3A49E"), (LILAC, "#BFA9D3")


def reach(x, y, skin, cloth, x0=1040, y0=-60, w=100):
    """A forearm from the edge of the picture to a hand at x y."""
    return line(f"M{x0} {y0} L{x:.0f} {y:.0f}", w, skin[0]) + line(f"M{x0} {y0} L{x + (x0 - x) * .45:.0f} {y + (y0 - y) * .45:.0f}", w * 1.45, cloth[0], BUTT) + oval(x, y, w * .58, w * .55, skin[0])


# ---------- drop, broken ----------
def vase(x, y, z=1.0, a=0):
    return at(fill("M-50 -170 L50 -170 L36 -110 C120 -60 130 70 70 130 L-70 130 C-130 70 -120 -60 -36 -110 Z", NAVY[0]) + box(-62, -186, 124, 26, 10, NAVY[1]) + line("M-104 0 Q0 44 104 0", 18, YELLOW[0]) + line("M-100 34 Q0 78 100 34", 8, PALE) + oval(-50, -40, 14, 34, "#5B8DBD"), x, y, z, a)


def drop_(p, m):
    t = min(1, max(0, (p - .24) / .34))
    s = room(R1, 800)
    y = 330 + 340 * t * t
    s += shadow(470, 850, 60 + 90 * t, "#8AB2CB")
    if t > 0:
        s += dots([(470 + (k % 2) * 60 - 30, y - 230 - 40 * k) for k in range(4) if y - 230 - 40 * k > 260], PALE, 15)
    s += vase(470, y, 1.0, 26 * t) if p < .92 else vase(470, 330, 1.0)
    o = 40 if .22 < p < .92 else 0
    s += line("M1040 -40 L640 220", 100, WHEAT[0]) + line("M1040 -40 L860 77", 146, GREEN[0], BUTT) + oval(620, 230 - o * .2, 62, 58, WHEAT[0]) + line(f"M600 230 L{530 + o * .6} {200 - o}", 36, WHEAT[0]) + line(f"M610 262 L{530 + o} {250 + o * .7:.0f}", 36, WHEAT[0])
    return s


def broken(p, m):
    s = room(R1, 800) + shadow(480, 850, 330, "#8AB2CB")
    e = 1 - math.exp(-9 * p)
    for x, y, a, d, c in ((-250, -20, -30, "M-60 40 L-30 -60 L50 -20 L60 40 Z", NAVY[0]), (-120, 0, 20, "M-70 46 L-50 -70 L20 -90 L70 -10 L40 46 Z", NAVY[0]), (20, 6, -10, "M-80 40 L-60 -40 L0 -90 L60 -50 L80 40 Z", NAVY[1]), (160, -4, 24, "M-60 40 L-70 -30 L10 -80 L60 0 L50 40 Z", NAVY[0]), (280, 4, -20, "M-46 36 L-20 -50 L46 -10 L50 36 Z", NAVY[0])):
        s += at(fill(d, c) + line("M-34 10 L30 -6", 14, YELLOW[0]), 480 + x * (.4 + .6 * e), 776 + y - 90 * math.sin(math.pi * min(1, p * 5)), 1.5, a * e)
    s += "".join(poly([(480 + x * (.5 + .5 * e) - 14, 860 + y), (480 + x * (.5 + .5 * e) + 4, 836 + y), (480 + x * (.5 + .5 * e) + 16, 864 + y)], NAVY[0]) for x, y in ((-330, 0), (-190, 14), (-40, 20), (110, 16), (230, 8), (360, 0)))
    return s + (rays(480, 720, 160, 260, (200, 235, 270, 305, 340), 20, PALE) if p < .3 else "")


# ---------- prick, burst ----------
def balloon(x, y, z=1.0, c=RED):
    return line(f"M{x} {y + 175 * z:.0f} q-30 90 10 170 t0 170", 7, SLATE) + at(fill("M0 170 C-120 110 -170 20 -170 -50 C-170 -150 -90 -210 0 -210 C90 -210 170 -150 170 -50 C170 20 120 110 0 170 Z", c[0]) + poly([(-20, 190), (20, 190), (0, 164)], c[1]) + oval(-70, -110, 30, 50, "#F08A7C", 'transform="rotate(24 -70 -110)"'), x, y, z)


def prick(p, m):
    t = key(p, (0, 0), (.7, 1), (.86, 1), (1, 0))
    j = 6 * sin(p, 6) if t > .8 else 0
    s = room(R2, 1000) + balloon(360 + j, 420, 1.15)
    x = 556 + 210 * (1 - t)
    s += line(f"M{x:.0f} 420 L{x + 160:.0f} 440", 11, STEEL2) + oval(x + 166, 441, 20, 20, YELLOW[0]) + reach(x + 210, 460, FAIR, NAVY, 1060, 760, 92) + line(f"M{x + 210:.0f} 440 L{x + 160:.0f} 426 M{x + 210:.0f} 480 L{x + 164:.0f} 462", 30, FAIR[0])
    return s


def burst(p, m):
    e = min(1, p * 4)
    fall = max(0, p - .25)
    s = room(R2, 1000)
    if p < .5:
        s += poly([(360 + (330 if k % 2 else 170) * e * math.cos(math.pi * k / 11), 420 + (330 if k % 2 else 170) * e * math.sin(math.pi * k / 11)) for k in range(22)], YELLOW[0], f'fill-opacity="{1 - p * 1.8:.2f}"')
    for k in range(9):
        a = 2 * math.pi * k / 9 + .3
        r = 230 * e
        s += at(fill("M-40 -20 C-10 -50 40 -40 50 0 C30 10 40 40 10 46 C0 20 -30 30 -40 -20 Z", RED[0] if k % 3 else RED[1]), 360 + r * math.cos(a), 420 + r * math.sin(a) + 260 * fall * fall * (1 + k % 3), 1.0, 60 * k + 200 * fall)
    s += line("M360 620 q-30 90 10 170 t0 170", 7, SLATE) + fill("M330 600 q30 -30 60 0 l-20 34 h-20 Z", RED[1])
    return s + line("M620 420 L780 440", 11, STEEL2) + oval(786, 441, 20, 20, YELLOW[0]) + reach(830, 460, FAIR, NAVY, 1060, 760, 92)


# ---------- heat, melted ----------
def pan(inner):
    return box(690, 520, 330, 48, 22, INK) + fill("M150 500 L730 500 L700 640 Q690 680 640 680 L240 680 Q190 680 180 640 Z", SLATE) + oval(440, 500, 290, 66, "#55616D") + oval(440, 508, 262, 50, "#2A3038") + inner


def butter(z):
    """What is left of the block of butter."""
    w, h = 130 * z, 100 * z
    return fill(f"M{440 - w:.0f} {500 - h * .2:.0f} L{440 - w + 50 * z:.0f} {500 - h:.0f} L{440 + w + 50 * z:.0f} {500 - h:.0f} L{440 + w:.0f} {500 - h * .2:.0f} Z", "#FBE39A") + fill(f"M{440 - w:.0f} {500 - h * .2:.0f} L{440 + w:.0f} {500 - h * .2:.0f} L{440 + w:.0f} {510 + h * .3:.0f} L{440 - w:.0f} {510 + h * .3:.0f} Z", "#F6D264") + fill(f"M{440 + w:.0f} {500 - h * .2:.0f} L{440 + w + 50 * z:.0f} {500 - h:.0f} L{440 + w + 50 * z:.0f} {500 - h * .3:.0f} L{440 + w:.0f} {510 + h * .3:.0f} Z", "#E3B93F")


def heat(p, m):
    s = room(R3, 1000) + stove(440, 690, 460, p, 6)
    s += "".join(flame(x, 740, .9 + .2 * abs(sin(p + x / 300, 2)), p + x / 500) for x in (330, 440, 550))
    s += pan(oval(440, 516, 150 + 30 * p, 26 + 6 * p, "#F6D264") + butter(1.0 - .16 * p))
    return s + "".join(arrow(x, 850, -90, 70, 20, ORANGE[0]) for x in (170, 720))


def melted(p, m):
    s = room(R3, 1000) + stove(440, 690, 460, p, 6)
    s += pan(oval(440, 510, 244, 44, "#F6D264") + oval(380, 500, 80, 12, "#FBE9B0") + "".join(oval(440 + 190 * math.cos(k * 2.1), 510 + 32 * math.sin(k * 2.1), 9 + 5 * abs(sin(p + k / 7, 2)), 6 + 3 * abs(sin(p + k / 7, 2)), "#FFF3C4") for k in range(9)))
    return s + steam((340, 440, 540), 430, p, w=18, h=70)


# ---------- pull, torn ----------
def tee(x, y, z=1.0, tear=0.0, dx=0):
    s = fill(f"M-110 -190 L-250 -110 L-200 30 L-130 -4 L-130 220 L{130 + dx * .4:.0f} 220 L{130 + dx * .6:.0f} -4 L{200 + dx} {30} L{250 + dx} -110 L110 -190 C80 -140 -80 -140 -110 -190 Z", GREEN[0]) + line("M-110 -190 C-80 -140 80 -140 110 -190", 14, GREEN[1])
    return at(s, x, y, z)


def pull(p, m):
    t = .5 + .5 * sin(p, 2)
    s = room(R4, 1000) + tee(480, 480, 1.2, 0, 60 * t)
    s += "".join(line(f"M{520 + 60 * k} {430 + 50 * j} L{640 + 40 * k + 50 * t:.0f} {440 + 34 * j}", 9, GREEN[1]) for k in (0,) for j in range(4))
    for k, c, cl in ((-1, BROWN, YELLOW), (1, FAIR, PURPLE)):
        x = 480 + k * (270 + (70 * t if k > 0 else 40 * t))
        s += line(f"M{480 + k * 620} 640 L{x:.0f} 420", 108, c[0]) + line(f"M{480 + k * 620} 640 L{(x + 480 + k * 620) / 2 + k * 40:.0f} 560", 156, cl[0], BUTT) + "".join(line(f"M{x + k * 40:.0f} {380 + 34 * j} L{x - k * 26:.0f} {372 + 34 * j}", 34, c[0]) for j in range(4))
    return s + arrow(200, 230, 180, 110, 24, PALE) + arrow(760, 230, 0, 110, 24, PALE)


def torn(p, m):
    a = 4 * sin(p)
    zig = [(0, -152), (26, -110), (-16, -70), (30, -30), (-10, 14), (24, 60), (-18, 110), (20, 160), (0, 220)]
    s = room(R4, 1000) + line("M60 190 L900 190", 12, SLATE)
    left = "M-110 -190 L-250 -110 L-200 30 L-130 -4 L-130 220 L" + " L".join(f"{x} {y}" for x, y in zig[::-1]) + " C-40 -152 -90 -154 -110 -190 Z"
    right = "M110 -190 L250 -110 L200 30 L130 -4 L130 220 L" + " L".join(f"{x} {y}" for x, y in zig[::-1]) + " C40 -152 90 -154 110 -190 Z"
    thr = "".join(line(f"M{x} {y} q16 10 30 -4", 6, GREEN[1]) for x, y in zig[1:-1])
    return s + at(fill(left, GREEN[0]) + thr, 400, 480, 1.2, -8 + a) + at(fill(right, GREEN[0]), 590, 480, 1.2, 8 + a) + "".join(box(x, 150, 24, 80, 6, WOOD[0]) for x in (300, 660))


# ---------- push, fallen ----------
BLOCKS = (RED, YELLOW, NAVY, GREEN, PURPLE)


def block(x, y, c, a=0, r=66):
    return at(box(-r, -r, 2 * r, 2 * r, 14, c[0]) + box(-r + 20, -r + 20, 2 * r - 40, 2 * r - 40, 8, c[1]), x, y, 1, a)


def push(p, m):
    t = key(p, (0, 0), (.3, .35), (.75, 1), (.9, 1), (1, 0))
    s = room(R5, 800) + shadow(560, 840, 130, "#A48BBE")
    s += "".join(block(560 + 22 * t * k * k * .5, 766 - 132 * k + 4 * t * k, BLOCKS[k], 5 * t * k) for k in range(5))
    x = 440 + 60 * t
    s += line(f"M-60 520 L{x - 60:.0f} 300", 104, WHEAT[0]) + line(f"M-60 520 L{x * .42 - 40:.0f} 420", 150, ORANGE[0], BUTT) + fill(f"M{x - 110:.0f} 330 L{x - 60:.0f} 210 L{x + 10:.0f} 190 L{x + 20:.0f} 360 L{x - 60:.0f} 390 Z", WHEAT[0]) + "".join(line(f"M{x - 30:.0f} {230 + 36 * k} L{x + 30:.0f} {222 + 36 * k}", 34, WHEAT[0]) for k in range(4))
    return s + arrow(150, 200, 0, 130, 24, PALE)


def fallen(p, m):
    s = room(R5, 800) + shadow(480, 846, 400, "#A48BBE")
    b = 40 * abs(math.sin(p * 14)) * math.exp(-6 * p)
    for k, (x, y, a) in enumerate(((190, 774, 0), (330, 780, 18), (500, 774, 90), (680, 782, -24), (838, 776, 6))):
        s += block(x, y - b * (1 + k % 2), BLOCKS[(k + 1) % 5], a + b * .5)
    return s + "".join(oval(x, 830 - 10 * (k % 2), 30, 14, "#D9CBE8") for k, x in enumerate((110, 420, 590, 920))) + (rays(480, 640, 80, 170, (215, 270, 325), 20, PALE) if p < .35 else "")


# ---------- bend, snapped ----------
def _fists(xl, xr, y, a):
    return fist(BROWN, (NAVY[0], YELLOW[0]), xl, y, 1.05, a) + fist(BROWN, (NAVY[0], YELLOW[0]), xr, y, 1.05, -a, True)


def bend(p, m):
    t = key(p, (0, 0), (.75, 1), (.88, 1), (1, 0))
    j = 5 * sin(p, 8) if t > .7 else 0
    s = room(R1, 1000)
    y = 440 + 60 * t
    s += line(f"M110 {y + 40 * t:.0f} Q480 {y - 260 * t + j:.0f} 850 {y + 40 * t:.0f}", 44, WOOD[1]) + line(f"M130 {y - 8 + 40 * t:.0f} Q480 {y - 8 - 260 * t + j:.0f} 830 {y - 8 + 40 * t:.0f}", 12, WOOD[0]) + line(f"M320 {y - 60 * t:.0f} q-10 -50 -40 -70", 14, WOOD[1]) + oval(276, y - 74 - 60 * t, 24, 14, GREEN[0])
    return s + _fists(210, 750, y + 14 * t, 8 + 16 * t) + (rays(480, 330, 60, 110, (225, 270, 315), 16, PALE) if t > .8 else "")


def snapped(p, m):
    e = 1 - math.exp(-8 * p)
    s = room(R1, 1000)
    d = 30 * e
    end = "l-20 -30 l34 10 l4 -30 l28 24"
    for k in (-1, 1):
        s += group(line(f"M-370 60 L-70 {-20 - d:.0f}", 44, WOOD[1]) + line(f"M-350 48 L-90 {-22 - d:.0f}", 12, WOOD[0]) + poly([(-84, -40 - d), (-30, -60 - d), (-52, -30 - d), (-14, -24 - d), (-50, -4 - d), (-24, 14 - d), (-78, 4 - d)], "#E8C795"), f"translate(480 470) scale({-k} 1)")
    s += line("M320 400 q-10 -50 -40 -70", 14, WOOD[1]) + oval(276, 330, 24, 14, GREEN[0])
    s += "".join(at(poly([(-16, -4), (14, -8), (4, 10)], WOOD[0]), 480 + 170 * e * math.cos(k * 1.1), 420 + 130 * e * math.sin(k * 1.1) + 340 * p * p, 1.2, 90 * k + 200 * p) for k in range(8))
    return s + _fists(200, 760, 520, 26) + (rays(480, 410, 90, 190, (215, 243, 270, 297, 325), 20, YELLOW[1]) if p < .4 else "")


# ---------- wash, clean ----------
def plate_(dirty):
    s = oval(480, 494, 300, 290, STONE[1]) + oval(480, 484, 300, 290, PALE) + oval(480, 484, 210, 202, STONE[0]) + oval(480, 488, 202, 194, "#F7F4EC")
    return s if not dirty else s + ("".join(oval(x, y, a, b, c) for x, y, a, b, c in ((420, 430, 80, 50, "#B9722B"), (540, 520, 90, 60, "#B9722B"), (440, 580, 60, 36, "#D9402F"), (590, 400, 40, 30, "#8A9B3A"), (360, 520, 30, 24, "#8A9B3A"))))


def wash(p, m):
    a = 2 * math.pi * p * 2
    s = room(R2, 1000) + plate_(True)
    x, y = 500 + 100 * math.cos(a), 470 + 90 * math.sin(a)
    s += "".join(oval(480 + 150 * math.cos(k * .9 + p * 3), 484 + 140 * math.sin(k * .9 + p * 3), 26 + 7 * (k % 3), 24 + 7 * (k % 3), "#E8F6FD") for k in range(8)) + box(440, 60, 50, 330, 14, WATER) + line("M458 70 L458 370", 8, WATER3)
    s += line(f"M1040 {y + 480:.0f} L{x + 60:.0f} {y + 40:.0f}", 104, DARK[0]) + line(f"M1040 {y + 480:.0f} L{(x + 1120) / 2:.0f} {y + 270:.0f}", 150, RED[0], BUTT) + box(x - 100, y - 50, 180, 100, 22, YELLOW[0]) + box(x - 100, y + 14, 180, 36, 14, GREEN[0]) + oval(x + 50, y + 26, 66, 60, DARK[0]) + "".join(line(f"M{x + 30:.0f} {y + 6 + 26 * k:.0f} L{x - 40:.0f} {y - 10 + 26 * k:.0f}", 32, DARK[0]) for k in range(3))
    return s


def clean(p, m):
    s = room(R2, 1000) + plate_(False) + line("M330 380 Q380 300 470 290", 20, PALE)
    return s + "".join(star(x, y, z * (.5 + .7 * abs(sin(p + k * .23))), YELLOW[0] if k % 2 else PALE) for k, (x, y, z) in enumerate(((300, 260, 2.0), (690, 300, 2.2), (740, 620, 1.8), (260, 660, 1.6), (520, 420, 1.8))))


# ---------- water, grown ----------
def pot_():
    return fill("M340 650 L620 650 L580 850 L380 850 Z", ORANGE[0]) + box(320, 620, 320, 54, 12, ORANGE[1]) + oval(480, 624, 140, 16, "#6B4226")


def water(p, m):
    s = room(R3, 820) + line("M480 620 Q484 570 478 540", 14, GREEN[1]) + oval(452, 540, 32, 15, GREEN[0], 'transform="rotate(24 452 540)"') + oval(510, 532, 32, 15, GREEN[0], 'transform="rotate(-24 510 532)"') + pot_()
    can = fill("M-100 -70 L90 -70 L100 90 L-110 90 Z", NAVY[0]) + line("M-96 40 L-230 -40", 28, NAVY[1]) + fill("M-216 -84 L-270 -44 L-244 0 L-196 -36 Z", NAVY[1]) + line("M80 -50 C190 -60 190 70 92 66", 24, NAVY[1])
    s += at(can + fist(FAIR, (RED[0], YELLOW[0]), 166, 6, .8, -86), 740, 260 + 8 * sin(p), 1.0, -22)
    for k in range(12):
        t = (p * 2 + k * .27) % 1
        s += drop(520 - 60 * t + 8 * (k % 5) - 20, 330 + 260 * t, .55, WATER)
    return s


def grown(p, m):
    t = min(1, p * 1.7) if p < .94 else 1 - (p - .94) / .06
    e = ease(t)
    top = 540 - 330 * e
    s = room(R3, 820) + line(f"M480 620 Q490 {(620 + top) / 2:.0f} 480 {top:.0f}", 18, GREEN[1])
    for k, (h, d) in enumerate(((.2, -1), (.42, 1), (.62, -1), (.8, 1))):
        if e > h:
            z = min(1, (e - h) * 5)
            s += at(fill("M0 0 C30 -50 110 -50 140 -20 C110 30 40 40 0 0 Z", GREEN[k % 2]), 482, 600 - 330 * h, z * (1 if d > 0 else 1), 0 if d > 0 else 0) if d > 0 else group(fill("M0 0 C30 -50 110 -50 140 -20 C110 30 40 40 0 0 Z", GREEN[k % 2]), f"translate(480 {600 - 330 * h:.0f}) scale({-z:.2f} {z:.2f})")
    if e > .8:
        z = min(1, (e - .8) * 5)
        s += at("".join(turn(oval(0, -70, 40, 60, RED[0] if k % 2 else "#E9796B"), 45 * k, 0, 0) for k in range(8)) + oval(0, 0, 44, 44, YELLOW[0]), 480, top - 10, z, 10 * sin(p))
    return s + pot_() + arrow(780, 700, -90, 90 + 250 * e, 28, PALE)


# ---------- light, burnt ----------
def match(x, y, head, burn=0.0, z=1.0):
    s = box(-12, 0, 24, 420, 6, "#E8C795")
    if burn:
        s += fill(f"M-12 0 C-4 {60} 10 60 14 90 L12 {420 * burn:.0f} L-12 {420 * burn:.0f} Z", INK) + line("M0 0 q16 -40 -8 -60", 16, INK)
    else:
        s += oval(0, 0, 24, 34, head)
    return at(s, x, y, z)


def light(p, m):
    t = key(p, (0, 0), (.4, 1), (1, 1))
    lit = p > .36
    s = room(R4, 1000)
    x, y = 640 - 250 * t - (40 * (p - .4) if lit else 0), 560 - 60 * t if not lit else 500 - 260 * min(1, (p - .36) * 4)
    s += box(120, 640, 420, 200, 14, YELLOW[0]) + box(120, 760, 420, 80, 8, "#7A4526") + star(330, 700, 1.4, RED[0])
    if .28 < p < .44:
        s += rays(x, y + 40, 40, 130, range(150, 390, 30), 16, YELLOW[1])
    s += group(match(0, 0, RED[0]), f"translate({x:.0f} {y + 30:.0f}) rotate(-52)")
    if lit:
        s += flame(x, y + 60, 1.7, p)
    hx, hy = x + 330 * math.sin(math.radians(52)), y + 30 + 330 * math.cos(math.radians(52))
    return s + reach(hx + 40, hy + 30, WHEAT, GREEN, 1080, hy + 380, 96) + line(f"M{hx + 30:.0f} {hy:.0f} L{hx - 20:.0f} {hy - 20:.0f}", 32, WHEAT[0])


def burnt(p, m):
    s = room(R4, 1000)
    x, y = 390, 240
    s += group(match(0, 0, INK, .72), f"translate({x} {y + 60}) rotate(-52)")
    for k in range(4):
        q = (p + k / 4) % 1
        s += oval(x - 14 + 26 * sin(q, 1.5), y + 30 - 200 * q, 14 + 26 * q, 12 + 22 * q, STEEL2, f'fill-opacity="{.8 * (1 - q):.2f}"')
    hx, hy = x + 330 * math.sin(math.radians(52)), y + 60 + 330 * math.cos(math.radians(52))
    return s + reach(hx + 40, hy + 30, WHEAT, GREEN, 1080, hy + 380, 96) + line(f"M{hx + 30:.0f} {hy:.0f} L{hx - 20:.0f} {hy - 20:.0f}", 32, WHEAT[0]) + "".join(oval(260 + 50 * k, 800 + 14 * (k % 2), 14, 8, INK) for k in range(5))


# ---------- hit, bent ----------
def wood():
    return box(-20, 680, 1000, 300, 0, WOOD[0]) + box(-20, 680, 1000, 24, 0, "#E2B27C") + line("M60 760 L420 766 M560 800 L900 790", 7, WOOD[1])


def hit(p, m):
    q = p * 2 % 1
    a = key(q, (0, 54), (.32, 0), (.44, 0), (1, 54))
    s = room(R5, 1000) + wood() + box(340, 480, 100, 26, 10, SLATE) + box(374, 500, 32, 184, 0, SLATE)
    h = box(-20, -34, 540, 62, 28, WOOD[1]) + box(330, -38, 190, 70, 30, RED[0]) + fill("M-70 -80 L70 -80 L70 60 L56 96 L-56 96 L-70 60 Z", STEEL2) + fill("M-70 -80 L70 -80 L70 -46 L-70 -46 Z", STEEL)
    s += turn(shift(h, 390, 386) + fist(FAIR, (GREEN[0], YELLOW[0]), 830, 386, .95, -14), a, 900, 470)
    return s + (rays(390, 480, 110, 200, (170, 200, 230, 330, 10), 22, YELLOW[1]) if .28 < q < .5 else "")


def bent(p, m):
    j = 10 * math.exp(-5 * p) * math.sin(p * 40)
    s = room(R5, 1000) + wood()
    s += turn('<path d="M390 690 C390 560 400 500 480 480 C560 464 600 500 640 540" fill="none" stroke="%s" stroke-width="34"/>' % SLATE + turn(box(590, 490, 100, 28, 10, SLATE), 46, 640, 540), j, 390, 690)
    return s + "".join(line(f"M{x} {y} q{d} 24 0 50", 16, PALE) for x, y, d in ((740, 480, 24), (780, 460, 30), (300, 520, -24)))


TILES = [
    ("drop", drop_, ALL, 1 / 3, .44), ("broken", broken, ALL, 1 / 3, .5), ("prick", prick, ALL, 1 / 3, .5), ("burst", burst, ALL, 1 / 3, .12),
    ("heat", heat, ALL, 1 / 3, .3), ("melted", melted, ALL, 2 / 3, .1), ("pull", pull, ALL, 1 / 3, .12), ("torn", torn, ALL, 1 / 3, .1),
    ("push", push, ALL, 1 / 3, .6), ("fallen", fallen, ALL, 1 / 3, .6), ("bend", bend, ALL, 1 / 3, .7), ("snapped", snapped, ALL, 1 / 3, .12),
    ("wash", wash, ALL, 1 / 3, .1), ("clean", clean, ALL, 1 / 3, .2), ("water", water, ALL, 2 / 3, .1), ("grown", grown, ALL, 1 / 3, .7),
    ("light", light, ALL, 1 / 3, .7), ("burnt", burnt, ALL, 1 / 3, .3), ("hit", hit, ALL, 2 / 3, .18), ("bent", bent, ALL, 1 / 3, .5),
]

if __name__ == "__main__":
    save("action-and-result", TILES)
