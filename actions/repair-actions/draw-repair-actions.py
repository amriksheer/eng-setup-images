#!/usr/bin/env python3
"""Draws the twenty "Repair actions" and saves each as a 960 x 960 WebP with no words: the tool at work and what it changes.

Run: python3 draw-repair-actions.py        the grid GIF: python3 ../build-grid-gif.py repair-actions
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Repair actions"
COLS = 4
COLOURS = 72

WALL = [("#FBEBC8", "#E3C98F"), ("#D5E6F3", "#A3C6DC"), ("#D6EBD6", "#9CCBA6"), ("#F9D9D0", "#E3A49E"), ("#E2D9F0", "#BFA9D3")]
CUFF = {k: (v[0], YELLOW[0]) for k, v in (("r", RED), ("g", GREEN), ("n", NAVY), ("p", PURPLE), ("o", ORANGE))}


def plank(y=640, h=90, x0=-20, x1=980, c=WOOD):
    return box(x0, y, x1 - x0, h, 8, c[0]) + box(x0, y + h - 22, x1 - x0, 22, 8, c[1]) + line(f"M{x0 + 60} {y + 26} L{x0 + 330} {y + 30} M{x0 + 480} {y + 44} L{x1 - 120} {y + 38}", 6, c[1])


def hammer(p, m):
    q = p * 2 % 1
    a = key(q, (0, -52), (.3, 0), (.42, 0), (1, -52))
    down = 34 * (0 if q < .3 else 1) * (p < .95) + (34 if p > .5 else 0) + (34 if p > .8 else 0)
    s = room(WALL[0], 1000) + plank(660)
    s += box(388, 520 + min(90, down) - 6, 84, 20, 8, STEEL2) + box(418, 530 + min(90, down), 24, 130 - min(90, down), 0, STEEL2)
    h = box(-30, -60, 520, 56, 24, WOOD[0]) + box(300, -64, 190, 64, 26, RED[0]) + fill("M-50 -120 L50 -120 L50 0 L36 40 L-36 40 L-50 0 Z", STEEL2) + fill("M-50 -120 L50 -120 L50 -86 L-50 -86 Z", STEEL) + fill("M-40 -120 C-50 -190 -110 -210 -140 -200 C-100 -180 -80 -150 -76 -100 Z", STEEL2)
    y = 480 + min(90, down)
    s += turn(shift(h, 430, y) + fist(BROWN, CUFF["r"], 830, y - 32, .88, -14), a * -1, 900, y + 60)
    if .28 < q < .45:
        s += rays(430, 520 + min(90, down), 80, 150, (180, 208, 236, 0), 18, YELLOW[1])
    return s


def saw(p, m):
    x = 70 * sin(p, 2)
    cut_ = 40 + 100 * p
    s = room(WALL[1], 1000) + plank(520, 150) + box(486, 510, 12, cut_ + 10, 0, WALL[1][0])
    s += "".join(oval(492 + 60 * math.sin(k * 2.2) * ((p * 3 + k / 9) % 1), 690 + 170 * ((p * 3 + k / 9) % 1), 8, 6, WOOD[0]) for k in range(9))
    s += oval(492, 850, 60 + 60 * p, 14 + 10 * p, WOOD[0])
    b = fill("M-330 -10 L250 -130 L250 40 L-330 40 Z", STEEL) + poly([(-330 + 20 * k + (10 if j else 0), 40 + (18 if j else 0)) for k in range(29) for j in (0, 1)] + [(250, 40)], STEEL) + fill("M240 -150 C330 -170 420 -120 400 -40 C390 50 310 80 240 50 Z", WOOD[1]) + box(290, -90, 60, 90, 24, WALL[1][0])
    s += at(b + fist(FAIR, CUFF["g"], 322, -44, .86, -60), 470 + x, 500 + cut_, 1.0, 14)
    return s + arrow(300, 250, 180, 90, 20, PALE) + arrow(400, 250, 0, 90, 20, PALE)


def drill(p, m):
    t = key(p, (0, 0), (.1, 0), (.7, 1), (.85, 1), (1, 0))
    j = 4 * sin(p, 12) if .1 < p < .7 else 0
    s = box(0, 0, 960, 960, 0, WALL[2][0]) + box(0, 0, 330, 960, 0, "#D9B9A0") + "".join(box(20 + (80 if r % 2 else 0) + 170 * k - 90, 40 + 90 * r, 160, 80, 4, "#C98E72") for r in range(11) for k in range(-1, 3) if 20 + (80 if r % 2 else 0) + 170 * k - 90 < 170) + box(310, 0, 24, 960, 0, "#B97F62")
    x = 420 - 110 * t
    s += box(max(334, x), 440, 180, 24, 0, STEEL2) + "".join(line(f"M{x + 30 * k + 30 * (p * 8 % 1):.0f} 440 l-14 24", 7, SLATE) for k in range(6) if x + 30 * k > 340) + oval(334, 452, 10, 26, INK)
    g = box(180, 390, 70, 124, 14, SLATE) + fill("M240 370 L560 370 Q600 370 600 410 L600 500 Q600 530 570 530 L520 530 L560 760 Q562 784 540 784 L440 784 Q420 784 416 760 L390 530 L240 530 Z", YELLOW[0]) + box(400, 770, 190, 80, 14, SLATE) + box(280, 400, 190, 22, 10, YELLOW[1]) + box(372, 540, 30, 70, 10, RED[0])
    s += shift(g, x, j) + shift(line("M1100 700 L510 640", 110, DARK[0]) + line("M1100 700 L760 666", 156, RED[0], BUTT) + "".join(line(f"M520 {600 + 44 * k} L412 {592 + 44 * k}", 42, DARK[0]) for k in range(4)), x - 40, j)
    if .12 < p < .72:
        s += "".join(oval(350 + 130 * ((p * 4 + k / 8) % 1), 452 + 40 * math.sin(k * 2.1) * ((p * 4 + k / 8) % 1) + 260 * ((p * 4 + k / 8) % 1) ** 2, 9, 8, "#C98E72") for k in range(8))
    return s


def screw_(x, y, h, a):
    """A screw standing in the wood at y, h of it above."""
    s = box(x - 15, y - h, 30, h, 0, STEEL2) + "".join(line(f"M{x - 18} {y - h + 26 + 22 * k} l36 -10", 7, SLATE) for k in range(int(max(0, h - 20) / 22)))
    return s + fill(f"M{x - 52} {y - h - 22} L{x + 52} {y - h - 22} L{x + 20} {y - h + 14} L{x - 20} {y - h + 14} Z", STEEL) + line(f"M{x - 40 * math.cos(a):.0f} {y - h - 22} L{x + 40 * math.cos(a):.0f} {y - h - 22}", 12, SLATE)


def _screw(p, in_):
    t = key(p, (0, 0), (.08, 0), (.85, 1), (.94, 1), (1, 0))
    h = 130 - 118 * t if in_ else 12 + 118 * t
    a = 2 * math.pi * p * 3 * (1 if in_ else -1)
    s = room(WALL[3 if in_ else 4], 1000) + plank(680, 120) + screw_(480, 682, h, a)
    y = 682 - h - 26
    d = box(-14, -230, 28, 230, 4, STEEL2) + box(-50, -470, 100, 260, 40, RED[0] if in_ else GREEN[0]) + "".join(box(-50 + (k * 34 + 34 * (p * 9 * (1 if in_ else -1) % 1)) % 100 - 5, -450, 12, 220, 6, (RED if in_ else GREEN)[1]) for k in range(3)) + fist(WHEAT if in_ else BROWN, CUFF["n" if in_ else "o"], 0, -320, .95, -84)
    s += shift(d, 480, y)
    r = 150
    k = 1 if in_ else -1
    return s + f'<path d="M{480 - k * r} {600} A{r} 42 0 0 {0 if in_ else 1} {480 + k * r} {600}" fill="none" stroke="{PALE}" stroke-width="20" stroke-linecap="round"/>' + arrow(480 + k * (r - 4), 604, -62 if in_ else -118, 24, 18, PALE) + arrow(760, 480 if in_ else 620, 90 if in_ else -90, 110, 24, PALE)


def screw_in(p, m):
    return _screw(p, True)


def unscrew(p, m):
    return _screw(p, False)


def tighten(p, m):
    q = p * 2 % 1
    a = key(q, (0, -34), (.6, 22), (1, -34))
    nut = 40 * (int(p * 2) + min(1, q / .6))
    s = room(WALL[1], 1000) + box(-20, 300, 1000, 360, 0, STEEL2) + box(-20, 300, 1000, 50, 0, STEEL) + "".join(oval(x, y, 24, 24, SLATE) for x in (90, 870) for y in (380, 590))
    s += oval(400, 480, 150, 150, STEEL) + turn(poly([(400 + 104 * math.cos(math.radians(60 * k)), 480 + 104 * math.sin(math.radians(60 * k))) for k in range(6)], YELLOW[1]) + poly([(400 + 84 * math.cos(math.radians(60 * k)), 480 + 84 * math.sin(math.radians(60 * k))) for k in range(6)], YELLOW[0]), nut, 400, 480) + oval(400, 480, 44, 44, SLATE)
    w = fill("M330 340 L480 340 L540 420 L920 440 L920 520 L540 540 L480 620 L330 620 L390 560 L500 540 L500 420 L390 400 Z", SLATE)
    s += turn(w + fist(DARK, CUFF["r"], 850, 480, .92, 0), a, 400, 480)
    return s + f'<path d="M250 300 A230 230 0 0 1 560 320" fill="none" stroke="{PALE}" stroke-width="20" stroke-linecap="round"/>' + arrow(552, 312, 48, 20, 18, PALE)


def measure(p, m):
    t = key(p, (0, 0), (.1, 0), (.6, 1), (.88, 1), (1, 0))
    x = 240 + 520 * t
    s = room(WALL[2], 1000) + plank(560, 120, 160, 780)
    s += box(150, 470, x - 150, 50, 0, YELLOW[0]) + "".join(line(f"M{160 + 26 * k} 470 l0 {30 if k % 5 == 0 else 17}", 6, INK) for k in range(int((x - 160) / 26))) + box(140, 460, 18, 80, 4, STEEL2)
    s += line("M-40 760 L110 560", 100, FAIR[0]) + line("M-50 800 L40 660", 146, NAVY[0], BUTT) + oval(120, 540, 54, 50, FAIR[0]) + line("M120 520 L160 490", 32, FAIR[0])
    s += box(x - 10, 400, 170, 160, 34, RED[0]) + oval(x + 76, 480, 50, 50, PALE) + oval(x + 76, 480, 30, 30, YELLOW[1]) + line(f"M{x + 700:.0f} 988 L{x + 150:.0f} 540", 104, FAIR[0]) + line(f"M{x + 700:.0f} 988 L{x + 270:.0f} 640", 150, NAVY[0], BUTT) + "".join(line(f"M{x + 150:.0f} {500 + 34 * k} L{x + 100:.0f} {440 + 50 * k}", 34, FAIR[0]) for k in range(3))
    if t > .97:
        s += line("M160 400 L160 350 M780 400 L780 350", 12, SLATE) + arrow(470, 376, 180, 290, 16, SLATE) + arrow(470, 376, 0, 290, 16, SLATE)
    return s


def sand(p, m):
    x = 480 + 190 * sin(p, 2)
    s = room(WALL[0], 1000) + plank(600, 140, -20, 980, ("#D9AE78", "#A9692F"))
    s += "".join(line(f"M{40 + 90 * k} 606 l24 -20 l20 16 l22 -14", 8, "#8A5226") for k in range(11) if abs(40 + 90 * k + 30 - 480) > 330) + box(170, 596, 620, 16, 6, "#F0CF9C")
    s += box(x - 130, 540, 260, 34, 6, "#7A4526") + box(x - 126, 570, 252, 20, 4, "#C98439") + box(x - 110, 470, 220, 74, 18, WOOD[1]) + at(group(grid.fist(*FAIR, NAIL[FAIR], *CUFF["g"]), "rotate(180)"), x, 460, 1.1, 14)
    return s + "".join(oval(x + 170 * math.cos(2.1 * k) * (.6 + .5 * ((p * 4 + k / 10) % 1)), 590 - 70 * ((p * 4 + k / 10) % 1), 9, 7, "#F0CF9C") for k in range(10)) + star(260, 560, .8 * abs(sin(p)), PALE)


def paint(p, m):
    y = 330 + 220 * sin(p * 1.0 + .75)
    t = min(1, p * 1.25) if p < .94 else 1 - (p - .94) / .06
    s = box(0, 0, 960, 960, 0, "#EFE6D6") + box(0, 0, 200 + 330 * t, 960, 0, "#8CC8EE") + "".join(box(180 + 330 * t, 60 + 110 * k, 40 + 26 * (k % 3), 70, 30, "#8CC8EE") for k in range(9))
    x = 250 + 330 * t
    s += box(x - 90, y - 60, 180, 120, 26, NAVY[0]) + box(x - 90, y - 60, 180, 30, 14, "#5B8DBD") + line(f"M{x + 90:.0f} {y:.0f} L{x + 130:.0f} {y:.0f} L{x + 130:.0f} {y + 110:.0f} L{x + 40:.0f} {y + 110:.0f} L{x + 40:.0f} {y + 170:.0f}", 18, STEEL2) + box(x + 10, y + 160, 60, 190, 26, RED[0]) + fist(BROWN, CUFF["o"], x + 40, y + 270, .9, -70)
    return s + "".join(drop(x - 60 + 60 * k, y + 80 + 40 * ((p * 2 + k / 3) % 1), .5, NAVY[0]) for k in range(2))


def plaster(p, m):
    t = key(p, (0, 0), (.1, 0), (.7, 1), (.92, 1), (1, 0))
    s = box(0, 0, 960, 960, 0, "#C98E72") + "".join(box((90 if r % 2 else 0) + 190 * k - 90, 90 * r, 178, 78, 4, "#B4735A") for r in range(11) for k in range(6))
    x = 130 + 700 * t
    s += fill(f"M0 200 L{x:.0f} 200 q40 60 -20 120 q60 60 0 130 q40 70 -20 130 q40 40 0 90 L0 670 Z", "#E8E2D4") + "".join(line(f"M{40 + 40 * k} {270 + 100 * k} q{x * .35:.0f} 26 {max(0, x - 200 - 40 * k):.0f} 0", 7, STONE[0]) for k in range(4) if x > 260)
    s += fill(f"M{x - 10:.0f} 260 L{x + 40:.0f} 260 L{x + 40:.0f} 620 L{x - 10:.0f} 620 Z", STEEL2) + box(x + 34, 390, 60, 100, 10, STEEL) + box(x + 80, 350, 60, 200, 26, WOOD[1])
    s += line(f"M{x + 640:.0f} 1046 L{x + 130:.0f} 470", 108, WHEAT[0]) + line(f"M{x + 640:.0f} 1046 L{x + 270:.0f} 630", 154, GREEN[0], BUTT) + "".join(line(f"M{x + 150:.0f} {410 + 40 * k} L{x + 86:.0f} {400 + 40 * k}", 40, WHEAT[0]) for k in range(4))
    return s


def glue(p, m):
    t = key(p, (0, 0), (.45, 0), (.66, 1), (.92, 1), (1, 0))
    n = min(1, p / .4)
    s = room(WALL[4], 760) + oval(400, 800, 220, 22, "#A78FBE")
    cup_ = fill("M-150 -190 L150 -190 C150 0 80 90 0 90 C-80 90 -150 0 -150 -190 Z", RED[0]) + oval(0, -190, 150, 30, RED[1]) + line("M-120 -120 C-116 -40 -90 20 -50 50", 14, "#F08A7C")
    s += at(cup_, 400, 700, 1.0) + oval(540, 566, 18, 24, PALE) + oval(512, 690, 16, 20, PALE)
    if p < .6:
        s += oval(546, 566, 20 * n, 24 * n, YELLOW[0]) + oval(520, 690, 20 * max(0, 2 * n - 1), 22 * max(0, 2 * n - 1), YELLOW[0])
    hx = 700 - 150 * t
    s += line(f"M{hx:.0f} 566 C{hx + 150:.0f} 540 {hx + 130:.0f} 720 {hx - 26:.0f} 690", 36, RED[1])
    if p < .46:
        by = 520 + 150 * (n > .5)
        s += at(fill("M-14 0 L14 0 L40 -70 L-40 -70 Z", ORANGE[0]) + box(-60, -260, 120, 200, 24, PALE) + box(-60, -190, 120, 70, 0, GREEN[0]) + fist(FAIR, CUFF["n"], 0, -160, .7, -60), 574, by, 1.0, 34)
    elif p < .95:
        s += line(f"M{hx + 420:.0f} 900 L{hx + 130:.0f} 650", 96, FAIR[0]) + line(f"M{hx + 420:.0f} 900 L{hx + 260:.0f} 762", 140, NAVY[0], BUTT) + oval(hx + 120, 630, 52, 50, FAIR[0])
    return s + (star(620, 480, 1.4) + star(300, 420, 1.0) if .7 < p < .92 else "")


def tape(p, m):
    t = key(p, (0, 0), (.1, 0), (.6, 1), (.9, 1), (1, 0))
    s = room(WALL[0], 700) + box(170, 420, 560, 400, 10, "#D29A5B") + fill("M170 420 L250 330 L810 330 L730 420 Z", "#E2B27C") + fill("M730 420 L810 330 L810 720 L730 820 Z", "#B97F43") + line("M210 376 L770 376", 7, "#8A5226")
    x = 210 + 540 * t
    s += fill(f"M196 392 L228 358 L{x + 16:.0f} 358 L{x - 16:.0f} 392 Z", "#5FA9DC") + ring(x + 60, 310, 66, 44, "#5FA9DC") + ring(x + 60, 310, 40, 14, WOOD[1]) + line(f"M{x:.0f} 374 L{x + 24:.0f} 354", 28, "#5FA9DC")
    s += line(f"M{x + 330:.0f} -20 L{x + 120:.0f} 230", 100, DARK[0]) + line(f"M{x + 330:.0f} -20 L{x + 220:.0f} 110", 146, YELLOW[0], BUTT) + oval(x + 100, 250, 58, 54, DARK[0]) + line(f"M{x + 90:.0f} 260 L{x + 60:.0f} 306", 34, DARK[0])
    return s


def sew(p, m):
    q = p * 4 % 1
    s = box(0, 0, 960, 960, 0, "#5B8DBD") + "".join(line(f"M0 {60 * k} L960 {60 * k + 20}", 4, "#4F7FAE") for k in range(18))
    s += fill("M60 480 C200 430 700 430 900 480 C700 530 200 530 60 480 Z", "#33475B") if p < .02 else fill(f"M{120 + 170 * (p * 4):.0f} 480 C{(120 + 170 * p * 4 + 900) / 2:.0f} 430 860 440 900 480 C860 520 {(120 + 170 * p * 4 + 900) / 2:.0f} 530 {120 + 170 * (p * 4):.0f} 480 Z", "#33475B")
    s += line(f"M60 480 L{120 + 170 * p * 4:.0f} 480", 6, "#3C6E9F") + "".join(line(f"M{90 + 60 * k} 440 L{120 + 60 * k} 520", 11, PALE) for k in range(int((60 + 170 * p * 4) / 60)))
    x = 130 + 170 * p * 4
    d = 70 * abs(2 * q - 1)
    s += line(f"M{x - 20:.0f} 500 Q{x + 40:.0f} {600} {x + 30:.0f} {410 - d:.0f}", 6, PALE)
    s += at(line("M0 0 L150 -190", 13, STEEL) + ring(158, -200, 9, 6, STEEL), x, 540 - d, 1.0)
    return s + line(f"M{x + 520:.0f} {40 - d:.0f} L{x + 240:.0f} {290 - d:.0f}", 100, WHEAT[0]) + line(f"M{x + 520:.0f} {40 - d:.0f} L{x + 370:.0f} {172 - d:.0f}", 146, RED[0], BUTT) + oval(x + 190, 330 - d, 58, 56, WHEAT[0]) + line(f"M{x + 180:.0f} {320 - d:.0f} L{x + 110:.0f} {400 - d:.0f} M{x + 190:.0f} {360 - d:.0f} L{x + 130:.0f} {420 - d:.0f}", 32, WHEAT[0])


def patch(p, m):
    t = key(p, (0, 0), (.12, 0), (.4, 1), (.94, 1), (1, 0))
    n = min(12, int(max(0, p - .42) / .03))
    s = room(WALL[2], 1000) + fill("M250 60 L720 60 L760 960 L560 960 L490 420 L420 960 L200 960 Z", NAVY[0]) + line("M252 120 L718 120", 10, NAVY[1]) + line("M490 200 L490 420", 9, NAVY[1])
    s += fill("M290 600 L330 560 L380 580 L430 556 L440 620 L420 690 L370 676 L310 700 L300 650 Z", WHEAT[0]) + "".join(line(f"M{300 + 30 * k} {596 + 14 * (k % 2)} l-8 -26", 6, "#8CB4D6") for k in range(5))
    x, y = 365 + 330 * (1 - t), 628 - 230 * (1 - t)
    s += at(box(-110, -100, 220, 200, 16, RED[0]) + "".join(line(f"M{-110 + 55 * k} -100 L{-110 + 55 * k} 100 M-110 {-100 + 50 * k} L110 {-100 + 50 * k}", 6, YELLOW[0]) for k in range(1, 4)), x, y, 1, 16 * (1 - t))
    pts = [(-94, -84), (-32, -84), (32, -84), (94, -84), (94, -28), (94, 28), (94, 84), (32, 84), (-32, 84), (-94, 84), (-94, 28), (-94, -28)]
    s += "".join(line(f"M{365 + a - 12} {628 + b - 8} l24 16", 9, PALE) for a, b in pts[:n])
    hx, hy = (x + 70, y + 60) if p < .42 else (365 + pts[min(11, n)][0] + 20, 628 + pts[min(11, n)][1])
    return s + line(f"M{hx + 1000:.0f} {hy + 580:.0f} L{hx + 90:.0f} {hy + 60:.0f}", 96, FAIR[0]) + line(f"M{hx + 1000:.0f} {hy + 580:.0f} L{hx + 240:.0f} {hy + 146:.0f}", 140, ORANGE[0], BUTT) + oval(hx + 70, hy + 44, 56, 52, FAIR[0]) + line(f"M{hx + 60:.0f} {hy + 30:.0f} L{hx + 14:.0f} {hy + 6:.0f}", 32, FAIR[0])


def pump_up(p, m):
    q = p * 3 % 1
    d = abs(2 * q - 1)
    f = min(1, p / .85) if p < .94 else 1 - (p - .94) / .06
    s = room(WALL[1], 790)
    s += turn("".join(line(f"M620 560 l{190 * math.cos(k * math.pi / 5):.0f} {190 * math.sin(k * math.pi / 5):.0f}", 6, STEEL2) for k in range(10)), 0, 620, 560) + ring(620, 560, 190, 14, STEEL2)
    h = 26 + 30 * f
    s += f'<path d="M{620 - 200 - h / 2:.0f} 560 A{200 + h / 2:.0f} {200 + h / 2:.0f} 0 0 1 {620 + 200 + h / 2:.0f} 560 C{620 + 200 + h / 2:.0f} {690} {740 + 40 * (1 - f):.0f} {790 - 4 * f:.0f} 620 {790 - 2 * f:.0f} C{500 - 40 * (1 - f):.0f} {790 - 4 * f:.0f} {620 - 200 - h / 2:.0f} 690 {620 - 200 - h / 2:.0f} 560 Z" fill="none" stroke="{INK}" stroke-width="{h:.0f}"/>' + oval(620, 560, 30, 30, SLATE)
    s += box(170, 520, 70, 270, 12, RED[0]) + box(130, 780, 150, 24, 8, SLATE) + line(f"M205 520 L205 {380 + 110 * (1 - d):.0f}", 18, STEEL2) + box(110, 356 + 110 * (1 - d), 190, 36, 18, INK) + f'<path d="M240 770 C340 800 340 700 420 640" fill="none" stroke="{SLATE}" stroke-width="14"/>'
    y = 366 + 110 * (1 - d)
    for x in (140, 270):
        s += line(f"M{x + (-90 if x < 200 else 40)} {y - 340:.0f} L{x} {y - 10:.0f}", 62, BROWN[0]) + line(f"M{x + (-90 if x < 200 else 40)} {y - 340:.0f} L{x + (-30 if x < 200 else 14)} {y - 130:.0f}", 90, GREEN[0], BUTT) + oval(x, y, 40, 36, BROWN[0])
    return s + arrow(60, 640, 90 if q < .5 else -90, 90, 20, PALE)


def oil(p, m):
    q = p * 2 % 1
    s = room(WALL[3], 1000)
    cx, cy = 430, 700
    s += "".join(oval(x, y, r, r, c) for x, y, r, c in ((cx, cy, 190, STEEL2),)) + turn("".join(turn(box(cx - 26, cy - 230, 52, 70, 8, STEEL2), 36 * k, cx, cy) for k in range(10)), 360 * p, cx, cy) + oval(cx, cy, 130, 130, STEEL) + oval(cx, cy, 44, 44, SLATE)
    s += at(fill("M-90 -100 L90 -100 L110 90 L-110 90 Z", GREEN[0]) + oval(0, -100, 90, 20, GREEN[1]) + line("M-90 40 L-230 130", 20, STEEL2) + fist(DARK, CUFF["p"], 130, 0, .8, -86), 690, 170, 1.0, -14)
    s += drop(462, 330 + 130 * q * q, 1.2, YELLOW[0]) if q < .8 else ""
    s += oval(440, 480, 70, 18, YELLOW[0]) + line("M480 486 C500 540 470 560 490 600", 18, YELLOW[0])
    return s + star(250, 520, 1.0 * abs(sin(p)), PALE) + star(640, 640, .9 * abs(cos(p)), PALE)


def weld(p, m):
    f = int(p * 15) % 3
    s = box(0, 0, 960, 960, 0, "#3A4A66") + box(0, 700, 960, 260, 0, "#2B384F")
    s += box(-20, 600, 480, 110, 6, STEEL2) + box(470, 600, 520, 110, 6, STEEL2) + "".join(oval(465, 612 + 22 * k, 20, 14, STEEL if k < int(p * 5) else SLATE) for k in range(5))
    s += who(WHEAT, BLACK, "short", BLUE, None, (640, 500, 860, 620), x=700, y=250, z=1.4, hat=fill("M-74 -70 C-70 -110 70 -110 74 -70 L70 60 C40 100 -40 100 -70 60 Z", SLATE) + box(-44, -26, 88, 40, 8, "#8CC8EE" if f else PALE))
    s += line("M640 510 L500 580", 26, INK) + line("M520 570 L474 596", 11, YELLOW[0]) + oval(650, 504, 46, 44, WOOD[1])
    s += oval(466, 600, 60 + 14 * f, 56 + 14 * f, YELLOW[0], 'fill-opacity=".55"') + oval(466, 600, 30 + 6 * f, 28 + 6 * f, PALE)
    for k in range(16):
        t = (p * 4 + k * .19) % 1
        a = math.radians(-170 + 160 * (k * .618 % 1))
        s += line(f"M{466 + 260 * t * math.cos(a):.0f} {600 + 240 * t * math.sin(a) + 260 * t * t:.0f} l{26 * math.cos(a):.0f} {26 * math.sin(a) + 20 * t:.0f}", 9, YELLOW[0] if k % 3 else ORANGE[0])
    return s


def replace(p, m):
    out = key(p, (0, 0), (.08, 0), (.36, 1), (1, 1))
    in_ = key(p, (0, 0), (.44, 0), (.72, 1), (1, 1))
    lit = p > .76
    s = room(("#FCEBB8", "#EBCB7A") if lit else ("#B9BFCB", "#8F98A8"), 1000) + line("M480 0 L480 230", 16, SLATE) + box(430, 200, 100, 90, 16, INK)

    def bulb(x, y, on, a=0):
        return at((rays(0, 90, 130, 190, range(-20, 220, 40), 18, YELLOW[1]) if on else "") + oval(0, 90, 96, 100, YELLOW[0] if on else "#DCE3E8") + box(-40, -30, 80, 60, 10, STEEL2) + line("M-20 40 L-16 100 L0 70 L16 100 L20 40", 7, ORANGE[1] if on else SLATE) + (line("M-50 60 L-10 100 L-30 140", 7, SLATE) if not on and x < 470 else ""), x, y, 1.1, a)
    if out < 1:
        x, y = 480 - 360 * out - (1 if out > .02 else 0) * 14, 310 + 240 * out
        s += bulb(x, y, False, -60 * out)
        s += line(f"M-40 {y + 400:.0f} L{x - 60:.0f} {y + 170:.0f}", 96, BROWN[0]) + oval(x - 40, y + 150, 58, 54, BROWN[0])
    else:
        s += bulb(120, 550, False, -60)
    if p > .38:
        x, y = 480 + 380 * (1 - in_), 310 + 260 * (1 - in_)
        s += bulb(x, y, lit)
        if p < .8:
            s += line(f"M1000 {y + 420:.0f} L{x + 60:.0f} {y + 180:.0f}", 96, BROWN[0]) + oval(x + 40, y + 160, 58, 54, BROWN[0])
    return s


def sharpen(p, m):
    x = 480 + 180 * sin(p, 2)
    s = room(WALL[4], 700) + box(180, 640, 600, 100, 14, "#7D8B95") + box(180, 640, 600, 34, 14, STEEL2) + box(140, 730, 680, 40, 10, WOOD[1])
    b = fill("M-300 0 C-300 -60 -240 -110 -140 -112 L120 -112 L120 0 Z", STEEL) + fill("M-300 0 L120 0 L120 -24 L-294 -24 Z", PALE) + box(110, -120, 260, 74, 28, INK) + fist(FAIR, CUFF["r"], 240, -84, .84, -70)
    s += at(b, x, 640, 1.0, -8)
    for k in range(8):
        t = (p * 4 + k / 8) % 1
        s += line(f"M{x - 120 - 180 * t:.0f} {640 - 140 * t * math.sin(k) - 40 * t + 160 * t * t:.0f} l-26 -8", 8, YELLOW[0] if k % 2 else ORANGE[0])
    return s + star(x - 270, 600, 1.0 + .5 * abs(sin(p, 2)), PALE)


def solder(p, m):
    t = p * 3 % 1
    s = room(WALL[2], 1000) + at(box(-330, -200, 660, 400, 20, "#2F7D4F") + line("M-280 -120 L-120 -120 L-60 -40 L120 -40 M-280 60 L-40 60 L20 120 L280 120 M160 -140 L160 -40 L260 40", 13, YELLOW[0]) + "".join(oval(x, y, 20, 20, STEEL) for x, y in ((-280, -120), (120, -40), (-280, 60), (280, 120), (160, -140), (260, 40))) + box(-150, -10, 110, 60, 6, INK) + box(150, 50, 80, 60, 6, INK) + "".join(line(f"M{-140 + 24 * k} -14 l0 -14 M{-140 + 24 * k} 54 l0 14", 7, STEEL) for k in range(5)), 420, 620, 1.0, -6)
    s += oval(536, 568, 28 + 5 * sin(p, 3), 24, STEEL3) + line("M540 560 L660 430", 18, STEEL2) + line("M650 440 L760 320", 36, INK) + line("M750 330 L860 210", 62, RED[0]) + line("M860 220 C940 200 940 120 1000 100", 14, INK) + fist(WHEAT, CUFF["n"], 800, 276, .8, -40)
    s += line("M530 562 C440 460 330 420 240 440", 9, STEEL2) + line("M-20 300 L200 420", 90, WHEAT[0]) + oval(214, 430, 50, 46, WHEAT[0]) + line("M220 440 L264 444", 28, WHEAT[0])
    return s + steam((520,), 500, p, "#F4F7F8", 16, 90) + oval(536, 520 - 220 * t, 18 + 26 * t, 14 + 20 * t, PALE, f'fill-opacity="{.8 * (1 - t):.2f}"')


TILES = [
    ("measure", measure, ALL, 1 / 3, .7), ("saw", saw, ALL, 2 / 3, .4), ("sand", sand, ALL, 2 / 3, .1), ("hammer", hammer, ALL, 2 / 3, .17),
    ("drill", drill, ALL, 1 / 3, .55), ("screw in", screw_in, ALL, 1 / 3, .45), ("unscrew", unscrew, ALL, 1 / 3, .6), ("tighten", tighten, ALL, 2 / 3, .15),
    ("glue", glue, ALL, 1 / 3, .25), ("tape", tape, ALL, 1 / 3, .4), ("sew", sew, ALL, 1 / 3, .55), ("patch", patch, ALL, 1 / 3, .66),
    ("paint", paint, ALL, 1 / 3, .5), ("plaster", plaster, ALL, 1 / 3, .45), ("weld", weld, ALL, 1 / 3, .47), ("solder", solder, ALL, 1 / 3, .1),
    ("oil", oil, ALL, 1 / 3, .15), ("pump up", pump_up, ALL, 1 / 3, .3), ("sharpen", sharpen, ALL, 2 / 3, .1), ("replace", replace, ALL, 1 / 3, .58),
]

if __name__ == "__main__":
    save("repair-actions", TILES)
