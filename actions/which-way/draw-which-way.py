#!/usr/bin/env python3
"""Draws the twelve "Which way?" directions and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-which-way.py        the grid GIF: python3 ../build-grid-gif.py which-way

One ball and one box, the same in every tile; only the ball's path changes. The box is open at its two sides and at the front, so the
same box can be gone into, out of and through. The ball leaves a trail of dots that grow towards it, so a still shows the way too.
Each tile starts, moves, settles and holds; the starts are staggered, and frame 0 shows every ball where it ends up.
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import box, ease, fill, oval  # noqa: E402


def load(name, *where):
    spec = importlib.util.spec_from_file_location(name, os.path.join(os.path.dirname(HERE), *where))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


place = load("draw_where", "where", "draw-where.py")          # the ball and the wood of "Where is it?"
FRONT, TOP, SIDE, INSIDE = place.FRONT, place.TOP, place.SIDE, place.INSIDE

TITLE = "Which way?"
COLOURS = 72

WALL, FLOOR, SHADE, TRAIL = "#D6EEE9", "#A9D6CC", "#86BDB1", "#4C8FDC"      # one family of teal; blue is for the thing to watch
SIZE = 1.05
R = place.R * SIZE                              # the ball
HORIZON = 620
HALF, BASE, LID = 205, 800, 490                 # the box: half its width, the floor under its front edge, the front edge of its top
MID = 770                                       # where a ball stands that is level with the middle of the box
ROLL, LOFT = MID - R, LID - 24 - R              # the ball's middle: on the floor, and on top of the box
REST, IN, OUT = .1, .62, .94                    # the ball waits, moves, and has arrived by IN; it holds until OUT


def crate(x):
    """The box in two layers: what is behind a ball inside it, and the frame in front of that ball."""
    a, b = x - HALF, x + HALF
    body = oval(x, BASE - 4, HALF + 26, 22, SHADE) + box(a + 12, LID + 10, 2 * HALF - 24, BASE - LID - 14, 2, INSIDE)
    body += fill(f"M{a + 12} {BASE - 8} L{a + 44} {BASE - 62} L{b - 44} {BASE - 62} L{b - 12} {BASE - 8} Z", SIDE)
    front = fill(f"M{a} {LID} L{a + 34} {LID - 50} L{b - 34} {LID - 50} L{b} {LID} Z", TOP) + box(a, LID, 2 * HALF, 38, 4, FRONT)
    front += box(a, BASE - 20, 2 * HALF, 20, 4, FRONT) + "".join(box(k, LID + 8, 22, BASE - LID - 12, 3, FRONT) for k in (a, b - 22))
    return body, front


# ---------- the paths: each gives, for t from 0 to 1, the ball's middle, its layer, its size and the height of its shadow ----------
BACK, INNER, NEAR = 0, 1, 2                     # behind the box, inside it (or level with it), in front of it


def roll(a, b, layer=INNER):
    return lambda t: (a + (b - a) * t, ROLL, layer, 1, MID)


def arc(a, b, t, high):
    """A hop from a to b, two (x, y) points, that rises `high` above the straight line."""
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - 4 * high * t * (1 - t)


def onto(t):
    if t < .3:
        return 85 + 185 * t / .3, ROLL, INNER, 1, MID
    if t < .82:
        x, y = arc((270, ROLL), (590, LOFT), (t - .3) / .52, 110)
        return x, y, NEAR, 1, MID if x < 390 else LID - 24
    x, y = arc((590, LOFT), (610, LOFT), (t - .82) / .18, 26)
    return x, y, NEAR, 1, LID - 24


def across(t):
    if t < .3:
        x, y = arc((80, ROLL), (350, LOFT), t / .3, 60)
        return x, y, NEAR, 1, MID if x < 270 else LID - 24
    if t < .7:
        return 350 + 260 * (t - .3) / .4, LOFT, NEAR, 1, LID - 24
    x, y = arc((610, LOFT), (880, ROLL), (t - .7) / .3, 60)
    return x, y, NEAR, 1, MID if x > 690 else LID - 24


def around(t):
    a = math.pi + 2 * math.pi * t
    deep = -math.sin(a)                         # 1 in front of the box, -1 behind it
    size = 1 + .06 * deep
    y = MID + 84 * deep
    return 480 + 345 * math.cos(a), y - R * size, NEAR if deep >= 0 else BACK, size, y


def along(t):
    return 190 + 580 * t, MID + 84 - R * 1.06, NEAR, 1.06, MID + 84


def upright(a, b):
    return lambda t: (700, a + (b - a) * t, INNER, 1, MID)


SKY = 196


def measure(way):
    """How far along the path the ball is at each of 200 moments."""
    pts = [way(k / 200)[:2] for k in range(201)]
    far = [0]
    for a, b in zip(pts, pts[1:]):
        far.append(far[-1] + math.dist(a, b))
    return far


def tile(way, x, start, arrive=IN, pace=ease):
    on_floor = way in (along, around)           # these two leave their trail on the floor, clear of the box
    far = measure(way)
    count = round(far[-1] / 62)
    dots = []                                   # evenly spaced along the path
    for k in range(count):
        want = far[-1] * k / count
        i = next(n for n, f in enumerate(far) if f >= want)
        dots.append((far[i], way(i / 200), 9 + 9 * k / count))

    def draw(p, m):
        q = (p + start) % 1
        t = pace(min(1, max(0, (q - REST) / (arrive - REST))))
        z = 1 if q < OUT else max(0, 1 - (q - OUT) / .06 - .2)
        gone = far[round(t * 200)]
        layers = ["", "", ""]
        for f, (dx, dy, deep, size, ground), r in dots:
            if f < gone - R * .9 and z == 1:
                layers[deep] += oval(round(dx), round(ground if on_floor else dy), round(r * size, 1), round(r * size, 1), TRAIL)
        bx, by, deep, size, ground = way(t)
        lift = max(0, ground - by - R * size)
        low = max(.35, 1 - lift / 700)
        layers[deep] += oval(bx, ground, 62 * low * z, 12 * low, INSIDE if deep == INNER and abs(bx - x) < HALF - 30 else SHADE if ground >= HORIZON else SIDE)
        layers[deep] += place.ball(bx, by, place.rolled(bx - x) if way not in STILL else 0, SIZE * size * z)
        body, front = crate(x)
        return box(0, 0, 960, 960, 0, WALL) + box(0, HORIZON, 960, 960 - HORIZON, 0, FLOOR) + layers[BACK] + body + layers[INNER] + front + layers[NEAR]
    return draw


UP, DOWN = upright(ROLL, SKY), upright(SKY, ROLL)
STILL = (UP, DOWN)                              # these two do not roll
FAR, CLOSE = 735, 225                           # a box at the end of the way, and a box at its beginning
ALL = (0, 84, 960)

# word, picture, the part of the drawing the grid shows (x, y, width), movements per second, the moment for the still
TILES = [(word, draw, ALL, 1 / 3, 0) for word, draw in (
    ("to", tile(roll(85, FAR - HALF - R), FAR, .70)),
    ("from", tile(roll(CLOSE + HALF + R, 872), CLOSE, .84)),
    ("into", tile(roll(85, 600), 600, .76)),
    ("onto", tile(onto, 610, .90)),
    ("out of", tile(roll(345, 872), 345, .72)),
    ("through", tile(roll(85, 875), 480, .88, .7)),
    ("across", tile(across, 480, .80, .72)),
    ("along", tile(along, 480, .92, .7)),
    ("around", tile(around, 480, .86, .8)),
    ("towards", tile(roll(85, 310), FAR, .92, .94, lambda t: t)),
    ("up", tile(UP, 280, .74)),
    ("down", tile(DOWN, 280, .82)))]

if __name__ == "__main__":
    load("grid", "build-grid-gif.py").save_stills("which-way", TILES, HERE)
