#!/usr/bin/env python3
"""Draws the twenty "Move verbs" and saves each as a 960 x 960 WebP with no words.

The same boy in the same park in every tile, and the same red box or ball wherever he moves a thing, so that only the movement changes.
Run: python3 draw-move-verbs.py        the grid GIF: python3 ../build-grid-gif.py move-verbs
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Move verbs"
COLS = 4
COLOURS = 44

PARK = ("#CFE8F0", GRASS)
G = 806


def kid(size=.94, view="side"):
    return Person(WHEAT, BLACK, "short", YELLOW, NAVY, view=view, sleeve="short", legs="shorts", shoe=RED[1], size=size, big_head=1.16)


def park(floor=790, clouds=True):
    return room(PARK, floor) + (cloud(200, 210, .7) + cloud(760, 170, .55) if clouds else "")


def crate(x, y, z=1.0, a=0):
    """The red box; x y is its middle, 200 wide."""
    return at(box(-100, -90, 200, 180, 14, RED[0]) + box(-100, -90, 200, 40, 14, RED[1]) + line("M-76 -26 L76 64 M76 -26 L-76 64", 16, RED[1]) + box(-100, -90, 200, 180, 14, "none", f'stroke="{RED[1]}" stroke-width="12"'), x, y, z, a)


def ground_dots(x0, x1, y=850):
    n = max(0, int((x1 - x0) / 48))
    return "".join(oval(x0 + 48 * k, y, 11, 8, PALE) for k in range(n))


def walk(p, m):
    k = kid()
    return park() + shadow(480, 830, 130, GRASS2) + ground_dots(60, 400) + k.draw(stand(k, gait(p, 23, 40, 22, 16, 3), G, 500))


def run(p, m):
    k = kid()
    s = park() + shadow(500, 832, 130, GRASS2)
    s += "".join(line(f"M{70 + 40 * i} {430 + 90 * i} l{150 - 20 * i} 0", 16, PALE) for i in range(3))
    return s + k.draw(stand(k, gait(p * 2 % 1, 47, 104, 60, 88, 16, -8, level=.5), 798, 520))


def jump(p, m):
    k = kid(.8)
    low = dict(lean=30, ua=-50, la=-40, th=70, sh=-46, head=-10)
    up = dict(lean=2, ua=172, la=176, ua2=160, la2=168, th=16, sh=-20, th2=-6, sh2=-30, ft=30, ft2=30, head=-6)
    q = pose_at(p, (0, dict(th=6, sh=-4)), (.2, low), (.34, up), (.6, up), (.74, low), (.88, dict(th=6, sh=-4)), (1, dict(th=6, sh=-4)))
    h = 150 * math.sin(math.pi * (p - .26) / .44) if .26 < p < .7 else 0
    s = park() + shadow(480, 832, 140 - .35 * h, GRASS2)
    if h > 40:
        s += "".join(oval(480, 800 - 44 * i, 12, 12, PALE) for i in range(int(h / 44)))
    return s + k.draw(stand(k, q, G - h, 480))


def hop(p, m):
    k = kid()
    j = abs(math.sin(math.pi * (p * 3 % 1)))
    x = 260 + 440 * p
    s = park() + shadow(x, 832, 90 - 30 * j, GRASS2)
    for i in range(3):
        s += "".join(oval(260 + 147 * i + 147 * u, 826 - 90 * math.sin(math.pi * u), 9, 9, PALE) for u in (.1, .3, .5, .7, .9) if 260 + 147 * i + 147 * u < x - 20)
    q = dict(lean=6, ua=40 + 30 * j, la=80, ua2=-30, la2=-10, th=4 + 14 * (1 - j), sh=-4 - 22 * (1 - j), th2=50, sh2=-70, ft2=40)
    return s + k.draw(stand(k, q, G - 74 * j, x))


def skip(p, m):
    k = Person(WHEAT, BLACK, "short", YELLOW, NAVY, view="front", sleeve="short", legs="shorts", shoe=RED[1], size=.84, big_head=1.16)
    a = 2 * math.pi * p
    j = max(0, math.cos(a)) ** .8
    q = dict(x=480, y=564 - 80 * j, ua=52, la=78, th=6, sh=-4 - 10 * j)
    s = park(clouds=False) + shadow(480, 832, 110 - 30 * j, GRASS2)
    body = k.draw(q, mouth="open")
    (x1, y1), (x2, y2) = k.at["hand2"], k.at["hand"]
    c = math.cos(a)
    low = 470 + 430 * c
    rope = line(f"M{x1:.0f} {y1:.0f} C{x1 - 150 * abs(c) - 60:.0f} {low + 40 * c:.0f} {x2 + 150 * abs(c) + 60:.0f} {low + 40 * c:.0f} {x2:.0f} {y2:.0f}", 15, RED[0])
    return s + (body + rope if math.sin(a) < 0 else rope + body)


def crawl(p, m):
    k = kid(.98)
    a = sin(p, 1)
    x = 500
    s = park() + shadow(480, 836, 260, GRASS2) + ground_dots(40, 200)
    q = dict(x=x - 80, y=626, lean=78, head=-52, ua=6 + 24 * a, la=2 + 20 * a, ua2=6 - 24 * a, la2=2 - 20 * a, th=4 - 20 * a, sh=-88, th2=4 + 20 * a, sh2=-88, ft=60, ft2=60)
    return s + k.draw(q)


def climb(p, m):
    s = park() + box(420, 0, 150, 830, 20, WOOD[1]) + "".join(line(f"M{440 + 40 * (i % 3)} {110 + 90 * i} l0 50", 9, "#8A5226") for i in range(8)) + oval(500, 60, 330, 130, GREEN[0]) + oval(260, 110, 150, 90, GREEN[1]) + oval(740, 110, 150, 90, GREEN[1])
    k = kid(.86)
    t = key(p, (0, 0), (.85, 1), (1, 1)) if p < .94 else 1 - ease((p - .94) / .06)
    a = sin(p, 3)
    y = 640 - 210 * t
    s += shadow(480, 834, 150, GRASS2) + "".join(oval(300, 800 - 46 * i, 12, 12, PALE) for i in range(int((800 - y - 60) / 46)))
    q = dict(x=360, y=y, lean=2, head=-24, ua=128 + 26 * a, la=122 + 14 * a, ua2=128 - 26 * a, la2=122 - 14 * a, th=72 + 18 * a, sh=-14 + 8 * a, th2=72 - 18 * a, sh2=-14 - 8 * a)
    return s + k.draw(q)


def roll(p, m):
    k = kid(.62)
    x, y = -40 + 1080 * p, 350 + 420 * p
    s = box(0, 0, 960, 960, 0, PARK[0]) + cloud(700, 200, .7) + fill("M0 420 L960 800 L960 960 L0 960 Z", PARK[1]) + fill("M0 420 L960 800 L960 830 L0 450 Z", GRASS2)
    q = dict(x=0, y=60, lean=52, head=40, ua=60, la=110, th=130, sh=-20, ft=30)
    s += "".join(oval(x - 130 - 60 * i, y - 40 - 26 * i, 13 - 2 * i, 12 - 2 * i, PALE) for i in range(4))
    return s + at(shift(k.draw(q), -30, 0), x, y - 60, 1.15, 720 * p) + arrow_curve(x, y - 60)


def arrow_curve(x, y, r=185, c=PALE):
    return f'<path d="M{x - r * .5:.0f} {y - r * .87:.0f} A{r} {r} 0 0 1 {x + r * .77:.0f} {y - r * .64:.0f}" fill="none" stroke="{c}" stroke-width="18" stroke-linecap="round"/>' + arrow(x + r * .74, y - r * .68, 52, 14, 18, c)


def slide(p, m):
    k = kid(.62)
    t = ease(min(1, max(0, (p - .1) / .55)))
    s = park(clouds=False) + line("M190 400 L150 820 M260 400 L220 820", 22, STONE[1]) + "".join(line(f"M{184 - 8 * i} {490 + 82 * i} L{252 - 8 * i} {490 + 82 * i}", 18, STONE[1]) for i in range(4))
    s += line("M200 400 L280 400 C420 420 560 780 760 790 L880 790", 60, GREEN[0]) + line("M200 382 L280 382 C420 402 570 760 770 772 L880 772", 14, GREEN[1])
    pts = [(236, 372, 0), (330, 398, 28), (440, 510, 48), (560, 650, 46), (680, 742, 22), (800, 764, 0)]

    def on(t):
        f = t * (len(pts) - 1)
        i = min(int(f), len(pts) - 2)
        return tuple(pts[i][j] + (pts[i + 1][j] - pts[i][j]) * (f - i) for j in range(3))
    x, y, a = on(t)
    s += "".join(oval(on(u)[0] - 10, on(u)[1] - 60, 11, 11, PALE) for u in (0, .1, .2, .3, .4, .5, .6, .7, .8) if u < t - .12)
    return s + shadow(820, 836, 130, GRASS2) + at(k.draw(dict(x=0, y=-34, lean=-16, ua=130, la=160, ua2=120, la2=150, th=88, sh=86, ft=-70)), x, y, 1, a)


def swing(p, m):
    k = kid(.8)
    a = 32 * sin(p)
    s = park(clouds=False) + line("M150 830 L230 110 L310 830 M650 830 L730 110 L810 830", 24, STONE[1]) + line("M200 112 L760 112", 30, SLATE)
    s += f'<path d="M230 560 A470 470 0 0 0 740 560" fill="none" stroke="{PALE}" stroke-width="14" stroke-dasharray="2 34" stroke-linecap="round"/>' + shadow(480 - 8 * a, 836, 120, GRASS2)
    q = dict(x=480, y=630, lean=-a * .3 - 4, ua=70, la=150, ua2=70, la2=150, th=86, sh=20 - a * 1.4)
    return s + turn(line("M520 112 L520 650", 10, WOOD[0]) + k.draw(q) + box(410, 654, 170, 22, 8, WOOD[1]) + line("M556 112 L556 640", 10, WOOD[0]), -a, 520, 112)


def spin(p, m):
    c = math.cos(2 * math.pi * p)
    k = Person(WHEAT, BLACK, "short", YELLOW, NAVY, view="front", sleeve="short", legs="shorts", shoe=RED[1], size=.94, big_head=1.16)
    q = dict(x=0, y=0, ua=84, la=96, th=5, sh=3)
    w = max(.16, abs(c)) * (1 if c > 0 else -1)
    s = park() + shadow(480, 832, 120, GRASS2)
    body = group(k.draw(q, face="front" if c > 0 else "back"), f"translate(480 {G - 282}) scale({w:.3f} 1)")
    r1 = f'<path d="M{480 - 270} 640 A270 60 0 0 0 {480 + 270} 640" fill="none" stroke="{PALE}" stroke-width="18" stroke-linecap="round"/>' + arrow(480 + 262, 650, -62, 30, 20, PALE)
    r2 = f'<path d="M{480 + 240} 330 A240 46 0 0 0 {480 - 240} 330" fill="none" stroke="{PALE}" stroke-width="14" stroke-linecap="round"/>'
    return s + r2 + body + r1


def bend(p, m):
    k = kid()
    t = key(p, (0, 0), (.1, 0), (.42, 1), (.62, 1), (.94, 0), (1, 0))
    s = park() + shadow(420, 832, 140, GRASS2) + ball(620, 780, 44)
    q = stand(k, dict(lean=4 + 98 * t, head=-10 * t, th=2 - 10 * t, sh=-2 - 8 * t, ua=6 + 34 * t, la=10 + 14 * t), G, 400)
    if t > .9:
        arm_to(k, q, (590, 750), "")
        arm_to(k, q, (580, 760), "2")
    s += f'<path d="M520 190 A330 330 0 0 1 730 440" fill="none" stroke="{PALE}" stroke-width="16" stroke-dasharray="2 32" stroke-linecap="round"/>' + arrow(728, 430, 84, 60, 18, PALE)
    return s + k.draw(q)


def stretch(p, m):
    k = Person(WHEAT, BLACK, "short", YELLOW, NAVY, view="front", sleeve="short", legs="shorts", shoe=RED[1], size=.9, big_head=1.16, arms=1 + .1 * m)
    q = dict(x=480, y=560 - 26 * m, ua=150 + 14 * m, la=160 + 14 * m, th=12 + 6 * m, sh=10 + 6 * m)
    s = park(clouds=False) + shadow(480, 834, 160, GRASS2) + k.draw(q, mouth="smile")
    d = 30 * m
    return s + "".join(arrow(480 + j * (190 + d * .4), 330 - d, -90 + j * 14, 90, 20, PALE) + arrow(480 + j * (210 + d * .5), 720, 90 - j * 30, 70, 20, PALE) for j in (-1, 1))


def push(p, m):
    k = kid()
    x = 170 + 330 * p if p < .92 else 474
    s = park() + ground_dots(40, x - 60) + shadow(x + 290, 834, 170, GRASS2)
    q = stand(k, {**gait(p * 3 % 1, 26, 34, 0, 0, 30, -12)}, G, x)
    arm_to(k, q, (x + 212, 600), "")
    arm_to(k, q, (x + 212, 650), "2")
    return s + crate(x + 330, 690, 1.2) + k.draw(q) + arrow(x + 270, 500, 0, 110, 20, PALE)


def pull(p, m):
    k = kid()
    x = 400 + 330 * p if p < .92 else 704
    s = park() + ground_dots(40, x - 460) + shadow(x - 330, 834, 170, GRASS2)
    s += crate(x - 360, 670, 1.1) + "".join(oval(x - 360 + d, 790, 34, 34, INK) + oval(x - 360 + d, 790, 14, 14, STEEL) for d in (-70, 70)) + line(f"M{x - 252:.0f} 700 L{x - 70:.0f} 570", 12, WOOD[1])
    q = stand(k, {**gait(p * 3 % 1, 24, 34, 0, 0, 22, -10)}, G, x)
    arm_to(k, q, (x - 74, 572), "")
    arm_to(k, q, (x - 60, 560), "2")
    return s + k.draw(q) + arrow(x - 210, 480, 0, 110, 20, PALE)


def lift(p, m):
    k = Person(WHEAT, BLACK, "short", YELLOW, NAVY, view="front", sleeve="short", legs="shorts", shoe=RED[1], size=.86, big_head=1.16)
    t = key(p, (0, 0), (.12, 0), (.6, 1), (.8, 1), (.96, 0), (1, 0))
    s = park() + shadow(480, 834, 190, GRASS2)
    low, mid, high = dict(th=54, sh=-34), dict(th=24, sh=-10), dict(th=6, sh=4)
    q = stand(k, pose_at(t, (0, low), (.4, mid), (1, high)), G, 480)
    y = 740 - 100 * min(1, t / .4) if t < .4 else 640 - 470 * (t - .4) / .6
    body = k.draw(q, mouth="open" if t < .9 else "smile", arms=False)
    arms_ = ""
    for n, j in (("", 1), ("2", -1)):
        sx, sy = k.at["shoulder" + n]
        ey = (sy + y) / 2 + (40 if y > sy else 0)
        arms_ += arm(WHEAT, YELLOW, ((sx, sy), (480 + j * (150 if abs(y - sy) < 150 else 118), ey), (480 + j * 100, y + 30)), 34, .3, 24)
    s += "".join(oval(740, 780 - 46 * i, 12, 12, PALE) for i in range(int(max(0, 760 - y) / 46)))
    c = crate(480, y, .95)
    return s + (body + c + arms_ if y > 420 else c + body + arms_)


def carry(p, m):
    k = kid()
    s = park() + shadow(520, 832, 170, GRASS2) + ground_dots(40, 380)
    q = stand(k, {**gait(p * 2 % 1, 20, 34, 0, 0, -8, 4)}, G, 440)
    arm_to(k, q, (600, 560), "", True)
    arm_to(k, q, (640, 560), "2", True)
    return s + k.draw(q, between=crate(600, 468 + 5 * sin(p, 4), .95, -3))


def drag(p, m):
    k = kid()
    x = 470 + 300 * p if p < .92 else 746
    s = park() + fill(f"M-20 826 L{x - 300:.0f} 826 L{x - 300:.0f} 850 L-20 850 Z", "#8A9E5E") + shadow(x - 300, 838, 180, GRASS2)
    sack = fill("M-190 110 C-230 20 -160 -70 -60 -80 C20 -88 70 -60 110 -110 L150 -84 C140 -20 150 60 110 110 Z", RED[0]) + line("M96 -96 L128 -60", 20, YELLOW[0]) + line("M-120 60 Q-60 20 0 60 M-60 -20 Q0 -50 40 -10", 9, RED[1])
    s += at(sack, x - 280, 730 + 4 * sin(p, 6), 1.0)
    fq = stand(k, {**gait(1 - p * 3 % 1, 26, 30, 0, 0, -26, 10)}, G, 960 - x)
    arm_to(k, fq, (960 - (x - 156), 636), "", True)
    arm_to(k, fq, (960 - (x - 150), 640), "2", True)
    return s + flip(k.draw(fq)) + arrow(x - 330, 520, 0, 110, 20, PALE)


def throw(p, m):
    k = kid()
    back_ = dict(lean=-16, ua=-110, la=-190, ua2=80, la2=90, th=34, sh=10, th2=-10, sh2=-22, head=6)
    over = dict(lean=8, ua=-195, la=-190, ua2=40, la2=60, th=30, sh=14, th2=-22, sh2=-40)
    done = dict(lean=24, ua=-300, la=-290, ua2=-20, la2=10, th=30, sh=8, th2=-30, sh2=-54, ft2=30)
    q = pose_at(p, (0, back_), (.24, back_), (.36, over), (.46, done), (.78, done), (1, back_))
    s = park(clouds=False) + shadow(270, 832, 160, GRASS2) + k.draw(stand(k, q, G, 260))
    hx, hy = k.at["hand"]
    if p < .38 or p > .9:
        return s + ball(hx, hy, 46)

    def way(t):
        return 400 + 640 * t, 230 - 240 * t * (1 - t) + 160 * t * t
    t = (p - .38) / .34
    return s + dots([way(t - .1 * i) for i in range(1, 7) if t - .1 * i > 0], PALE, 16) + (ball(*way(t), 46, 500 * t) if t < 1.2 else "")


def kick(p, m):
    k = kid()
    back_ = dict(lean=-4, ua=50, la=70, ua2=-40, la2=-20, th=-50, sh=-100, th2=6, sh2=-6)
    hit = dict(lean=-14, ua=-40, la=-20, ua2=60, la2=80, th=70, sh=62, ft=-20, th2=4, sh2=-8)
    rest = dict(lean=2, ua=10, la=16, ua2=-6, la2=6, th=6, sh=-4, th2=-6, sh2=-10)
    q = pose_at(p, (0, rest), (.1, rest), (.24, back_), (.34, hit), (.5, hit), (.7, rest), (1, rest))
    s = park(clouds=False) + shadow(270, 832, 130, GRASS2)
    q = {**q, "x": 260, "y": G - 298 * .94}

    def way(t):
        return 450 + 620 * t, 770 - 520 * t + 90 * t * t
    t = (p - .32) / .3
    if t < 0 or p > .9:
        return s + ball(440, 772, 46) + k.draw(q)
    return s + dots([way(t - .1 * i) for i in range(1, 7) if t - .1 * i > 0], PALE, 16) + (ball(*way(t), 46, 600 * t) if t < 1.2 else "") + k.draw(q)


TILES = [
    ("walk", walk, ALL, 2 / 3, .1), ("run", run, ALL, 2 / 3, .12), ("jump", jump, ALL, 2 / 3, .47), ("hop", hop, ALL, 1 / 3, .5),
    ("skip", skip, ALL, 1, .1), ("crawl", crawl, ALL, 2 / 3, .2), ("climb", climb, ALL, 1 / 3, .5), ("roll", roll, ALL, 1 / 3, .5),
    ("slide", slide, ALL, 1 / 3, .4), ("swing", swing, ALL, 2 / 3, .2), ("spin", spin, ALL, 1, .02), ("bend", bend, ALL, 1 / 3, .5),
    ("stretch", stretch, ALL, 2 / 3, .5), ("push", push, ALL, 1 / 3, .4), ("pull", pull, ALL, 1 / 3, .5), ("lift", lift, ALL, 1 / 3, .7),
    ("carry", carry, ALL, 1 / 3, .1), ("drag", drag, ALL, 1 / 3, .5), ("throw", throw, ALL, 1 / 3, .58), ("kick", kick, ALL, 1 / 3, .5),
]

if __name__ == "__main__":
    save("move-verbs", TILES)
