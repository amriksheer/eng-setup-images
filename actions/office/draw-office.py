#!/usr/bin/env python3
"""Draws the twelve "Office actions" and saves each as a 960 x 960 WebP with no words.

The finger and forearm shapes come from ../hand/draw-hand.py. Run: python3 draw-office.py
The grid GIF: python3 ../build-grid-gif.py office
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import (BLACK, BROWN, DARK, FAIR, GREEN, GREY, INK, NAVY, ORANGE, PURPLE, RED, SILVER, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: E402
                     Person, box, ease, fill, group, line, oval, pose_at)

spec = importlib.util.spec_from_file_location("hands", os.path.join(os.path.dirname(HERE), "hand", "draw-hand.py"))
hands = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hands)
finger, forearm, between, shift, NAIL = hands.finger, hands.forearm, hands.between, hands.shift, hands.NAIL

TITLE = "Office actions"
COLOURS = 96

# one family of lilacs
LILAC, MAUVE, PERI, PLUM = ("#E2D9F3", "#B9A7D6"), ("#EAD5E8", "#C9A3C6"), ("#CFD3F1", "#A5ABDD"), ("#D0C2E6", "#A78FC9")
PAPER, RULE = "#FFFFFF", "#B9C0D4"


def room(c, floor=800):
    return box(0, 0, 960, 960, 0, c[0]) + box(0, floor, 960, 960 - floor, 0, c[1])


def rules(x, y, w, n, gap=44, last=.6):
    """Grey rules on a sheet, standing for writing. Never letters."""
    return "".join(line(f"M{x} {y + k * gap} L{x + w * (last if k == n - 1 else 1):.0f} {y + k * gap}", 10, RULE) for k in range(n))


def typing_hand(skin, cloth, p, turn):
    """The back of a hand with four fingers that tap one after another."""
    c, d = skin
    s = line("M0 60 L0 620", 108, c) + line("M0 260 L0 700", 154, cloth[0], 'style="stroke-linecap:butt"') + line("M-76 260 L76 260", 20, cloth[1])
    s += line("M56 40 C96 10 104 -30 92 -66", 40, c) + oval(91, -70, 11, 13, NAIL[skin])
    s += fill("M-72 -30 C-78 50 -62 100 -48 124 L50 124 C70 90 78 30 72 -30 Z", c)
    for k, (a, b, t) in enumerate(((-52, -66, -128), (-18, -22, -158), (17, 20, -156), (50, 62, -126))):
        up = 26 * max(0, math.sin(2 * math.pi * (p + k * .25 + turn)))
        s += line(f"M{a} -20 L{b} {t + up:.0f}", 40, c) + oval(b, t + up - 3, 11, 13, NAIL[skin])
    for a, b, t in ((-35, -43, -96), (0, -1, -110), (33, 40, -94)):
        s += line(f"M{a} -24 L{b} {t}", 5, d)
    return s


def pen_hand(skin, cloth, pen=NAVY):
    """A hand holding a pen; the tip of the pen is at 0 0."""
    c, d = skin
    s = forearm(560, 420, 230, 90, c, cloth, 104, .42)
    s += fill("M120 -40 C200 -70 300 0 300 90 C290 170 200 190 130 160 C80 130 70 20 120 -40 Z", c)
    s += finger(((190, 150), (110, 170), (64, 104)), 44, c) + finger(((180, 110), (90, 120), (52, 58)), 44, c)
    s += line("M4 -10 L150 -270", 24, pen[0]) + line("M0 0 L16 -30", 11, INK) + line("M136 -246 L150 -270", 24, pen[1])
    s += finger(((190, -10), (110, -70), (46, -62)), 46, c, NAIL[skin]) + finger(((150, 90), (110, 20), (62, -22)), 44, c, NAIL[skin])
    return s + line("M170 30 Q130 10 104 20", 5, d)


# ---------- the twelve; p runs 0..1 once per movement, m goes 0-1-0 ----------
def type_(p, m):
    s = box(0, 0, 960, 960, 0, PERI[0])
    s += box(110, 226, 740, 330, 30, STONE[1]) + box(110, 210, 740, 330, 30, STONE[0])
    for r in range(4):
        n = 11 - (r == 3) * 4
        for k in range(n):
            x, w = 140 + k * 63 + (r % 2) * 6, 50
            if r == 3:
                x, w = (140 + k * 63 + (189 if k > 3 else 0), 50) if k != 3 else (329, 239)
            hit = (k * 3 + r * 5 + int(p * 4)) % 9 == 0
            s += box(x, 236 + r * 72 + (5 if hit else 0), w, 54, 10, YELLOW[0] if hit else "#FFFFFF")
    s += group(typing_hand(FAIR, NAVY, p, 0), "translate(320 574) rotate(10) scale(1.1)")
    return s + group(typing_hand(FAIR, NAVY, p, .5), "translate(640 574) rotate(-10) scale(-1.1 1.1)")


def print_(p, m):
    out = ease(p / .75)
    s = room(LILAC, 700)
    s += box(330, 130, 300, 240, 8, PAPER) + box(310, 300, 340, 60, 14, STONE[1])
    s += box(180, 340, 600, 300, 34, STONE[0]) + box(180, 560, 600, 110, 30, STONE[1])
    s += box(260, 470, 440, 34, 12, INK)
    y = 486
    h = 40 + 270 * out
    sheet = box(300, y, 360, h, 4, PAPER)
    for k in range(5):
        ry = y + h - 40 - k * 48
        if ry > y + 14:
            sheet += line(f"M340 {ry:.0f} L{620 if k != 0 else 520} {ry:.0f}", 10, RULE)
    if h > 285:
        sheet += box(340, y + h - 276, 90, 14, 0, RED[0])
    s += sheet
    s += oval(716, 408, 24, 24, GREEN[0]) + oval(652, 408, 15, 15, YELLOW[0])
    away = 1 - max(0, 1 - abs(p - .06) / .12) if p < .5 else 1 - max(0, 1 - abs(p - 1.06) / .12)
    c, d = DARK
    f = forearm(620, 330, 270, 130, c, YELLOW, 104, .4) + fill("M130 40 C200 -10 320 60 320 150 C310 220 200 230 140 180 C100 140 90 80 130 40 Z", c)
    f += line("M160 60 L10 8", 48, c) + oval(4, 5, 14, 12, NAIL[DARK])
    for a, b, e, g in ((160, 104, 96, 92), (164, 146, 106, 138), (180, 186, 124, 180)):
        f += line(f"M{a} {b} L{e} {g}", 44, c)
    f += line("M168 84 L104 68", 5, d) + line("M170 126 L104 114", 5, d) + line("M176 166 L116 158", 5, d)
    return s + shift(f, 728 + 70 * away, 414 + 40 * away)


def staple(p, m):
    c, d = BROWN
    a = 15 * (1 - ease(m * 1.15))
    s = room(MAUVE, 690)
    s += box(60, 640, 500, 14, 4, PAPER) + box(74, 654, 500, 14, 4, STONE[0]) + box(50, 626, 500, 14, 4, PAPER)
    s += fill("M250 700 L820 700 C840 700 846 672 826 668 L250 668 Z", NAVY[1])
    top = fill("M236 560 L800 540 C836 540 846 640 810 648 L262 624 C236 620 224 574 236 560 Z", RED[0]) + fill("M250 600 L812 622 L806 648 L262 626 Z", RED[1])
    top += box(244, 612, 40, 20, 4, STONE[1])
    h = forearm(1040, 60, 700, 330, c, WHITE, 112, .42)
    h += fill("M560 370 C600 300 720 270 780 340 C810 400 770 500 700 540 L560 548 C520 500 530 420 560 370 Z", c)
    for x0, y0, x1, y1 in ((600, 400, 392, 484), (610, 440, 400, 522), (630, 484, 440, 550)):
        h += line(f"M{x0} {y0} L{x1} {y1}", 48, c) + oval(x1 - 2, y1, 12, 11, NAIL[BROWN])
    h += line("M596 424 L424 494", 5, d) + line("M610 466 L440 529", 5, d)
    s += group(top + h, f"rotate({a:.1f} 800 640)")
    s += oval(800, 640, 20, 20, STONE[0])
    if m > .9:
        for x0, y0, x1, y1 in ((210, 590, 150, 556), (196, 540, 150, 480), (236, 516, 220, 446)):
            s += line(f"M{x0} {y0} L{x1} {y1}", 18, "#FFFFFF")
    return s


def signature(t):
    """A point on a made-up flourish of loops, not letters."""
    a = 2 * math.pi * 4.5 * t
    return 250 + 330 * t + 26 * math.sin(a), 600 - (62 - 40 * t) * math.cos(a) * (1 if t < .85 else .4)


def sign(p, m):
    t = min(1, p / .72)
    s = box(0, 0, 960, 960, 0, PLUM[1])
    s += group(box(150, 60, 560, 760, 8, "#8E76B4") + box(136, 44, 560, 760, 8, PAPER) + box(200, 110, 230, 20, 6, NAVY[0]) + rules(200, 190, 430, 6), "rotate(-3 420 430)")
    s += line("M210 690 L620 668", 8, INK)
    pts = [signature(t * k / 60) for k in range(61)]
    s += line("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts), 11, NAVY[0])
    x, y = signature(t)
    lift_ = 60 * ease((p - .74) / .1) if p < .9 else 60 * (1 - ease((p - .9) / .1))
    if p >= .9:
        x0, y0 = signature(0)
        k = ease((p - .9) / .1)
        x, y = x + (x0 - x) * k, y + (y0 - y) * k
    return s + shift(pen_hand(WHEAT, WHITE), x + lift_, y - lift_ * .5)


def present(p, m):
    woman = Person(DARK, BLACK, "bun", RED, RED, view="front", extra="earring bindi", sleeve="short", legs="saree", scarf=YELLOW[0], shoe="#5C3420", size=.96)
    s = room(LILAC, 800)
    s += line("M560 700 L520 846 M830 700 L870 846", 18, WOOD[1]) + box(440, 130, 490, 560, 14, WOOD[1]) + box(460, 150, 450, 520, 6, PAPER)
    s += line("M510 200 L510 610 L870 610", 10, NAVY[1])
    for k, (h, c) in enumerate(((120, NAVY[0]), (190, GREEN[0]), (250, YELLOW[0]), (350, RED[0]))):
        g = h * (.55 + .45 * ease(m * 1.3 - k * .1))
        s += box(540 + k * 82, 605 - g, 56, g, 4, c)
    q = dict(x=210, y=540, ua=76 + 16 * m, la=100 + 26 * m, ua2=14, la2=-24, th=3, sh=0, head=3 * math.sin(2 * math.pi * p))
    body = woman.draw(q, mouth="open" if m > .5 else "smile")
    hx, hy = woman.at["hand"]
    return s + oval(210, 846, 130, 20, "#9C86C0") + body + line(f"M{hx - 10:.0f} {hy + 6:.0f} L{hx + 170:.0f} {hy - 70 - 40 * m:.0f}", 11, INK)


def file_(p, m):
    c, d = FAIR
    y = pose_at(p, (0, dict(y=-150)), (.12, dict(y=-150)), (.5, dict(y=96)), (.72, dict(y=96)), (1, dict(y=-150)))["y"]
    s = box(0, 0, 960, 960, 0, PERI[0]) + box(90, 470, 780, 490, 20, STONE[1])
    for k, (x, col) in enumerate(((150, GREEN), (210, RED), (270, NAVY))):
        s += box(x + 30 + k * 130, 390 + k * 14, 130, 60, 12, col[1]) + box(150, 424 + k * 14, 660, 240, 10, col[0])
    f = box(500, 250, 170, 60, 12, YELLOW[1]) + box(180, 288, 600, 330, 12, YELLOW[1]) + box(214, 270, 530, 200, 4, PAPER) + box(180, 312, 600, 306, 12, YELLOW[0])
    h = forearm(980, -140, 700, 150, c, GREEN, 108, .5) + fill("M600 130 C660 70 780 110 790 200 C790 280 730 320 660 320 C600 310 570 200 600 130 Z", c)
    for x0, y0, x1, y1 in ((620, 210, 560, 366), (656, 236, 606, 384), (694, 246, 654, 386), (730, 240, 702, 376)):
        h += line(f"M{x0} {y0} L{x1} {y1}", 45, c) + oval(x1 - 1, y1 + 3, 11, 13, NAIL[FAIR])
    for x0, y0, x1, y1 in ((640, 240, 586, 360), (678, 254, 632, 372), (714, 254, 680, 368)):
        h += line(f"M{x0} {y0} L{x1} {y1}", 5, d)
    s += shift(f + h, 0, y)
    s += box(110, 600, 740, 330, 16, STONE[0]) + box(380, 730, 200, 40, 18, NAVY[1]) + box(400, 640, 160, 60, 8, PAPER) + line("M426 670 L534 670", 10, RULE)
    return s


def photocopy(p, m):
    old = Person(WHEAT, SILVER, "bald", GREEN, STONE, extra="glasses moustache", sleeve="long", shoe="#2B1B17", size=.96, width=1.12)
    q = dict(x=200, y=540, lean=4, ua=48 + 5 * m, la=88 - 8 * m, ua2=6, la2=14, th=2, sh=0, head=4 * m)
    s = room(MAUVE, 800) + oval(520, 846, 420, 20, "#B78FB4")
    # the machine: lid, glass with the moving light, body, tray with copies coming out
    s += fill("M400 420 L800 420 L800 300 C800 286 790 280 776 280 L440 280 C420 280 412 288 410 304 Z", STONE[1]) + box(384, 436, 440, 60, 12, INK)
    x = 400 + 330 * m
    s += box(396, 446, 416, 40, 8, "#BFE8E0") + box(x, 420, 76, 72, 14, "#FFFFFF")
    s += fill(f"M{x:.0f} 424 L{x - 40:.0f} 330 L{x + 116:.0f} 330 L{x + 76:.0f} 424 Z", "#FFFFFF", 'fill-opacity=".55"')
    s += box(384, 490, 440, 340, 16, STONE[0]) + box(420, 640, 368, 14, 6, STONE[1]) + box(420, 730, 368, 14, 6, STONE[1])
    s += box(560, 672, 80, 18, 8, STONE[1]) + box(560, 762, 80, 18, 8, STONE[1]) + box(396, 510, 120, 44, 10, NAVY[1]) + oval(424, 532, 11, 11, GREEN[0]) + oval(460, 532, 11, 11, RED[0])
    out = 120 * ease(p / .6)
    s += box(700 + out, 556, 130, 16, 3, PAPER) + box(700, 540, 124, 50, 10, INK) + line("M824 610 L936 590", 18, STONE[1]) + box(832, 582, 96, 14, 3, PAPER)
    return s + old.draw(q)


def phone(p, m):
    c, d = BROWN
    woman = Person(BROWN, BLACK, "long", PURPLE, PURPLE, view="front", extra="earring bindi", sleeve="long", size=1.3, scarf=ORANGE[0], arms=.96)
    talk = math.sin(6 * math.pi * p) > 0
    tilt = 4 * math.sin(2 * math.pi * p)
    s = room(LILAC, 740)
    s += woman.draw(dict(x=430, y=800, ua=36, la=176, ua2=22, la2=-50, head=tilt), mouth="open" if talk else "smile")
    hx, hy = woman.at["hand"]
    ex, ey = woman.at["head"]
    s += line(f"M{ex + 98:.0f} {ey - 10:.0f} Q{ex + 150:.0f} {ey + 60:.0f} {ex + 92:.0f} {ey + 112:.0f}", 32, RED[0])
    s += line(f"M{ex + 92:.0f} {ey - 18:.0f} L{ex + 100:.0f} {ey + 8:.0f}", 50, RED[0]) + line(f"M{ex + 80:.0f} {ey + 104:.0f} L{ex + 94:.0f} {ey + 112:.0f}", 46, RED[0])
    for k in range(3):
        yy = ey + 26 + 24 * k
        s += line(f"M{ex + 150:.0f} {yy:.0f} L{ex + 112:.0f} {yy - 2:.0f}", 27, c)
    s += oval(ex + 154, ey + 58, 34, 44, c)
    for k, r in enumerate((0, 44)):
        if talk or k == 0:
            s += line(f"M{ex - 128 - r:.0f} {ey + 20 - r * .5:.0f} Q{ex - 156 - r * 1.2:.0f} {ey + 60:.0f} {ex - 128 - r:.0f} {ey + 100 + r * .5:.0f}", 16, "#FFFFFF")
    s += box(0, 790, 960, 170, 0, WOOD[1]) + box(0, 790, 960, 22, 0, WOOD[0])
    s += fill("M640 800 L670 700 L850 700 L880 800 Z", RED[0]) + box(664, 676, 40, 34, 8, RED[1]) + box(816, 676, 40, 34, 8, RED[1])
    for r in range(3):
        for k in range(3):
            s += box(716 + k * 32, 716 + r * 26, 22, 17, 5, "#FFFFFF")
    return s + line(f"M670 780 C600 800 610 700 {ex + 104:.0f} {ey + 130:.0f}", 8, INK)


def write(p, m):
    c, d = FAIR
    woman = Person(FAIR, GREY, "bun", NAVY, NAVY, view="front", extra="glasses", sleeve="long", size=1.12, scarf=None)
    s = room(PERI, 1000)
    s += box(60, 110, 330, 230, 10, WOOD[1]) + box(76, 126, 298, 198, 4, "#3E7A5C") + line("M110 180 L250 180 M110 226 L300 226", 9, "#A9D6BC")
    row = 0 if p < .5 else 1
    s += woman.draw(dict(x=520, y=690, head=2 * math.sin(2 * math.pi * p)), arms=False)
    right, left = woman.at["shoulder"], woman.at["shoulder2"]
    s += box(0, 720, 960, 240, 0, WOOD[0]) + box(0, 720, 960, 18, 0, "#DDA868")
    s += fill("M300 890 L350 750 L520 750 L520 890 Z", PAPER) + fill("M520 890 L520 750 L690 750 L740 890 Z", "#F3F1FA") + line("M520 750 L520 890", 6, RULE)
    s += "".join(line(f"M{372 - 14 * k} {780 + 34 * k} L{496} {780 + 34 * k}", 8, RULE) for k in range(3))
    w = p * 2 % 1
    for k in range(3):
        y, x0, x1 = 780 + 34 * k, 546, 676 + 12 * k
        done = 1 if k < row + 0 else w if k == row else 0
        if done:
            s += line(f"M{x0} {y} L{x0 + (x1 - x0) * done:.0f} {y}", 9, NAVY[0])
    tx, ty = 546 + (130 + 12 * row) * w, 780 + 34 * row
    s += box(130, 770, 90, 100, 14, RED[0]) + line("M160 770 L146 690", 14, YELLOW[0]) + line("M184 770 L196 680", 14, GREEN[0])
    s += line(f"M{left[0]:.0f} {left[1]:.0f} L336 690 L404 806", 64, NAVY[1]) + line("M404 806 L420 838", 40, c) + oval(424, 846, 36, 32, c)
    s += line(f"M{right[0]:.0f} {right[1]:.0f} L{770 + (tx - 600) * .3:.0f} 700 L{tx + 116:.0f} {ty - 24:.0f}", 64, NAVY[1])
    h = line("M116 -24 L70 0", 42, c) + line("M4 -8 L70 -120", 16, RED[1]) + oval(66, 0, 40, 34, c)
    for a, b, e, g in ((60, -24, 26, -30), (54, 2, 20, -8), (60, 22, 28, 14)):
        h += line(f"M{a} {b} L{e} {g}", 25, c)
    return s + shift(h, tx, ty)


def hand_over(p, m):
    a, b = WHEAT, DARK
    give = pose_at(p, (0, dict(x=-170)), (.36, dict(x=0)), (.5, dict(x=0)), (.8, dict(x=-300)), (1, dict(x=-300)))["x"]
    take = pose_at(p, (0, dict(x=260)), (.36, dict(x=0)), (.5, dict(x=0)), (.82, dict(x=180)), (1, dict(x=180)))["x"]
    ex = give if p < .44 else take
    s = room(PLUM, 1000)
    env = box(296, 346, 390, 270, 12, WOOD[1]) + box(290, 334, 390, 270, 12, ORANGE[0]) + fill("M290 346 L485 480 L680 346 L680 340 C680 336 676 334 670 334 L300 334 C294 334 290 338 290 346 Z", ORANGE[1])
    env += oval(485, 470, 22, 22, RED[0])

    def reach(skin, cloth, front):
        c, d = skin
        if not front:
            return finger(((230, 520), (300, 580), (372, 556)), 50, c)
        h = forearm(-300, 700, 130, 520, c, cloth, 112, .56) + fill("M120 440 C190 390 270 420 290 480 C300 560 240 610 170 604 C110 590 90 500 120 440 Z", c)
        h += finger(((200, 440), (270, 390), (356, 432)), 50, c, NAIL[skin])
        return h + line("M176 470 Q210 440 250 440", 5, d)
    back = shift(reach(a, NAVY, False), give, 0) + shift(group(reach(b, RED, False), "translate(970 0) scale(-1 1)"), take, 0)
    front = shift(reach(a, NAVY, True), give, 0) + shift(group(reach(b, RED, True), "translate(970 0) scale(-1 1)"), take, 0)
    return s + back + shift(env, ex, 0) + front


def fold(p, m):
    c, d = BROWN
    f = pose_at(p, (0, dict(f=0)), (.1, dict(f=0)), (.6, dict(f=1)), (.84, dict(f=1)), (1, dict(f=0)))["f"]
    k = math.cos(math.pi * f)
    s = box(0, 0, 960, 960, 0, MAUVE[1]) + box(278, 176, 420, 304, 4, "#B48CB1") + box(270, 164, 420, 306, 4, PAPER) + rules(320, 226, 320, 5, 48)
    y = 470 + 296 * k
    wide = 26 * math.sin(math.pi * f)
    s += fill(f"M270 470 L690 470 L{690 + wide:.0f} {y:.0f} L{270 - wide:.0f} {y:.0f} Z", PAPER if k > 0 else "#E9E4F3")
    s += line("M270 470 L690 470", 5, RULE)
    for q in (-1, 1):
        X = lambda v: 480 + q * v
        e = 196 + wide
        s += line(f"M{X(420)} 1060 L{X(e + 50)} {y + 120:.0f}", 104, c) + line(f"M{X(470)} 1180 L{X(330 + wide)} {y / 2 + 520:.0f}", 150, GREEN[0], 'style="stroke-linecap:butt"')
        s += fill(f"M{X(e - 20)} {y + 40:.0f} C{X(e + 40)} {y:.0f} {X(e + 120)} {y + 60:.0f} {X(e + 110)} {y + 130:.0f} C{X(e + 80)} {y + 190:.0f} {X(e)} {y + 180:.0f} {X(e - 20)} {y + 120:.0f} Z", c)
        for a, b, g, h in ((20, 60, -40, -24), (54, 50, 6, -44), (86, 70, 52, -34)):
            s += line(f"M{X(e + a)} {y + b:.0f} L{X(e + g)} {y + h:.0f}", 42, c) + oval(X(e + g), y + h - 2, 11, 12, NAIL[BROWN])
    return s


def pin(p, m):
    c, d = WHEAT
    s = box(0, 0, 960, 960, 0, LILAC[0]) + box(50, 90, 860, 780, 18, WOOD[1]) + box(84, 124, 792, 712, 6, PLUM[1])
    s += box(130, 170, 200, 170, 4, "#FFFFFF") + rules(160, 214, 140, 3, 40) + oval(230, 176, 15, 15, NAVY[0])
    s += box(640, 170, 190, 200, 4, MAUVE[0]) + oval(735, 178, 15, 15, GREEN[0]) + rules(668, 226, 134, 3, 44)
    s += box(120, 560, 190, 210, 4, "#BFE8E0") + oval(215, 568, 15, 15, RED[0]) + rules(148, 620, 134, 3, 44)
    s += group(box(356, 330, 280, 330, 4, "#8E76B4") + box(346, 318, 280, 330, 4, YELLOW[0]) + "".join(line(f"M386 {430 + 50 * k} L{586 if k < 3 else 500} {430 + 50 * k}", 10, YELLOW[1]) for k in range(4)), "rotate(-3 480 480)")
    away = 90 * (1 - ease(m * 1.2))
    h = line("M4 0 L40 -8", 10, STONE[1]) + oval(50, -10, 22, 32, RED[0]) + oval(68, -13, 18, 26, RED[1])
    h += forearm(620, 420, 300, 130, c, PURPLE, 108, .42)
    h += fill("M180 20 C260 -20 360 40 360 130 C350 220 250 240 180 200 C130 160 130 70 180 20 Z", c)
    for a, b, e, g in ((200, 120, 122, 118), (204, 162, 130, 164), (220, 200, 152, 206)):
        h += line(f"M{a} {b} L{e} {g}", 46, c)
    h += line("M206 98 L128 94", 5, d) + line("M206 142 L128 141", 5, d) + line("M212 182 L144 186", 5, d)
    h += finger(((230, 40), (160, -40), (98, -20)), 50, c, NAIL[WHEAT])
    return s + shift(h, 474 + away, 372 + away * .35)


ALL = (0, 84, 960)
TILES = [
    ("type", type_, ALL, 4 / 3, .1), ("print", print_, ALL, 1 / 3, .7), ("staple", staple, ALL, 2 / 3, .5),
    ("sign", sign, (60, 130, 860), 1 / 3, .72), ("present", present, ALL, 2 / 3, .5), ("file", file_, ALL, 1 / 3, .3),
    ("photocopy", photocopy, ALL, 2 / 3, .5), ("phone", phone, (20, 130, 900), 2 / 3, .1), ("write", write, (90, 170, 850), 2 / 3, .8),
    ("hand over", hand_over, ALL, 1 / 3, .42), ("fold", fold, ALL, 1 / 3, .27), ("pin", pin, (40, 90, 880), 2 / 3, .5),
]

if __name__ == "__main__":
    hands.grid.save_stills("office", TILES, HERE)
