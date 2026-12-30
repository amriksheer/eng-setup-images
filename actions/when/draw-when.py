#!/usr/bin/env python3
"""Draws the twelve "When?" words and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-when.py        the grid GIF: python3 ../build-grid-gif.py when

One timeline in every tile: the same line (time runs to the right, and what is still to come is dashed), the same "now" mark with a clock
on it, and the same event block in the same place. Only what moves or lights up changes, and that is always blue:
a ball is something that happens at a point, a bar is something that goes on. A dashed slot is where the event was expected.
Each tile runs, settles and holds; the starts are staggered, and frame 0 shows all twelve settled.
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import INK, box, ease, fill, line, oval  # noqa: E402

TITLE = "When?"
COLOURS = 72

PAGE, PALE, GHOST = "#E9E3F6", "#FFFFFF", "#CFC5E6"                        # one family of lavender
TIME, AMBER, HONEY = "#6A5A8C", "#F2B632", "#FAD98A"                       # the line; the event block, lit and not lit
BLUE, SHINE = "#2B78D0", "#A9CDF2"                                         # the thing to watch
RED, GOOD = "#D94F3D", "#3E9A66"
LINE, NOW, EVENT, SLOT = 716, 672, 300, 812                                # heights and places: the line, now, the event, a place to come
W, H, R, BAR = 180, 240, 70, 76                                            # the block, the ball, the thickness of a bar
OUT = .94


def when(p, start):
    q = (p + start) % 1
    return q, 1 if q < OUT else 0


def part(q, a, b):
    return min(1, max(0, (q - a) / (b - a)))


def pop(t):
    """Grows from nothing, a little too far, and settles."""
    return 0 if t <= 0 else 1 if t >= 1 else ease(t / .7) * 1.14 if t < .7 else 1.14 - .14 * ease((t - .7) / .3)


# ---------- the frame: the same in all twelve ----------
def timeline():
    s = box(0, 0, 960, 960, 0, PAGE) + line(f"M44 {LINE} L{NOW} {LINE}", 18, TIME)
    s += "".join(line(f"M{x} {LINE} L{x + 26} {LINE}", 18, TIME) for x in range(NOW + 44, 880, 56))
    return s + fill(f"M884 {LINE - 36} L936 {LINE} L884 {LINE + 36} Z", TIME)


def now(x=NOW):
    s = line(f"M{x:.1f} 300 L{x:.1f} {LINE + 66}", 20, RED) + oval(x, 224, 100, 100, RED) + oval(x, 224, 78, 78, "#FFFFFF")
    return s + line(f"M{x:.1f} 224 L{x:.1f} 172", 15, INK) + line(f"M{x:.1f} 224 L{x + 36:.1f} 244", 15, INK)


def block(x=EVENT, colour=AMBER, size=1.0, y=0.0, h=H):
    if size <= 0:
        return ""
    w, k = W * size, h * size
    return box(round(x - w / 2, 1), round(LINE - 9 - k - y, 1), round(w, 1), round(k, 1), 22, colour)


def slot(x, colour=TIME):
    """Where the event was expected: its outline only."""
    return f'<rect x="{x - W / 2 + 6}" y="{LINE - H - 3}" width="{W - 12}" height="{H - 12}" rx="18" fill="{PALE}" stroke="{colour}" stroke-width="11" stroke-dasharray="26 17"/>'


def ball(x, y, size=1.0):
    return oval(round(x, 1), round(y, 1), R * size, R * size, BLUE) + oval(round(x - 23 * size, 1), round(y - 27 * size, 1), 19 * size, 13 * size, SHINE) if size > 0 else ""


def bar(a, b):
    return box(round(a, 1), LINE - BAR / 2, round(b - a, 1), BAR, 0, BLUE) if b > a else ""


REST = LINE - 9 - R


def landing(t):
    """How high above the line a falling ball is: one drop and one small bounce."""
    return 430 * (1 - (t / .7) ** 2) if t < .7 else 40 * 4 * (t - .7) / .3 * (1 - (t - .7) / .3)


def falls(x, t, on):
    return ball(x, REST - landing(t)) if t > 0 and on else ""


def frame(under="", over="", mark=None):
    """The line, then what stands on it, then now. `under` is drawn on the line and behind the mark."""
    return timeline() + under + (now() if mark is None else mark) + over


# ---------- the twelve ----------
def before(p, m):
    """The ball has come down first; only then does the event come."""
    q, z = when(p, .78)
    return frame(falls(112, part(q, .04, .32), z) + block(size=pop(part(q, .42, .6)) * z))


def after(p, m):
    """The event first; only then the ball."""
    q, z = when(p, .86)
    return frame(block(size=pop(part(q, .02, .2)) * z) + falls(500, part(q, .34, .62), z))


def until(p, m):
    """It goes on, reaches the event, and stops dead there."""
    q, z = when(p, .74)
    end = EVENT - W / 2
    t = part(q, .06, .56)
    hit = math.sin(math.pi * part(q, .56, .68)) * 14
    stop = line(f"M{end - 7} {LINE - 78} L{end - 7} {LINE + 78}", 26, BLUE) if t >= 1 and z else ""
    return frame(block(EVENT + hit) + (bar(44, 44 + (end - 44) * t) if z else "") + stop)


def since(p, m):
    """It starts at the event and has run from there to now."""
    q, z = when(p, .82)
    t = part(q, .12, .64)
    return frame(block() + ((bar(EVENT, EVENT + (NOW - EVENT) * t) + oval(EVENT, LINE, 58, 58, BLUE) + oval(EVENT, LINE, 26, 26, PALE)) if z and q > .05 else ""))


def during(p, m):
    """Inside the event, from its one side to its other."""
    q, z = when(p, .70)
    a = EVENT - W / 2
    w = W * part(q, .08, .66) if z else 0
    clip = f'<clipPath id="in"><rect x="{a}" y="{LINE - 9 - H}" width="{W}" height="{H}" rx="22"/></clipPath>'
    s = clip + block(colour=HONEY) + (f'<g clip-path="url(#in)">{box(a, LINE - 9 - H, round(w, 1), H, 0, BLUE)}</g>' if w else "")
    s += f'<rect x="{a}" y="{LINE - 9 - H}" width="{W}" height="{H}" rx="22" fill="none" stroke="{AMBER}" stroke-width="24"/>'
    return frame(s)


def while_(p, m):
    """Two things over the same stretch: they start together, run together and end together."""
    q, z = when(p, .90)
    t = part(q, .1, .7) if z else 0
    a, h = EVENT - W / 2, 136
    s = clip = ""
    for k, (y, lit, dim) in enumerate(((LINE - 9 - h, AMBER, HONEY), (LINE - 9 - 2 * h - 22, BLUE, SHINE))):
        clip += f'<clipPath id="w{k}"><rect x="{a}" y="{y}" width="{W}" height="{h}" rx="22"/></clipPath>'
        s += box(a, y, W, h, 22, dim) + (f'<g clip-path="url(#w{k})">{box(a, y, round(W * t, 1), h, 0, lit)}</g>' if t else "")
    if 0 < t < 1:
        s += line(f"M{a + W * t:.1f} {LINE - 2 * h - 66} L{a + W * t:.1f} {LINE + 34}", 10, INK)
    return frame(clip + s)


def then(p, m):
    """First the one, next the other."""
    q, z = when(p, .84)
    x = 534
    a, b = EVENT + 8, x - 8
    top = LINE - 9 - H - 24
    t = part(q, .24, .5)
    pts = [(a + (b - a) * k / 24, top - 4 * 130 * (k / 24) * (1 - k / 24)) for k in range(25)]
    n = round(24 * t)
    arc = ""
    if n and z:
        arc = line("M" + " L".join(f"{u:.0f} {v:.0f}" for u, v in pts[:max(2, n - 1)]), 21, TIME)
        if n > 20:
            arc += fill(f"M{b - 50} {top - 50} L{b + 42} {top - 54} L{b + 6} {top + 18} Z", TIME)
    return frame(block(size=pop(part(q, .02, .2)) * z) + arc + block(x, BLUE, pop(part(q, .5, .68)) * z))


SMALL = .78                                                                # the ball that steps back, small enough for the steps between
LOW, HIGH = LINE - 9 - R * SMALL, LINE - 9 - H - R * SMALL
HOPS = ((NOW, LOW, 0), (572, LOW, 150), (472, LOW, 150), (EVENT, HIGH, 60))


def ago(p, m):
    """From now, step by step back to the event."""
    q, z = when(p, .80)
    s = ""
    x, y = HOPS[0][:2]
    for k, ((ax, ay, _), (bx, by, high)) in enumerate(zip(HOPS, HOPS[1:])):
        t = part(q, .1 + .19 * k, .1 + .19 * k + .16)
        spot = lambda u: (ax + (bx - ax) * u, ay + (by - ay) * u - 4 * high * u * (1 - u))
        if t > 0 and z:
            s += line("M" + " L".join(f"{u:.0f} {v:.0f}" for u, v in (spot(t * i / 14) for i in range(15))), 18, "#6FA6E8")
        if t > 0:
            x, y = spot(t)
    return frame(block() + s, ball(x, y, SMALL) if z else "")


def still(p, m):
    """It began at the event, it has reached now, and it runs on: nothing stops it."""
    q, z = when(p, .76)
    end = EVENT + (868 - EVENT) * part(q, .06, .52)
    s = block()
    if z:
        s += bar(EVENT, end) + fill(f"M{end - 2:.1f} {LINE - 74} L{end + 70:.1f} {LINE} L{end - 2:.1f} {LINE + 74} Z", BLUE) + oval(EVENT, LINE, BAR / 2, BAR / 2, BLUE)
        flow = (p * 9) % 1
        for k in range(8):
            x = EVENT + 6 + 76 * (k + flow)
            if x < end - 26:
                s += line(f"M{x:.1f} {LINE - 18} l18 18 l-18 18", 12, SHINE)
    return frame(s)


def yet(p, m):
    """Now has come and gone past the place, and the place is still empty."""
    q, z = when(p, .70)
    x = 120 + (NOW - 120) * ease(part(q, .04, .5)) if z else 120
    blink = .55 < q < .62 or .69 < q < .76 or .83 < q < .9
    return timeline() + slot(EVENT, RED if blink else TIME) + now(x)


def already(p, m):
    """It was expected later, over there; it has been done here, before now."""
    q, z = when(p, .82)
    t = ease(part(q, .14, .54)) if z else 0
    x = SLOT + (EVENT - SLOT) * t
    k = pop(part(q, .58, .74)) * z
    done = oval(EVENT, LINE - 9 - H / 2, 70 * k, 70 * k, GOOD) + (line(f"M{EVENT - 33} {LINE - 127} l23 24 l44 -50", 20, "#FFFFFF") if k > .9 else "") if k else ""
    return timeline() + slot(SLOT) + now() + block(x, y=4 * 150 * t * (1 - t)) + done


def once(p, m):
    """Time runs by all its places, and it happens in one of them, one time."""
    q, z = when(p, .72)
    s = "".join(block(x, GHOST) for x in (106, EVENT, 494, SLOT))
    run = part(q, .04, .62)
    x = 44 + 800 * run
    up = part(x, EVENT - 60, EVENT + 90)
    if z:
        s += block(EVENT, BLUE, pop(up)) if up else ""
        if 0 < up < 1:
            s += "".join(line(f"M{EVENT + 120 * math.sin(a):.0f} {LINE - H - 24 - 24 * math.cos(a):.0f} L{EVENT + 166 * math.sin(a):.0f} {LINE - H - 44 - 60 * math.cos(a):.0f}", 14, BLUE)
                         for a in (-.9, 0, .9))
        if run < 1:
            s += oval(round(x, 1), LINE, 32, 32, BLUE)
    return frame(s)


ALL = (0, 84, 960)

# word, picture, the part of the drawing the grid shows (x, y, width), movements per second, the moment for the still
TILES = [(word, draw, ALL, 1 / 3, 0) for word, draw in (
    ("before", before), ("after", after), ("until", until), ("since", since), ("during", during), ("while", while_), ("then", then), ("ago", ago),
    ("still", still), ("yet", yet), ("already", already), ("once", once))]

if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("grid", os.path.join(os.path.dirname(HERE), "build-grid-gif.py"))
    grid = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(grid)
    grid.save_stills("when", TILES, HERE)
