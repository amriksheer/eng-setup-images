#!/usr/bin/env python3
"""Draws the twelve "How much?" amounts and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-how-much.py        the grid GIF: python3 ../build-grid-gif.py how-much

One clear jar in every tile; only what is in it changes. Things you count are marbles (every, all, some, any, no, more, many, few, both);
a mass is water (less, enough, little). every, all, some and any use the same seven marbles: a blue one is meant, a pale one is not.
Each tile fills, settles and holds; the starts are staggered, and frame 0 shows every jar with its amount.
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import box, ease, fill, line, oval  # noqa: E402

TITLE = "How much?"
COLOURS = 72

WALL, FLOOR, SHADE = "#FCE6CB", "#F3CDA0", "#DBAF7C"                        # one family of peach
BLUE, SHINE, DEEP = "#2B78D0", "#A9CDF2", "#1D5CA8"                       # the marbles that are meant
PALE, PALE_SHINE = "#D3D6DA", "#F1F2F3"                                    # the marbles that are not
WATER, SURFACE = "#5AA9E6", "#9CD0F5"
GLASS, RIM, RING, GOOD = "#FFFFFF", "#B9CCD6", "#E2572B", "#3E9A66"

LEFT, RIGHT, MOUTH, BASE = 236, 724, 232, 800                             # the inside of the jar
R = 58                                                                    # a marble
FLOOR_IN = BASE - 14                                                      # where the lowest marbles stand
OUT = .94


def when(p, start):
    q = (p + start) % 1
    return q, 1 if q < OUT else max(0, 1 - (q - OUT) / .06 - .2)


def part(q, a, b):
    return min(1, max(0, (q - a) / (b - a)))


def spots(rows):
    """The places of a neat heap: rows of 4 and 3 in turn, from the bottom."""
    out = []
    for k in range(rows):
        n = 4 if k % 2 == 0 else 3
        for i in range(n):
            out.append((480 + (i - (n - 1) / 2) * (2 * R + 4), FLOOR_IN - R - k * 101))
    return out


SEVEN = spots(2)


def marble(x, y, on=1.0, size=1.0):
    c, s = (BLUE, SHINE) if on >= .5 else (PALE, PALE_SHINE)
    return oval(round(x, 1), round(y, 1), round(R * size, 1), round(R * size, 1), c) + oval(round(x - 19 * size, 1), round(y - 22 * size, 1), round(15 * size, 1), round(11 * size, 1), s)


def ring(x, y, r=R + 9, w=11, ry=None):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{ry or r:.1f}" fill="none" stroke="{RING}" stroke-width="{w}"/>'


def jar(inside, over="", under=""):
    """The same jar round whatever is in it. `over` is drawn on top of the glass."""
    a, b = LEFT - 16, RIGHT + 16
    shape = f"M{a + 26} {MOUTH} L{b - 26} {MOUTH} C{b} {MOUTH + 24} {b} {MOUTH + 44} {b} {MOUTH + 84} L{b} {BASE - 50} C{b} {BASE - 12} {b - 24} {BASE} {b - 50} {BASE} L{a + 50} {BASE} C{a + 24} {BASE} {a} {BASE - 12} {a} {BASE - 50} L{a} {MOUTH + 84} C{a} {MOUTH + 44} {a} {MOUTH + 24} {a + 26} {MOUTH} Z"
    s = box(0, 0, 960, 960, 0, WALL) + box(0, 690, 960, 270, 0, FLOOR) + oval(480, BASE, 292, 24, SHADE) + under
    w = (b - a) / 2 - 20                                                    # the open mouth: its far edge is behind what falls in
    s += fill(shape, GLASS, 'fill-opacity=".62"') + line(f"M{a + 26} {MOUTH + 100} L{a + 26} {BASE - 250}", 12, GLASS)
    s += oval(480, MOUTH - 4, w, 24, "#FFF6EA") + f'<path d="M{480 - w} {MOUTH - 4} A{w} 24 0 0 1 {480 + w} {MOUTH - 4}" fill="none" stroke="{RIM}" stroke-width="12"/>' + inside
    s += f'<path d="{shape[shape.index("L", 2):].replace("L", "M", 1).replace(" Z", "")}" fill="none" stroke="{RIM}" stroke-width="12"/>'
    s += f'<path d="M{480 - w} {MOUTH - 4} A{w} 24 0 0 0 {480 + w} {MOUTH - 4}" fill="none" stroke="{RIM}" stroke-width="14"/>'
    return s + over


def drop(q, a, b, y, top=60):
    """A marble let go at `a` that lands on its place at `b`, with one small bounce."""
    t = part(q, a, b)
    if t < .8:
        return top + (y - top) * (t / .8) ** 2
    u = (t - .8) / .2
    return y - 26 * 4 * u * (1 - u)


def pouring(q, places, a, b, each=.22):
    """Marbles that fall in one after another between a and b."""
    s = ""
    gap = (b - a - each) / max(1, len(places) - 1)
    for k, (x, y) in enumerate(places):
        go = a + gap * k
        if q > go:
            s += marble(x, drop(q, go, go + each, y))
    return s


# ---------- the same seven marbles: which of them are meant ----------
def every(p, m):
    """One at a time, and none is missed: each marble gets its own turn and its own ring."""
    q, z = when(p, .86)
    s = over = ""
    order = [0, 4, 1, 5, 2, 6, 3]
    for n, k in enumerate(order):
        x, y = SEVEN[k]
        t = part(q, .06 + .1 * n, .06 + .1 * n + .1)
        done = t > 0 and z == 1
        s += marble(x, y, done)
        if done:
            over += ring(x, y, R - 5 + 34 * (1 - ease(t)))
    return jar(s + over)


def everything(p, m):
    """The whole lot at once: one jump, one ring round them together."""
    q, z = when(p, .72)
    on = q > .2 and z == 1
    hop = 62 * abs(math.sin(math.pi * part(q, .2, .5) * 2)) * (1 - .55 * part(q, .2, .5)) if q < .5 else 0
    s = "".join(marble(x, y - hop, on) for x, y in SEVEN)
    if on:
        t = ease(part(q, .2, .34))
        s += f'<rect x="{LEFT + 2}" y="{FLOOR_IN - 226 - hop:.1f}" width="{RIGHT - LEFT - 4}" height="236" rx="86" fill="none" stroke="{RING}" stroke-width="{round(11 * t, 1)}"/>'
    return jar(s)


def some(p, m):
    """A part of them, more than one and not all."""
    q, z = when(p, .78)
    s = ""
    for k in (0, 3, 4, 6, 1, 2, 5):
        (x, y), mine = SEVEN[k], k in (1, 2, 5)
        on = mine and q > .2 and z == 1
        hop = 62 * abs(math.sin(math.pi * part(q, .2, .5) * 2)) * (1 - .55 * part(q, .2, .5)) if mine and q < .5 else 0
        s += marble(x, y - hop, on)
    return jar(s)


def any_one(p, m):
    """It does not matter which: the choice jumps from one to another, and each is as good as the last."""
    turns = [5, 0, 3, 4, 2, 6]
    q = (p + .083) % 1
    n = int(q * len(turns))
    t = q * len(turns) - n
    up = 300 * ease(part(t, 0, .3)) * (1 - ease(part(t, .75, 1)))
    s = "".join(marble(x, y, 0) for k, (x, y) in enumerate(SEVEN) if k != turns[n])
    x, y = SEVEN[turns[n]]
    return jar(s + marble(x, y - up, 1) + ring(x, y - up))


# ---------- how many marbles ----------
def no(p, m):
    """The jar is turned over and shaken, and nothing falls out."""
    q, z = when(p, .84)
    turn = 128 * (ease(part(q, .08, .26)) - ease(part(q, .62, .8)))
    shake = 16 * math.sin(10 * math.pi * part(q, .28, .6)) if .28 < q < .6 else 0
    whole = jar("")
    ground = box(0, 0, 960, 960, 0, WALL) + box(0, 690, 960, 270, 0, FLOOR)
    body = whole[whole.index(oval(480, BASE, 292, 24, SHADE)) + len(oval(480, BASE, 292, 24, SHADE)):]
    small = 1 - .24 * min(1, turn / 60)
    return ground + oval(480, BASE, 292 - 80 * min(1, turn / 60), 24, SHADE) + f'<g transform="translate(480 {516 + shake - 40 * min(1, turn / 60):.1f}) rotate({turn:.1f}) scale({small:.3f}) translate(-480 -516)">{body}</g>'


def level(y, colour=RING):
    """A mark on the outside of the jar: where the amount was, or where it has to come to."""
    dots = "".join(box(x, y - 5, 34, 10, 5, colour) for x in range(LEFT + 8, RIGHT - 30, 58))
    return dots + "".join(fill(f"M{480 + k * 262} {y} l{k * 52} -34 l0 68 Z", colour) for k in (-1, 1))


HEAP = spots(5)


def more(p, m):
    """It had this much, up to the mark; then others come in on top."""
    q, z = when(p, .84)
    s = "".join(marble(x, y) for x, y in HEAP[:4])
    if z == 1:
        s += pouring(q, HEAP[4:11], .16, .74)
    return jar(s, level(FLOOR_IN - 2 * R - 8))


def many(p, m):
    q, z = when(p, .90)
    return jar(pouring(q, HEAP, .02, .72, .16) if z == 1 else "")


FEW = [(330, FLOOR_IN - R), (452, FLOOR_IN - R), (628, FLOOR_IN - R)]


def few(p, m):
    q, z = when(p, .70)
    return jar(pouring(q, FEW, .1, .56) if z == 1 else "")


def both(p, m):
    """Two, and the two of them together."""
    q, z = when(p, .76)
    on = q > .2 and z == 1
    hop = 90 * abs(math.sin(math.pi * part(q, .2, .54) * 2)) * (1 - .5 * part(q, .2, .54)) if q < .54 else 0
    s = "".join(marble(x, FLOOR_IN - R * 1.0 - hop, on) for x in (404, 556))
    if on:
        s += ring(404, FLOOR_IN - R - hop, R - 5) + ring(556, FLOOR_IN - R - hop, R - 5)
    return jar(s)


# ---------- how much water ----------
def water(y, sway=0.0):
    """Water up to y; its top leans a little while it moves."""
    a, b = LEFT - 10, RIGHT + 10
    d = 12 * sway
    foot = f"L{b} {BASE - 50} C{b} {BASE - 16} {b - 22} {BASE - 6} {b - 46} {BASE - 6} L{a + 46} {BASE - 6} C{a + 22} {BASE - 6} {a} {BASE - 16} {a} {BASE - 50} Z"
    return fill(f"M{a} {y + d:.1f} L{b} {y - d:.1f} {foot}", WATER) + fill(f"M{a} {y + d:.1f} L{b} {y - d:.1f} L{b} {y - d + 16:.1f} L{a} {y + d + 16:.1f} Z", SURFACE)


def sway(q, a, b):
    t = part(q, a, b)
    return math.sin(6 * math.pi * t) * (1 - t)


def stream(top, y, w=34):
    return box(480 - w / 2, top, w, y - top, w / 2, WATER)


def less(p, m):
    """It was up to the mark; now it is lower."""
    q, z = when(p, .84)
    y = 360 + 205 * ease(part(q, .16, .62))
    return jar(water(y if z == 1 else 360, sway(q, .62, .84)), level(360))


def enough(p, m):
    """It has to come up to the mark. It does, the pouring stops there, and that is right."""
    q, z = when(p, .88)
    y = 770 - 360 * part(q, .06, .6)
    s = "" if z < 1 else (stream(40, y + 20) if q < .6 else "") + water(y, sway(q, .6, .8))
    full = q >= .6 and z == 1
    t = ease(part(q, .6, .7))
    tick = ""
    if full:
        tick = oval(480, 580, 104 * t, 104 * t, GOOD) + (line("M432 582 L466 618 L532 546", 26, GLASS) if t > .8 else "")
    return jar(s, level(410, GOOD if full else RING) + tick)


def little(p, m):
    """A small amount of the same water."""
    q, z = when(p, .74)
    if z < 1:
        return jar("")
    y = 784 - 68 * part(q, .16, .4)
    s = water(y, .7 * sway(q, .4, .66)) if q > .16 else ""
    return jar((stream(40 + 720 * part(q, .32, .42), y + 14, 26) if .08 < q < .42 else "") + s)


NEAR = (60, 138, 840)

# word, picture, the part of the drawing the grid shows (x, y, width), movements per second, the moment for the still
TILES = [(word, draw, NEAR, 1 / 3, 0) for word, draw in (
    ("every", every), ("all", everything), ("some", some), ("any", any_one), ("no", no), ("more", more), ("many", many), ("less", less),
    ("enough", enough), ("few", few), ("little", little), ("both", both))]

if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("grid", os.path.join(os.path.dirname(HERE), "build-grid-gif.py"))
    grid = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(grid)
    grid.save_stills("how-much", TILES, HERE)
