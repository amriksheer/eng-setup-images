#!/usr/bin/env python3
"""Draws the twelve "Where is it?" positions and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-where.py        the grid GIF: python3 ../build-grid-gif.py where

Positions, not actions, so everything else stays the same: seven tiles are one room, one box and one ball, drawn by the same
functions, and only the ball's place changes ("between" needs a second copy of the box). "at" and the last four share one figure:
"at" is a point somebody has come to, which a ball and a box cannot show.
What moves is always blue. Each tile arrives, settles and holds; the starts are staggered, and frame 0 shows all twelve settled.
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import BLACK, INK, WHEAT, Person, box, ease, fill, group, line, oval  # noqa: E402

TITLE = "Where is it?"
COLOURS = 72

# one family of rose; the box is wood, and blue is kept for the thing to watch
WALL, FLOOR, SHADE = "#F8DADB", "#E9B4B8", "#D4959B"
FRONT, TOP, SIDE, INSIDE = "#D29A5B", "#E8BE86", "#A9692F", "#54301C"
BLUE, DEEP = "#2B78D0", "#1D5CA8"
HORIZON, GROUND = 690, 800                      # where the floor starts, and where the box stands on it
R = 76                                          # the ball
BOX_W, LEGS, BODY = 290, 166, 250               # the box: an open front, legs high enough for the ball
LID = GROUND - LEGS - BODY                      # the front edge of its top
IN, OUT = .42, .94                              # the ball or figure has arrived by IN and holds until OUT


# ---------- the room, the box and the ball: the same in all seven ----------
def room():
    return box(0, 0, 960, 960, 0, WALL) + box(0, HORIZON, 960, 960 - HORIZON, 0, FLOOR)


def crate(x=480):
    """The box in three layers, so the ball can be behind it, under it, inside it or in front of it."""
    a, b, y = x - BOX_W / 2, x + BOX_W / 2, GROUND - LEGS
    back = oval(x, GROUND - 6, BOX_W / 2 + 24, 24, SHADE) + box(a + 30, y - 10, 24, LEGS - 18, 4, SIDE) + box(b - 54, y - 10, 24, LEGS - 18, 4, SIDE)
    body = fill(f"M{a} {LID} L{a + 30} {LID - 44} L{b - 30} {LID - 44} L{b} {LID} Z", TOP) + box(a, LID, BOX_W, BODY, 6, FRONT)
    body += box(a + 30, LID + 30, BOX_W - 60, BODY - 58, 4, INSIDE) + fill(f"M{a + 30} {y - 28} L{a + 56} {y - 62} L{b - 56} {y - 62} L{b - 30} {y - 28} Z", SIDE)
    front = box(a, y - 28, BOX_W, 28, 0, FRONT) + "".join(box(k, y - 8, 34, LEGS + 8, 4, FRONT) for k in (a, b - 34))
    return back, body, front


def ball(x, y, turn=0, size=1.0, sx=1.0, sy=1.0):
    w = 21
    e = math.sqrt(R * R - w * w)
    s = oval(0, 0, R, R, BLUE) + group(fill(f"M{-e:.1f} {-w} Q0 {-w - 34} {e:.1f} {-w} A{R} {R} 0 0 1 {e:.1f} {w} Q0 {w - 34} {-e:.1f} {w} A{R} {R} 0 0 1 {-e:.1f} {-w} Z", "#FFFFFF"), f"rotate({turn + 20:.1f})")
    return group(s, f"translate({x:.1f} {y:.1f}) scale({size * sx:.3f} {size * sy:.3f})")


def rolled(dx):
    """How far a ball turns when it rolls dx."""
    return math.degrees(dx / R)


def slow(t):
    """Rolls in fast and comes to a stop."""
    return 1 - (1 - min(1, max(0, t))) ** 2


def when(p, start):
    """(arriving 0-1, holding 0-1, size). Each tile starts at its own moment; at the end the ball is gone in two frames."""
    q = (p + start) % 1
    return min(1, q / IN), min(1, max(0, (q - IN) / (OUT - IN))), 1 if q < OUT else max(0, 1 - (q - OUT) / .06 - .2)


def fall(t, h, times=((0, .5, 1), (.5, .8, .22), (.8, 1, .05))):
    """Height above the landing place: a drop and two small bounces."""
    for k, (a, b, part) in enumerate(times):
        if t <= b:
            u = (t - a) / (b - a)
            return h * part * ((1 - u * u) if k == 0 else 4 * u * (1 - u))
    return 0


REST = GROUND - R - 6                           # the ball's middle when it is on the floor beside or under the box


# ---------- seven places for the ball ----------
def inside(p, m):
    t, _, z = when(p, .5)
    back, body, front = crate()
    x, y = -90 + 570 * ease(t), GROUND - LEGS - 40 - R
    hop = y - 250 * math.sin(math.pi * min(1, t / .8)) * (1 - t) if t < .8 else y - 26 * math.sin(math.pi * (t - .8) / .2)
    b = ball(x, hop, rolled(x - 480), z * (1.18 - .18 * t))
    return room() + back + body + (front + b if t < .72 else b + front)


def on(p, m):
    t, _, z = when(p, .86)
    back, body, front = crate()
    h = fall(t, 480)
    return room() + back + body + front + oval(480, LID - 20, 58 - .12 * h, 10 - .02 * h, SIDE) + ball(480, LID - 18 - R - h, 0, z)


def under(p, m):
    t, _, z = when(p, .56)
    back, body, front = crate()
    x = -90 + 570 * slow(t)
    return room() + back + oval(x, GROUND, 66 * z, 14, SHADE) + ball(x, REST, rolled(x - 480), z) + body + front


def over(p, m):
    t, h, z = when(p, .92)
    back, body, front = crate()
    x = -90 + 570 * slow(t)
    y = LID - 74 - R - 60 * math.sin(math.pi * t) + 12 * math.sin(4 * math.pi * h)
    seen = max(0, 1 - abs(x - 480) / 160) * z
    return room() + back + body + front + oval(480, LID - 22, 62 * seen, 11 * seen, SIDE) + ball(x, y, rolled(x - 480) * .5, z)


def between(p, m):
    t, _, z = when(p, .64)
    one, two = crate(480 - 250), crate(480 + 250)
    h = fall(t, 760)
    s = room() + "".join(a + b for a, b in zip(one, two))
    return s + oval(480, GROUND, (66 - .085 * h) * z, 14 - .017 * h, SHADE) + ball(480, REST - h, 0, z)


def behind(p, m):
    t, _, z = when(p, .78)
    back, body, front = crate()
    x = 1050 - 1050 * slow(t) + 312 * slow(t)
    y = HORIZON + 34 - R
    return room() + oval(x, HORIZON + 34, 60 * z, 11, SHADE) + ball(x, y, rolled(x - 312), z * .94) + back + body + front


def against(p, m):
    t, h, z = when(p, .46)
    back, body, front = crate()
    stop = 480 - BOX_W / 2 - R
    u = min(1, t / .7)
    push = .11 * ease((t - .7) / .3) - .035 * (1 - math.cos(6 * math.pi * h))                      # it leans on the box and keeps pressing
    x = stop - 330 * (1 - u) + R * push
    return room() + back + body + front + oval(x, GROUND, 66 * z, 14, SHADE) + ball(x, REST - R * push * .5, rolled(x - stop) + 25, z, 1 - push, 1 + push * .5)


# ---------- the figure: the same boy in all five ----------
Z = .7
BOY = dict(skin=WHEAT, hair=BLACK, style="short", top=(BLUE, DEEP), bottom=("#33475B", "#26364A"), size=Z, big_head=1.25, shoe=INK)
GREY = dict(skin=("#C9AEB2", "#B9999E"), hair=("#A5868B", "#A5868B"), style="short", top=("#D9C3C6", "#C9AEB2"), bottom=("#A5868B", "#957479"),
            size=Z, big_head=1.25, shoe="#957479")
FEET = 836
RED, CREAM, LIGHT = "#D94F3D", "#FFF4E3", "#F2B632"


def person(view="side", **who):
    return Person(**{**BOY, **who}, view=view)


def walk(k, x):
    """One moment of walking at x, facing right; k counts whole strides."""
    a, c = math.sin(2 * math.pi * k), math.cos(2 * math.pi * k)
    return dict(x=x, y=FEET - 318 * Z + 8 * abs(a), lean=3, ua=-26 * a, la=-26 * a + 20, ua2=26 * a, la2=26 * a + 20,
                th=26 * a, sh=26 * a - 30 * max(0, c), th2=-26 * a, sh2=-26 * a - 30 * max(0, -c))


def facing(x, y=FEET, **more):
    """Standing and looking at us."""
    return dict(dict(x=x, y=y - 318 * Z, ua=10, la=6, th=5, sh=1), **more)


def arrives(p, start):
    """(how far he has walked 0-1, how long he has stood there 0-1). At 1 he turns to face us; None in the two empty frames."""
    t, h, z = when(p, start)
    if z < 1:
        return None, 0
    return (t, h) if t < .92 else (1, h)


def here(p, m):
    t, h = arrives(p, .6)
    jump = 26 * abs(math.sin(3 * math.pi * h / .5)) * (1 - h / .5) if 0 < h < .5 else 0
    s = room() + oval(480, 846, 190, 42, CREAM) + oval(480, 846, 146, 31, RED) + oval(480, 846, 92, 19, CREAM)
    if t is not None:
        s += person().draw(walk(t * 2, -120 + 600 * t)) if t < 1 else person("front").draw(facing(480, ua=30, la=-6 + jump * .5))
    pin = fill("M0 0 C-22 -46 -80 -76 -80 -134 A80 80 0 0 1 80 -134 C80 -76 22 -46 0 0 Z", RED) + oval(0, -134, 32, 32, CREAM)
    return s + group(pin, f"translate(480 {318 - jump:.0f})")


def home(p, m):
    t, h = arrives(p, .74)
    s = room() + box(690, 130, 70, 150, 0, SIDE) + box(270, 270, 620, 566, 0, CREAM) + fill("M210 300 L580 104 L950 300 Z", RED)
    s += box(700, 460, 130, 130, 8, LIGHT) + line("M765 460 L765 590 M700 525 L830 525", 12, CREAM)
    s += box(392, 326, 256, 510, 10, SIDE) + box(412, 346, 216, 490, 4, LIGHT) + box(392, 828, 256, 26, 6, SHADE)
    if t is not None:
        s += person().draw(walk(t * 2, -120 + 640 * t)) if t < 1 else person("front").draw(facing(520))
    return s


def ahead(p, m):
    q = (p + .5) % 1
    s = room() + oval(220, 846, 190, 16, SHADE)
    for k, x in enumerate((130, 310)):
        s += person(**GREY).draw(walk(3 * p + .3 * k, x))
    x = -120 + 860 * ease(q / .45) if q < .9 else 740 + 400 * ((q - .9) / .1)
    return s + oval(x, 846, 84, 16, SHADE) + person().draw(walk(3 * p + .1, x))


def aside(p, m):
    q = (p + .55) % 1
    s = room() + fill("M400 690 L560 690 L820 960 L140 960 Z", CREAM)
    off = ease((q - .04) / .2) - ease((q - .92) / .08)                      # he steps off the path, and back once it is clear
    come = min(1, max(0, (q - .06) / .86))                                  # somebody comes down the path and has room to pass
    near = Z * (.42 + .75 * come + .9 * max(0, come - .8) * 5 * .5)
    hop = 30 * math.sin(math.pi * off) if 0 < off < 1 else 0
    a = math.sin(8 * math.pi * come)
    s += person("front", **dict(GREY, size=near)).draw(dict(x=480, y=712 + 120 * come + 500 * max(0, come - .82) - 318 * near, ua=8, la=6, th=5 + 7 * a, sh=0, th2=5 - 7 * a, sh2=0)) if q < .92 else ""
    return s + person("front").draw(facing(480 - 335 * off, FEET - hop, ua=10 + 26 * off, la=6 + 62 * off, ua2=10, la2=8))


def at(p, m):
    """He walks up to a shop counter and stops at it. A point he has come to, so it is in the figure's half, not the ball and box."""
    t, h = arrives(p, .7)
    clerk = person("front", **dict(GREY, size=.66))
    s = room() + box(548, 236, 24, 600, 0, SIDE) + box(916, 236, 24, 600, 0, SIDE)
    s += clerk.draw(dict(x=748, y=655, ua=16, la=-10, th=70, sh=-40))
    s += fill("M540 150 L948 150 L990 262 L498 262 Z", RED) + "".join(fill(f"M{a} 150 L{a + 51} 150 L{b + 61.5} 262 L{b} 262 Z", CREAM) for a, b in ((591, 559.5), (693, 682.5), (795, 805.5)))
    s += oval(750, 838, 214, 16, SHADE) + box(556, 604, 384, 232, 4, FRONT) + box(590, 640, 316, 160, 4, SIDE) + box(532, 574, 428, 38, 8, TOP)
    if t is None:
        return s
    x = -120 + 556 * t
    s += oval(x + 8, 846, 84, 14, SHADE)
    if t < 1:
        return s + person().draw(walk(t * 2, x))
    rest = ease(h / .16)                                                    # he stops, and one hand comes to rest on the counter
    return s + person().draw(dict(x=436, y=FEET - 318 * Z, lean=3 * rest, ua=8 + 22 * rest, la=14 + 68 * rest, ua2=-6, la2=4, th=4, sh=0, th2=-5, sh2=-5))


# word, picture, the part of the drawing the grid shows (x, y, width), movements per second, the moment for the still
ALL, NEAR = (0, 84, 960), (60, 138, 840)
BALL = (inside, on, under, over, between, behind, against)
TILES = [(w, d, NEAR if d in BALL else ALL, 1 / 3, 0) for w, d in (
    ("in", inside), ("on", on), ("at", at), ("under", under), ("over", over), ("between", between), ("behind", behind), ("against", against),
    ("here", here), ("home", home), ("ahead", ahead), ("aside", aside))]

if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("grid", os.path.join(os.path.dirname(HERE), "build-grid-gif.py"))
    grid = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(grid)
    grid.save_stills("where", TILES, HERE)
