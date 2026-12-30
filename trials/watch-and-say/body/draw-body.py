#!/usr/bin/env python3
"""Draws the twelve "Body movements" and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-body.py        the grid GIF: python3 ../build-grid-gif.py body
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import (BLACK, BROWN, DARK, FAIR, GREEN, GREY, NAVY, ORANGE, PURPLE, RED, SILVER, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: E402
                     Person, box, fill, flip, group, line, oval, pose_at)

TITLE = "Body movements"
COLOURS = 72

# one family of blues
SKY, SEA, MIST, ICE = ("#BBDCF1", "#8DBFDF"), ("#A5D3DE", "#78B3C2"), ("#C9D8F2", "#9FB6DE"), ("#CDE8EC", "#9CCBD3")
FLOOR = 800


def room(c, floor=FLOOR):
    return box(0, 0, 960, 960, 0, c[0]) + box(0, floor, 960, 960 - floor, 0, c[1])


def shadow(x, y, w, c):
    return oval(x, y, w, 20, c)


def arrow(up, x, y, p):
    """A soft arrow beside the person, so sitting and standing cannot be mixed up."""
    d = -1 if up else 1
    return (line(f"M{x} {y - d * 90} L{x} {y + d * 70}", 26, "#FFFFFF") + line(f"M{x - 46} {y + d * 30} L{x} {y + d * 82} L{x + 46} {y + d * 30}", 26, "#FFFFFF"))


# ---------- the twelve; p runs 0..1 once per movement, m goes 0-1-0 ----------
def jump(p, m):
    girl = Person(WHEAT, BLACK, "plaits", WHITE, NAVY, view="front", legs="shorts", hem=.55, size=.82, big_head=1.2, shoe="#2B1B17")
    low = dict(x=480, y=606, ua=24, la=-10, th=30, sh=-24)
    up = dict(x=480, y=478, ua=140, la=160, th=30, sh=2)
    q = pose_at(p, (0, low), (.5, up), (1, low))
    s = room(SKY) + shadow(480, 846, 150 - 60 * m, "#6FA8CC")
    return s + girl.draw(q, mouth="open")


def crawl(p, m):
    baby = Person(FAIR, BLACK, "baby", YELLOW, YELLOW, legs="shorts", sleeve="short", size=.98, big_head=1.36, shoe=None, width=1.35)
    a = math.sin(2 * math.pi * p)
    s = room(MIST, 720)
    for k in range(-1, 6):
        x = k * 220 - 220 * p
        s += fill(f"M{x:.0f} 880 L{x + 110:.0f} 880 L{x + 170:.0f} 740 L{x + 60:.0f} 740 Z", "#B5C8EA")
    s += shadow(500, 822, 300, "#8AA3D0")
    q = dict(x=330, y=640 - 8 * abs(a), lean=82, head=-62, ua=26 * a, la=10 + 14 * a, ua2=-26 * a, la2=10 - 14 * a, th=22 * -a, sh=-86, th2=22 * a, sh2=-86, ft=90, ft2=90)
    return s + baby.draw(q)


def stretch(p, m):
    man = Person(BROWN, BLACK, "short", ORANGE, NAVY, view="front", extra="moustache", shoe="#2B1B17", width=1.12, size=.94, arms=1.3)
    a = 17 * math.sin(2 * math.pi * p)
    q = dict(x=480, y=536, lean=a, ua=160 - a, la=190 - a, ua2=160 + a, la2=190 + a, th=10, sh=4)
    return room(ICE) + shadow(480, 846, 160, "#7DB4BE") + man.draw(q)


def bend(p, m):
    man = Person(WHEAT, SILVER, "bald", WHITE, STONE, extra="glasses moustache", hem=.5, sleeve="long", shoe="#8A5636", width=1.15)
    up = dict(footx=470, footy=812, lean=0, ua=4, la=10, th=0, sh=0)
    low = dict(footx=470, footy=812, lean=112, head=20, ua=10, la=4, th=12, sh=12)
    return room(SEA) + shadow(490, 846, 170, "#5F9CAC") + man.draw(pose_at(p, (0, up), (.45, low), (.6, low), (1, up)))


def kneel(p, m):
    woman = Person(DARK, BLACK, "braid", RED, WHITE, extra="earring", hem=.5, sleeve="long", scarf=YELLOW[0], shoe="#D9921E")
    up = dict(footx=560, footy=812, lean=0, ua=6, la=14, th=4, sh=0, th2=-4, sh2=-4, ft2=0)
    low = dict(footx=560, footy=812, lean=6, ua=50, la=70, ua2=44, la2=70, th=86, sh=0, th2=2, sh2=-86, ft2=120)
    return room(MIST) + shadow(470, 846, 220, "#8AA3D0") + woman.draw(pose_at(p, (0, up), (.45, low), (.7, low), (1, up)))


def chair(x, c, c2):
    s = line(f"M{x - 96} 640 L{x - 108} 836", 22, c2) + line(f"M{x + 84} 640 L{x + 92} 836", 22, c2)
    s += line(f"M{x - 104} 420 L{x - 92} 640", 30, c) + box(x - 114, 622, 220, 34, 16, c)
    return s


def sit(p, m):
    man = Person(FAIR, BLACK, "short", GREEN, NAVY, extra="", sleeve="short", shoe="#2B1B17")
    up = dict(footx=540, footy=812, lean=2, ua=4, la=14, th=2, sh=2)
    mid = dict(footx=540, footy=812, lean=34, ua=40, la=60, th=62, sh=-6)
    down = dict(footx=540, footy=812, lean=0, ua=26, la=74, th=88, sh=0)
    q = pose_at(p, (0, up), (.1, up), (.35, mid), (.55, down), (.88, down), (1, up))
    return room(SKY) + shadow(450, 850, 240, "#6FA8CC") + chair(390, RED[0], RED[1]) + arrow(False, 800, 330, p) + man.draw(q)


def stand_up(p, m):
    old = Person(BROWN, GREY, "bun", PURPLE, PURPLE, extra="earring bindi", legs="saree", scarf=YELLOW[0], shoe="#5C3420")
    down = dict(footx=540, footy=812, lean=6, ua=20, la=70, th=88, sh=0)
    mid = dict(footx=540, footy=812, lean=40, ua=24, la=40, th=60, sh=-8)
    up = dict(footx=540, footy=812, lean=2, ua=6, la=16, th=2, sh=2)
    q = pose_at(p, (0, down), (.12, down), (.35, mid), (.6, up), (.88, up), (1, down))
    s = shadow(450, 850, 240, "#5F9CAC") + line("M282 640 L282 836 M476 640 L476 836", 26, WOOD[1]) + box(262, 616, 236, 40, 12, WOOD[0])
    s += line("M276 430 L276 620", 26, WOOD[1]) + box(258, 400, 36, 130, 14, WOOD[0])
    return room(SEA) + flip(s + old.draw(q)) + arrow(True, 160, 330, p)


def lie_down(p, m):
    boy = Person(DARK, BLACK, "short", ORANGE, WHITE, sleeve="long", size=.92, big_head=1.12, shoe=None)
    sit_ = dict(x=430, y=560, lean=-4, ua=20, la=50, th=88, sh=90, ft=-70)
    low = dict(x=430, y=560, lean=-88, head=40, ua=66, la=100, th=88, sh=90, ft=-70)
    q = pose_at(p, (0, sit_), (.1, sit_), (.5, low), (.86, low), (1, sit_))
    s = room(ICE, 760)
    s += line("M90 620 L90 850 M870 620 L870 850", 34, WOOD[1]) + box(60, 610, 840, 60, 20, WOOD[0]) + box(70, 572, 820, 52, 24, "#FFFFFF")
    s += line("M70 440 L70 640", 34, WOOD[1]) + box(100, 512, 190, 76, 34, NAVY[0])
    return s + boy.draw(q, asleep=.4 < p < .92)


def lean(p, m):
    teen = Person(WHEAT, BLACK, "short", RED, NAVY, sleeve="long", extra="", shoe="#F4EFE4", width=.9)
    up = dict(footx=470, footy=812, lean=0, ua=26, la=112, ua2=30, la2=100, th=0, sh=0, th2=2, sh2=0, ft2=0)
    low = dict(footx=470, footy=812, lean=-17, head=8, ua=16, la=104, ua2=20, la2=92, th=17, sh=17, th2=66, sh2=-34, ft2=20)
    s = room(MIST) + box(0, 0, 296, 960, 0, "#9FB6DE") + box(278, 0, 18, 960, 0, "#8AA3D0")
    return s + shadow(450, 846, 170, "#8AA3D0") + teen.draw(pose_at(p, (0, up), (.4, low), (.75, low), (1, up)))


def squat(p, m):
    woman = Person(BROWN, BLACK, "bun", YELLOW, BLACK, sleeve="short", shoe="#F4EFE4")
    up = dict(footx=440, footy=812, lean=2, ua=60, la=80, th=2, sh=0)
    low = dict(footx=440, footy=812, lean=38, head=-20, ua=86, la=88, th=104, sh=-28)
    return room(SKY) + shadow(460, 846, 190, "#6FA8CC") + woman.draw(pose_at(p, (0, up), (.45, low), (.6, low), (1, up)))


def climb(p, m):
    man = Person(DARK, BLACK, "short", WHITE, GREEN, view="front", sleeve="short", shoe=DARK[0])
    a = math.sin(2 * math.pi * p)
    s = room(ICE, 1000)
    s += line("M330 -20 L330 980 M630 -20 L630 980", 32, WOOD[1])
    for k in range(-1, 9):
        s += line(f"M330 {k * 130 + 130 * p:.0f} L630 {k * 130 + 130 * p:.0f}", 26, WOOD[0])
    q = dict(x=480, y=530 - 10 * abs(a), lean=3 * a, ua=128 + 18 * a, la=172 + 6 * a, ua2=128 - 18 * a, la2=172 - 6 * a,
             th=52 - 34 * a, sh=-26 + 28 * a, th2=52 + 34 * a, sh2=-26 - 28 * a)
    return s + man.draw(q, face="back")


def reach(p, m):
    girl = Person(FAIR, BLACK, "braid", PURPLE, WHITE, sleeve="short", hem=.6, extra="", size=.86, big_head=1.12, shoe="#2B1B17", arms=1.12)
    low = dict(footx=420, footy=816, lean=0, ua=120, la=140, ua2=0, la2=8, th=0, sh=0, ft=0)
    up = dict(footx=430, footy=786, lean=8, head=-22, ua=150, la=150, ua2=-14, la2=0, th=2, sh=0, ft=34)
    s = room(SEA) + shadow(440, 846, 130, "#5F9CAC")
    s += box(530, 296, 450, 30, 6, WOOD[0]) + line("M900 326 L900 400", 22, WOOD[1])
    s += box(566, 186, 96, 110, 20, "#FFFFFF") + box(566, 214, 96, 60, 0, ORANGE[0]) + box(574, 164, 80, 30, 10, RED[0])
    s += box(740, 196, 84, 100, 18, "#FFFFFF") + box(740, 226, 84, 48, 0, GREEN[0]) + box(746, 174, 72, 30, 10, NAVY[1])
    return s + girl.draw(pose_at(p, (0, low), (.4, up), (.62, up), (1, low)))


# word, picture, the part of the drawing the grid shows (x, y, width), movements per second, the moment for the still
ALL = (0, 84, 960)
TILES = [
    ("jump", jump, ALL, 1, .5), ("crawl", crawl, (60, 180, 850), 1, .2), ("stretch", stretch, ALL, 2 / 3, .25),
    ("bend", bend, ALL, 1 / 3, .5), ("kneel", kneel, ALL, 1 / 3, .55), ("sit", sit, ALL, 1 / 3, .7),
    ("stand up", stand_up, ALL, 1 / 3, .36), ("lie down", lie_down, ALL, 1 / 3, .7), ("lean", lean, ALL, 1 / 3, .5),
    ("squat", squat, ALL, 2 / 3, .5), ("climb", climb, ALL, 2 / 3, .25), ("reach", reach, ALL, 2 / 3, .5),
]

if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("grid", os.path.join(os.path.dirname(HERE), "build-grid-gif.py"))
    grid = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(grid)
    grid.save_stills("body", TILES, HERE)
