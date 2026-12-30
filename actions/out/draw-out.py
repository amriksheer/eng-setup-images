#!/usr/bin/env python3
"""Draws the twelve "OUT" phrases and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-out.py        the grid GIF: python3 ../build-grid-gif.py out

As in ../up, every phrase has a scene of its own and is drawn by what it means, and only phrases whose meaning still goes out are here:
"leave out" is the child who gets no balloon, "find out" is a trail that is followed to its end, "look out" is a warning just in time,
"push out" is a shove over the edge of a ring. Left out: "work out" (exercise goes nowhere) and "bring out" (only a woman who serves a cake).
The room, the clock of a tile and the small helpers come from ../up/draw-up.py, the hand with the pen from ../office/draw-office.py.
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import (BLACK, BROWN, DARK, FAIR, GREEN, INK, NAVY, ORANGE, PURPLE, RED, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: E402
                     Person, box, fill, flip, group, line, oval, pose_at)

spec = importlib.util.spec_from_file_location("draw_up", os.path.join(os.path.dirname(HERE), "up", "draw-up.py"))
up = importlib.util.module_from_spec(spec)
spec.loader.exec_module(up)
office = up.load("office", "office", "draw-office.py")
part, go, pop, room, shade, stand, walk, waves, burst, sun, sad, tiles = up.part, up.go, up.pop, up.room, up.shade, up.stand, up.walk, up.waves, up.burst, up.sun, up.sad, up.tiles
finger, forearm, NAIL, FEET, PAPER, WATER = up.finger, up.forearm, up.NAIL, up.FEET, up.PAPER, up.WATER

TITLE = "OUT"
COLOURS = 72

# one family of light blues and aquas: the wall and the floor
SKY, AQUA, MIST, DUSK = ("#CBE7F5", "#8FC1DC"), ("#C6EBE6", "#86C9C0"), ("#D9E4F7", "#A5B9DF"), ("#B7DCEB", "#7FB4CB")
GRASS, LEAF = "#A9C793", "#7DB077"


# ---------- the twelve; q runs 0..1 once, and the end of the story is held until about .94 ----------
def go_out(q):
    """The house is cut open: he walks through the door, from the room to the street."""
    man = Person(WHEAT, BLACK, "short", ORANGE, NAVY, size=.94, big_head=1.1, shoe="#5C3420")
    s = box(0, 0, 960, 960, 0, SKY[0]) + box(0, FEET - 10, 960, 200, 0, GRASS) + sun(850, 190, 52, 0)
    s += box(0, 0, 440, FEET - 10, 0, "#F6D9A8") + box(0, FEET - 10, 460, 200, 0, WOOD[1])
    s += box(70, 250, 170, 170, 8, PAPER) + box(86, 266, 138, 138, 4, NAVY[0]) + oval(155, 350, 40, 40, YELLOW[0])
    s += line("M900 838 L900 640", 30, WOOD[1]) + oval(900, 560, 100, 120, LEAF)
    x = 120 + 590 * part(q, .02, .8)
    s += box(440, 0, 48, 330, 0, "#C0694A") + (shade(x, 846, 110, "#7D9E68" if x > 460 else "#8A5526") if q < .97 else "")
    s += fill("M488 330 L572 304 L572 800 L488 828 Z", RED[0]) + oval(552, 566, 9, 13, YELLOW[0])
    return s + (man.draw(walk(3 * part(q, .02, .8) + .1, x, FEET - 282)) if q < .97 else "")


def come_out(q):
    """The sun comes out from behind a cloud."""
    t = go(q, .1, .62) - go(q, .95, 1)
    x, y = 400 + 200 * t, 520 - 130 * t
    s = box(0, 0, 960, 960, 0, SKY[0])
    if t > .5:
        s += oval(round(x), round(y), round(320 * go(t, .5, 1)), round(320 * go(t, .5, 1)), "#E4F2F5")
    s += sun(x, y, 150, 40 * q) if t > .15 else oval(x, y, 150, 150, YELLOW[0])

    def cloud(cx, cy, z, a, b):
        c = oval(-170, 30, 130, 100, b) + oval(170, 34, 140, 104, b) + box(-280, 40, 570, 110, 55, b)
        c += oval(-40, -40, 170, 150, a) + oval(-170, 26, 120, 92, a) + oval(130, 4, 140, 116, a) + box(-280, 30, 560, 92, 46, a)
        return group(c, f"translate({cx:.0f} {cy:.0f}) scale({z})")
    return s + cloud(390 - 60 * t, 590 + 40 * t, 1.12, PAPER, "#A9C9DC")


def take_out(q):
    """A hand takes the money out of the wallet."""
    t = go(q, .22, .66) - go(q, .96, 1)
    near = go(q, .04, .22)
    y = 610 - 300 * t
    s = room(AQUA, 760) + shade(430, 852, 330, "#6BB0A6")
    s += box(140, 470, 580, 370, 34, "#7A4526")
    c, d = FAIR
    hx, hy = 560 + 30 * t + 330 * (1 - near), y - 96 - 200 * (1 - near)
    note = box(-190, -120, 380, 240, 14, GREEN[1]) + box(-172, -102, 344, 204, 8, "#7DC49A") + oval(0, 0, 62, 62, GREEN[1]) + oval(0, 0, 38, 38, "#CDEBD6") + box(-150, -84, 46, 34, 6, GREEN[1]) + box(104, 50, 46, 34, 6, GREEN[1])
    behind = finger(((150, 20), (90, -10), (-26, 40)), 52, c)
    s += group(behind, f"translate({hx:.0f} {hy:.0f})") + group(note, f"translate(400 {y + 24:.0f}) rotate(-4)") + group(note, f"translate({430 + 14 * t:.0f} {y:.0f}) rotate({5 * t:.1f})")
    h = forearm(560, -330, 190, -40, c, RED, 108, .5) + fill("M96 -96 C160 -150 270 -110 280 -20 C282 60 210 110 140 90 C80 70 50 -40 96 -96 Z", c)
    h += finger(((140, 60), (60, 90), (-34, 62)), 54, c, NAIL[FAIR]) + line("M130 22 Q96 40 62 52", 5, d)
    s += group(h, f"translate({hx:.0f} {hy:.0f})")
    return s + box(140, 566, 580, 274, 34, "#A15F38") + line("M170 596 L690 596 M170 810 L690 810", 7, "#D29A5B", 'stroke-dasharray="20 16"') + box(600, 640, 150, 100, 26, "#7A4526") + oval(650, 690, 17, 17, YELLOW[0])


def put_out(q):
    """Water from a bucket; the fire goes down to smoke."""
    t = go(q, .3, .72)                                                      # how much of the fire is gone
    if q > .97:
        t = 0
    s = room(DUSK, 700) + shade(400, 846, 300, "#5F9BB4")
    for k in range(4):
        u = (q * 1.6 + k / 4) % 1
        if t > .25:
            s += oval(400 + 60 * math.sin(5 * u + k), 640 - 460 * u, round(34 + 56 * u), round(30 + 48 * u), "#E9EEF0", f'fill-opacity="{min(1, 2.4 * (1 - u)) * min(1, (t - .25) * 3):.2f}"')
    big = 1 - t
    f = math.sin(12 * math.pi * q)
    if big > .06:
        flame = fill(f"M0 0 C-190 0 -230 -150 -150 -260 C-140 -200 -110 -190 -96 -200 C-120 -310 {-30 + 20 * f:.0f} -400 {10 + 26 * f:.0f} -480 C40 -380 130 -320 110 -210 C130 -210 150 -230 156 -270 C230 -150 190 0 0 0 Z", RED[0])
        flame += fill(f"M0 0 C-120 0 -140 -110 -80 -180 C-60 -140 -40 -150 -36 -180 C-30 -250 {10 - 14 * f:.0f} -290 {20 - 18 * f:.0f} -330 C40 -250 90 -210 80 -140 C100 -150 104 -160 110 -180 C140 -90 110 0 0 0 Z", YELLOW[0])
        s += group(flame, f"translate(400 806) scale({.5 + .5 * big:.3f} {big:.3f})")
    s += line("M220 838 L570 776", 54, "#7A4526") + line("M230 776 L580 838", 54, WOOD[1]) + oval(580, 838, 20, 25, "#E8BE86") + oval(570, 776, 0, 0, INK)
    tilt = go(q, .1, .26) - go(q, .9, .99)
    if .2 < q < .74:
        e = part(q, .2, .3)
        a = part(q, .66, .74)
        s += fill(f"M632 {300 + 420 * a:.0f} C520 {300 + 330 * a:.0f} 440 {380 + 200 * a:.0f} 400 {330 + 440 * e:.0f} L468 {340 + 440 * e:.0f} C500 {480 + 100 * a:.0f} 560 {400 + 300 * a:.0f} 660 {370 + 370 * a:.0f} Z", WATER)
        s += burst(420, 770, 70, 130, (-70, -40, 40, 70), WATER, 20) if e == 1 and a == 0 else ""
    bucket = fill("M-120 -130 L120 -130 L88 130 L-88 130 Z", STONE[0]) + fill("M50 -130 L120 -130 L88 130 L30 130 Z", STONE[1]) + oval(0, -130, 120, 30, STONE[1]) + oval(0, -130, 98, 21, WATER if q < .6 else "#7D8B95")
    bucket += line("M-104 0 L104 0", 12, STONE[1])
    c = DARK[0]
    arm = forearm(1040, 60, 830, 250, c, YELLOW, 104, .4)
    pail = group(bucket, f"translate({740 - 20 * tilt:.0f} {300 - 10 * tilt:.0f}) rotate({-74 * tilt:.1f})")
    return s + pail + arm + oval(812, 268, 62, 58, c) + line("M800 250 L744 262", 44, c) + line("M806 292 L752 306", 44, c)


def pick_out(q):
    """A crate of green apples and one red one: the hand takes that one, moves it out, and leaves a hole."""
    c, d = DARK
    near = go(q, .04, .24) - go(q, .97, 1)
    shut = go(q, .22, .32)
    t = go(q, .34, .62)
    if q > .97:
        t = shut = 0
    s = box(0, 0, 960, 960, 0, AQUA[0]) + box(38, 200, 560, 590, 26, "#6BB0A6") + box(30, 186, 560, 590, 26, WOOD[1]) + box(58, 214, 504, 534, 14, "#7A4526")
    for k in range(9):
        x, y = 146 + 164 * (k % 3), 314 + 167 * (k // 3)
        if k != 5:
            s += oval(x, y, 74, 74, GREEN[0]) + oval(x - 24, y - 28, 17, 13, "#8FCFA8") + line(f"M{x + 4} {y - 10} L{x + 14} {y - 34}", 9, "#5C3420")
    x, y = 474 + 206 * t, 481 - 30 * t
    apple = oval(0, 0, 74, 74, RED[0]) + oval(-24, -28, 17, 13, "#F2A092") + line("M4 -10 L14 -34", 9, "#5C3420")
    o = 98 - 36 * shut                                                      # thumb and finger, open round the apple, then closed on it
    h = forearm(1240, 760, 760, 520, c, YELLOW)
    for v, u in ((640, 640), (600, 620), (556, 606)):
        h += line(f"M750 {v - 40} L{u} {v}", 62, c)
    h += line("M700 612 L640 628 M700 570 L626 584", 5, d) + fill("M640 330 C740 320 850 420 840 540 C820 640 700 660 640 580 C600 520 590 400 640 330 Z", c)
    h += finger(((690, 580), (540, 650 + o / 3), (346, 496 + o)), 62, c, NAIL[DARK]) + line(f"M660 380 Q540 {260 - o / 2:.0f} 440 {290 - o:.0f} L345 {404 - o:.0f}", 60, c) + oval(338, 410 - o, 15, 19, NAIL[DARK])
    return s + group(apple, f"translate({x:.0f} {y:.0f})") + group(h, f"translate({x + 460 * (1 - near):.0f} {y + 60 * (1 - near):.0f}) scale(.86) translate(-344 -450)")


def push_out(q):
    """Two wrestlers in a ring: one shoves, the other slides over the edge and lands outside it."""
    strong = Person(BROWN, BLACK, "short", RED, NAVY, extra="moustache", legs="shorts", size=.94, width=1.14, shoe=None)
    other = Person(FAIR, BLACK, "short", YELLOW, NAVY, legs="shorts", size=.9, shoe=None)
    s = box(0, 0, 960, 960, 0, DUSK[0]) + box(0, 690, 960, 270, 0, DUSK[1])
    back, s = s, oval(262, 838, 372, 98, PAPER) + oval(262, 838, 344, 82, "#F3C592")
    t = go(q, .2, .5) if q < .97 else 0
    fall = go(q, .44, .6) if q < .97 else 0
    shake = 6 * math.sin(20 * math.pi * q) if q < .2 else 0
    x1, x2 = 130 + 230 * t + shake, 440 + 300 * t + shake                   # the second one looks at the first, so he is drawn turned round
    hold = dict(x=960 - x2, y=FEET - 258, lean=20 - 44 * t, head=-10, ua=70 + 34 * t, la=84 + 40 * t, ua2=80 + 50 * t, la2=80 + 62 * t, th=20 + 40 * t, sh=-24 + 40 * t, th2=-20 + 30 * t, sh2=-34 + 20 * t)
    down = dict(x=960 - 846, y=FEET - 14, lean=-22, head=10, ua=-40, la=-16, ua2=110, la2=140, th=122, sh=22, th2=108, sh2=44)
    s += shade(x2 + 10, 862, 110 + 20 * fall, "#5F9BB4" if x2 > 610 else "#D29A5B", 16)
    push = dict(x=x1, y=FEET - 268, lean=26, head=-12, ua=74, la=86, ua2=82, la2=86, th=34, sh=-12, th2=-22, sh2=-40)
    rest = dict(push, lean=8, ua=70, la=84, ua2=78, la2=84, th=12, sh=-4, th2=-10, sh2=-14, y=FEET - 278, head=0)
    s += shade(x1, 862, 120, "#D29A5B", 16) + flip(other.draw(pose_at(fall, (0, hold), (1, down)))) + strong.draw(pose_at(go(q, .54, .68) if q < .97 else 0, (0, push), (1, rest)))
    s += burst(860, FEET - 10, 110, 156, (40, 64, 88), PAPER, 16) if .57 < q < .72 else ""
    return back + group(s, "translate(-54 0)")


def bird(flap):
    """A small bird flying to the right; flap goes from -1 to 1."""
    s = fill("M-96 6 L-176 -34 L-166 6 L-184 40 Z", RED[1]) + oval(0, 0, 108, 66, RED[0]) + oval(84, -38, 50, 46, RED[0]) + fill("M126 -48 L172 -34 L128 -20 Z", YELLOW[0])
    s += oval(98, -48, 8, 9, INK) + oval(20, 26, 70, 34, "#F6C9A8")
    return s + fill(f"M-50 -14 C-60 {-100 * flap:.0f} -50 {-150 * flap:.0f} -80 {-176 * flap:.0f} C10 {-150 * flap:.0f} 60 {-90 * flap:.0f} 50 -10 Z", RED[1])


def let_out(q):
    """The door of the cage opens and the bird flies away."""
    s = box(0, 0, 960, 960, 0, SKY[0]) + box(0, 770, 960, 200, 0, SKY[1]) + shade(300, 852, 230, "#6FA5C4")
    opened = go(q, .06, .24) - go(q, .96, 1)
    t = part(q, .26, .84)
    x, y = 270 + 560 * t, 640 - 400 * math.sin(math.pi / 2 * t) + (0 if t else 10 * math.sin(8 * math.pi * q))
    flap = math.sin(2 * math.pi * 8 * q) if t else .2
    pet = group(bird(flap if t else -.25), f"translate({x:.0f} {y:.0f}) rotate({-22 * math.sin(math.pi * min(1, t * 1.2)):.0f}) scale(.92)") if q < .97 else group(bird(-.25), "translate(270 640) scale(.92)")
    back = box(84, 806, 420, 36, 12, WOOD[1]) + line("M294 180 L294 130", 14, WOOD[1])
    bars = "M104 806 L104 420 C104 250 200 180 294 180 C388 180 484 250 484 420"
    cage = line(bars, 16, WOOD[1]) + line("M104 420 L484 420", 14, WOOD[1])
    cage += "".join(line(f"M{x0} 806 L{x0} 420 Q{x0 + (294 - x0) * .2:.0f} 250 294 180", 11, WOOD[1]) for x0 in (180, 256, 332, 408)) + line("M484 806 L484 760", 16, WOOD[1])
    w = 150 * math.sin(math.pi / 2 * opened)
    door = line(f"M484 440 L{484 + w:.0f} {440 - 26 * opened:.0f} L{484 + w:.0f} {760 - 26 * opened:.0f} L484 760", 16, YELLOW[1])
    if w > 20:
        door += "".join(line(f"M{484 + w * k / 3:.0f} {440 - 26 * opened * k / 3:.0f} L{484 + w * k / 3:.0f} {760 - 26 * opened * k / 3:.0f}", 10, YELLOW[1]) for k in (1, 2))
    return s + back + (pet + cage if x < 400 else cage) + door + (pet if x >= 400 else "")


def balloon(x, y, hx, hy, c):
    return line(f"M{hx:.0f} {hy:.0f} Q{(x + hx) / 2 + 12:.0f} {(y + hy) / 2:.0f} {x:.0f} {y + 78:.0f}", 6, INK) + oval(round(x), round(y), 66, 80, c) + oval(round(x - 22), round(y - 28), 13, 20, "#FFFFFF", 'fill-opacity=".6"')


def leave_out(q):
    """Three children get balloons and play; the fourth stands apart with none."""
    s = room(AQUA, 760)
    kids = ((168, WHEAT, "short", RED, YELLOW[0]), (338, DARK, "plaits", ORANGE, RED[0]), (508, FAIR, "short", GREEN, NAVY[0]))
    for k, (x, skin, style, top, c) in enumerate(kids):
        kid = Person(skin, BLACK, style, top, NAVY, view="front", legs="shorts", size=.62, big_head=1.36, shoe=INK)
        t = pop(part(q, .06 + .12 * k, .24 + .12 * k)) if q < .96 else 0
        hop = 40 * math.sin(math.pi * part(q, .5 + .06 * k, .66 + .06 * k))
        s += shade(x, 846, 74, "#6BB0A6")
        side = "" if k != 0 else "2"
        q2 = dict(x=x, y=FEET - 186 - hop, th=7, sh=2, ua=16, la=10)
        q2.update({"ua2": 118 + 30 * (t > 0), "la2": 168} if side else {"ua": 118, "la": 168, "ua2": 16, "la2": 10})
        body = kid.draw(q2 if t else dict(x=x, y=FEET - 186, th=7, sh=2, ua=16, la=10), mouth="open" if t else "smile")
        hx, hy = kid.at["hand" + side]
        s += (balloon(hx + (26 if side else 12), hy - 190 * t, hx, hy, c) if t > .3 else "") + body
    left = Person(BROWN, BLACK, "short", ("#8FA6B8", "#778FA2"), ("#6F8496", "#5E7283"), view="front", legs="shorts", size=.62, big_head=1.36, shoe=INK)
    low = go(q, .4, .56) - go(q, .96, 1)
    body = left.draw(dict(x=826, y=FEET - 186, th=5, sh=1, ua=9, la=2, head=-13 * low, lean=-2 * low))
    x, y = left.at["head"]
    return s + shade(826, 846, 74, "#6BB0A6") + body + (group(sad(left), f"rotate({-15 * low:.0f} {x:.0f} {y:.0f})") if low > .4 else "")


def cat():
    """The face of a cat, about 260 wide."""
    s = fill("M-120 -20 L-128 -160 L-30 -100 Z M120 -20 L128 -160 L30 -100 Z", ORANGE[0]) + fill("M-104 -60 L-108 -124 L-60 -92 Z M104 -60 L108 -124 L60 -92 Z", "#F6C9B0")
    s += oval(0, 0, 134, 116, ORANGE[0]) + "".join(line(f"M{x} -106 L{x * .8:.0f} -66", 14, ORANGE[1]) for x in (-34, 0, 34)) + oval(0, 48, 62, 44, PAPER)
    s += "".join(oval(k * 54, -10, 25, 28, "#CDEB8A") + oval(k * 54, -10, 9, 23, INK) for k in (-1, 1)) + fill("M-14 26 L14 26 L0 42 Z", "#C2413A")
    return s + line("M0 42 Q-6 62 -28 58 M0 42 Q6 62 28 58", 7, INK) + line("M-70 40 L-150 26 M-70 56 L-148 64 M70 40 L150 26 M70 56 L148 64", 6, PAPER)


def find_out(q):
    """Who did it? The glass follows the paw prints to the curtain, and there is the cat."""
    s = room(MIST, 650)
    s += box(500, 0, 460, 700, 0, PURPLE[0]) + "".join(box(x, 0, 36, 700, 0, PURPLE[1]) for x in (560, 680, 800, 920)) + box(470, 84, 500, 34, 12, WOOD[1])
    s += fill("M60 850 L70 760 L104 794 L130 750 L160 800 L196 770 L206 850 Z", NAVY[0]) + fill("M190 868 L226 820 L262 868 Z M20 880 L40 846 L66 880 Z", NAVY[1])
    prints = [(270, 800), (360, 836), (440, 764), (530, 790), (590, 710), (670, 720)]
    for x, y in prints:
        s += oval(x, y, 23, 18, INK) + "".join(oval(x + a, y - b, 9, 10, INK) for a, b in ((-24, 20), (-8, 32), (10, 32), (26, 18)))
    t = go(q, .06, .56) - go(q, .96, 1)
    keys = [(200, 700), (360, 740), (500, 700), (620, 420)]
    u = t * (len(keys) - 1)
    i = min(len(keys) - 2, int(u))
    x, y = (a + (b - a) * (u - i) for a, b in zip(keys[i], keys[i + 1]))
    found = go(q, .52, .62) if q < .96 else 0
    r = 210
    lens = f'<clipPath id="lens"><circle cx="0" cy="0" r="{r}"/></clipPath><g clip-path="url(#lens)">'
    if found:
        inside = box(-r, -r, 2 * r, 2 * r, 0, "#FAD98A") + group(cat(), f"translate(0 {30 + 260 * (1 - found):.0f}) scale(1.16)")
    else:
        inside = oval(0, 0, r, r, "#FFFFFF", 'fill-opacity=".4"')
    lens += inside + "</g>"
    g = line(f"M{r * .74:.0f} {r * .74:.0f} L{r * 1.6:.0f} {r * 1.6:.0f}", 58, WOOD[1]) + lens + f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="{INK}" stroke-width="28"/>'
    return s + group(g, f"translate({x:.0f} {y:.0f}) scale({.72 + .28 * t:.2f})") + (burst(x, y, 246, 300, (-78, -50, -22), YELLOW[0], 24) if .6 < q < .95 else "")


def fill_out(q):
    """A form with empty boxes; the pen fills them one after another."""
    s = box(0, 0, 960, 960, 0, DUSK[1]) + box(134, 78, 640, 860, 14, "#6A9DB5") + box(118, 64, 640, 860, 14, PAPER) + box(170, 122, 300, 34, 8, NAVY[0]) + box(614, 112, 96, 112, 8, "#D5E3EA") + oval(662, 150, 22, 24, "#9DB6C2") + fill("M622 218 C626 176 698 176 702 218 Z", "#9DB6C2")
    t = part(q, .06, .78) if q < .96 else 0
    n = 4
    tip = (240, 330)
    for k in range(n):
        y = 282 + 142 * k
        s += box(170, y - 30, 130 + 40 * (k % 2), 16, 8, "#B9C7CF") + f'<rect x="170" y="{y}" width="536" height="72" rx="10" fill="#EAF3F7" stroke="#7FA3B5" stroke-width="7"/>'
        u = min(1, max(0, t * n - k))
        if u > 0:
            w = (430, 330, 460, 380)[k] * min(1, u * 1.15)
            pts = [(196 + w * i / 30, y + 38 - 19 * math.sin(i * (1.5 + .13 * k)) * (1 if i % 7 else .2)) for i in range(31)]
            s += line("M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts), 12, NAVY[0])
            tip = pts[-1]
    return s + group(office.pen_hand(BROWN, YELLOW, RED), f"translate({tip[0]:.0f} {tip[1]:.0f}) scale(.9)")


def pot(broken=False):
    if broken:
        s = fill("M-150 40 L-120 -30 L-70 10 L-40 40 Z M40 40 L60 -34 L120 -10 L150 40 Z", "#C8643A") + fill("M-90 40 C-60 -20 50 -24 90 40 Z", "#6B4326")
        return s + line("M0 6 L-50 -60", 12, GREEN[1]) + oval(-62, -78, 34, 30, RED[0]) + oval(-62, -78, 12, 11, YELLOW[0])
    s = line("M0 -60 L0 -130", 12, GREEN[1]) + line("M0 -90 Q-40 -100 -50 -130", 14, GREEN[1]) + oval(0, -150, 42, 38, RED[0]) + oval(0, -150, 15, 14, YELLOW[0])
    return s + fill("M-70 -56 L70 -56 L48 70 L-48 70 Z", "#C8643A") + box(-82, -76, 164, 40, 8, "#E07F50")


def look_out(q):
    """He walks along; a flower pot falls; he jumps back just in time."""
    boy = Person(DARK, BLACK, "short", YELLOW, NAVY, size=.92, big_head=1.12, shoe="#F4EFE4", sleeve="short")
    s = room(MIST, 800) + box(560, 84, 400, 716, 0, "#EBC9A0") + box(640, 380, 210, 260, 8, NAVY[1]) + line("M745 380 L745 640 M640 510 L850 510", 12, PAPER)
    s += box(500, 214, 460, 40, 6, "#C0A07A") + "".join(line(f"M{x} 214 L{x} 84", 12, INK) for x in range(690, 960, 54)) + line("M690 110 L960 110", 14, INK)
    fall = part(q, .34, .62) if q <= .97 else 0
    y = 144 + 640 * fall ** 2
    x = 580
    jump = go(q, .42, .6)
    walkx = 80 + 330 * part(q, .02, .42)
    base = walk(2.2 * part(q, .02, .42), walkx, FEET - 276)
    back = dict(x=250, y=FEET - 262, lean=-24, head=-6, ua=112, la=128, ua2=92, la2=116, th=42, sh=10, th2=12, sh2=-14)
    pose = pose_at(jump, (0, base), (1, back))
    if 0 < jump < 1:
        pose["y"] -= 60 * math.sin(math.pi * jump)
    s += shade(pose["x"], 852, 130, "#8DA3CC")
    if q < .62 or q > .97:
        wob = 9 * math.sin(20 * math.pi * q) if .2 < q < .34 else 0
        s += shade(x, 852, 30 + 60 * fall, "#8DA3CC") if fall else ""
        s += "".join(line(f"M{x + d} {y - 230:.0f} L{x + d} {y - 340:.0f}", 13, PAPER) for d in (-46, 0, 46)) if fall > .25 else ""
        s += group(pot(), f"translate({x} {y:.0f}) rotate({wob + 24 * fall:.0f})")
    else:
        s += group(pot(True), f"translate({x + 10} 812)") + (burst(x + 10, 780, 130, 200, (-70, -35, 0, 35, 70), PAPER, 20) if q < .76 else "")
    s += boy.draw(pose) if q < .97 else boy.draw(walk(0, 80, FEET - 276))
    if jump > .3 and q < .95:
        hx, hy = boy.at["head"]
        s += oval(hx + 46, hy + 48, 15, 20, "#8E2F2F") + burst(hx, hy, 112, 158, (-50, -15, 20), RED[0], 17)
    return s


def call_out(q):
    """She puts her hands to her mouth, and her voice goes out, wave after wave."""
    girl = Person(FAIR, BLACK, "braid", ORANGE, NAVY, size=1.34, big_head=1.16, sleeve="short")
    t = go(q, .02, .16) - go(q, .97, 1)
    calm = dict(x=230, y=900, lean=2, ua=14, la=30)
    loud = dict(x=230, y=900, lean=10, ua=66, la=163, ua2=74, la2=160)
    s = box(0, 0, 960, 960, 0, AQUA[0]) + fill("M0 780 C200 660 420 700 560 760 C720 690 860 690 960 740 L960 960 L0 960 Z", AQUA[1])
    body = girl.draw(pose_at(t, (0, calm), (1, loud)))
    x, y = girl.at["head"]
    mx, my = x + 92, y + 78
    s += body
    if .16 < q < .97:                                                       # four waves, one after another; then once more
        u = part(q, .16, .5) if q < .56 else part(q, .56, .8)
        for j in range(4):
            if u * 4 > j:
                w = 130 + 125 * j
                s += line(f"M{mx + w * math.cos(.6):.0f} {my - w * math.sin(.6):.0f} A{w} {w} 0 0 1 {mx + w * math.cos(.6):.0f} {my + w * math.sin(.6):.0f}", 28, PAPER if j % 2 else NAVY[0])
    return s


TILES = tiles((
    ("go out", go_out, .72), ("come out", come_out, .80), ("take out", take_out, .76),
    ("put out", put_out, .56), ("pick out", pick_out, .78), ("push out", push_out, .72),
    ("let out", let_out, .62), ("leave out", leave_out, .74), ("find out", find_out, .80),
    ("fill out", fill_out, .66), ("look out", look_out, .58), ("call out", call_out, .88)))

if __name__ == "__main__":
    up.grid.save_stills("out", TILES, HERE)
