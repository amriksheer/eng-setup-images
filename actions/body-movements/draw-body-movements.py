#!/usr/bin/env python3
"""Draws the twenty "Body movements" and saves each as a 960 x 960 WebP with no words.

Twelve are the tiles of ../body/, drawn by its own functions; eight are new.
Run: python3 draw-body-movements.py        the grid GIF: python3 ../build-grid-gif.py body-movements
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

old = load("draw_body", "body", "draw-body.py")
SKY, SEA, MIST, ICE = old.SKY, old.SEA, old.MIST, old.ICE
DUSK = {SKY: "#6FA8CC", SEA: "#5F9CAC", MIST: "#8AA3D0", ICE: "#7DB4BE"}

TITLE = "Body movements"
COLS = 4
COLOURS = 56


def hop(p, m):
    boy = Person(DARK, BLACK, "short", YELLOW, NAVY, legs="shorts", sleeve="short", shoe=INK, size=.86, big_head=1.12)
    low = dict(lean=10, ua=20, la=70, ua2=-10, la2=40, th=30, sh=-30, th2=36, sh2=-84, ft2=70)
    up = dict(lean=2, ua=70, la=110, ua2=50, la2=100, th=6, sh=-10, th2=40, sh2=-84, ft=36, ft2=70)
    s = room(SEA)
    for k in range(4):                                                        # chalk squares
        s += fill(f"M{70 + 230 * k} 850 L{270 + 230 * k} 850 L{260 + 230 * k - 20} 812 L{100 + 230 * k} 812 Z", "none", 'stroke="#FFFFFF" stroke-width="9"')
    k = int(p * 3)
    q3 = p * 3 % 1
    j = math.sin(math.pi * q3)
    x = 170 + 230 * (k + ease(q3))
    q = stand(boy, mix(low, up, min(1, 1.5 * j)), 822, x)
    q["y"] -= 84 * j
    return s + shadow(x, 836, 90 - 30 * j, DUSK[SEA], 14) + boy.draw(q)


def kick(p, m):
    girl = Person(WHEAT, BLACK, "braid", RED, NAVY, legs="shorts", sleeve="short", shoe="#F4EFE4", size=.98, big_head=1.08)
    back = dict(high=290, lean=12, ua=40, la=70, ua2=-40, la2=-10, th2=8, sh2=-6, th=-34, sh=-96, ft=50)
    hit = dict(high=290, lean=-12, ua=-50, la=-30, ua2=60, la2=80, th2=2, sh2=-6, th=62, sh=58, ft=-10)
    q = pose_at(p, (0, back), (.24, back), (.4, hit), (.62, hit), (1, back))
    s = room(ICE) + shadow(330, 836, 130, DUSK[ICE])
    t = max(0, p - .37) / .3
    bx, by = (560, 776) if t == 0 else (560 + 560 * t, 776 - 330 * t)
    if p > .86:
        bx, by = 1060 - 500 * ease((p - .86) / .13), 776
    ball = oval(0, 0, 50, 50, PALE) + oval(0, 0, 17, 17, INK) + "".join(turn(oval(0, -42, 13, 9, INK), 72 * k, 0, 0) for k in range(5))
    if 0 < t < 1:
        s += "".join(oval(bx - 74 * k, by + 44 * k, 14 - 3 * k, 14 - 3 * k, PALE) for k in (1, 2))
    return s + at(ball, bx, by, 1, 500 * t) + girl.draw(stand(girl, q, 812, 330))


def bow(p, m):
    man = Person(BROWN, BLACK, "turban", WHITE, WHITE, extra="beard", hem=.55, sleeve="long", shoe="#8A5636", size=1.0)
    man.hair = PURPLE
    up = dict(high=299, lean=0, ua=36, la=138, ua2=36, la2=138, th=0, sh=0)
    low = dict(high=296, lean=52, head=12, ua=46, la=120, ua2=46, la2=120, th=-6, sh=-2)
    q = pose_at(p, (0, up), (.15, up), (.45, low), (.7, low), (1, up))
    return room(MIST) + shadow(420, 836, 150, DUSK[MIST]) + man.draw(stand(man, q, 812, 410))


def dance(p, m):
    man = Person(FAIR, BLACK, "turban", ORANGE, YELLOW, view="front", extra="", sleeve="long", hem=.62, shoe="#8A5636", size=.92, big_head=1.05)
    man.hair = RED
    a = sin(p)
    left = dict(lean=-7, ua=128, la=176, ua2=112, la2=196, th=52, sh=-16, th2=10, sh2=-2)
    right = dict(lean=7, ua=112, la=196, ua2=128, la2=176, th=10, sh=-2, th2=52, sh2=-16)
    q = mix(left, right, (1 + a) / 2)
    q = stand(man, q, 816, 480)
    q["y"] -= 34 * abs(a)
    s = room(SKY) + shadow(480, 846, 160, DUSK[SKY])
    for x, y, k in ((130, 330, 1), (180, 560, -1), (820, 300, -1), (790, 540, 1)):
        note = oval(0, 0, 24, 18, NAVY[1]) + line("M20 -4 L20 -90 Q50 -84 56 -50", 11, NAVY[1])
        s += at(note, x, y - 16 * a * k, 1, 8 * k)
    return s + man.draw(q, mouth="open")


def shrug(p, m):
    t = ease(min(1, max(0, (p - .1) / .2))) if p < .7 else 1 - ease((p - .74) / .16)
    s = room(ICE, 1000)
    lift = 34 * t
    c, d = WHEAT
    body = fill(f"M210 1000 C200 760 216 {690 - lift} 330 {640 - lift} L430 {610 - lift / 2} Q480 660 530 {610 - lift / 2} L630 {640 - lift} C744 {690 - lift} 760 760 750 1000 Z", NAVY[0])
    arms = ""
    for k in (-1, 1):
        X = lambda v: 480 + k * v
        hx, hy = 330 + 70 * t, 900 - 190 * t
        arms += line(f"M{X(214)} {720 - lift:.0f} L{X(262 + 14 * t):.0f} {930 + 10 * t:.0f}", 104, NAVY[1])
        arms += line(f"M{X(262 + 14 * t):.0f} {930 + 10 * t:.0f} L{X(hx):.0f} {hy:.0f}", 66, c)
        arms += oval(X(hx), hy, 44, 32, c) + "".join(line(f"M{X(hx)} {hy:.0f} L{X(hx + e):.0f} {hy + f:.0f}", 22, c) for e, f in ((60, -26), (72, 0), (66, 24), (10, -60)))
    head = big_front(WHEAT, GREY, "short", eyes=(1, 1), look=(0, -4 * t), brow=11 * t, angry=-.6 * t, mouth=lips("flat") if t < .5 else lips("frown", .5), extra="moustache")
    return s + line("M480 540 L480 660", 120, d) + body + arms + at(head, 480, 400 + 12 * t, 2.35, 7 * t)


def balance(p, m):
    woman = Person(BROWN, BLACK, "bun", GREEN, PURPLE, view="front", sleeve="short", shoe=None, size=.92, extra="earring")
    a = 5 * sin(p)
    q = dict(x=480, y=560, lean=a * .6, ua=150, la=198, th=0, sh=0, th2=66, sh2=-64)
    s = room(MIST) + shadow(480, 846, 100, DUSK[MIST])
    return s + turn(woman.draw(q), a, 480, 840)


def duck(p, m):
    man = Person(FAIR, BLACK, "short", RED, NAVY, sleeve="long", shoe=INK, size=.98, extra="glasses")
    t = pose_at(p, (0, dict(k=0)), (.12, dict(k=0)), (.36, dict(k=1)), (.64, dict(k=1)), (.86, dict(k=0)), (1, dict(k=0)))["k"]
    x = -60 + 1080 * p
    q = gait(p * 3, 20, 30, 18, 24, 4)
    crouch = gait(p * 3, 22, 30, 8, 60, 52, -30, 84)
    q = mix(q, crouch, t)
    s = room(SEA) + shadow(x, 836, 140, DUSK[SEA])
    beam = line("M480 60 L480 330", 14, STONE[1]) + box(300, 316, 360, 84, 12, WOOD[0]) + line("M330 344 L620 344 M350 372 L640 372", 7, WOOD[1])
    return s + beam + man.draw(stand(man, q, 812, x))


def fall(p, m):
    boy = Person(WHEAT, BLACK, "short", ORANGE, WHITE, sleeve="short", shoe=INK, size=.92, big_head=1.12)
    w1 = dict(lean=4, ua=20, la=40, ua2=-20, la2=0, th=22, sh=16, th2=-18, sh2=-34)
    slip = dict(lean=-34, head=14, ua=110, la=130, ua2=-120, la2=-140, th=70, sh=74, th2=20, sh2=40)
    air = dict(lean=-66, head=30, ua=120, la=150, ua2=-60, la2=-80, th=94, sh=104, th2=74, sh2=80)
    down = dict(lean=-26, head=10, ua=-28, la=-12, ua2=-34, la2=-20, th=92, sh=66, th2=80, sh2=88, ft=-20, ft2=-20)
    q = pose_at(p, (0, w1), (.2, w1), (.36, slip), (.46, air), (.58, down), (.95, down), (1, down))
    x = 180 + 270 * min(1, p / .36)
    hip = pose_at(p, (0, dict(y=544)), (.2, dict(y=544)), (.36, dict(y=560)), (.46, dict(y=600)), (.58, dict(y=776)), (1, dict(y=776)))["y"]
    s = room(ICE) + shadow(x + 20, 836, 170, DUSK[ICE])
    px = 470 if p < .2 else 470 + 330 * ease((p - .2) / .3)
    py = 806 if p < .2 or p > .5 else 806 - 130 * math.sin(math.pi * (p - .2) / .3)
    peel = fill("M0 -40 C20 -30 30 -10 90 10 C60 24 20 10 6 0 C10 20 0 30 -10 34 C-14 20 -10 10 -8 0 C-30 14 -60 24 -90 14 C-40 -6 -24 -30 0 -40 Z", YELLOW[0]) + box(-9, -54, 18, 22, 5, WOOD[1])
    s += boy.draw({**q, "x": x, "y": hip}) + at(peel, px, py, 1, 0 if p < .2 else 300 * min(1, (p - .2) / .3))
    if .56 < p < .74:
        s += "".join(line(f"M{x + a:.0f} {b} l{d} {e}", 20, RED[0]) for a, b, d, e in ((-120, 780, -56, -26), (-104, 820, -64, 6), (-60, 740, -36, -44)))
    return s


TILES = [
    ("jump", old.jump, ALL, 1, .5), ("hop", hop, ALL, 1 / 3, .5), ("kick", kick, ALL, 2 / 3, .5), ("dance", dance, ALL, 1, .25),
    ("stretch", old.stretch, ALL, 2 / 3, .25), ("bend", old.bend, ALL, 1 / 3, .5), ("bow", bow, ALL, 1 / 3, .55), ("shrug", shrug, ALL, 2 / 3, .5),
    ("sit", old.sit, ALL, 1 / 3, .7), ("stand up", old.stand_up, ALL, 1 / 3, .36), ("lie down", old.lie_down, ALL, 1 / 3, .7), ("kneel", old.kneel, ALL, 1 / 3, .55),
    ("squat", old.squat, ALL, 2 / 3, .5), ("lean", old.lean, ALL, 1 / 3, .5), ("reach", old.reach, ALL, 2 / 3, .5), ("climb", old.climb, ALL, 2 / 3, .25),
    ("crawl", old.crawl, (60, 180, 850), 1, .2), ("duck", duck, ALL, 1 / 3, .5), ("balance", balance, ALL, 2 / 3, .25), ("fall", fall, ALL, 1 / 3, .62),
]

if __name__ == "__main__":
    save("body-movements", TILES)
