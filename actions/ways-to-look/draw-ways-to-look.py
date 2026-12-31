#!/usr/bin/env python3
"""Draws the sixteen "Ways to look" and saves each as a 960 x 960 WebP with no words.

The same girl looks in every tile, so only the way she looks changes: how wide her eyes are, how long, how near and at what.
Sixteen tiles, 4 x 4. Left out: "notice" (the same picture as spot), "examine" (inspect), "see" (every tile) and "view".
Run: python3 draw-ways-to-look.py        the grid GIF: python3 ../build-grid-gif.py ways-to-look
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "Ways to look"
COLS = 4
COLOURS = 80

A, B, C, D = (SKY, "#A3C6DC"), (MINT, "#9CCBA6"), (CREAM, "#E3C98F"), (LILAC, "#BFA9D3")
SIGHT = "#E0641E"                                                           # the line of sight


def face(x, y, z, tilt=0, over="", **f):
    """Her face from the front, large."""
    f.setdefault("mouth", lips("flat"))
    return big(FAIR, YELLOW, x, y, z, tilt, style="plaits", over=over, extra="earring", **f)


def side(x, y, z, a=0, **f):
    return aside(FAIR, YELLOW, x, y, z, a, style="braid", extra="earring", **f)


def sight(x0, y0, x1, y1, w=15, gap=34):
    return way(f"M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}", SIGHT, w, gap)


def look(p, m):
    t = key(p, (0, 0), (.14, 0), (.3, 1), (.86, 1), (1, 0))
    s = box(0, 0, 960, 960, 0, A[0]) + side(300, 520, 2.6, 14 - 26 * t, mouth="smile" if t > .5 else "shut", brow=5 * t)
    s += line("M640 960 C700 760 640 560 980 420", 30, WOOD[1]) + line("M760 560 L700 440", 16, WOOD[1]) + oval(690, 430, 34, 20, GREEN[0]) + oval(900, 470, 40, 24, GREEN[0])
    s += group(oval(0, 0, 60, 46, RED[0]) + oval(50, -34, 32, 30, RED[0]) + fill("M78 -40 L112 -30 L78 -20 Z", YELLOW[0]) + oval(58, -40, 6, 7, INK) + fill("M-50 0 L-120 20 L-112 -14 Z", RED[1]) + oval(-10, 4, 34, 22, RED[1]) + line("M-6 44 L-6 62 M14 44 L14 62", 7, INK), "translate(800 420) scale(-1 1)")
    return s + (sight(480, 462, 664, 402) if t > .8 else "")


def watch(p, m):
    """A match on the screen; her eyes and her head go with the ball."""
    s = box(0, 0, 960, 960, 0, D[0]) + box(420, 150, 560, 400, 24, INK) + box(446, 176, 534, 348, 6, GRASS) + line("M713 176 L713 524", 7, PALE) + ring(713, 350, 64, 7, PALE)
    k = abs(2 * p - 1)
    x, y = 510 + 390 * k, 440 - 130 * abs(sin(p, 1.5))
    s += "".join(line(f"M{x + 60 * j:.0f} 400 l0 56 m0 0 l-20 48 m20 -48 l20 48", 14, (RED, NAVY)[j > 0][0]) + oval(x + 60 * j, 380, 17, 17, FAIR[0]) for j in (-1, 1)) + oval(x, y, 24, 24, PALE) + oval(x, y, 9, 9, INK)
    s += side(230, 610, 2.2, -8 - 6 * k, mouth="smile", brow=3)
    return s + sight(400, 540 - 6 * k, 455, 512)


def stare(p, m):
    """Her eyes are wide open and do not move; the clock does, and a fly walks by."""
    s = box(0, 0, 960, 960, 0, C[0]) + clock(790, 260, 104, 60 + 30 * p, 360 * p, NAVY[0])
    s += face(420, 500, 3.3, eyes=(1.55, 1.55), brow=9, mouth=lips("flat"))
    a = 2 * math.pi * p
    fx, fy = 420 + 330 * math.cos(a), 250 + 120 * math.sin(2 * a)
    return s + at(at(oval(0, 0, 9, 17, PALE), -9, -14, 1, -40) + at(oval(0, 0, 9, 17, PALE), 9, -14, 1, 40) + oval(0, 0, 13, 10, INK) + oval(13, 2, 7, 7, INK), fx, fy, 1.5)


def glance(p, m):
    """She types; for one moment her eyes go to the clock, and then back."""
    t = key(p, (0, 0), (.38, 0), (.44, 1), (.62, 1), (.68, 0), (1, 0))
    s = room(B, 1000) + clock(800, 250, 110, 120, 350 + 20 * p, RED[0])
    k = 8 * sin(p, 6) * (1 - t)
    s += who(FAIR, BLACK, "plaits", YELLOW, (300, 800 + k, 170, 780), (510, 800 - k, 640, 780), x=400, y=400, z=1.95, sleeve="short", look=(8 * t, 6 - 14 * t), turn=5 * t, eyes=(1.1, 1.1), extra="earring", mouth=lips("flat"))
    s += fill("M190 850 L610 850 L660 960 L140 960 Z", STEEL2) + box(180, 826, 440, 34, 10, SLATE)
    if t > .6:
        s += sight(520, 372, 680, 300) + line("M640 150 l-34 -26 M690 120 l-22 -40", 12, SIGHT)
    return s


def peep(p, m):
    """One eye and some fingers come round the edge of the door, and go away again."""
    t = key(p, (0, 0), (.24, 1), (.8, 1), (1, 0))
    s = box(0, 0, 960, 960, 0, "#4B4358")
    x = 90 + 300 * t
    s += '<clipPath id="pp"><rect x="440" y="0" width="520" height="960"/></clipPath><g clip-path="url(#pp)">' + box(440, 0, 520, 960, 0, "#6A5F7C") + face(x + 120, 470, 3.1, 10 * t, eyes=(1.3, 1.3), look=(-8, 0), brow=8, mouth=lips("smile", .7)) + "</g>"
    s += box(0, 0, 440, 960, 0, D[0]) + box(400, 0, 60, 960, 0, PALE) + box(60, 180, 280, 300, 10, D[1]) + box(60, 560, 280, 420, 10, D[1]) + oval(350, 560, 24, 28, YELLOW[0])
    # the door hides half of her face
    if t > .4:
        s += "".join(line(f"M476 {680 + 46 * k} L424 {684 + 46 * k}", 40, FAIR[0]) + oval(420, 684 + 46 * k, 11, 13, NAIL[FAIR]) for k in range(4))
    return s


def peer(p, m):
    """It is dark behind the glass: she puts her hands round her eyes, comes close and narrows them."""
    t = key(p, (0, 0), (.3, 1), (.85, 1), (1, 0))
    s = box(0, 0, 960, 960, 0, "#33475B") + '<clipPath id="pr"><rect x="150" y="120" width="660" height="720"/></clipPath><g clip-path="url(#pr)">' + box(150, 120, 660, 720, 0, "#7F9DB8")
    z = 2.5 + .7 * t
    s += face(480, 540 - 10 * t, z, 5 * sin(p, 2) * t, eyes=(1 - .45 * t,) * 2, look=(7 * sin(p, 2) * t, 2), brow=-4 * t, angry=.25 * t, mouth=lips("flat"))
    for g in (-1, 1):
        s += line(f"M{480 + g * 420} 980 L{480 + g * (330 - 40 * t):.0f} {620 - 90 * t:.0f}", 96, FAIR[0]) + line(f"M{480 + g * (330 - 40 * t):.0f} {640 - 90 * t:.0f} L{480 + g * (236 - 30 * t):.0f} {400 - 10 * t:.0f}", 72, FAIR[0]) + "".join(line(f"M{480 + g * (246 - 30 * t + 22 * j):.0f} {420 - 10 * t:.0f} L{480 + g * (190 - 30 * t + 26 * j):.0f} {316 + 12 * j:.0f}", 40, FAIR[0]) for j in range(3))
    s += line("M200 420 L420 160 M240 480 L500 170", 14, "#C9DCEA", 'stroke-opacity=".5"') + "</g>"
    return s + box(120, 90, 720, 40, 6, WOOD[0]) + box(120, 820, 720, 50, 6, WOOD[0]) + box(120, 90, 40, 760, 6, WOOD[0]) + box(800, 90, 40, 760, 6, WOOD[0])


def glare(p, m):
    """Angry eyes that do not leave the boy who broke the pot; he grows small."""
    k = 3 * sin(p, 6)
    s = room(("#F6C9BD", "#D99A8A"), 760)
    s += side(270, 470, 2.7, 10 + k * .3, eyes=.62, brow=-7, mouth="shut")
    x, y, z = 270, 470, 2.7
    s += at(line("M14 -40 L62 -17", 11, INK), x, y, z, 10 + k * .3)
    b = Person(WHEAT, BLACK, "short", NAVY, STONE, view="front", size=.6, big_head=1.3, shoe=INK)
    body = b.draw(stand(b, dict(ua=8, la=-14, ua2=8, la2=-14, th=3), 830, 780), mouth="smile")
    hx, hy = b.at["head"]
    s += body + oval(hx, hy + 38, 22, 11, WHEAT[0]) + line(f"M{hx - 14} {hy + 42} Q{hx} {hy + 30} {hx + 14} {hy + 42}", 6, LIP)
    s += fill("M640 850 L650 800 L690 806 L700 850 Z", ORANGE[0]) + fill("M600 850 L622 818 L642 850 Z", ORANGE[1]) + fill("M900 850 L880 806 L930 820 Z", ORANGE[0])
    return s + line(f"M480 {470 + k:.0f} L{hx - 90:.0f} {hy + 4:.0f}", 16, RED[1], 'stroke-dasharray="40 24"') + tip(hx - 62, hy + 6, 4, RED[1])


def gaze(p, m):
    """Night: she looks up at the moon for a long, long time, and dreams."""
    s = box(0, 0, 960, 960, 0, "#3A4A78") + oval(730, 270, 150, 150, "#4C5E90") + oval(730, 270, 104, 104, "#FCEBB8") + oval(700, 250, 20, 16, "#EFD58F") + oval(760, 300, 26, 20, "#EFD58F")
    for k, (x, y) in enumerate(((120, 160), (420, 130), (520, 300), (880, 480), (640, 470), (260, 240))):
        z = .5 + .3 * abs(sin(p + k * .17, 2))
        s += star(x, y, z, "#FCEBB8")
    s += side(290, 590, 2.5, -26 - 2 * m, mouth="smile", brow=6, eyes=1.1)
    return s + heart(560, 560 - 60 * p, .5 * min(1, 4 * p, 4 * (1 - p)), "#F2A9B0")


def squint(p, m):
    """The sun is in her eyes: they close to two thin lines and her nose wrinkles."""
    t = key(p, (0, 0), (.2, 1), (.85, 1), (1, 0))
    s = box(0, 0, 960, 960, 0, "#FDE9A9" if t > .5 else A[0])
    s += "".join(at(line(f"M0 -{170 + 12 * m:.0f} L0 -{240 + 24 * m:.0f}", 26, YELLOW[0]), 800, 190, 1, 30 * k) for k in range(12)) + oval(800, 190, 140, 140, YELLOW[0])
    e = 1 - .68 * t
    lines = line("M-54 6 L-44 2 M-54 -6 L-44 -4 M54 6 L44 2 M54 -6 L44 -4 M-8 4 L-3 8 M8 4 L3 8", 4, FAIR[1]) if t > .5 else ""
    return s + face(400, 540, 3.2, -6 * t, over=lines, eyes=(e, e), brow=-5 * t, angry=.2 * t, mouth=lips("flat"), cheeks="#EBA085" if t > .5 else "")


def scan(p, m):
    """A hand over her eyes; they go along the whole line of the hills, from one end to the other."""
    k = -math.cos(2 * math.pi * p)
    s = box(0, 0, 960, 960, 0, A[0]) + fill("M0 330 C160 200 300 210 420 300 C520 180 700 190 800 290 C860 250 920 250 960 280 L960 960 L0 960 Z", "#9CC7A0") + box(0, 380, 960, 580, 0, GRASS)
    x = 480 + 380 * k
    s += fill(f"M{430 + 20 * k:.0f} 560 L{x - 90:.0f} 200 L{x + 90:.0f} 200 L{530 + 20 * k:.0f} 560 Z", "#FFF6D8", 'fill-opacity=".6"')
    s += who(FAIR, BLACK, "plaits", YELLOW, None, (560, 470, 790, 640), x=480, y=590, z=1.9, sleeve="short", look=(9 * k, -4), turn=9 * k, eyes=(.9, .9), extra="earring", mouth=lips("flat"), palms=0, over=line("M610 486 L400 470", 52, FAIR[0]) + line("M590 520 L560 500", 40, FAIR[0]))
    return s + way("M130 140 L830 140", SIGHT, 16, 36) + tip(90, 140, 180, SIGHT) + tip(870, 140, 0, SIGHT)


def spot(p, m):
    """Among the leaves something is there; now she has it, and her finger shows where."""
    t = key(p, (0, 0), (.36, 0), (.46, 1), (.93, 1), (1, 0))
    s = box(0, 0, 960, 960, 0, B[0]) + oval(690, 330, 260, 220, GREEN[0]) + oval(560, 240, 150, 130, GREEN[1]) + oval(830, 250, 150, 130, "#5DB37F") + oval(600, 440, 140, 110, "#5DB37F") + box(660, 520, 60, 440, 10, WOOD[1])
    s += at(oval(-30, 0, 26, 30, "#7DB356") + oval(30, 0, 26, 30, "#7DB356") + oval(0, 26, 58, 40, "#7DB356") + oval(-30, -2, 13, 15, PALE) + oval(30, -2, 13, 15, PALE) + oval(-30, 0, 7, 8, INK) + oval(30, 0, 7, 8, INK) + line("M-26 34 Q0 50 26 34", 6, INK), 760, 360, 1.1)
    if t > .3:
        s += ring(760, 372, 104, 18, RED[0])
    ex = 8 * sin(p, 4) if p < .36 else 9
    s += who(FAIR, BLACK, "plaits", YELLOW, None, (470, 640, 420, 800) if t > .3 else None, x=250, y=520, z=1.75, sleeve="short", look=(ex, -5), turn=6 * t, eyes=(1.1 + .3 * t,) * 2, brow=8 * t, extra="earring", mouth=lips("grin", .9) if t > .5 else lips("flat"), over=line("M470 640 L556 560", 28, FAIR[0]) if t > .3 else "")
    return s


def search(p, m):
    """In the dark with a torch: here, there, under the bed, for the one thing that is not there."""
    k = sin(p)
    s = box(0, 0, 960, 960, 0, "#3B3F55") + box(0, 780, 960, 180, 0, "#2E3144")
    dim = box(560, 420, 360, 380, 12, "#565B78") + "".join(box(584, 446 + 118 * j, 312, 98, 6, "#474B66") + oval(740, 495 + 118 * j, 14, 14, "#8D93B5") for j in range(3)) + box(430, 120, 300, 20, 4, "#565B78") + "".join(box(450 + 62 * j, 40 + 10 * (j % 2), 44, 80, 4, "#6A7092") for j in range(4))
    s += dim
    tx, ty = 690 + 120 * math.cos(2 * math.pi * p), 470 + 230 * k
    hx, hy = 420, 560
    s += fill(f"M{hx + 40} {hy - 14} L{tx - 40:.0f} {ty - 130:.0f} L{tx + 40:.0f} {ty + 130:.0f} L{hx + 40} {hy + 14} Z", "#FCEBB8", 'fill-opacity=".45"') + oval(tx, ty, 140, 140, "#FCEBB8", 'fill-opacity=".55"')
    ang = math.degrees(math.atan2(ty - hy, tx - hx))
    s += side(170, 480, 2.0, 6 + ang * .4, mouth="shut", brow=4)
    s += line(f"M150 860 L250 800 L{hx - 30} {hy + 14}", 60, FAIR[0]) + line("M150 860 L240 806", 86, YELLOW[1]) + at(box(-60, -20, 90, 40, 8, RED[0]) + fill("M24 -20 L60 -34 L60 34 L24 20 Z", RED[1]), hx, hy, 1.1, ang) + oval(hx - 34, hy + 8, 38, 34, FAIR[0])
    return s + at(line("M-20 -34 q4 -30 30 -30 q34 0 30 32 q-4 20 -28 30 l0 22", 15, "#FCEBB8") + oval(12, 48, 10, 10, "#FCEBB8"), 330, 210, 1.3)


def browse(p, m):
    """Along the shelf of the bookshop, no hurry: a finger goes over the backs of the books, one is pulled out a little."""
    t = key(p, (0, 0), (.5, 1), (1, 0))
    cs = (NAVY, YELLOW, GREEN, RED, PURPLE, ORANGE)
    s = box(0, 0, 960, 960, 0, C[0])
    for r, y in enumerate((330, 640)):
        for k in range(14):
            h = 190 + 30 * ((k * 5 + r) % 3)
            c = cs[(k * 5 + r * 2) % 6]
            x = 10 + 68 * k
            out = 26 if r == 0 and abs(x - (300 + 420 * t)) < 34 and .4 < p < .6 else 0
            s += box(x, y - h + out, 60, h, 6, c[0]) + box(x, y - h + 26 + out, 60, 12, 0, c[1])
        s += box(0, y, 960, 30, 0, WOOD[1])
    s += box(0, 670, 960, 300, 0, "#7A4526")
    x = 210 + 420 * t
    g = Person(FAIR, BLACK, "plaits", YELLOW, RED, view="front", sleeve="short", hem=.5, shoe=INK, size=1.3, big_head=1.12)
    body = g.draw(dict(x=x, y=920, head=10 * sin(p), ua=10, la=6), face="back", arms=False)
    hx, hy = 300 + 420 * t, 290
    sx, sy = g.at["shoulder"]
    s += "".join(line(f"M{x + k_ * 60:.0f} 640 C{x + k_ * 92:.0f} 690 {x + k_ * 92:.0f} 720 {x + k_ * 84:.0f} 760", 30, BLACK[0]) + oval(x + k_ * 84, 768, 17, 15, RED[0]) for k_ in (-1, 1))
    s += body + g.arm("2") + line(f"M{sx:.0f} {sy:.0f} L{sx + 80:.0f} {sy - 130:.0f} L{hx:.0f} {hy + 40:.0f}", 50, FAIR[0]) + line(f"M{sx:.0f} {sy:.0f} L{sx + 50:.0f} {sy - 80:.0f}", 74, YELLOW[1]) + line(f"M{hx:.0f} {hy + 30:.0f} L{hx + 8:.0f} {hy - 40:.0f}", 26, FAIR[0])
    return s


def inspect(p, m):
    """The apple goes round under the glass, and behind the glass her eye is huge: there is the hole."""
    s = box(0, 0, 960, 960, 0, D[0])
    s += face(400, 420, 3.0, 4, eyes=(.8, 1), look=(5, 9), brow=2, angry=.8, mouth=lips("flat"))
    gx, gy = 500 + 10 * sin(p), 430
    s += line(f"M{gx + 100:.0f} {gy + 110} L{gx + 250:.0f} {gy + 300}", 40, WOOD[1]) + oval(gx, gy, 158, 158, SLATE) + oval(gx, gy, 136, 136, FAIR[0]) + oval(gx, gy + 8, 108, 76, PALE) + oval(gx + 22, gy + 32, 54, 54, "#6B4526") + oval(gx + 22, gy + 32, 28, 28, INK) + oval(gx + 2, gy + 12, 13, 13, PALE) + line(f"M{gx - 100:.0f} {gy - 88} Q{gx:.0f} {gy - 128} {gx + 100:.0f} {gy - 84}", 18, INK) + line(f"M{gx - 104:.0f} {gy - 30} Q{gx - 80:.0f} {gy - 100} {gx - 10:.0f} {gy - 108}", 10, PALE, 'stroke-opacity=".7"')
    s += line(f"M{gx + 220:.0f} {gy + 250} L900 960", 96, FAIR[0]) + oval(gx + 226, gy + 256, 62, 58, FAIR[0])
    a = 10 * sin(p)
    s += apple(330, 770, 1.05, RED, a) + at(oval(0, 0, 22, 20, INK) + line("M0 0 q20 -40 40 -20 q14 10 10 26", 18, "#A9CF5A"), 356 + 1.4 * a, 770, 1, a)
    return s + line("M60 960 L190 850", 90, FAIR[0]) + "".join(line(f"M170 {830 + 30 * k} L240 {806 + 34 * k}", 36, FAIR[0]) for k in range(3))


def skim(p, m):
    """Her eyes run down the page, a word here and a word there, and the page is turned."""
    t = min(1, p / .7)
    s = box(0, 0, 960, 960, 0, A[0]) + face(480, 300, 2.3, 0, eyes=(.9, .9), look=(7 * sin(p, 5), 3 + 7 * t), mouth=lips("flat"))
    s += fill("M480 520 C400 470 220 460 100 490 L60 940 C200 910 400 920 480 960 Z", PALE) + fill("M480 520 C560 470 740 460 860 490 L900 940 C760 910 560 920 480 960 Z", "#F4EFE4") + line("M480 520 L480 960", 8, STONE[1])
    for k in range(6):
        y = 560 + 58 * k
        s += line(f"M140 {y} L430 {y + 14}", 12, STONE[0]) + line(f"M530 {y + 14} L820 {y}", 12, STONE[0])
    pts = [(560, 540), (800, 600), (550, 670), (810, 740), (550, 810), (790, 860)]
    n = t * (len(pts) - 1)
    i = min(int(n), len(pts) - 2)
    x, y = (pts[i][j] + (pts[i + 1][j] - pts[i][j]) * (n - i) for j in (0, 1))
    s += line("M" + " L".join(f"{a} {b}" for a, b in pts[:i + 1]) + f" L{x:.0f} {y:.0f}", 20, SIGHT) + oval(x, y, 24, 24, SIGHT)
    if p > .74:
        u = math.cos(math.pi * (p - .74) / .26)
        s += fill(f"M480 520 L{480 + 390 * u:.0f} {480 - 60 * (1 - u * u):.0f} L{480 + 420 * u:.0f} {930 - 60 * (1 - u * u):.0f} L480 960 Z", PALE) + line(f"M480 520 L{480 + 390 * u:.0f} {480 - 60 * (1 - u * u):.0f} L{480 + 420 * u:.0f} {930 - 60 * (1 - u * u):.0f}", 6, STONE[1])
    return s


def observe(p, m):
    """Still and quiet with her field glasses: she watches the nest, and writes down what she sees."""
    s = box(0, 0, 960, 960, 0, B[0]) + line("M560 330 C700 300 820 330 980 300", 34, WOOD[1]) + oval(900, 240, 90, 50, GREEN[0]) + oval(620, 270, 60, 30, GREEN[1])
    s += fill("M660 250 Q760 340 860 250 L840 310 Q760 350 680 310 Z", "#8A5226")
    o = 1 if p * 4 % 1 < .5 else .2
    for k in range(3):
        x = 700 + 60 * k
        s += oval(x, 238, 26, 26, YELLOW[0]) + fill(f"M{x - 12} 222 L{x} {222 - 26 * o:.0f} L{x + 12} 222 Z", ORANGE[0]) + oval(x - 10, 236, 4, 5, INK) + oval(x + 10, 236, 4, 5, INK)
    s += side(250, 540, 2.5, -14, mouth="shut", eyes=0)
    s += at(box(-20, -62, 120, 66, 14, SLATE) + box(96, -72, 60, 86, 14, INK) + box(-44, -54, 30, 50, 10, INK), 372, 500, 1.1, -22)
    s += line("M120 960 L330 800 L420 560", 72, FAIR[0]) + line("M120 960 L300 820", 100, YELLOW[1]) + oval(424, 540, 48, 44, FAIR[0])
    s += at(box(-120, -90, 240, 180, 8, PALE) + box(-120, -90, 240, 30, 8, RED[0]) + line("M-90 -30 L80 -30 M-90 0 L60 0", 9, STONE[1]) + line(f"M-90 34 L{-90 + 150 * (p * 2 % 1):.0f} 34", 9, INK), 700, 780, 1.1, -4)
    px = 600 + 165 * (p * 2 % 1)
    s += line(f"M{px:.0f} 812 L{px + 60:.0f} 720", 14, YELLOW[1])
    return s + sight(560, 420, 650, 340)


TILES = [
    ("look", look, ALL, 1 / 3, .5), ("watch", watch, ALL, 1 / 3, .8), ("stare", stare, ALL, 1 / 3, .1), ("glance", glance, ALL, 1 / 3, .52),
    ("gaze", gaze, ALL, 1 / 3, .4), ("glare", glare, ALL, 1 / 3, .04), ("squint", squint, ALL, 1 / 3, .5), ("peep", peep, ALL, 1 / 3, .5),
    ("peer", peer, ALL, 1 / 3, .5), ("scan", scan, ALL, 1 / 3, .4), ("spot", spot, ALL, 1 / 3, .7), ("search", search, ALL, 1 / 3, .9),
    ("browse", browse, ALL, 1 / 3, .5), ("skim", skim, ALL, 1 / 3, .6), ("inspect", inspect, ALL, 1 / 3, .1), ("observe", observe, ALL, 1 / 3, .3),
]

if __name__ == "__main__":
    save("ways-to-look", TILES)
