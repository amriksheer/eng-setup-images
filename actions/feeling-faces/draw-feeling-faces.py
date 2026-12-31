#!/usr/bin/env python3
"""Draws the sixteen "Feeling faces" and saves each as a 960 x 960 WebP with no words.

One boy in every tile, so that only the feeling changes. Kept to feelings that a face alone can tell apart.
Run: python3 draw-feeling-faces.py        the grid GIF: python3 ../build-grid-gif.py feeling-faces
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Feeling faces"
COLS = 4
COLOURS = 110

SKIN = WHEAT
BLUSH = "#E27D6A"


def face(back, x=480, y=500, z=3.0, a=0, skin=SKIN, over="", front="", **f):
    """The same boy: a, x and y move the head only; over is drawn on the face, front on the picture."""
    s = box(0, 0, 960, 960, 0, back) + at(bust(SKIN, GREEN), 480, 500, 3.0)
    return s + at(turn(big_front(skin, BLACK, "short", **f) + over, a, 0, 80), x, y, z) + front


def hand(x, y, a=0, z=1.0, fingers=4, flip=False):
    """The back of a loose hand with its fingers up, and its forearm."""
    s = line("M0 60 L30 620", 100, SKIN[0]) + line("M14 330 L40 700", 146, GREEN[1], BUTT) + fill("M-66 -20 C-70 60 -50 100 0 104 C56 100 72 50 66 -20 Z", SKIN[0])
    s += "".join(line(f"M{-48 + 32 * k} -10 L{-54 + 36 * k} {-86 - 14 * (k in (1, 2))}", 33, SKIN[0]) for k in range(fingers)) + "".join(line(f"M{-32 + 32 * k} -20 L{-35 + 35 * k} -66", 4, SKIN[1]) for k in range(3))
    return at(group(s, "scale(-1 1)") if flip else s, x, y, z, a)


def happy(p, m):
    return face(LEMON, y=500 - 14 * m, a=5 * sin(p), brow=5, cheeks=BLUSH, mouth=lips("grin", 1), eyes=(1, 1) if p < .7 else (0, 0), shut="up")


def sad(p, m):
    s = face("#C3D4E6", y=512 + 6 * m, a=5, brow=2, angry=-1.7, eyes=(.8, .8), look=(0, 5), mouth=lips("frown", 1.25))
    t = min(1, p / .8)
    return s + drop(378 - 14 * t, 540 + 330 * t * t, .9 if p < .8 else 0, "#4F9FD8")


def angry(p, m):
    j = 5 * sin(p, 4)
    red = (("#D98A5C", "#B9683F"))
    s = face("#F4B6A6", x=480 + j, a=-2, skin=red, brow=-7, angry=1.9, eyes=(.85, .85), mouth=mouth("teeth"))
    for k in (-1, 1):
        t = p * 2 % 1
        for i, r in enumerate((30, 40, 26)):
            s += oval(480 + k * (250 + 110 * t + 34 * i), 500 - 60 * t - 24 * i, r * (1 - .4 * t), r * (1 - .4 * t), PALE)
    return s


def surprised(p, m):
    t = key(p, (0, 0), (.15, 0), (.26, 1), (.85, 1), (1, 0))
    s = face("#CFE8EE", y=510 - 30 * t, brow=2 + 16 * t, eyes=(1 + .45 * t,) * 2, mouth=lips("open", .2 + .75 * t) if t > .1 else lips("flat"))
    return s + (rays(480, 480, 330, 330 + 80 * t, (200, 225, 250, 290, 315, 340), 22, PALE) if t > .5 else "")


def scared(p, m):
    j = 7 * sin(p, 8)
    pale = ("#D9B48E", "#B08A66")
    s = face("#B9B4D6", x=480 + j, y=520, skin=pale, brow=10, angry=-1.5, eyes=(1.4, 1.4), mouth=mouth("wavy"), over=oval(-28, 0, 5, 5, INK) + oval(28, 0, 5, 5, INK))
    s = s.replace('rx="7.5"', 'rx="4.5"')
    for k in (-1, 1):
        s += hand(480 + k * 190 + j, 720, -k * 14, .92, flip=k > 0)
    return s + drop(300, 330 + 40 * (p * 2 % 1), .8, WATER) + drop(668, 310 + 40 * (p * 2 % 1), .8, WATER)


def disgusted(p, m):
    t = key(p, (0, 0), (.2, 0), (.4, 1), (.85, 1), (1, 0))
    green = ("#B9A25E", "#8F7A3E")
    return face("#D5E3B0", x=480 - 26 * t, a=-9 * t, skin=green, turn=-10 * t, brow=-3, angry=1.0, eyes=(.42, .3), look=(5, 2), mouth=mouth("tongue", 1.0 * t + .3), over=line("M-10 14 q6 -8 12 0 M-12 24 q6 -8 12 0", 4, green[1]))


def sleepy(p, m):
    t = key(p, (0, 0), (.62, 1), (.72, 1), (.8, 0), (1, 0))
    return face("#C9C6E6", y=500 + 40 * t, a=12 * t, eyes=(1, 1) if t < .82 else (0, 0), look=(0, 4), over=lids(.45 + .5 * t, SKIN) if t < .82 else "", mouth=lips("open", .55) if t > .6 else lips("flat"), brow=4 * (1 - t) - 2)


def bored(p, m):
    lx = -7 if p < .5 else 7
    s = face(STONE[0], x=470, y=540, a=-13, eyes=(1, 1), look=(lx, 2), brow=-3, over=lids(.42, SKIN), mouth=line("M-20 52 L16 46", 7, LIP))
    fist_ = line("M250 1000 L300 780", 100, SKIN[0]) + line("M236 1060 L282 860", 150, GREEN[1], BUTT) + fill("M250 660 C270 610 370 620 384 690 C390 770 360 810 310 806 C250 800 236 730 250 660 Z", SKIN[0]) + line("M286 660 L280 700 M318 654 L314 700 M350 662 L346 704", 5, SKIN[1])
    tap = 26 * abs(sin(p, 2))
    return s + fist_ + box(560, 860, 420, 60, 0, WOOD[0]) + "".join(line(f"M{820 + 42 * k} 880 Q{800 + 42 * k} {820 - tap * (k % 2 == int(p * 8) % 2):.0f} {760 + 42 * k} {846 - tap * (k % 2 == int(p * 8) % 2):.0f}", 40, SKIN[0]) for k in range(4))


def confused(p, m):
    s = face(LILAC, a=11, x=470, brow=0, eyes=(1.05, .8), look=(6 * sin(p), -6), mouth=line("M-22 52 q10 -12 20 -4 t24 -6", 7, LIP), over="")
    s = s.replace("M-43 -24.0 Q-29 -31.0 -15 -24.0", "M-44 -34 Q-29 -48 -14 -36").replace("M43 -24.0 Q29 -31.0 15 -24.0", "M43 -20 Q29 -22 14 -14")
    curl = "M-40 40 C-90 -20 -40 -70 10 -50 C60 -30 50 30 6 26 C-30 20 -20 -20 10 -16"
    return s + at(line(curl, 15, PURPLE[0]), 780, 250, 1.1, 360 * p) + at(line(curl, 13, NAVY[0]), 170, 300, .8, -360 * p)


def shy(p, m):
    t = m
    s = face(PINK, y=530, a=10, brow=3, eyes=(.8, .8), look=(-7, 6 - 9 * t), cheeks=BLUSH, mouth=lips("smile", .55))
    d = 14 * t
    for k in (-1, 1):
        s += line(f"M{480 + k * 330} 1000 L{480 + k * 120} 850", 100, SKIN[0]) + oval(480 + k * (104 + d), 830, 56, 50, SKIN[0]) + line(f"M{480 + k * (90 + d):.0f} 810 L{480 + k * (22 + d):.0f} 790", 34, SKIN[0])
    return s


def embarrassed(p, m):
    t = key(p, (0, 0), (.3, 1), (.85, 1), (1, 0))
    c = tuple("#%02x%02x%02x" % tuple(round(int(a[i:i + 2], 16) + (int(b[i:i + 2], 16) - int(a[i:i + 2], 16)) * t) for i in (1, 3, 5)) for a, b in zip(SKIN, ("#D9654F", "#B0483A")))
    s = face("#FBE3C9", y=520, a=-6, skin=c, brow=4, angry=-1.2, eyes=(1, 1), look=(8, 3), mouth=mouth("teeth") if t > .4 else lips("flat"))
    return s + hand(330 - 160 * (1 - t), 480 + 240 * (1 - t), 26, 1.0) + drop(690, 380 + 90 * p, .9, WATER)


def worried(p, m):
    s = face("#D9DCE3", x=480 + 5 * sin(p), brow=3, angry=-1.8, eyes=(1, 1), look=(8 * sin(p), 1), mouth=mouth("wavy"), over=line("M-14 -48 q14 -7 28 0 M-10 -40 q10 -5 20 0", 4, SKIN[1]))
    s += line("M690 1010 L590 760", 100, SKIN[0]) + line("M716 1070 L640 880", 146, GREEN[1], BUTT) + oval(586, 744, 66, 58, SKIN[0])
    b = 6 * abs(sin(p, 3))
    return s + "".join(line(f"M{570 + 26 * k} 730 Q{530 + 26 * k} {680 - b:.0f} {504 + 24 * k} {680 - b + 6 * k:.0f}", 32, SKIN[0]) for k in range(3)) + drop(276, 400 + 60 * p, .9, WATER)


def excited(p, m):
    j = abs(sin(p))
    s = face("#FBD98A", y=540 - 50 * j, brow=9, eyes=(1.15, 1.15), cheeks=BLUSH, mouth=lips("grin", 1.35))
    s += "".join(at(fill("M0 -10 L3 -3 L10 0 L3 3 L0 10 L-3 3 L-10 0 L-3 -3 Z", PALE), 480 + k * 84 + 8, 536 - 50 * j, 1) for k in (-1, 1))
    for k in (-1, 1):
        s += line(f"M{480 + k * 400} 1000 L{480 + k * 350} {640 - 60 * j:.0f}", 96, SKIN[0]) + line(f"M{480 + k * 410} 1040 L{480 + k * 372} {800 - 40 * j:.0f}", 142, GREEN[1], BUTT) + fill(f"M{480 + k * 350 - 62} {600 - 60 * j:.0f} q0 -70 62 -70 q62 0 62 70 q0 70 -62 74 q-62 -4 -62 -74 Z", SKIN[0]) + "".join(line(f"M{480 + k * 350 - 30 + 30 * i} {548 - 60 * j:.0f} l0 44", 5, SKIN[1]) for i in range(3))
    for i, (x, y) in enumerate(((150, 260), (300, 170), (680, 170), (820, 260))):
        s += star(x, y, .7 + .5 * abs(sin(p + i / 4)), RED[0] if i % 2 else PALE)
    return s


def in_love(p, m):
    z = 1 + .16 * abs(sin(p, 2))
    s = face("#F9CBD2", y=505, a=6 * sin(p), brow=8, eyes=(1, 1), cheeks=BLUSH, mouth=lips("grin", .75), over=box(-46, -16, 92, 32, 0, SKIN[0]) + heart(-28, 6, .5 * z) + heart(28, 6, .5 * z))
    for i, (x, r) in enumerate(((180, 1.0), (790, 1.3), (250, .7), (720, .8))):
        t = (p + i * .27) % 1
        s += heart(x + 20 * sin(t), 640 - 480 * t, r * min(1, 4 * t, 4 * (1 - t)))
    return s


def suspicious(p, m):
    lx = key(p, (0, -8), (.35, -8), (.5, 8), (.85, 8), (1, -8))
    s = face("#CBBFA6", a=3, turn=lx * .8, brow=-7, angry=.9, eyes=(.45, .45), look=(lx, 0), mouth=line("M-16 50 L20 44", 7, LIP))
    return s


def in_pain(p, m):
    j = abs(sin(p, 2))
    s = face("#F2C48F", y=520, a=-7 + 3 * j, brow=-5, angry=1.4, eyes=(0, 0), shut="tight", mouth=mouth("teeth"), over=line("M-10 -48 L-6 -34 M10 -48 L6 -34", 5, SKIN[1]))
    b = "M0 -60 L26 -10 L4 -10 L22 50 L-24 -2 L0 -2 L-16 -60 Z"
    for x, y, a in ((190, 280, -40), (770, 280, 40), (480, 128, 0)):
        s += at(fill(b, RED[0]), x, y, .9 + .7 * j, a)
    return s + drop(300, 560 + 60 * p, .8, "#4F9FD8")


TILES = [
    ("happy", happy, ALL, 1, .3), ("sad", sad, ALL, 1 / 3, .45), ("angry", angry, ALL, 2 / 3, .1), ("scared", scared, ALL, 1 / 3, .1),
    ("surprised", surprised, ALL, 1 / 3, .6), ("disgusted", disgusted, ALL, 1 / 3, .6), ("in love", in_love, ALL, 1 / 3, .3), ("in pain", in_pain, ALL, 2 / 3, .12),
    ("sleepy", sleepy, ALL, 1 / 3, .5), ("bored", bored, ALL, 1 / 3, .2), ("excited", excited, ALL, 1, .25), ("worried", worried, ALL, 1 / 3, .2),
    ("shy", shy, ALL, 1 / 3, .1), ("embarrassed", embarrassed, ALL, 1 / 3, .6), ("confused", confused, ALL, 1 / 3, .25), ("suspicious", suspicious, ALL, 1 / 3, .1),
]

if __name__ == "__main__":
    save("feeling-faces", TILES)
