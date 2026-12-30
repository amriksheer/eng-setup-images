#!/usr/bin/env python3
"""Draws the twenty "Ways to move" and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-ways-to-move.py        the grid GIF: python3 ../build-grid-gif.py ways-to-move
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Ways to move"
COLS = 4
COLOURS = 60

SKY, WATER, DEEP_, GRASS, GRASS2, ROAD = "#CDE9F1", "#6DB6DA", "#4F9CC6", "#A9D08A", "#86B768", "#B9BFC6"
FIELD = (SKY, GRASS)


def wheel(x, y, r, a, tyre=INK, rim=STONE[0], spokes=3, w=18):
    s = oval(x, y, r, r, tyre) + oval(x, y, r - w, r - w, rim)
    return s + turn("".join(line(f"M{x + (r - w) * math.cos(k * math.pi / spokes):.0f} {y + (r - w) * math.sin(k * math.pi / spokes):.0f} "
                                 f"L{x - (r - w) * math.cos(k * math.pi / spokes):.0f} {y - (r - w) * math.sin(k * math.pi / spokes):.0f}", 7, STONE[1]) for k in range(spokes)), a, x, y) + oval(x, y, 11, 11, STONE[1])


def run(p, m):
    who = Person(DARK, BLACK, "braid", YELLOW, RED, legs="shorts", sleeve="short", shoe=PALE, size=.96, extra="")
    q = gait(p, 46, 100, 58, 86, 15, -6, level=.5)
    s = box(0, 0, 960, 960, 0, SKY) + box(0, 700, 960, 260, 0, "#D98A62") + line("M0 716 L960 716", 12, PALE)
    s += marks(PALE, p * 2, 862, 400, 200) + shadow(480, 822, 150, "#B96B45")
    return s + who.draw(stand(who, q, 794, 480))


def skip(p, m):
    girl = Person(FAIR, BLACK, "plaits", PURPLE, NAVY, view="front", sleeve="short", legs="shorts", hem=.5, shoe=INK, size=.84, big_head=1.12)
    a = 2 * math.pi * p                                                       # 0: the rope is under her feet
    j = max(0, math.cos(a)) ** .8
    q = dict(x=480, y=574 - 70 * j, ua=52, la=78, th=6, sh=-4 - 10 * j)
    s = room(FIELD) + shadow(480, 846, 110 - 30 * j, GRASS2)
    body = girl.draw(q, mouth="open")
    (x1, y1), (x2, y2) = girl.at["hand2"], girl.at["hand"]
    low = 480 + (430 if math.cos(a) > 0 else 420) * math.cos(a)
    rope = line(f"M{x1:.0f} {y1:.0f} C{x1 - 150 * abs(math.cos(a)) - 60:.0f} {low + 40 * math.cos(a):.0f} {x2 + 150 * abs(math.cos(a)) + 60:.0f} {low + 40 * math.cos(a):.0f} {x2:.0f} {y2:.0f}", 12, RED[0])
    front = math.sin(a) < 0
    return s + (body + rope if front else rope + body)


def swim(p, m):
    man = Person(BROWN, BLACK, "bald", BROWN, NAVY, legs="shorts", sleeve="short", shoe=None, size=1.0, big_head=1.1)
    s = box(0, 0, 960, 960, 0, SKY) + waves(430, DEEP_, p, 12)
    k = 16 * sin(p, 2)
    q = dict(x=330, y=560, lean=84, head=-50, ua=-360 * p + 90, la=-360 * p + 90 + 24 * max(0, sin(p)), ua2=-360 * p - 90, la2=-360 * p - 90, th=-84 + k, sh=-86 + k, th2=-84 - k, sh2=-86 - k, ft=80, ft2=80)
    body = man.draw(q)
    hx, hy = man.at["head"]
    cap = at(fill("M-62 4 C-86 -76 -20 -112 30 -96 C66 -84 74 -50 64 -30 Z", RED[0]), hx, hy, 1.1, 0) + at(line("M20 -10 L64 -14", 26, NAVY[1]) + oval(46, -12, 13, 9, "#8CC8EE"), hx, hy, 1.1)
    s += body + cap + waves(556, WATER, p + .4, 14).replace("/>", ' fill-opacity=".62"/>')
    for i, (dx, dy) in enumerate(((-60, -30), (-20, -62), (30, -50), (70, -20))):
        t = (p * 2 + i / 4) % 1
        s += oval(80 + dx * .8, 520 + dy - 50 * math.sin(math.pi * t), 13, 13, PALE)
    return s + marks("#A8D7EC", p, 780, 320, 130, w=12) + marks("#A8D7EC", p + .4, 850, 320, 90, w=12)


def dive(p, m):
    boy = Person(WHEAT, BLACK, "short", WHEAT, RED, legs="shorts", sleeve="short", shoe=None, size=.62, big_head=1.12)
    s = box(0, 0, 960, 960, 0, SKY)
    s += box(-10, 520, 330, 36, 10, PALE) + box(40, 556, 60, 420, 0, STONE[0])
    t = min(1, max(0, (p - .18) / .4))
    if p < .6:
        a = -10 + 150 * ease(t)                                               # how far he has turned
        x, y = 250 + 370 * t, 520 - 306 * .62 - 200 * t * (1 - t) + 480 * t * t
        pose = dict(x=0, y=0, lean=20 * (1 - t), ua=170, la=176, th=8 * (1 - t), sh=0 - 20 * (1 - t), ft=60)
        s += group(boy.draw(pose), f"translate({x:.0f} {y:.0f}) rotate({a:.0f})")
    water = waves(690, WATER, p, 12)
    s += water
    if p > .54:
        q = min(1, (p - .54) / .3)
        for k in range(9):
            an = math.radians(-150 + 15 * k)
            r = 60 + 190 * ease(q)
            s += oval(640 + r * math.cos(an) * .8, 700 + r * math.sin(an) + 230 * q * q, 20 - 9 * q, 24 - 9 * q, PALE if k % 2 else "#A8D7EC")
        s += f'<ellipse cx="640" cy="712" rx="{60 + 190 * q:.0f}" ry="{12 + 26 * q:.0f}" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-opacity="{1 - q:.2f}"/>'
    return s


def slide(p, m):
    kid = Person(BROWN, BLACK, "short", YELLOW, NAVY, sleeve="short", shoe=INK, size=.62, big_head=1.24)
    t = ease(min(1, max(0, (p - .12) / .55)))
    s = room(FIELD)
    s += line("M190 400 L150 820 M260 400 L220 820", 22, STONE[1]) + "".join(line(f"M{184 - 8 * k} {490 + 82 * k} L{252 - 8 * k} {490 + 82 * k}", 18, STONE[1]) for k in range(4))
    s += line("M200 400 L280 400 C420 420 560 780 760 790 L880 790", 60, RED[0]) + line("M200 382 L280 382 C420 402 570 760 770 772 L880 772", 14, RED[1])
    pts = [(236, 372, 0), (330, 398, 28), (440, 510, 48), (560, 650, 46), (680, 742, 22), (800, 764, 0)]
    f = t * (len(pts) - 1)
    i = min(int(f), len(pts) - 2)
    x, y, a = (pts[i][k] + (pts[i + 1][k] - pts[i][k]) * (f - i) for k in range(3))
    q = dict(x=0, y=-34, lean=-16, ua=120, la=150, ua2=110, la2=140, th=88, sh=86, ft=-70)
    return s + shadow(820, 836, 130, GRASS2) + at(kid.draw(q), x, y, 1, a)


def swing(p, m):
    girl = Person(WHEAT, BLACK, "braid", RED, WHITE, sleeve="short", hem=.5, shoe="#5C3420", size=.8, big_head=1.12)
    a = 30 * sin(p)
    s = room(FIELD) + fill("M-20 84 L980 84 L980 110 C700 130 300 130 -20 116 Z", WOOD[1])
    for x, y in ((80, 90), (220, 70), (380, 84), (560, 70), (730, 86), (880, 76)):
        s += oval(x, y, 100, 52, GREEN[0])
    s += shadow(480 - 8 * a, 836, 120, GRASS2)
    q = dict(x=480, y=630, lean=-a * .3 - 4, ua=70, la=150, ua2=70, la2=150, th=86, sh=20 - a * 1.4)
    rope = line("M556 100 L556 640", 10, WOOD[0])
    body = line("M520 100 L520 650", 10, WOOD[0]) + girl.draw(q) + box(410, 654, 170, 22, 8, WOOD[1])
    return s + turn(body, -a, 520, 100)


def ride(p, m):
    man = Person(FAIR, BLACK, "turban", GREEN, STONE, sleeve="short", extra="black beard", shoe=INK, size=.86)
    man.hair = ORANGE
    s = room((SKY, ROAD), 780) + marks(PALE, p * 2, 860, 380, 170) + shadow(480, 830, 270, STONE[1])
    a = 2 * math.pi * p
    cx, cy = 450, 708
    pedal = [(cx + 46 * math.cos(a + k), cy + 46 * math.sin(a + k)) for k in (0, math.pi)]
    q = dict(x=390, y=476, lean=26, head=-14)
    leg_to(man, q, (pedal[0][0] - 6, pedal[0][1] - 24), "")
    leg_to(man, q, (pedal[1][0] - 6, pedal[1][1] - 24), "2")
    arm_to(man, q, (634, 486), "")
    arm_to(man, q, (634, 486), "2")
    bike = "".join(ring(x, 700, 112, 14, INK) + turn("".join(line(f"M{x} 700 l{104 * math.cos(k * math.pi / 4):.0f} {104 * math.sin(k * math.pi / 4):.0f}", 4, STONE[1]) for k in range(8)), 360 * p, x, 700) for x in (250, 700))
    bike += line(f"M250 700 L380 540 L{cx} {cy} L250 700 M380 540 L640 540 L{cx} {cy} M640 540 L628 480 M640 540 L700 700 M380 540 L372 504", 16, NAVY[0]) + line("M330 500 L420 500", 22, INK) + line("M628 480 L668 478", 16, INK)
    bike += oval(cx, cy, 24, 24, STONE[1]) + line(f"M{pedal[0][0]:.0f} {pedal[0][1]:.0f} L{pedal[1][0]:.0f} {pedal[1][1]:.0f}", 12, STONE[1])
    return s + bike + man.draw(q)


def drive(p, m):
    s = room((SKY, ROAD), 740)
    for k in range(-1, 4):
        x = 480 * k - 480 * p
        s += box(x + 200, 560, 22, 190, 4, WOOD[1]) + oval(x + 211, 520, 74, 84, GREEN[0])
    s += marks(PALE, p * 2, 850, 380, 180) + shadow(480, 806, 350, STONE[1])
    car = fill("M280 520 C300 380 350 330 440 326 L580 326 C660 330 700 420 730 520 Z", RED[1]) + fill("M320 516 C334 420 372 364 440 360 L492 360 L492 516 Z", "#E9F5F9") + fill("M520 360 L576 360 C630 364 662 440 684 516 L520 516 Z", "#E9F5F9")
    who = at(big_side(WHEAT, BLACK, "short", mouth="smile", extra="moustache"), 566, 446, .66) + fill("M498 516 C500 494 540 486 580 494 L596 516 Z", YELLOW[0]) + line("M640 516 L616 470", 13, INK) + line("M560 512 Q600 510 624 486", 22, WHEAT[0])
    car += who + fill("M110 640 C106 560 150 520 260 512 L740 512 C820 520 876 560 880 640 L880 690 C880 716 860 724 840 724 L150 724 C124 724 110 710 110 690 Z", RED[0])
    car += box(100, 670, 790, 26, 13, STONE[0]) + oval(846, 590, 26, 30, YELLOW[0]) + box(114, 570, 30, 50, 10, RED[1]) + line("M506 520 L506 660", 6, RED[1]) + line("M430 566 L476 566", 12, STONE[0])
    return s + car + wheel(270, 734, 82, 720 * p, spokes=2, w=28) + wheel(712, 734, 82, 720 * p, spokes=2, w=28)


def sail(p, m):
    a = 5 * sin(p)
    s = box(0, 0, 960, 960, 0, SKY) + oval(800, 210, 66, 66, YELLOW[0]) + cloud(260, 220, .9) + waves(650, DEEP_, p, 16, 240)
    boat = line("M470 150 L470 660", 18, WOOD[1]) + fill("M490 170 C640 300 700 460 700 590 L490 590 Z", PALE) + fill("M450 210 C360 340 320 460 310 590 L450 590 Z", ORANGE[0]) + fill("M470 150 L560 172 L470 200 Z", RED[0])
    boat += fill("M230 640 L760 640 C740 740 690 790 640 790 L340 790 C290 780 250 720 230 640 Z", RED[1]) + box(220, 624, 552, 34, 14, WOOD[0])
    return s + turn(boat, a, 480, 760) + waves(740, WATER, p + .5, 18, 240) + marks("#A8D7EC", p, 830, 320, 130, w=13)


def row(p, m):
    man = Person(DARK, BLACK, "short", WHITE, NAVY, sleeve="short", shoe=None, size=.84, extra="moustache")
    t = (1 - math.cos(2 * math.pi * p)) / 2
    s = box(0, 0, 960, 960, 0, SKY) + box(0, 440, 960, 220, 0, GRASS) + waves(600, DEEP_, p, 10, 240)
    q = dict(x=430, y=620, lean=-20 + 42 * t, head=4, th=88, sh=60)
    hand = (560 + 90 * t, 500 + 24 * sin(p))
    arm_to(man, q, hand); arm_to(man, q, hand, "2")
    hull = fill("M130 610 C300 650 660 650 850 580 C830 720 760 780 660 780 L320 780 C210 770 150 710 130 610 Z", WOOD[1]) + fill("M130 610 C300 650 660 650 850 580 L846 616 C660 690 300 690 136 646 Z", WOOD[0])
    px, py = 540, 640
    dx, dy = px - hand[0], py - hand[1]
    d = math.hypot(dx, dy)
    ex, ey = px + dx / d * 330, py + dy / d * 330
    ang = math.degrees(math.atan2(dy, dx))
    oar = line(f"M{hand[0]:.0f} {hand[1]:.0f} L{ex:.0f} {ey:.0f}", 16, WOOD[0]) + turn(oval(ex, ey, 74, 28, YELLOW[0]), ang, ex, ey)
    s += man.draw(q) + hull + oar + oval(px, py, 14, 14, INK)
    s += waves(770, WATER, p + .5, 12, 240).replace("/>", ' fill-opacity=".85"/>')
    return s + marks("#A8D7EC", p, 846, 320, 130, w=13)


def bird_body(c, c2, beak):
    s = fill("M-250 60 L-120 -10 L-110 60 Z", c2) + fill("M-170 40 C-100 -80 80 -90 150 -40 C190 -10 170 60 60 90 C-40 110 -140 90 -170 40 Z", c)
    s += oval(170, -50, 70, 62, c) + fill("M226 -66 L300 -40 L226 -26 Z", beak) + oval(190, -62, 11, 13, INK) + fill("M-60 86 C20 100 110 80 150 20 C130 90 40 116 -60 86 Z", c2)
    return s


def fly(p, m):
    f = math.cos(2 * math.pi * p)
    s = box(0, 0, 960, 960, 0, SKY)
    for x, y, z in ((150, 250, .8), (700, 760, 1)):
        s += cloud(x, y, z)
    y = 500 + 20 * f
    wing = lambda k, c: fill(f"M-70 {-20} C-90 {-20 - 160 * k:.0f} -40 {-20 - 300 * k:.0f} -130 {-20 - 340 * k:.0f} C30 {-20 - 330 * k:.0f} 110 {-20 - 160 * k:.0f} 90 -10 Z", c)
    b = shift(wing(f * .92, GREEN[1]), 40, -10) + bird_body(GREEN[0], "#7DBB88", RED[0]) + wing(f, "#2F7D4F")
    return s + shift(b, 470, y)


def glide(p, m):
    a = 9 * sin(p)
    s = box(0, 0, 960, 960, 0, SKY) + fill("M-20 860 L200 620 L380 800 L600 560 L980 860 L980 960 L-20 960 Z", "#A9BFD6") + box(0, 800, 960, 160, 0, GRASS)
    b = fill("M0 -40 C-120 -110 -300 -120 -440 -40 C-400 -30 -410 -10 -420 10 C-380 0 -370 20 -376 36 C-330 20 -320 40 -322 56 C-220 30 -100 60 0 70 C100 60 220 30 322 56 C320 40 330 20 376 36 C370 20 380 0 420 10 C410 -10 400 -30 440 -40 C300 -120 120 -110 0 -40 Z", WOOD[1])
    b += fill("M-60 60 L60 60 L90 190 L30 170 L0 194 L-30 170 L-90 190 Z", "#7A4526") + oval(0, 30, 62, 88, "#7A4526") + oval(0, -52, 44, 46, PALE) + fill("M-12 -76 L12 -76 L0 -118 Z", YELLOW[0]) + oval(-17, -66, 6, 7, INK) + oval(17, -66, 6, 7, INK)
    return s + cloud(180, 640, .6) + at(b, 480 + 50 * sin(p), 380 + 14 * cos(p, 2), .92, a)


def bounce(p, m):
    h = 1 - (2 * p - 1) ** 2
    sq = max(0, 1 - h * 9)
    s = room(("#DDF0DD", GRASS)) + shadow(480, 830, 130 - 60 * h, GRASS2)
    y = 820 - 118 * (1 - .28 * sq) - 440 * h
    ball = oval(0, 0, 118, 118, RED[0]) + fill("M-118 0 C-70 -44 70 -44 118 0 C70 44 -70 44 -118 0 Z", YELLOW[0]) + oval(-44, -66, 22, 14, "#F2A298")
    s += "".join(line(f"M{480 + k * 170} {y - 60:.0f} L{480 + k * 170} {y + 70:.0f}", 14, PALE) for k in (-1, 1)) if h > .2 else ""
    return s + at(ball, 480, y, 1 + .16 * sq, 0, 1 - .28 * sq)


def roll(p, m):
    s = box(0, 0, 960, 960, 0, "#DDF0DD") + fill("M-10 420 L970 760 L970 970 L-10 970 Z", GRASS)
    t = p
    x = -140 + 1240 * t
    y = 420 + (x + 10) * .347 - 150
    b = oval(0, 0, 140, 140, INK) + ring(0, 0, 118, 12, "#55616D", 'stroke-dasharray="22 20"') + oval(0, 0, 86, 86, RED[0]) + "".join(turn(oval(0, -46, 19, 19, STONE[0]), 72 * k, 0, 0) for k in range(5)) + oval(0, 0, 20, 20, STONE[0])
    for k in range(3):
        s += line(f"M{x - 190 - 20 * k:.0f} {y - 60 + 62 * k - 60:.0f} l-90 -31", 14, PALE)
    return s + at(b, x, y, 1, 720 * p)


def spin(p, m):
    s = room(("#F6EBD2", "#DCC596"), 760) + shadow(480, 836, 120, "#C9B27E")
    top = fill("M300 420 C300 340 660 340 660 420 C660 560 540 660 490 800 L470 800 C420 660 300 560 300 420 Z", RED[0]) + oval(480, 400, 180, 54, "#E9796B") + box(456, 290, 48, 110, 20, WOOD[0]) + fill("M470 780 L490 780 L480 838 Z", STONE[1])
    for k, (y, w) in enumerate(((470, 172), (560, 128), (640, 82))):
        top += line(f"M{480 - w} {y} Q480 {y + 44} {480 + w} {y}", 20, (YELLOW[0], GREEN[0], YELLOW[0])[k])
    for k in range(4):                                                        # dots that run round the top
        t = (p + k / 4) % 1
        x = math.sin(2 * math.pi * t)
        if math.cos(2 * math.pi * t) > 0:
            top += oval(480 + 150 * x, 520 + 24 * (1 - x * x), 20 * math.sqrt(1 - x * x) + 3, 20, PALE)
    s += turn(top, 5 * sin(p), 480, 836)
    for k in (-1, 1):
        s += line(f"M{480 + k * 230} {360 + 20 * k} Q{480 + k * 300} 450 {480 + k * 220} 540", 20, PALE) + line(f"M{480 + k * 262} {516 + 6 * k} L{480 + k * 216} 546 L{480 + k * 226} 490", 18, PALE)
    return s


def float_(p, m):
    s = box(0, 0, 960, 960, 0, "#F6EBD2") + waves(560, WATER, p, 12, 240) + box(0, 700, 960, 260, 0, DEEP_, 'fill-opacity=".45"')
    duck = fill("M-190 20 C-200 -40 -160 -70 -140 -100 C-120 -40 -60 -30 0 -34 C20 -60 10 -90 14 -130 C20 -220 170 -220 170 -120 C170 -70 140 -50 134 -20 C190 40 130 130 20 130 L-60 130 C-140 130 -186 90 -190 20 Z", YELLOW[0])
    duck += fill("M160 -140 C210 -150 240 -130 236 -110 C220 -92 180 -92 160 -100 Z", ORANGE[0]) + oval(110, -146, 15, 18, INK) + fill("M-110 20 C-60 0 30 0 60 30 C30 90 -80 90 -110 20 Z", YELLOW[1])
    s += at(duck, 470, 520 + 18 * sin(p), 1.15, 5 * cos(p))
    return s + waves(600, WATER, p + .3, 12, 240).replace("/>", ' fill-opacity=".85"/>') + marks("#A8D7EC", p, 780, 480, 130, w=13)


def sink(p, m):
    s = box(0, 0, 960, 960, 0, "#F6EBD2") + waves(250, WATER, p, 10, 240) + box(0, 270, 960, 700, 0, WATER) + box(0, 560, 960, 400, 0, DEEP_, 'fill-opacity=".5"') + box(0, 820, 960, 140, 0, "#C9B27E")
    t = min(1, max(0, (p - .06) / .7))
    y = 120 + 640 * t
    x = 480 + 26 * math.sin(6 * t)
    stone = fill("M-130 40 C-140 -30 -90 -90 -10 -94 C80 -100 140 -40 134 30 C130 80 70 96 0 94 C-70 94 -124 90 -130 40 Z", "#7D8790") + fill("M-96 -10 C-80 -60 -30 -76 20 -74 C-20 -54 -60 -40 -96 -10 Z", STONE[1])
    for k in range(6):
        b = t - .05 - .09 * k
        if b > .1 and t < 1 or 0 < p - .76 < .14 and k < 3:
            s += ring(x + (-60, 40, -20, 70, -46, 20)[k], y - 150 - 66 * k, 22 - 2 * k, 8, PALE)
    s += at(stone, x, y, 1, 24 * math.sin(5 * t))
    return s + waves(250, WATER, p, 10, 240, 300).replace("/>", ' fill-opacity=".6"/>')


def slither(p, m):
    s = box(0, 0, 960, 960, 0, "#F0DFB4") + "".join(oval(x, y, 60, 14, "#DFC88F") for x, y in ((160, 240), (720, 200), (420, 780), (820, 720)))
    pts = []
    for k in range(61):
        x = 90 + 640 * k / 60
        w = 90 * min(1, .35 + k / 40) * (1 if k < 50 else 1 - (k - 50) / 13)
        pts.append((x, 490 + w * math.sin(2 * math.pi * (k / 26 + p))))
    d = path(*pts)
    s += line(d, 84, GREEN[1]) + line(d, 60, GREEN[0]) + line(d, 14, YELLOW[0])
    hx, hy = pts[-1]
    s += line(path(*pts[-6:]), 96, GREEN[1])
    head = line("M80 0 L150 0 M150 0 L184 -18 M150 0 L184 18", 9, RED[0]) if p * 4 % 2 < 1 else ""
    head += oval(30, 0, 92, 62, GREEN[1]) + oval(56, -26, 14, 14, PALE) + oval(56, 26, 14, 14, PALE) + oval(60, -26, 7, 8, INK) + oval(60, 26, 7, 8, INK)
    return s + shift(head, hx, hy)


def horse(p, coat=("#A8683C", "#7E4A28"), mane=INK, x=0, y=0):
    """A galloping horse, facing right, with its middle on 0 0."""
    a = 2 * math.pi * p
    s = ""

    def leg(hx, hy, ph, c, back):
        t = 42 * math.sin(a + ph)
        fold = max(0, math.cos(a + ph))
        k = step((hx, hy), 120, t)
        f = step(k, 116, t - 78 * fold if not back else t - 60 * fold - 8)
        return line(path((hx, hy), k), 50, c) + line(path(k, f), 32, c) + oval(f[0] + 6, f[1] + 4, 24, 17, INK)

    s += leg(-150, 40, 2.6, coat[1], True) + leg(150, 40, .7, coat[1], False)
    s += line(f"M-226 -40 C-310 {-60 + 14 * math.sin(a):.0f} -350 {-10 + 20 * math.sin(a):.0f} -390 {30 + 26 * math.sin(a):.0f}", 44, mane)
    s += fill("M-236 -20 C-240 -110 -100 -100 0 -84 C80 -90 130 -130 190 -100 C240 -40 220 60 150 74 C40 90 -60 60 -140 80 C-210 80 -236 40 -236 -20 Z", coat[0])
    s += fill("M120 -90 C170 -170 210 -250 280 -262 C310 -300 316 -282 316 -254 C350 -236 390 -190 400 -160 C396 -130 360 -130 336 -146 C310 -160 300 -166 290 -166 C270 -110 240 -60 200 -10 Z", coat[0])
    s += line("M140 -110 C180 -180 220 -250 290 -274", 34, mane) + oval(330, -212, 9, 10, INK) + oval(384, -156, 6, 6, INK)
    s += leg(-160, 30, 3.3, coat[0], True) + leg(140, 40, 0, coat[0], False)
    return s


def gallop(p, m):
    s = room(FIELD, 780) + marks(GRASS2, p * 2, 850, 380, 150)
    s += "".join(oval(100 - 60 * k - 30 * (p * 3 % 1), 800 - 12 * k, 40 - 6 * k, 26 - 4 * k, "#E9DDBB") for k in range(3)) + shadow(480, 812, 260, GRASS2)
    return s + shift(horse(p), 470, 530)


def leap(p, m):
    t = min(1, max(0, (p - .2) / .45))
    up = 0 < t < 1
    s = box(0, 0, 960, 960, 0, "#8CC8E4") + marks("#B4DCEF", 0, 300, 420, 140) + marks("#B4DCEF", .4, 420, 380, 110)
    for x in (190, 770):
        s += oval(x, 790, 180, 52, GREEN[1]) + oval(x, 780, 180, 50, GREEN[0]) + fill(f"M{x} 780 L{x + 120} 744 L{x + 176} 776 Z", "#8CC8E4")
    x = 190 + 580 * t
    y = 730 - 1560 * t * (1 - t)
    a = -28 + 62 * t if up else 0
    c, d = "#7DB356", "#5E9440"
    if up:
        f = line("M-60 20 L-150 70 L-240 40 M-60 40 L-150 110 L-230 120", 34, d) + line("M80 40 L150 90 L200 70", 28, d)
    else:
        f = line("M-70 30 L-140 -10 L-130 50 L-60 56", 40, d) + line("M80 20 L96 60 L130 60", 28, d)
    f += fill("M-130 40 C-130 -30 -40 -80 40 -100 C120 -110 160 -60 150 -10 C140 40 40 66 -30 66 C-90 66 -130 60 -130 40 Z", c) + fill("M150 -10 C140 40 40 66 -30 66 C40 40 110 10 150 -10 Z", "#D8E8A8")
    f += oval(74, -108, 34, 34, c) + oval(80, -112, 20, 20, PALE) + oval(86, -112, 10, 12, INK) + line("M96 -34 Q130 -26 150 -44", 7, d)
    if up:
        s += "".join(oval(190 + 580 * q, 700 - 1560 * q * (1 - q), 13, 13, PALE) for q in (t - .2 - .08 * k for k in range(8)) if q > 0)
    if .64 < p < .85:
        s += f'<ellipse cx="770" cy="800" rx="{200 + 260 * (p - .64):.0f}" ry="{60 + 90 * (p - .64):.0f}" fill="none" stroke="#FFFFFF" stroke-width="9"/>'
    return s + at(f, x, y, 1.05, a)


TILES = [
    ("run", run, ALL, 4 / 3, .2), ("skip", skip, ALL, 1, .78), ("leap", leap, ALL, 1 / 3, .42), ("gallop", gallop, ALL, 4 / 3, .2),
    ("swim", swim, ALL, 2 / 3, .1), ("dive", dive, ALL, 1 / 3, .42), ("float", float_, ALL, 2 / 3, .1), ("sink", sink, ALL, 1 / 3, .55),
    ("slide", slide, ALL, 1 / 3, .4), ("swing", swing, ALL, 2 / 3, .25), ("ride", ride, ALL, 1, .1), ("drive", drive, ALL, 2 / 3, .1),
    ("row", row, ALL, 2 / 3, .1), ("sail", sail, ALL, 1 / 3, .2), ("fly", fly, ALL, 4 / 3, .05), ("glide", glide, ALL, 1 / 3, .1),
    ("bounce", bounce, ALL, 4 / 3, .3), ("roll", roll, ALL, 2 / 3, .5), ("spin", spin, ALL, 4 / 3, .1), ("slither", slither, ALL, 1, .1),
]

if __name__ == "__main__":
    save("ways-to-move", TILES)
