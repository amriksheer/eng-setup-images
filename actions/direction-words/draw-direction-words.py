#!/usr/bin/env python3
"""Draws the sixteen "Direction words" and saves each as a 960 x 960 WebP with no words.

Around, up, down, across and through are small words: "Which way?" has them. As there, whatever moves leaves a trail of blue dots, so a still shows the way too.
Run: python3 draw-direction-words.py        the grid GIF: python3 ../build-grid-gif.py direction-words
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Direction words"
COLS = 4
COLOURS = 72

WALL, FLOOR, SHADE, TRAIL = "#D6EEE9", "#A9D6CC", "#86BDB1", "#3F7FD0"
GRASS, GRASS2, ROAD, KERB = "#BFDDA3", "#A3C984", "#A9B0B8", "#8F979F"
PLACE = (WALL, FLOOR)


def going(p, start=.08, end=.8):
    """How far along its way the thing is: it waits, goes, and holds."""
    return ease((p - start) / (end - start))


def dots(way, t, gap=.09, back=.06, r=15):
    """The trail: dots every `gap` of the way, up to just behind the thing."""
    return "".join(oval(*(round(v) for v in way(k * gap)), r, r, TRAIL) for k in range(int(1 / gap) + 1) if k * gap < t - back)


def along(pts):
    """A way through points; gives the point at moment t, evenly by distance."""
    far = [0]
    for a, b in zip(pts, pts[1:]):
        far.append(far[-1] + math.dist(a, b))

    def way(t):
        want = min(1, max(0, t)) * far[-1]
        i = next((n for n in range(1, len(far)) if far[n] >= want), len(far) - 1)
        q = (want - far[i - 1]) / (far[i] - far[i - 1])
        return pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * q, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * q
    return way


def heading(way, t, d=.02):
    a, b = way(max(0, t - d)), way(min(1, t + d))
    return math.degrees(math.atan2(b[0] - a[0], a[1] - b[1]))


def car_top(c=RED):
    """A car from above, its nose up, on 0 0."""
    s = "".join(box(x, y, 26, 54, 10, INK) for x in (-80, 54) for y in (-86, 40))
    s += box(-68, -124, 136, 248, 46, c[0]) + fill("M-52 -52 Q0 -84 52 -52 L44 -16 L-44 -16 Z", "#DFF1F5") + fill("M-46 74 Q0 94 46 74 L40 50 L-40 50 Z", "#DFF1F5") + box(-46, -14, 92, 62, 12, c[1])
    return s + oval(-44, -112, 15, 11, YELLOW[0]) + oval(44, -112, 15, 11, YELLOW[0])


def roads(*parts):
    """A map from above; parts are road shapes as paths."""
    s = box(0, 0, 960, 960, 0, GRASS)
    s += "".join(line(d, 250, KERB, 'style="stroke-linecap:butt"') for d in parts) + "".join(line(d, 222, ROAD, 'style="stroke-linecap:butt"') for d in parts)
    return s


def dash(d):
    return line(d, 10, PALE, 'stroke-dasharray="44 40" style="stroke-linecap:butt"')


def trees(*pts):
    return "".join(oval(x, y, 66, 66, GREEN[1]) + oval(x - 8, y - 10, 50, 50, GREEN[0]) for x, y in pts)


def curve(a, corner, b, n=14):
    """A road corner: straight, a quarter turn, straight."""
    out = []
    p0 = (corner[0] + (0 if a[0] == corner[0] else 110 * (1 if a[0] > corner[0] else -1)), corner[1] + (0 if a[1] == corner[1] else 110 * (1 if a[1] > corner[1] else -1)))
    p2 = (corner[0] + (0 if b[0] == corner[0] else 110 * (1 if b[0] > corner[0] else -1)), corner[1] + (0 if b[1] == corner[1] else 110 * (1 if b[1] > corner[1] else -1)))
    for k in range(n + 1):
        t = k / n
        out.append(tuple((1 - t) ** 2 * p0[i] + 2 * t * (1 - t) * corner[i] + t * t * p2[i] for i in (0, 1)))
    return [a] + out + [b]


def corner(p, k):
    """The car turns left (k = -1) or right (k = 1) at a crossroads."""
    way = along(curve((480, 800), (480, 420), (480 + k * 330, 420)))
    t = going(p)
    s = roads("M480 960 L480 0", "M0 420 L960 420") + dash("M480 960 L480 560") + dash("M480 280 L480 0") + dash("M0 420 L350 420") + dash("M610 420 L960 420")
    s += trees((130, 700), (830, 700), (150, 180), (820, 170))
    x, y = way(t)
    return s + dots(way, t, .085, .13, 17) + at(car_top(), x, y, .95, heading(way, t))


def left(p, m):
    return corner(p, -1)


def right(p, m):
    return corner(p, 1)


def straight_on(p, m):
    way = along([(480, 800), (480, 190)])
    t = going(p)
    s = roads("M480 960 L480 0", "M0 490 L960 490") + dash("M480 960 L480 640") + dash("M480 340 L480 0") + dash("M0 490 L350 490") + dash("M610 490 L960 490")
    x, y = way(t)
    return s + trees((130, 760), (830, 760), (150, 200), (820, 200)) + dots(way, t, .11, .2, 17) + at(car_top(), x, y, .95)


def walker(kind=0, z=.86):
    return [Person(WHEAT, BLACK, "short", RED, NAVY, sleeve="short", shoe=INK, size=z, big_head=1.12),
            Person(BROWN, BLACK, "braid", PURPLE, WHITE, sleeve="short", hem=.5, shoe="#5C3420", size=z, big_head=1.08),
            Person(FAIR, BLACK, "turban", GREEN, STONE, sleeve="short", shoe=INK, size=z, extra="black beard"),
            Person(DARK, BLACK, "short", YELLOW, NAVY, sleeve="short", shoe=INK, size=z, big_head=1.12)][kind]


def walk_to(who, p, x0, x1, ground, start=.08, end=.8, steps=2, flipx=False, backward=False, stride=22):
    t = min(1, max(0, (p - start) / (end - start)))
    x = x0 + (x1 - x0) * t
    q = gait((-1 if backward else 1) * t * steps, stride if 0 < t < 1 else 4, 40, 20, 18, -8 if backward else 3)
    body = who.draw(stand(who, q, ground, 0))
    return group(body, f"translate({x:.0f} 0) scale({-1 if flipx else 1} 1)"), x, t


def forward(p, m):
    """One of a line of people steps out in front of it, towards us: the others stay, his place is empty, and the dots show the way he came."""
    s = box(0, 0, 960, 960, 0, WALL) + box(0, 470, 960, 490, 0, FLOOR)
    t = min(1, max(0, (p - .08) / .72))
    folk = [Person(FAIR, BLACK, "turban", GREEN, STONE, view="front", size=.56), Person(BROWN, BLACK, "plaits", PURPLE, WHITE, view="front", hem=.5, size=.56),
            Person(DARK, BLACK, "short", YELLOW, NAVY, view="front", size=.56), Person(FAIR, BLACK, "bun", ORANGE, STONE, view="front", hem=.5, size=.56)]
    for f, x in zip(folk, (90, 235, 525, 670)):
        s += f.draw(stand(f, dict(ua=10, la=4, th=2, sh=0), 570, x))
    x, y, z = 380 + 400 * t, 570 + 280 * t, .56 + .5 * t
    who = Person(WHEAT, BLACK, "short", RED, NAVY, view="front", size=z)
    k = math.sin(4 * math.pi * t)                                            # one knee up, then the other
    q = dict(ua=12, la=4, th=3 + 20 * max(0, k), sh=-20 * max(0, k), th2=3 + 20 * max(0, -k), sh2=-20 * max(0, -k))
    s += "".join(oval(round(380 + 400 * d), round(586 + 290 * d), round(12 + 10 * d), round(9 + 7 * d), TRAIL) for d in (0, .14, .28, .42, .56, .7) if d < t - .16)
    return s + who.draw(stand(who, q, y, x))


def backward(p, m):
    who = walker(0, .98)
    body, x, t = walk_to(who, p, 740, 200, 800, backward=True, steps=3, stride=16)
    s = room(PLACE, 790) + "".join(oval(k, 850, 17, 17, TRAIL) for k in range(800, int(x) + 50, -74))
    return s + shadow(x, 818, 110, SHADE) + body


def sideways(p, m):
    t = going(p)
    x = 210 + 540 * t
    s = box(0, 0, 960, 960, 0, "#F6E5BE") + box(0, 0, 960, 330, 0, "#8CC8E4") + line("M-10 330 Q120 300 240 330 T480 330 T720 330 T970 330", 22, PALE)
    s += "".join(oval(k, 740, 17, 17, TRAIL) for k in range(130, int(x) - 150, 74))
    w = 14 * math.sin(20 * t)
    crab = "".join(line(f"M{k * 110} {20 + 30 * i} L{k * (190 + (w if i % 2 else -w)):.0f} {10 + 46 * i} L{k * (214 + (w if i % 2 else -w)):.0f} {90 + 30 * i}", 22, RED[1]) for k in (-1, 1) for i in range(3))
    crab += "".join(line(f"M{k * 100} -30 L{k * 190} -90 L{k * 160} -150", 28, RED[1]) + fill(f"M{k * 160} -140 C{k * 80} -170 {k * 90} -260 {k * 160} -270 L{k * 158} -210 L{k * 214} -250 C{k * 230} -190 {k * 210} -150 {k * 160} -140 Z", RED[0]) for k in (-1, 1))
    crab += oval(0, 20, 150, 100, RED[0]) + "".join(line(f"M{k * 40} -60 L{k * 44} -110", 14, RED[1]) + oval(k * 44, -120, 26, 26, PALE) + oval(k * 44 + 6, -120, 11, 12, INK) for k in (-1, 1)) + line("M-40 50 Q0 78 40 50", 9, DEEP)
    return s + shadow(x, 660, 210, "#E0CB98", 24) + at(crab, x, 540, .92)


def stairs(p, up):
    who = walker(2 if up else 3, .58)
    s = box(0, 0, 960, 960, 0, WALL)
    n, w, h = 6, 124, 60
    steps = [(110 + w * k, 830 - h * k) for k in range(n)]
    d = f"M{steps[0][0]} 960 " + " ".join(f"L{x} {y} L{x + w} {y}" for x, y in steps) + " L960 530 L960 960 Z"
    s += box(0, 830, 960, 130, 0, FLOOR) + fill(d, WOOD[1]) + "".join(box(x - 8, y - 8, w + 16, 22, 6, WOOD[0]) for x, y in steps)
    k = min(n - .001, max(0, (p - .06) / .74 * n))
    i = int(k)
    if not up:
        i, k = n - 1 - int(k), k
    f = k - int(k)
    x, y = steps[i][0] + w / 2, steps[i][1]
    last = steps[i - 1] if up and i > 0 else steps[i + 1] if not up and i < n - 1 else steps[i]
    q = ease(min(1, f * 2.2))
    x0, y0 = last[0] + w / 2, last[1]
    bx, by = x0 + (x - x0) * q, y0 + (y - y0) * q - 16 * math.sin(math.pi * q)
    near = i % 2 == 0
    bent = math.sin(math.pi * q)
    a, b = ("", "2") if near else ("2", "")
    pose = {"lean": 8 if up else -3, "th" + a: 62 * bent, "sh" + a: -14 * bent, "th" + b: -4, "sh" + b: -12 * bent, "ua" + a: -24 * bent, "la" + a: -4, "ua" + b: 24 * bent, "la" + b: 44 * bent, "high": 296}
    body = who.draw(stand(who, pose, by - 22, 0))
    s += "".join(oval(xx + w / 2, yy - 34, 15, 15, TRAIL) for j, (xx, yy) in enumerate(steps) if (j < i if up else j > i))
    return s + group(body, f"translate({bx:.0f} 0) scale({1 if up else -1} 1)")


def upstairs(p, m):
    return stairs(p, True)


def downstairs(p, m):
    return stairs(p, False)


def car_side(c, a):
    s = fill("M-130 -60 C-110 -140 -70 -150 -20 -150 L40 -150 C90 -148 110 -100 130 -60 Z", c[1]) + fill("M-104 -62 C-90 -120 -60 -132 -20 -132 L-6 -132 L-6 -62 Z M12 -132 L38 -132 C76 -130 92 -96 104 -62 L12 -62 Z", "#E9F5F9")
    s += fill("M-210 20 C-214 -40 -190 -62 -130 -66 L130 -66 C180 -60 208 -36 210 20 L210 40 C210 54 200 58 190 58 L-190 58 C-204 58 -210 50 -210 40 Z", c[0]) + oval(190, -6, 15, 18, YELLOW[0])
    for x in (-118, 118):
        s += oval(x, 60, 50, 50, INK) + oval(x, 60, 28, 28, STONE[0]) + turn(line(f"M{x - 26} 60 L{x + 26} 60", 8, STONE[1]), a, x, 60)
    return s


def hill(p, up):
    t = going(p, .04, .84)
    s = box(0, 0, 960, 960, 0, "#CDE9F1") + cloud(230 if up else 730, 230, .9)
    land = "M-10 850 C260 830 420 700 560 560 C680 440 760 400 970 390 L970 970 L-10 970 Z"
    s += fill(land, GRASS2) + line("M-10 850 C260 830 420 700 560 560 C680 440 760 400 970 390", 30, KERB)
    pts = [(60, 846), (190, 820), (310, 764), (420, 684), (520, 598), (620, 502), (710, 444), (800, 412), (890, 398)]
    pts = pts[1:-1]
    if not up:
        pts = pts[::-1]
    way = along(pts)
    x, y = way(t)
    a = heading(way, t, .05) - 90
    s += "".join(oval(round(way(k * .1)[0]), round(way(k * .1)[1]) + 64, 16, 16, TRAIL) for k in range(11) if k * .1 < t - .12)
    if up:
        return s + group(at(car_side(RED, 900 * t), 0, -104 * .8, .8), f"translate({x:.0f} {y:.0f}) rotate({a:.1f})")
    return s + group(group(at(car_side(YELLOW, 900 * t), 0, -104 * .8, .8), "scale(-1 1)"), f"translate({x:.0f} {y:.0f}) rotate({a + 180:.1f})")


def uphill(p, m):
    return hill(p, True)


def downhill(p, m):
    return hill(p, False)


def house(p, into):
    s = box(0, 0, 960, 960, 0, "#CDE9F1") + box(0, 800, 960, 160, 0, GRASS2)
    s += fill("M400 330 L690 110 L980 330 Z", RED[1]) + box(440, 330, 540, 480, 0, "#F3C98B") + box(476, 366, 504, 434, 0, "#FFF1D2")
    s += box(620, 430, 150, 130, 6, "#8CC8E4") + line("M695 430 L695 560 M620 495 L770 495", 9, PALE) + box(790, 640, 160, 160, 14, NAVY[0]) + box(790, 700, 190, 100, 14, "#5B8DBD")
    s += box(440, 330, 36, 130, 0, "#D9A765") + box(0, 800, 960, 16, 0, "#8FB56E")
    if into:                                                                   # rain outside, dry inside
        for k in range(12):
            x, y = (k * 97) % 400, 100 + ((k * 173) % 700 + 700 * (p * 2 % 1)) % 700
            s += line(f"M{x} {y:.0f} l-10 44", 9, "#5FA9DC")
    else:
        s += oval(150, 220, 70, 70, YELLOW[0]) + "".join(turn(line("M150 118 L150 88", 14, YELLOW[0]), 45 * k, 150, 220) for k in range(8))
    who = walker(1 if into else 0, .82)
    body, x, t = walk_to(who, p, 110 if into else 670, 670 if into else 170, 800, flipx=not into)
    ks = range(60, int(x) - 60, 74) if into else range(730, int(x) + 60, -74)
    return s + "".join(oval(k, 846, 16, 16, TRAIL) for k in ks) + body + box(440, 330, 36, 130, 0, "#D9A765")


def inside(p, m):
    return house(p, True)


def outside(p, m):
    return house(p, False)


def past(p, m):
    s = box(0, 0, 960, 960, 0, WALL) + box(0, 760, 960, 200, 0, FLOOR)
    s += box(300, 280, 380, 480, 8, "#F3C98B") + box(340, 460, 150, 180, 6, "#E9F5F9") + box(530, 470, 110, 290, 6, WOOD[1]) + oval(550, 620, 9, 9, YELLOW[0])
    s += "".join(fill(f"M{280 + 60 * k} 320 h60 v70 a30 30 0 0 1 -60 0 Z", RED[0] if k % 2 else PALE) for k in range(7)) + box(270, 280, 440, 50, 10, WOOD[0])
    s += "".join(oval(368 + 46 * k, 612, 22, 22, (YELLOW[0], RED[0], GREEN[0])[k]) for k in range(3))
    who = walker(3, .86)
    body, x, t = walk_to(who, p, -80, 1040, 820, 0, 1, 4)
    return s + "".join(oval(k, 852, 16, 16, TRAIL) for k in range(30, int(x) - 50, 74)) + shadow(x, 834, 90, SHADE) + body


def away(p, m):
    t = going(p, .06, .86)
    s = box(0, 0, 960, 960, 0, "#CDE9F1") + box(0, 420, 960, 540, 0, GRASS) + fill("M440 420 L520 420 L860 960 L100 960 Z", ROAD)
    z = 1.15 * (1 - t) ** 1.6 + .1
    y = 436 + 330 * (z - .1) / 1.05
    for k in range(5):
        d = 1.1 * (1 - .19 * k) ** 1.6 + .1
        if d > z + .12:
            s += oval(480, 470 + 360 * (d - .1), 22 * d + 3, 15 * d + 2, TRAIL)
    bus = "".join(box(k, 110, 60, 60, 12, INK) for k in (-120, 60)) + box(-150, -170, 300, 310, 34, YELLOW[0]) + box(-120, -130, 240, 120, 16, "#E9F5F9") + box(-150, 60, 300, 26, 0, YELLOW[1]) + oval(-112, 40, 20, 16, RED[0]) + oval(112, 40, 20, 16, RED[0]) + box(-60, 90, 120, 30, 6, PALE)
    return s + at(bus, 480, y - 120 * z, z)


def clock(p, way, rim):
    """A clock whose red hand and arrows turn one way: 1 is clockwise, -1 is against it."""
    s = box(0, 0, 960, 960, 0, WALL) + oval(480, 484, 250, 250, rim) + oval(480, 484, 218, 218, PALE)
    s += "".join(turn(line("M480 296 L480 326" if k % 3 else "M480 292 L480 340", 12 if k % 3 else 18, INK), 30 * k, 480, 484) for k in range(12))
    s += line("M480 484 L390 432", 22, INK) + turn(line("M480 484 L480 320", 16, RED[0]), way * 360 * p, 480, 484) + oval(480, 484, 20, 20, RED[0])
    arc = ""
    for k in range(3):
        a0 = 360 * p + 120 * k
        pts = [(480 + way * 318 * math.sin(math.radians(a0 + j * 8)), 484 - 318 * math.cos(math.radians(a0 + j * 8))) for j in range(10)]
        ex, ey = pts[-1]
        arc += line(path(*pts), 26, TRAIL) + at(fill("M0 -52 L62 0 L0 52 Z", TRAIL), ex, ey, 1, a0 + 72 if way > 0 else 180 - a0 - 72)
    return s + arc


def clockwise(p, m):
    return clock(p, 1, NAVY[0])


def anticlockwise(p, m):
    return clock(p, -1, ORANGE[0])


TILES = [
    ("left", left, ALL, 1 / 3, .72), ("right", right, ALL, 1 / 3, .72), ("straight on", straight_on, ALL, 1 / 3, .7), ("sideways", sideways, ALL, 1 / 3, .6),
    ("forward", forward, ALL, 1 / 3, .74), ("backward", backward, ALL, 1 / 3, .6), ("upstairs", upstairs, ALL, 1 / 3, .5), ("downstairs", downstairs, ALL, 1 / 3, .5),
    ("clockwise", clockwise, ALL, 1 / 3, .1), ("anticlockwise", anticlockwise, ALL, 1 / 3, .1), ("uphill", uphill, ALL, 1 / 3, .6), ("downhill", downhill, ALL, 1 / 3, .6),
    ("inside", inside, ALL, 1 / 3, .75), ("outside", outside, ALL, 1 / 3, .75), ("past", past, ALL, 1 / 3, .75), ("away", away, ALL, 1 / 3, .5),
]

if __name__ == "__main__":
    save("direction-words", TILES)
