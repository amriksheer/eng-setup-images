#!/usr/bin/env python3
"""Draws the twelve "UP" phrases and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-up.py        the grid GIF: python3 ../build-grid-gif.py up

One small word and twelve verbs. Only phrases whose meaning still goes up are here: hands go up in "give up", the bars rise in "turn up",
"keep up" stays level with somebody who climbs. Left out: "call up" (a phone call goes nowhere), "take up" (a hobby), "come up" (only a sunrise).
"put up" and "set up" are both tents: a rope pulls the small one straight; the big one rises on its poles and is made ready.
Each tile plays its little story once, settles and holds; frame 0 shows all twelve at the end.
The first part (the room, the bag, the pointing hand, the clock of a tile) also serves ../out and ../on.
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import (BLACK, BROWN, DARK, FAIR, GREEN, GREY, INK, NAVY, ORANGE, PURPLE, RED, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: E402
                     Person, box, ease, fill, flip, group, line, oval, pose_at)


def load(name, *where):
    spec = importlib.util.spec_from_file_location(name, os.path.join(os.path.dirname(HERE), *where))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


grid = load("grid", "build-grid-gif.py")
hands = load("hands", "hand", "draw-hand.py")
finger, forearm, NAIL = hands.finger, hands.forearm, hands.NAIL

TITLE = "UP"
COLOURS = 72                                                               # 96 made 409 KB

# one family of warm yellows: the wall and the floor
CORN, SAND, PEACH, CREAM = ("#FBE8A6", "#EBCB72"), ("#F2D39C", "#DDB277"), ("#FCDDB8", "#EDB988"), ("#FFF1C9", "#EFD58F")
PAPER, RULE, WATER = "#FFFFFF", "#C9BFA6", "#5AA9E6"
FEET = 838                                                                 # where people stand


# ---------- shared by UP, OUT and ON ----------
def part(q, a, b):
    return min(1, max(0, (q - a) / (b - a)))


def go(q, a, b):
    return ease(part(q, a, b))


def pop(t):
    """Grows from nothing, a little too far, and settles."""
    return 0 if t <= 0 else 1 if t >= 1 else ease(t / .7) * 1.14 if t < .7 else 1.14 - .14 * ease((t - .7) / .3)


def room(c, floor=770):
    return box(0, 0, 960, 960, 0, c[0]) + box(0, floor, 960, 960 - floor, 0, c[1])


def shade(x, y, w, c, h=18):
    return oval(round(x), round(y), round(max(1, w)), h, c)


def stand(who, x, **q):
    """A pose standing on the floor at x."""
    return dict(dict(x=x, y=FEET - 300 * who.size, ua=8, la=6, th=4, sh=1), **q)


def walk(k, x, y, swing=26, arms=26):
    """One moment of walking, facing right; k counts whole strides, y is the height of the hips."""
    a, c = math.sin(2 * math.pi * k), math.cos(2 * math.pi * k)
    return dict(x=x, y=y + 8 * abs(a), lean=3, ua=-arms * a, la=-arms * a + 20, ua2=arms * a, la2=arms * a + 20,
                th=swing * a, sh=swing * a - 30 * max(0, c), th2=-swing * a, sh2=-swing * a - 30 * max(0, -c))


def pointer(skin, cloth):
    """A hand that points to the right; the tip of the finger is at 0 0."""
    c, d = skin
    h = line("M-900 125 L-398 84", 112, c) + line("M-1040 136 L-668 106", 156, cloth[0], 'style="stroke-linecap:butt"') + line("M-672 26 L-662 184", 20, cloth[1])
    h += fill("M-458 8 C-398 -28 -278 -26 -238 6 L-228 124 C-248 180 -378 194 -438 148 Z", c) + line("M-278 10 L-22 2", 54, c) + oval(-14, 1, 16, 14, NAIL[skin])
    for y, x in ((60, -212), (108, -218), (152, -238)):
        h += line(f"M-318 {y} L{x} {y}", 48, c)
    h += line("M-298 40 L-198 40", 5, d) + line("M-304 85 L-202 85", 5, d) + line("M-308 131 L-216 131", 5, d)
    return h + line("M-408 24 Q-338 44 -272 56", 44, c) + oval(-266, 58, 13, 11, NAIL[skin]) + line("M-388 54 Q-338 74 -278 82", 5, d)


def waves(x, y, n, t, r=70, gap=44, c="#FFFFFF", w=16, turn=0, wide=38):
    """Sound: n arcs that leave a point one after another, to the right or turned."""
    s = ""
    for k in range(n):
        if t * n > k:
            q, a = r + gap * k, math.radians(wide)
            s += line(f"M{q * math.cos(a):.0f} {-q * math.sin(a):.0f} A{q} {q} 0 0 1 {q * math.cos(a):.0f} {q * math.sin(a):.0f}", w, c)
    return group(s, f"translate({x:.0f} {y:.0f}) rotate({turn:.0f})") if s else ""


def burst(x, y, r0, r1, angles, c="#FFFFFF", w=18):
    s = ""
    for a in angles:
        u, v = math.sin(math.radians(a)), -math.cos(math.radians(a))
        s += line(f"M{x + r0 * u:.0f} {y + r0 * v:.0f} L{x + r1 * u:.0f} {y + r1 * v:.0f}", w, c)
    return s


def sun(x, y, r, turn=0, c=YELLOW[0]):
    s = "".join(line(f"M0 {-r * 1.28:.0f} L0 {-r * 1.6:.0f}", r * .2, c, f'transform="rotate({k * 45 + turn:.1f})"') for k in range(8))
    return group(s + oval(0, 0, r, r, c), f"translate({x:.0f} {y:.0f})")


def sad(who):
    """A straight, unhappy mouth over the smile of a front face."""
    x, y = who.at["head"]
    z = who.size * who.big_head
    return oval(x, y + 50 * z, 28 * z, 15 * z, who.skin[0]) + line(f"M{x - 18 * z:.0f} {y + 58 * z:.0f} Q{x:.0f} {y + 42 * z:.0f} {x + 18 * z:.0f} {y + 58 * z:.0f}", 6 * z, "#A33A3A")


def late(draw, start):
    """The tile, begun at another moment of its story, so that twelve tiles do not move together. Moment 0 is `start`, in its held end."""
    return lambda p, m: draw((p + start) % 1)


def tiles(rows, view=(0, 84, 960)):
    """(word, drawing, start[, view[, loops in three seconds]]) as the grid wants them."""
    out = []
    for word, draw, start, *more in rows:
        out.append((word, late(draw, start), more[0] if more and more[0] else view, (more[1] if len(more) > 1 else 1) / 3, 0))
    return out


# ---------- the twelve; q runs 0..1 once, and the end of the story is held until about .94 ----------
def get_up(q):
    """Asleep in bed; the alarm clock rings; up, on his feet, with a stretch."""
    boy = Person(WHEAT, BLACK, "short", NAVY, NAVY, sleeve="long", size=.96, big_head=1.15, shoe=None)
    low = dict(x=470, y=548, lean=-88, head=20, ua=70, la=94, th=88, sh=90, ft=-70)
    sit = dict(x=560, y=552, lean=4, ua=20, la=50, th=84, sh=4)
    up = dict(x=600, y=FEET - 288, lean=6, ua=10, la=20, th=3, sh=0, th2=-5, sh2=-4)
    pose = pose_at(q, (0, low), (.24, low), (.4, sit), (.46, sit), (.58, up), (1, up)) if q < .96 else low
    s = room(CORN) + shade(470, 852, 400, "#D3B055")
    ring = .06 < q < .3
    jig = 7 * math.sin(40 * math.pi * q) if ring else 0
    s += box(760, 560, 190, 290, 10, WOOD[1]) + box(748, 540, 220, 34, 8, WOOD[0])
    clock = oval(-34, -50, 24, 20, RED[1]) + oval(34, -50, 24, 20, RED[1]) + oval(0, 0, 58, 58, RED[0]) + oval(0, 0, 42, 42, PAPER) + line("M0 0 L0 -26 M0 0 L18 8", 8, INK)
    s += group(clock, f"translate(850 482) rotate({jig:.1f})") + (burst(850, 482, 92, 124, (-60, -30, 30, 60), RED[0], 13) if ring else "")
    s += line("M70 610 L70 850 M700 620 L700 850", 34, WOOD[1]) + line("M70 400 L70 640", 40, WOOD[0]) + box(50, 602, 670, 66, 18, WOOD[0]) + box(64, 560, 646, 56, 24, PAPER)
    s += box(92, 492, 190, 84, 36, "#F3C8B0")
    flat = 1 if q > .96 else 1 - go(q, .24, .4)
    man = boy.draw(pose, asleep=q < .2 or q > .96)
    if .58 < q < .96:                                                       # he turns to us and stretches
        tall = Person(WHEAT, BLACK, "short", NAVY, NAVY, view="front", sleeve="long", size=.96, big_head=1.15, shoe=WHEAT[0])
        t = go(q, .58, .72)
        a = 9 * math.sin(2 * math.pi * part(q, .72, .96))
        man = tall.draw(stand(tall, 560, lean=a, ua=20 + 118 * t, la=20 + 152 * t, th=6), mouth="open")
    if flat > .5:
        return s + man + fill("M360 610 C350 520 420 470 520 474 L712 500 L724 640 L360 640 Z", ORANGE[0])
    return s + fill("M330 620 C330 540 400 540 470 548 L690 560 L712 640 L330 640 Z", ORANGE[0]) + man


def bag():
    """A school bag; the middle of its handle is at 0 0."""
    s = line("M-62 70 C-62 -6 62 -6 62 70", 24, RED[1]) + box(-170, 58, 340, 330, 60, RED[0]) + box(-170, 58, 340, 130, 60, "#E8705F")
    return s + box(-120, 232, 240, 124, 26, RED[1]) + box(-24, 160, 48, 60, 12, YELLOW[0]) + line("M-84 268 L84 268", 10, "#E8705F")


def pick_up(q):
    """A hand comes down, takes the bag by its handle, and the bag leaves the floor."""
    down = go(q, .04, .3) - go(q, .96, 1)
    up = go(q, .38, .66) - go(q, .92, .96)
    y = 460 - 180 * up
    s = room(SAND, 740) + shade(480, 846, 190 - 70 * up, "#CBA66B")
    fist = group(grid.fist(*BROWN, NAIL[BROWN], *GREEN), f"translate(480 {460 - 180 * up - 420 * (1 - down):.0f}) rotate(180)")
    return s + group(bag(), f"translate(480 {y:.0f}) rotate({7 * math.sin(6 * math.pi * part(q, .62, .9)) * (1 - part(q, .62, .9)):.1f})") + fist


def put_up(q):
    """A flat cloth on the grass; a girl pulls the rope and the tent stands."""
    girl = Person(FAIR, BLACK, "braid", PURPLE, NAVY, legs="trousers", size=.86, big_head=1.12, shoe="#F4EFE4")
    t = go(q, .1, .62) - go(q, .95, 1)
    top = 716 - 470 * t
    x = 300
    s = box(0, 0, 960, 960, 0, CREAM[0]) + box(0, 730, 960, 230, 0, "#A9C793") + shade(310, 838, 320, "#8DB176")
    s += line(f"M{x} 810 L{x} {top - 26:.0f}", 20, WOOD[1])
    s += fill(f"M{x} {top:.0f} L20 830 L580 830 Z", ORANGE[0]) + fill(f"M{x} {top:.0f} L440 830 L580 830 Z", ORANGE[1])
    if t > .12:
        s += fill(f"M{x - 10} {top + 180 * t:.0f} L{x - 96} 830 L{x + 84} 830 Z", "#7A4526")
    s += line("M16 800 L34 846 M584 800 L566 846", 16, INK)
    pull = dict(x=210, y=FEET - 262, lean=-16 * t, ua=70 + 14 * t, la=96 + 6 * t, ua2=60 + 14 * t, la2=88 + 6 * t, th=16 * t + 2, sh=10 * t, th2=-4, sh2=-10 * t)
    body = girl.draw(pull)
    hx, hy = girl.at["hand"]
    return s + line(f"M{x} {top - 6:.0f} L{960 - hx:.0f} {hy:.0f}", 10, INK) + flip(body)


def set_up(q):
    """A big striped canopy lies flat; two men raise it on its poles; the table goes under it and all is ready."""
    left = Person(BROWN, BLACK, "short", GREEN, NAVY, extra="moustache", size=.8, big_head=1.12, shoe="#F4EFE4", arms=1.1)
    right = Person(WHEAT, GREY, "short", PURPLE, WHITE, size=.8, big_head=1.12, shoe="#5C3420", arms=1.1)
    t = go(q, .08, .56) - go(q, .95, 1)
    y = 760 - 420 * t                                                       # the lower edge of the roof
    s = room(CORN, 740) + shade(480, 846, 400, "#D3B055")
    for x in (300, 660):
        s += line(f"M{x} 790 L{x} {y:.0f}", 16, WOOD[1])
    k = pop(part(q, .58, .72)) if q < .95 else 0
    if k:
        table = line("M-92 0 L-92 104 M92 0 L92 104", 18, WOOD[1]) + box(-124, -16, 248, 34, 8, WOOD[0])
        table += box(-86, -58, 44, 42, 8, RED[0]) + box(-22, -70, 44, 54, 8, GREEN[0]) + box(42, -58, 44, 42, 8, RED[0])
        s += group(table, f"translate(480 740) scale({k:.2f})")
    peak = 60 + 100 * t
    roof = fill(f"M190 {y:.0f} L480 {y - peak:.0f} L770 {y:.0f} Z", PAPER)
    for a in (190, 422, 654):
        roof += fill(f"M{a} {y:.0f} L480 {y - peak:.0f} L{a + 116} {y:.0f} Z", NAVY[0])
    for j in range(5):
        roof += fill(f"M{190 + 116 * j} {y - 2:.0f} l116 0 l0 34 a58 34 0 0 1 -116 0 Z", PAPER if j % 2 else NAVY[0])
    s += roof + line(f"M480 {y - peak:.0f} l0 -46", 10, WOOD[1]) + fill(f"M480 {y - peak - 50:.0f} l58 20 l-58 20 Z", RED[0])
    for x in (200, 760):
        s += line(f"M{x} 846 L{x} {y + 4:.0f}", 20, WOOD[1])
    pose = dict(x=96, y=FEET - 246, lean=16 - 14 * t, ua=52 + 58 * t, la=66 + 60 * t, ua2=44 + 44 * t, la2=74 + 40 * t, th=26 - 20 * t, sh=-16 + 14 * t, th2=-8, sh2=-14 + 6 * t)
    return s + left.draw(pose) + flip(right.draw(pose))


def hang_up(q):
    """A coat goes from her arm to the hook on the wall, and stays there."""
    woman = Person(DARK, BLACK, "bun", GREEN, WHITE, extra="earring", hem=.5, sleeve="short", size=.98, shoe="#5C3420", arms=1.12)
    low = stand(woman, 270, lean=0, ua=26, la=62)
    high = stand(woman, 290, lean=6, ua=122, la=126, ft=0)
    done = stand(woman, 270, ua=14, la=22)
    woman.joints(high)
    hook = woman.at["hand"]
    pose = pose_at(q, (0, low), (.12, low), (.44, high), (.52, high), (.7, done), (.95, done), (1, low))
    body = woman.draw(pose)
    held = q < .5 or q > .98
    x, y = woman.at["hand"] if held else hook
    s = room(PEACH) + shade(280, 852, 150, "#D9A06C") + box(hook[0] - 130, hook[1] - 46, 420, 44, 10, WOOD[0]) + box(hook[0] - 130, hook[1] - 14, 420, 12, 0, WOOD[1])
    for k in (0, 200):
        s += line(f"M{hook[0] + k:.0f} {hook[1] - 20:.0f} l0 26 q0 20 22 14", 13, INK)
    s += box(hook[0] + 166, hook[1] + 10, 76, 210, 16, YELLOW[0]) + line(f"M{hook[0] + 166:.0f} {hook[1] + 170:.0f} l76 0", 12, YELLOW[1])
    swing = 9 * math.sin(6 * math.pi * part(q, .5, .8)) * (1 - part(q, .5, .8)) if not held else 0
    coat = line("M0 0 L0 34 M-78 72 L0 34 L78 72", 13, WOOD[1])
    coat += line("M-74 92 L-124 300", 62, NAVY[1]) + line("M74 92 L124 300", 62, NAVY[1])
    coat += fill("M-34 48 L34 48 C70 54 104 70 104 100 L112 400 L-112 400 L-104 100 C-104 70 -70 54 -34 48 Z", NAVY[0]) + fill("M-34 48 L0 130 L34 48 Z", "#F6D9A8") + line("M0 130 L0 396", 7, NAVY[1])
    coat += "".join(oval(22, v, 9, 9, YELLOW[0]) for v in (190, 260, 330))
    return s + (body if not held else "") + group(coat, f"translate({x:.0f} {y:.0f}) rotate({swing:.1f})") + (body if held else "")


def fill_up(q):
    """An empty bottle under the tap: the water comes up to the very top."""
    t = part(q, .1, .66) - part(q, .96, 1)
    top, foot = 344, 836
    y = foot - 14 - (foot - 14 - top - 26) * t
    s = room(CREAM, 730) + shade(500, 846, 190, "#D9BC6C")
    s += box(560, 154, 420, 62, 22, STONE[1]) + line("M640 186 C530 170 500 196 500 246", 66, STONE[0]) + box(456, 238, 88, 28, 10, STONE[1]) + box(690, 122, 40, 54, 12, "#7D8B95") + box(644, 104, 132, 32, 16, RED[0])
    if .06 < q < .67:
        s += box(480, 260, 40, y - 260 + 30, 18, WATER)
    glass = f"M424 {top} L576 {top} L576 {top + 40} C576 {top + 84} 660 {top + 90} 660 {top + 160} L660 {foot - 34} C660 {foot - 10} 646 {foot} 624 {foot} L376 {foot} C354 {foot} 340 {foot - 10} 340 {foot - 34} L340 {top + 160} C340 {top + 90} 424 {top + 84} 424 {top + 40} Z"
    s += fill(glass, "#FFFFFF", 'fill-opacity=".7"')
    if t > .01:
        s += f'<clipPath id="bottle"><path d="{glass}"/></clipPath><g clip-path="url(#bottle)">' + box(330, round(y), 340, 700, 0, WATER) + box(330, round(y), 340, 16, 0, "#9CD0F5") + "</g>"
    s += f'<path d="{glass}" fill="none" stroke="#9DB6C2" stroke-width="14"/>' + box(408, top - 16, 184, 30, 12, NAVY[0]) + line(f"M374 {top + 190} L374 {foot - 80}", 14, "#FFFFFF")
    if .64 < q < .94:
        k = part(q, .64, .8)
        s += "".join(oval(500 + a * (90 + 50 * k), top - 40 - 70 * math.sin(math.pi * k) + 90 * k, 15, 19, WATER) for a in (-1.3, 1.3, -.7, .7)) if k < 1 else ""
    return s


def go_up(q):
    """A boy walks up the stairs, from the bottom to the top."""
    boy = Person(BROWN, BLACK, "short", RED, NAVY, size=.68, big_head=1.2, shoe="#F4EFE4")
    n, w, h = 5, 150, 72
    s = room(SAND, 1000)
    base = 868
    for k in range(n):
        x, y = 160 + k * w, base - h * (k + 1)
        s += box(x, y, 960 - x, h + 4, 0, WOOD[0] if k % 2 else "#DDA868") + box(x - 10, y, 970 - x, 14, 4, WOOD[1])
    s += box(0, base, 960, 100, 0, WOOD[1])
    t = part(q, .04, .76)
    k = t * (n - 1)
    i, u = int(k), k - int(k)
    lift = i + ease(part(u, .1, .8))
    x = 96 + w * k + 6
    y = base - 16 - h * lift - 300 * .68
    a = math.sin(math.pi * k)
    c = abs(math.sin(math.pi * u)) if 0 < t < 1 else 0
    near, far = (1, 0) if i % 2 == 0 else (0, 1)
    q2 = dict(x=x, y=y, lean=8 * (c > 0) + 2, ua=-24 * a, la=-24 * a + 24, ua2=24 * a, la2=24 * a + 24, th=8 + 56 * c * near - 14 * c * far, sh=2 - 24 * c * near - 22 * c * far,
              th2=-2 + 56 * c * far - 14 * c * near, sh2=-2 - 24 * c * far - 22 * c * near)
    s += line(f"M150 {base - h - 200} L{150 + w * (n - 1)} {base - h * n - 200}", 20, "#A9692F")
    s += "".join(line(f"M{180 + w * j} {base - h * (j + 1) - 214} L{180 + w * j} {base - h * (j + 1)}", 10, "#C99B5C") for j in range(n))
    return s + boy.draw(q2) if q < .95 else s


def turn_up(q):
    """The sound grows: the bars rise, and the loudspeaker beats harder."""
    t = part(q, .08, .7) - part(q, .95, 1)
    beat = abs(math.sin(8 * math.pi * q))
    s = room(PEACH, 780) + shade(490, 846, 440, "#D9A06C")
    s += box(60, 330, 300, 510, 30, NAVY[1]) + oval(210, 430, 52, 52, STONE[1]) + oval(210, 430, 24, 24, INK)
    r = 104 + 16 * beat * t
    s += oval(210, 650, 122, 122, STONE[1]) + oval(210, 650, round(r), round(r), INK) + oval(210, 650, round(r * .42), round(r * .42), STONE[0])
    for k in range(6):
        high = 96 + 96 * k
        on = go(t * 6 - k, 0, 1)
        x = 424 + k * 86
        c = (GREEN[0], GREEN[0], YELLOW[0], YELLOW[0], ORANGE[0], RED[0])[k]
        s += box(x, 840 - high, 62, high, 14, "#F3C592")
        if on > .05:
            s += box(x, round(840 - high * on), 62, round(high * on), 14, c)
    return s


def look_up(q):
    """A finger runs down the list, line by line, and stops at the right one, which lights up."""
    rows, gap, y0 = 6, 104, 214
    goal = 4
    t = part(q, .08, .62) - part(q, .95, 1)
    at = goal * t
    found = q > .62 and q < .95
    s = box(0, 0, 960, 960, 0, SAND[1]) + box(120, 96, 640, 800, 18, "#C49C62") + box(104, 80, 640, 800, 18, PAPER)
    colours = (GREEN[0], RED[0], NAVY[0], PURPLE[0], ORANGE[0], GREEN[1])
    for k in range(rows):
        y = y0 + gap * k
        if found and k == goal:
            s += box(124, y - 46, 600, 92, 20, YELLOW[0])
        s += oval(182, y, 27, 27, colours[k]) + box(236, y - 11, 190 + (k * 67) % 130, 22, 11, INK if found and k == goal else RULE)
        s += box(580, y - 11, 110, 22, 11, INK if found and k == goal else RULE)
    y = y0 + gap * at
    tap = 14 * math.sin(math.pi * part(q, .62, .7))
    return s + group(pointer(WHEAT, GREEN), f"translate({470 - tap:.0f} {y + 26:.0f}) scale(-.92 .92) rotate(24)")


def climb(k, x, y):
    """One moment on a ladder, seen from behind; k counts rungs, y is the height of the hips."""
    a = (1 - math.cos(math.pi * k)) / 2
    return dict(x=x, y=y, ua=112 + 50 * a, la=196 - 12 * a, ua2=162 - 50 * a, la2=184 + 12 * a, th=12 + 40 * (1 - a), sh=-4 - 24 * (1 - a), th2=12 + 40 * a, sh2=-4 - 24 * a)


def keep_up(q):
    """Two climb side by side. She goes up a rung, he comes level; she goes up again, he comes level again."""
    lead = Person(DARK, BLACK, "bun", RED, NAVY, view="front", size=.72, big_head=1.12, shoe="#F4EFE4", sleeve="long")
    mate = Person(FAIR, BLACK, "short", GREEN, NAVY, view="front", legs="shorts", size=.72, big_head=1.12, shoe="#F4EFE4")
    s = room(PEACH, 810) + shade(480, 852, 360, "#D9A06C")
    for x in (270, 690):
        s += line(f"M{x - 80} 856 L{x - 80} 40 M{x + 80} 856 L{x + 80} 40", 24, WOOD[1]) + "".join(line(f"M{x - 80} {v} L{x + 80} {v}", 20, WOOD[0]) for v in range(104, 850, 84))
    k = 3 * part(q, .02, .80) if q < .96 else 0
    i, u = int(k), k - int(k)
    first, second = i + go(u, .08, .5), i + go(u, .3, .74)
    if first - second < .06:                                                # level: a line from head to head
        s += "".join(oval(v, round(406 - 84 * second), 12, 12, NAVY[0]) for v in range(400, 570, 40))
    return s + lead.draw(climb(first, 270, 646 - 84 * first), face="back") + mate.draw(climb(second, 690, 646 - 84 * second), face="back")


def catch_up(q):
    """An uphill road. She is far ahead; he runs, the gap closes, and they go on side by side."""
    girl = Person(WHEAT, BLACK, "braid", PURPLE, WHITE, size=.76, big_head=1.16, shoe="#5C3420")
    boy = Person(BROWN, BLACK, "short", RED, NAVY, size=.76, big_head=1.16, shoe="#F4EFE4")
    slope = lambda x: 870 - .3 * x
    s = box(0, 0, 960, 960, 0, SAND[0]) + fill(f"M0 {slope(0):.0f} L960 {slope(960):.0f} L960 960 L0 960 Z", "#A9C793") + line(f"M-20 {slope(-20):.0f} L980 {slope(980):.0f}", 70, SAND[1])
    if q > .96:
        q = 0
    t, after = part(q, .04, .6), part(q, .6, .94)
    x1 = 570 + 130 * q / .96
    x2 = 70 + 484 * t + 48 * after
    level = go(q, .56, .68)
    s += girl.draw(walk(2 * q + .1, x1, slope(x1) - 222, 20, 20))
    run = walk(4 * t + .1 + .75 * after, x2, slope(x2) - 200, 44 - 22 * level, 50 - 28 * level)
    run["lean"] = 18 - 14 * level
    if t < 1:
        s += "".join(line(f"M{x2 - 120 - 30 * j:.0f} {slope(x2) - 330 + 90 * j:.0f} l-70 21", 13, PAPER) for j in range(3))
    return s + boy.draw(run)


def give_up(q):
    """He pushes at the rock, and pushes; it does not move; he stops and raises his hands."""
    s = room(CREAM, 780) + shade(660, 850, 280, "#D9BC6C")
    rock = fill("M420 844 C380 700 440 520 560 420 C660 340 820 350 900 470 C960 560 990 760 960 844 Z", STONE[1]) + fill("M480 700 C500 560 590 450 690 420 C640 520 600 600 590 720 C560 760 480 780 480 700 Z", STONE[0])
    s += rock + line("M740 520 L800 600 L770 680", 12, "#7D8B95")
    if q < .46 or q > .96:
        man = Person(DARK, BLACK, "short", ORANGE, NAVY, extra="moustache", size=1.0, shoe="#F4EFE4")
        k = abs(math.sin(math.pi * q / .23))
        body = man.draw(dict(x=212 + 16 * k, y=FEET - 270, lean=22 + 14 * k, head=-10, ua=70, la=80, ua2=76, la2=78, th=22, sh=-22, th2=-12 - 6 * k, sh2=-32 - 8 * k))
        drops = "".join(oval(180 - 26 * j, 190 + 46 * j - 26 * k, 10, 15, WATER) for j in range(2))
        return s + shade(200, 852, 170, "#D9BC6C") + body + drops
    man = Person(DARK, BLACK, "short", ORANGE, NAVY, extra="moustache", view="front", size=.95, shoe="#F4EFE4")
    t = go(q, .46, .62)
    shake = 9 * math.sin(6 * math.pi * part(q, .62, .92))
    body = man.draw(stand(man, 214, ua=30 + 76 * t, la=10 + 160 * t, head=shake, th=6))
    mouth = group(sad(man), f"rotate({shake:.1f} {man.at['head'][0]:.0f} {man.at['head'][1]:.0f})")
    hx, hy = man.at["hand"]
    flag = line(f"M{hx:.0f} {hy + 40:.0f} L{hx + 16:.0f} {hy - 150:.0f}", 13, WOOD[1])
    f = 14 * math.sin(4 * math.pi * part(q, .5, 1))
    flag += group(fill(f"M0 0 C46 {-24 + f:.0f} 96 {30 - f:.0f} 156 {4 + f:.0f} L150 {98 + f:.0f} C96 {118 - f:.0f} 46 {74 + f:.0f} -6 96 Z", PAPER), f"translate({hx + 14:.0f} {hy - 150:.0f})")
    return s + shade(214, 852, 150, "#D9BC6C") + (flag if t > .5 else "") + body + mouth


TILES = tiles((
    ("get up", get_up, .80), ("pick up", pick_up, .74), ("put up", put_up, .84),
    ("set up", set_up, .82), ("hang up", hang_up, .86), ("fill up", fill_up, .82),
    ("go up", go_up, .65), ("turn up", turn_up, .78), ("look up", look_up, .76),
    ("keep up", keep_up, .56), ("catch up", catch_up, .52), ("give up", give_up, .80)))

if __name__ == "__main__":
    grid.save_stills("up", TILES, HERE)
