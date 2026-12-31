#!/usr/bin/env python3
"""Draws the twenty "Direction words" and saves each as a 960 x 960 WebP with no words.

As in "Which way?", whatever moves leaves a trail of blue dots, so a still shows the way too.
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


def around(p, m):
    s = box(0, 0, 960, 960, 0, GRASS) + oval(480, 484, 400, 372, KERB) + oval(480, 484, 386, 358, ROAD) + oval(480, 484, 176, 164, KERB) + oval(480, 484, 164, 152, GRASS2) + trees((480, 470))
    s += "".join(oval(480 + x, 484 + y, 16, 16, c) for x, y, c in ((-100, 30, RED[0]), (-70, 84, YELLOW[0]), (90, 60, RED[0]), (102, -30, YELLOW[0]), (-90, -60, YELLOW[0]), (40, 104, RED[0])))
    way = lambda t: (480 - 280 * math.cos(2 * math.pi * t), 484 - 262 * math.sin(2 * math.pi * t))
    t = p
    x, y = way(t)
    trail = "".join(oval(*(round(v) for v in way(t - .08 - .055 * k)), 17 - k, 17 - k, TRAIL) for k in range(1, 10))
    return s + trail + at(car_top(YELLOW), x, y, .8, heading(lambda q: way(q), t) if .02 < t < .98 else 0)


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


def lift(p, up):
    """A lift in its shaft, with the doors open so its passenger is seen."""
    t = going(p)
    s = box(0, 0, 960, 960, 0, WALL) + box(270, 0, 420, 960, 0, SHADE) + "".join(box(0, y, 270, 26, 0, FLOOR) + box(690, y, 270, 26, 0, FLOOR) for y in (300, 600, 890))
    s += box(300, 0, 360, 960, 0, "#5F9A8E")
    way = (lambda q: (480, 760 - 420 * q)) if up else (lambda q: (480, 340 + 420 * q))
    x, y = way(t)
    s += line(f"M480 0 L480 {y - 170:.0f}", 12, STONE[1])
    s += box(312, y - 176, 336, 330, 14, STONE[0]) + box(338, y - 150, 284, 280, 6, "#F6EBD2")
    who = walker(1, .43)
    body = who.draw(stand(who, dict(ua=8, la=16), y + 116, 480))
    k = -1 if up else 1
    ax = 835
    s += body + line(f"M{ax} {480 - k * 120} L{ax} {480 + k * 120}", 34, TRAIL) + line(f"M{ax - 62} {480 + k * 62} L{ax} {480 + k * 126} L{ax + 62} {480 + k * 62}", 34, TRAIL)
    return s


def up(p, m):
    return lift(p, True)


def down(p, m):
    return lift(p, False)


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


def across(p, m):
    s = box(0, 0, 960, 960, 0, WALL) + box(0, 470, 960, 490, 0, FLOOR)
    s += fill("M250 470 L710 470 L830 960 L130 960 Z", ROAD) + line("M250 470 L130 960 M710 470 L830 960", 18, KERB)
    for k in range(5):                                                         # a zebra crossing
        a, b = 236 + 104 * k, 292 + 104 * k
        s += fill(f"M{a} 700 L{b} 700 L{b + (b - 480) * .1:.0f} 850 L{a + (a - 480) * .1:.0f} 850 Z", PALE)
    s += box(60, 250, 20, 260, 6, STONE[1]) + box(28, 150, 84, 190, 20, INK) + oval(70, 200, 26, 26, "#6E1F27") + oval(70, 290, 28, 28, "#4CC47A")
    who = walker(2, .86)
    body, x, t = walk_to(who, p, 110, 850, 780, .04, .86, 3)
    return s + "".join(oval(k, 802, 16, 16, TRAIL) for k in range(60, int(x) - 50, 74)) + body


def through(p, m):
    s = box(0, 0, 960, 960, 0, "#CDE9F1") + box(0, 740, 960, 220, 0, GRASS)
    x = -330 + 1800 * p
    rail = box(0, 736, 960, 16, 0, KERB)
    train = box(-250, -190, 330, 170, 20, NAVY[0]) + box(-600, -190, 330, 170, 20, NAVY[0]) + fill("M100 -20 L100 -190 L190 -190 C260 -180 300 -100 300 -20 Z", RED[0]) + box(-280, -60, 420, 20, 0, YELLOW[0]) + box(-600, -60, 330, 20, 0, YELLOW[0])
    train += "".join(box(k, -160, 60, 60, 10, "#E9F5F9") for k in (-570, -490, -410, -330, -220, -140, -60, 10, 130)) + "".join(oval(k, -14, 26, 26, INK) for k in (-560, -470, -390, -310, -210, -130, 0, 60, 150, 240)) + box(80, -130, 26, 60, 0, INK)
    s += rail + shift(train, x, 740)
    s += fill("M220 752 C230 420 330 250 480 250 C640 250 730 420 750 752 Z", "#86A66A") + fill("M300 480 C340 330 420 290 480 288 C400 340 360 420 340 560 Z", "#9CBC7E")
    for k in (218, 752):                                                       # the two mouths of the tunnel
        s += box(k - 26, 500, 52, 256, 20, WOOD[1])
    s += "".join(oval(k, 812, 16, 16, TRAIL) for k in range(60, 960, 74) if k < x - 20)
    return s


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


def clockwise(p, m):
    s = box(0, 0, 960, 960, 0, WALL) + oval(480, 484, 250, 250, NAVY[0]) + oval(480, 484, 218, 218, PALE)
    s += "".join(turn(line("M480 296 L480 326" if k % 3 else "M480 292 L480 340", 12 if k % 3 else 18, INK), 30 * k, 480, 484) for k in range(12))
    s += line("M480 484 L390 432", 22, INK) + turn(line("M480 484 L480 320", 16, RED[0]), 360 * p, 480, 484) + oval(480, 484, 20, 20, RED[0])
    arc = ""
    for k in range(3):
        a0 = 360 * p + 120 * k
        pts = [(480 + 318 * math.sin(math.radians(a0 + j * 8)), 484 - 318 * math.cos(math.radians(a0 + j * 8))) for j in range(10)]
        arc += line(path(*pts), 26, TRAIL)
        ex, ey = pts[-1]
        arc += at(fill("M0 -52 L62 0 L0 52 Z", TRAIL), ex, ey, 1, a0 + 72)
    return s + arc


TILES = [
    ("left", left, ALL, 1 / 3, .72), ("right", right, ALL, 1 / 3, .72), ("straight on", straight_on, ALL, 1 / 3, .7), ("around", around, ALL, 1 / 3, .6),
    ("up", up, ALL, 1 / 3, .5), ("down", down, ALL, 1 / 3, .5), ("upstairs", upstairs, ALL, 1 / 3, .5), ("downstairs", downstairs, ALL, 1 / 3, .5),
    ("forward", forward, ALL, 1 / 3, .74), ("backward", backward, ALL, 1 / 3, .6), ("sideways", sideways, ALL, 1 / 3, .6), ("clockwise", clockwise, ALL, 1 / 3, .1),
    ("uphill", uphill, ALL, 1 / 3, .6), ("downhill", downhill, ALL, 1 / 3, .6), ("inside", inside, ALL, 1 / 3, .75), ("outside", outside, ALL, 1 / 3, .75),
    ("across", across, ALL, 1 / 3, .5), ("through", through, ALL, 1 / 3, .52), ("past", past, ALL, 1 / 3, .75), ("away", away, ALL, 1 / 3, .5),
]

if __name__ == "__main__":
    save("direction-words", TILES)
