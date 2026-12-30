#!/usr/bin/env python3
"""Draws the twelve "ON" phrases and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-on.py        the grid GIF: python3 ../build-grid-gif.py on

As in ../up and ../out, every phrase has a scene of its own and is drawn by what it means. Five of the twelve are close to each other, so each
has its own proof: "go on" passes somebody who has stopped, "keep on" does the same thing by day and by night, "push on" has the hill and the
rain against it, "hang on" holds tight, "work on" has a thing to mend.
The room, the pointing hand, the clock of a tile and the small helpers come from ../up/draw-up.py.
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import (BLACK, BROWN, DARK, FAIR, GREEN, GREY, INK, NAVY, ORANGE, PURPLE, RED, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: E402
                     Person, box, fill, group, line, oval, pose_at)

spec = importlib.util.spec_from_file_location("draw_up", os.path.join(os.path.dirname(HERE), "up", "draw-up.py"))
up = importlib.util.module_from_spec(spec)
spec.loader.exec_module(up)
part, go, pop, room, shade, stand, walk, waves, burst, sad, tiles = up.part, up.go, up.pop, up.room, up.shade, up.stand, up.walk, up.waves, up.burst, up.sad, up.tiles
FEET, PAPER, WATER = up.FEET, up.PAPER, up.WATER

TITLE = "ON"
COLOURS = 72

# one family of pinks and mauves: the wall and the floor
ROSE, MAUVE, SHELL, HEATHER = ("#F8D3DF", "#DE9DB4"), ("#EBD3EE", "#C49ACB"), ("#FAD5CB", "#E3A392"), ("#DCC8E6", "#AE8DC2")
DOWN = "#CC8AA2"                                                           # a shadow on the floor


def laugh(who, wide=1.0):
    """An open mouth on a side face."""
    x, y = who.at["head"]
    z = who.size * who.big_head
    return oval(x + 50 * z, y + 48 * z, 15 * z * wide, 17 * z * wide, "#8E2F2F")


# ---------- the twelve; q runs 0..1 once, and the end of the story is held until about .94 ----------
def cap(c=RED):
    """A cap seen from the front; the middle of its lower edge is at 0 0."""
    return fill("M-84 0 C-88 -96 -44 -122 0 -122 C44 -122 88 -96 84 0 Z", c[0]) + fill("M-20 0 C-30 -70 -14 -110 0 -122 C14 -110 30 -70 20 0 Z", "#E8705F") + oval(0, -122, 13, 9, c[1]) + fill("M-92 -6 C-60 -30 60 -30 92 -6 C110 26 60 34 0 34 C-60 34 -110 26 -92 -6 Z", c[1])


def put_on(q):
    """He lifts the cap from his side and puts it on his head."""
    boy = Person(WHEAT, BLACK, "short", GREEN, NAVY, view="front", size=1.42, big_head=1.12)
    low = dict(x=480, y=946, ua=44, la=70, ua2=10, la2=6)
    top = dict(x=480, y=946, ua=128, la=212, ua2=10, la2=6)
    done = dict(x=480, y=946, ua=14, la=8, ua2=10, la2=6)
    pose = pose_at(q, (0, low), (.1, low), (.48, top), (.62, top), (.8, done), (.95, done), (1, low))
    s = box(0, 0, 960, 960, 0, ROSE[0])
    body = boy.draw(pose, mouth="open" if .56 < q < .95 else "smile", arms=False)
    hx, hy = boy.at["hand"]
    x, y = boy.at["head"]
    z = boy.size * boy.big_head
    rest = (x, y - 38 * z)
    held = (hx - 40, hy + 10)
    t = 1 if .48 <= q < .95 else 0
    near = go(q, .3, .48) if q < .95 else 0
    cx, cy = (rest if t else (held[0] + (rest[0] - held[0]) * near, held[1] + (rest[1] - held[1]) * near))
    turn = 0 if t else 26 * (1 - near)
    return s + body + boy.arm("2") + group(cap(), f"translate({cx:.0f} {cy:.0f}) rotate({turn:.0f}) scale({z * .98:.2f})") + boy.arm("")


def get_on(q):
    """The bus waits with its door open; she walks up, steps in, and is on it."""
    girl = Person(BROWN, BLACK, "braid", YELLOW, NAVY, size=.74, big_head=1.2, shoe="#F4EFE4")
    s = room(SHELL, 800)
    s += box(290, 176, 760, 590, 46, RED[0]) + box(290, 640, 760, 40, 0, PAPER) + box(290, 740, 760, 40, 0, RED[1])
    for k, x in enumerate((640, 830)):
        s += box(x, 256, 160, 180, 16, "#CFE6F2")
        who = ((FAIR, GREY, "bun", GREEN), (DARK, BLACK, "short", ORANGE))[k]
        s += f'<clipPath id="win{k}"><rect x="{x}" y="256" width="160" height="180" rx="16"/></clipPath><g clip-path="url(#win{k})">' + Person(*who[:3], who[3], NAVY, view="front", size=.62, big_head=1.1).draw(dict(x=x + 80, y=530, ua=8, la=4)) + "</g>"
    s += oval(800, 786, 88, 88, INK) + oval(800, 786, 40, 40, STONE[0])
    s += box(370, 236, 218, 560, 12, "#5A2A2A") + box(370, 756, 218, 44, 0, STONE[1]) + box(340, 236, 34, 520, 8, STONE[0]) + box(586, 236, 34, 520, 8, STONE[0]) + line("M560 420 L560 700", 14, YELLOW[0])
    t = part(q, .04, .52)
    u = go(q, .52, .74)
    if q > .96:
        t = u = 0
    x = 70 + 270 * t + 146 * u
    y = FEET - 222 - 82 * u
    if u <= 0:
        pose = walk(2 * t, x, y)
    else:
        a = math.sin(math.pi * u)
        pose = dict(x=x, y=y, lean=8 * a + 1, ua=20 + 50 * a, la=30 + 60 * a, ua2=-10 * a, la2=10, th=6 + 58 * a, sh=2 - 14 * a, th2=-4 - 18 * a, sh2=-4 - 30 * a)
    return s + (shade(x, 852, 96, "#CC8877") if u < .5 else "") + girl.draw(pose)


def turn_on(q):
    """A finger presses the switch, and the lamp lights the room."""
    on = .42 < q < .95
    s = box(0, 0, 960, 960, 0, "#FBE6B8" if on else "#7E6A93")
    if on:
        s += oval(330, 420, 330, 330, "#FFF6D8")
    s += line("M330 0 L330 250", 13, INK) + box(286, 236, 88, 82, 14, STONE[1]) + line("M290 264 L370 264 M290 290 L370 290", 7, "#7D8B95")
    s += fill("M286 314 C286 350 214 380 214 462 A116 116 0 0 0 446 462 C446 380 374 350 374 314 Z", YELLOW[0] if on else "#C9BCD8")
    s += line("M296 462 L312 412 L330 452 L348 412 L364 462", 9, RED[0] if on else "#8D7CA3")
    if on:
        s += burst(330, 450, 158, 216, (-135, -105, -75, -45, 45, 75, 105, 135, 180), YELLOW[0], 22)
    press = go(q, .16, .4) - go(q, .56, .76)
    s += box(560, 540, 190, 260, 24, "#E6DCEF" if on else "#B7A8C9") + box(606, 590, 98, 160, 14, PAPER)
    s += box(606, 590 + (0 if on else 76), 98, 84, 14, "#D5C8E2")
    return s + group(up.pointer(BROWN, GREEN), f"translate({656 + 120 * (1 - press):.0f} {(716 if on else 636) + 90 * (1 - press) - (80 if on else 0):.0f}) scale(-.86 .86) rotate(-40)")


def go_on(q):
    """Two walk along the road. One stops and sits down; the other goes on."""
    stay = Person(("#C9AEB2", "#B9999E"), ("#A5868B", "#A5868B"), "short", ("#E6CDD6", "#D9BAC5"), ("#B695A2", "#A38390"), size=.86, big_head=1.12, shoe="#957479")
    goes = Person(DARK, BLACK, "bun", NAVY, WHITE, size=.86, big_head=1.12, shoe=RED[0], extra="earring")
    s = room(ROSE, 740) + "".join(line(f"M{x} 884 L{x + 90} 884", 14, ROSE[0]) for x in range(20, 960, 180))
    s += box(170, 640, 250, 32, 8, WOOD[0]) + line("M200 672 L200 834 M390 672 L390 834", 20, WOOD[1])
    t = part(q, .02, .3)
    y = FEET - 258
    sit = dict(x=290, y=626, lean=-3, ua=22, la=62, th=86, sh=2)
    if q > .97:
        return s
    a = stay.draw(walk(1.2 * t, 40 + 250 * t, y)) if t < 1 else stay.draw(pose_at(part(q, .3, .42), (0, walk(1.2, 290, y)), (1, sit)))
    x = 262 + 600 * part(q, .02, .92)
    s += "".join(oval(k, 858, 17, 12, NAVY[0]) for k in range(440, int(x) - 60, 60))
    return s + a + shade(x, 852, 96, DOWN) + goes.draw(walk(3 * part(q, .02, .92) + .2, x, y))


def keep_on(q):
    """She knits; day turns to night and to day again, and she is still knitting. The scarf gets longer."""
    old = Person(WHEAT, GREY, "bun", PURPLE, PURPLE, extra="glasses", legs="saree", size=.98, big_head=1.1, sleeve="long", shoe="#5C3420")
    t = part(q, .02, .94) if q < .97 else 0
    night = .34 < t < .68
    s = room(SHELL, 780) + shade(380, 852, 260, "#CC8877")
    s += box(590, 116, 310, 330, 12, WOOD[1]) + box(616, 142, 258, 278, 4, "#34406B" if night else "#BFE3F2")
    u = (t * 3) % 1 if t < 1 else .99
    x, y = 640 + 210 * u, 300 - 100 * math.sin(math.pi * u)
    s += f'<clipPath id="pane"><rect x="616" y="142" width="258" height="278"/></clipPath><g clip-path="url(#pane)">'
    if night:
        s += oval(round(x), round(y), 42, 42, PAPER) + oval(round(x) + 18, round(y) - 12, 36, 36, "#34406B") + "".join(oval(a, b, 6, 6, PAPER) for a, b in ((650, 180), (720, 350), (840, 330), (800, 176)))
    else:
        s += oval(round(x), round(y), 46, 46, YELLOW[0])
    s += "</g>" + line("M745 142 L745 420 M616 281 L874 281", 14, WOOD[1])
    s += line("M220 640 L200 846 M430 640 L440 846", 28, WOOD[1]) + line("M206 330 L226 640", 44, WOOD[1]) + box(196, 610, 270, 44, 16, WOOD[0])
    k = math.sin(14 * math.pi * q)
    body = old.draw(dict(x=330, y=584, lean=2, head=16, ua=30, la=86 + 6 * k, ua2=36, la2=80 - 6 * k, th=86, sh=0))
    hx, hy = old.at["hand"]
    long = 60 + 330 * t
    drop = min(long, 846 - hy - 20)
    scarf = ""
    n = int(long // 44) + 1
    for j in range(n):
        d = 44 * j
        h = min(44, long - d)
        c = RED[0] if j % 2 else YELLOW[0]
        if d + h <= drop + 4:
            scarf += box(hx + 14, hy + 8 + d, 104, h + 1, 0, c)
        else:
            scarf += box(hx + 14 + (d - drop) + 40, 846 - 40, h + 1, 42, 0, c)
    s += body + scarf + line(f"M{hx - 20:.0f} {hy - 50 - 10 * k:.0f} L{hx + 112:.0f} {hy + 26:.0f} M{hx + 140:.0f} {hy - 50 + 10 * k:.0f} L{hx + 6:.0f} {hy + 26:.0f}", 11, INK)
    return s


def hang_on(q):
    """He holds the branch tight with both hands; one hand slips, and takes hold again."""
    boy = Person(FAIR, BLACK, "short", RED, NAVY, view="front", legs="shorts", size=.9, big_head=1.14, shoe="#F4EFE4")
    a = 11 * math.sin(4 * math.pi * q)
    slip = go(q, .3, .42) - go(q, .52, .64)
    s = box(0, 0, 960, 960, 0, MAUVE[0]) + fill("M0 880 C260 820 700 820 960 880 L960 960 L0 960 Z", MAUVE[1])
    s += line("M-20 190 C260 230 640 170 1000 210", 54, WOOD[1]) + line("M640 190 C720 130 760 110 850 96", 30, WOOD[1])
    s += "".join(group(fill("M0 0 C30 -50 90 -50 120 0 C90 40 30 40 0 0 Z", GREEN[k % 2]), f"translate({x} {y}) rotate({r})") for k, (x, y, r) in enumerate(((60, 180, -60), (120, 215, 50), (850, 100, -20), (800, 130, 60), (880, 220, 70), (700, 150, -80))))
    pose = dict(x=0, y=0, ua=152, la=176, ua2=152 - 60 * slip, la2=176 - 60 * slip, th=8 + a * .8, sh=-4 + a, th2=8 - a * .8, sh2=-4 - a)
    boy.joints(pose)
    ax, ay = boy.at["hand"]
    pose.update(x=480 + 112 - ax, y=206 - ay)
    body = boy.draw(pose, mouth="open")
    hx, hy = boy.at["hand"]
    fingers = line(f"M{hx - 24:.0f} {hy - 14:.0f} L{hx - 24:.0f} {hy + 12:.0f} M{hx:.0f} {hy - 16:.0f} L{hx:.0f} {hy + 12:.0f} M{hx + 24:.0f} {hy - 14:.0f} L{hx + 24:.0f} {hy + 12:.0f}", 21, FAIR[0])
    kx, ky = boy.at["hand2"]
    if slip < .1:
        fingers += line(f"M{kx - 24:.0f} {ky - 14:.0f} L{kx - 24:.0f} {ky + 12:.0f} M{kx:.0f} {ky - 16:.0f} L{kx:.0f} {ky + 12:.0f} M{kx + 24:.0f} {ky - 14:.0f} L{kx + 24:.0f} {ky + 12:.0f}", 21, FAIR[0])
    x, y = boy.at["head"]
    drops = "".join(oval(x + d * 104, y - 20 + 20 * e, 10, 15, WATER) for d, e in ((-1, 0), (1, 1))) if slip > .5 else ""
    return s + group(body + fingers + drops, f"rotate({(5 + 5 * slip) * math.sin(4 * math.pi * q):.1f} {hx:.0f} {hy:.0f})")


def folder(k):
    c = (YELLOW, GREEN, RED, NAVY, ORANGE, PURPLE)[k % 6]
    return box(-168, -58, 336, 58, 8, c[1]) + box(-160, -48, 332, 36, 4, PAPER) + box(-168, -58, 336, 16, 6, c[0]) + box(-168, -16, 336, 16, 6, c[0]) + box(-168, -58, 28, 58, 6, c[0])


def take_on(q):
    """He has some work already; more is put on the pile, and more; his knees bend and he takes it."""
    man = Person(BROWN, BLACK, "short", WHITE, NAVY, view="front", extra="glasses", sleeve="long", size=.98, big_head=1.05, shoe="#5C3420")
    n, first = 6, 1
    done = 0 if q > .97 else sum(q > .16 + .13 * k for k in range(n - first))
    dip = sum(max(0, 1 - abs(q - (.18 + .13 * k)) / .05) for k in range(n - first))
    low = 9 * done + 16 * dip
    s = room(HEATHER, 780) + shade(480, 852, 200, "#967AAA")
    pose = dict(x=480, y=FEET - 290 + low * 1.1, ua=30, la=-22, th=6 + low * .42, sh=2 - low * .5)
    s += man.draw(pose, arms=False, mouth="smile")
    (ax, ay), (bx, by) = man.at["hand"], man.at["hand2"]
    y0 = (ay + by) / 2 + 16
    for k in range(first + done):
        s += group(folder(k), f"translate({480 + (-10, 12, -6, 14, -12, 4)[k]} {y0 - 58 * k:.0f})")
    if done < n - first and q < .97:
        u = part(q, .16 + .13 * done - .13, .16 + .13 * done)
        s += group(folder(first + done), f"translate({480 + (-10, 12, -6, 14, -12, 4)[first + done]} {40 + (y0 - 58 * (first + done) - 40) * u * u:.0f})")
    s += man.arm("2") + man.arm("")
    s += line(f"M{ax - 34:.0f} {ay + 8:.0f} L{ax + 10:.0f} {ay + 8:.0f} M{bx - 10:.0f} {by + 8:.0f} L{bx + 34:.0f} {by + 8:.0f}", 38, BROWN[0])
    x, y = man.at["head"]
    return s + ("".join(oval(x + d * 108, y - 30 + e, 11, 17, WATER) for d, e in ((-1, 0), (1, 24))) if done > 3 else "")


def work_on(q):
    """A car with its bonnet up; the mechanic turns and turns the spanner."""
    man = Person(DARK, BLACK, "short", NAVY, NAVY, extra="moustache", sleeve="short", size=1.0, shoe="#5C3420")
    a = math.sin(6 * math.pi * q)
    s = room(ROSE, 790) + shade(690, 850, 330, DOWN)
    s += fill("M470 520 L960 520 L960 780 L470 780 C440 780 430 760 430 730 L430 570 C430 540 440 520 470 520 Z", ORANGE[0]) + fill("M760 520 L850 330 L960 330 L960 520 Z", "#CFE6F2") + line("M756 522 L846 326 L960 326", 24, ORANGE[1])
    s += box(500, 500, 230, 44, 10, "#5C4A55") + box(530, 474, 90, 40, 10, STONE[1]) + box(640, 466, 60, 48, 10, STONE[0])
    s += line("M752 510 L520 250", 34, ORANGE[1]) + line("M640 510 L600 344", 9, INK) + oval(462, 600, 28, 36, YELLOW[0]) + box(424, 690, 260, 36, 14, STONE[0])
    s += oval(640, 782, 90, 90, INK) + oval(640, 782, 42, 42, STONE[0])
    pose = dict(x=236, y=FEET - 296, lean=38, head=-6, ua=58, la=92 + 9 * a, ua2=40, la2=80, th=4, sh=-2, th2=-8, sh2=-8)
    man.joints(pose)
    hx, hy = man.at["hand"]
    tool = line(f"M0 0 L118 26", 24, "#7D8B95") + oval(128, 28, 32, 32, "#7D8B95") + oval(136, 30, 15, 15, "#5C4A55")
    s += shade(250, 852, 150, DOWN)
    body = man.draw(pose, between=group(tool, f"translate({hx:.0f} {hy:.0f}) rotate({24 * a:.0f})"))
    s += body
    s += box(40, 780, 130, 66, 8, RED[0]) + line("M70 780 L70 752 L140 752 L140 780", 12, RED[1])
    return s + (burst(hx + 130, hy + 20, 60, 96, (-30, 0, 30), YELLOW[0], 14) if abs(a) > .8 else "")


def push_on(q):
    """Uphill, against the wind and the rain, step after step towards the flag."""
    girl = Person(WHEAT, BLACK, "short", GREEN, NAVY, sleeve="long", size=.84, big_head=1.12, shoe="#5C3420")
    s = box(0, 0, 960, 960, 0, HEATHER[0])
    s += oval(230, 150, 150, 62, "#A79AB8") + oval(380, 130, 170, 78, "#A79AB8") + oval(520, 158, 120, 50, "#A79AB8")
    slope = lambda x: 872 - .34 * x
    s += fill(f"M0 {slope(0)} L880 {slope(880):.0f} L960 {slope(860):.0f} L960 960 L0 960 Z", HEATHER[1]) + line(f"M0 {slope(0)} L880 {slope(880):.0f}", 18, "#8D6CA3")
    s += line(f"M880 {slope(880):.0f} L880 300", 14, WOOD[1]) + fill("M880 300 L772 336 L880 376 Z", RED[0])
    t = part(q, .02, .94) if q < .97 else 0
    x = 170 + 380 * t
    y = slope(x) - 250
    for k in range(7):
        u = (2 * q + k * .37) % 1
        a, b = 1000 - (k * 131) % 900 - 160 * u, 200 + 520 * u + (k * 53) % 120
        s += line(f"M{a:.0f} {b:.0f} L{a - 50:.0f} {b + 66:.0f}", 13, WATER)
    n = 3.5 * t
    pose = walk(n, x, y, 30, 20)
    pose.update(lean=30, head=-14)
    girl.joints(pose)
    (nx, ny), (hx, hy) = girl.at["neck"], girl.at["hip"]
    pack = group(box(-96, -128, 96, 190, 34, RED[0]) + box(-96, -20, 70, 72, 18, RED[1]) + line("M-100 -140 L0 -140", 34, YELLOW[0]), f"translate({hx + (nx - hx) * .55:.0f} {hy + (ny - hy) * .55:.0f}) rotate(30)")
    return s + girl.draw(pose, behind=pack)


def shades():
    """Big sunglasses, for a front face whose middle is at 0 0."""
    return line("M-64 -6 L64 -6", 13, YELLOW[0]) + "".join(oval(k * 31, 4, 31, 27, YELLOW[0]) + oval(k * 31, 4, 21, 18, INK) for k in (-1, 1))


def catch_on(q):
    """One person wears them; then the neighbours do; then everybody."""
    crowd = ((190, 380, FAIR, "bun", BLACK, GREEN, 2), (480, 350, DARK, "short", BLACK, RED, 1), (770, 380, WHEAT, "bald", GREY, NAVY, 4),
             (110, 690, BROWN, "short", BLACK, ORANGE, 3), (356, 680, WHEAT, "plaits", BLACK, PURPLE, 0), (604, 690, FAIR, "short", GREY, GREEN, 1), (852, 690, BROWN, "bun", BLACK, RED, 5))
    s = box(0, 0, 960, 960, 0, MAUVE[0])
    for x, y, skin, style, hair, top, n in crowd:
        who = Person(skin, hair, style, top, NAVY, view="front", size=1.0, big_head=1.22)
        t = 1 if n == 0 else pop(part(q, .1 + .12 * (n - 1), .2 + .12 * (n - 1))) if q < .97 else 0
        hop = 26 * math.sin(math.pi * part(q, .1 + .12 * (n - 1), .24 + .12 * (n - 1))) if n else 0
        body = who.draw(dict(x=x, y=y + 336 - hop, ua=10, la=6), mouth="open" if t else "smile")
        hx, hy = who.at["head"]
        s += body + (group(shades(), f"translate({hx:.0f} {hy:.0f}) scale({1.3 * t:.2f})") if t else "")
    return s


def call_on(q):
    """Three hands are up; the teacher points at one, and that one stands and speaks."""
    teacher = Person(FAIR, BLACK, "bun", PURPLE, PURPLE, extra="earring bindi glasses", legs="saree", scarf=YELLOW[0], size=.92, shoe="#5C3420")
    s = room(SHELL, 780) + box(-20, 112, 372, 330, 10, WOOD[1]) + box(-20, 132, 352, 290, 4, GREEN[1]) + line("M226 200 L300 200 M226 250 L286 250 M226 300 L300 300", 11, "#BFD9C6")
    pick = go(q, .3, .5) - go(q, .96, 1)
    aim = go(q, .14, .32) - go(q, .96, 1)
    chosen = 1
    if pick > .3:
        s += fill("M560 84 L760 84 L800 800 L520 800 Z", "#FFF3DC") + oval(660, 800, 140, 26, "#FFF3DC")
    for k, (x, skin, style, top) in enumerate(((452, DARK, "plaits", GREEN), (664, WHEAT, "short", RED), (866, BROWN, "short", NAVY))):
        kid = Person(skin, BLACK, style, top, NAVY, view="front", size=.6, big_head=1.3, arms=1.3)
        mine = k == chosen
        rise = 124 * pick if mine else 0
        down = go(q, .46, .6) - go(q, .96, 1) if not mine else pick
        body = kid.draw(dict(x=x, y=742 - rise, ua=12 + 134 * (1 - down), la=6 + 172 * (1 - down), ua2=10, la2=4), mouth="open" if mine and q > .5 and (q * 9) % 1 < .55 else "smile")
        s += body
        if mine and .52 < q < .95:
            hx, hy = kid.at["head"]
            s += waves(hx + 20, hy + 20, 2, 1, 96, 44, NAVY[0], 15, -20, 30)
        s += box(x - 92, 690, 184, 34, 8, WOOD[0]) + box(x - 80, 724, 160, 120, 4, WOOD[1])
    body = teacher.draw(dict(x=150, y=FEET - 276, lean=4 * aim, ua=20 + 72 * aim, la=40 + 54 * aim, ua2=6, la2=14, th=3, sh=0))
    hx, hy = teacher.at["hand"]
    s += shade(160, 852, 120, "#CC8877") + body
    return s + (line(f"M{hx + 6:.0f} {hy:.0f} L{hx + 62:.0f} {hy + 2:.0f}", 21, FAIR[0]) if aim > .6 else "")


def pick_on(q):
    """Two big boys and one small one: they poke him, again and again. He looks down."""
    big = Person(BROWN, BLACK, "short", RED, NAVY, size=1.0, big_head=1.06, shoe=INK, width=1.2)
    pal = Person(FAIR, BLACK, "short", ORANGE, ("#6E5A7E", "#5B496A"), size=.96, big_head=1.06, shoe=INK, width=1.1)
    small = Person(WHEAT, BLACK, "short", ("#9CC3E6", "#7FA9CF"), NAVY, view="front", legs="shorts", size=.62, big_head=1.36, shoe="#F4EFE4")
    m = (1 - math.cos(4 * math.pi * q)) / 2
    hit = max(0, m - .6) / .4
    s = room(HEATHER, 790) + shade(150, 852, 120, "#967AAA") + shade(390, 852, 140, "#967AAA") + shade(720, 852, 100, "#967AAA")
    s += pal.draw(dict(x=140, y=FEET - 288, lean=6 + 5 * m, head=-6, ua=62, la=98, ua2=8, la2=16, th=4, sh=0, th2=-6, sh2=-4)) + laugh(pal, .9 + .3 * m)
    pose = dict(x=360, y=FEET - 300, lean=12 + 8 * m, head=2, ua=58 + 26 * m, la=112 - 22 * m, ua2=-16, la2=24, th=14, sh=6, th2=-12, sh2=-12)
    boy = big.draw(pose)
    hx, hy = big.at["hand"]
    boy += line(f"M{hx + 8:.0f} {hy:.0f} L{hx + 56:.0f} {hy + 6:.0f}", 24, BROWN[0]) + laugh(big, .8)
    kid = small.draw(dict(x=716 + 34 * hit, y=FEET - 186, lean=7 + 9 * hit, head=9, ua=10, la=-10, ua2=16, la2=-34, th=5, sh=1))
    x, y = small.at["head"]
    z = small.size * small.big_head
    tilt = (7 + 9 * hit) * .6 + 9
    tear = (2 * q) % 1
    face = group(sad(small), f"rotate({tilt:.0f} {x:.0f} {y:.0f})") + oval(x - 30, y + 26 + 66 * tear, 9, 13, WATER)
    return s + kid + face + boy + (burst(hx + 78, hy + 6, 26, 62, (-20, 20, 160), PAPER, 14) if hit > .5 else "")


TILES = tiles((
    ("put on", put_on, .60), ("get on", get_on, .66), ("turn on", turn_on, .50),
    ("go on", go_on, .785), ("keep on", keep_on, .56), ("hang on", hang_on, .08),
    ("take on", take_on, .86), ("work on", work_on, .25), ("push on", push_on, .74),
    ("catch on", catch_on, .78), ("call on", call_on, .64), ("pick on", pick_on, .25)))

if __name__ == "__main__":
    up.grid.save_stills("on", TILES, HERE)
