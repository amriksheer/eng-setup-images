#!/usr/bin/env python3
"""Draws the twenty "Make and do" phrases and saves each as a 960 x 960 WebP with no words.

Columns one and three are make (something new is there afterwards), columns two and four are do (a job gets done).
Run: python3 draw-make-and-do.py        the grid GIF: python3 ../build-grid-gif.py make-and-do
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Make and do"
COLS = 4
COLOURS = 76

MAKE = [("#FCEBB8", "#EBCB7A"), ("#FBE0C4", "#E8B888")]                      # warm rooms for make, cool ones for do
DO = [("#D3E7F2", "#A3C6DC"), ("#D5EBD8", "#9CCBA6")]


def make_tea(p, m):
    f = key(p, (0, 0), (.14, 0), (.28, 1), (.74, 1), (.88, 0), (1, 0))
    s = room(MAKE[0], 740)
    s += cup(330, 760, 1.35, RED, False) + oval(330, 560 + 0, 112, 19, "#A8653A" if p > .32 else RED[1])
    if f > .7:
        s += line("M348 330 L340 556", 24, "#B9743F")
    s += line("M196 470 L464 470", 12, STEEL2) + fill("M250 470 C256 548 404 548 410 470 Z", STEEL) + line("M464 470 L560 440", 18, INK)
    if f > .7:
        s += oval(340, 474, 60, 12, "#A8653A")
    pan = fill("M-150 -80 L150 -80 L136 70 Q132 90 110 90 L-110 90 Q-132 90 -136 70 Z", STEEL2) + oval(0, -80, 150, 26, SLATE) + oval(0, -76, 130, 18, "#A8653A") + box(146, -70, 260, 40, 18, INK) + fist(BROWN, (GREEN[0], YELLOW[0]), 330, -50, .85, -58)
    s += at(pan, 540, 250 - 20 * f, 1, -40 * f)
    return s + (steam((250, 420), 430, p, w=16, h=60) if p > .3 else "")


def make_the_bed(p, m):
    t = key(p, (0, 0), (.12, 0), (.6, 1), (.88, 1), (1, 0))
    s = room(MAKE[1], 800) + bed(60, 600, 700, cover=False) + box(110, 550, 170, 62, 30, "#F4EFE4") + box(110, 560, 170, 50, 26, PALE)
    x0 = 560 - 270 * t                                                        # the edge of the cover comes up to the pillow
    s += fill(f"M{x0:.0f} 596 " + (f"q40 {-90 * (1 - t):.0f} 80 {-20 * (1 - t):.0f} q30 {-80 * (1 - t):.0f} 70 0 " if t < .9 else "") + f"L736 {590 - 30 * (1 - t):.0f} L736 690 L{x0:.0f} 690 Z", NAVY[0]) + line(f"M{x0:.0f} 600 L{x0:.0f} 686", 26, "#5B8DBD")
    g = woman(.86)
    q = stand(g, dict(lean=22 - 6 * t, head=6, th=14, sh=0, th2=-10, sh2=-14), 830, 0)
    q["x"] = 840 - 150 * t
    # she faces left: draw her turned round
    who_ = Person(BROWN, BLACK, "bun", RED, YELLOW, view="side", sleeve="short", hem=.6, extra="earring bindi", shoe=INK, size=.86)
    q["x"] = 960 - q["x"]
    arm_to(who_, q, (960 - x0 - 6, 600), "", False)
    arm_to(who_, q, (960 - x0 - 6, 640), "2", False)
    return s + flip(who_.draw(q))


def make_a_mess(p, m):
    s = room(MAKE[0], 700)
    things = [(150, 780, "blot", RED[0]), (780, 800, "blot", GREEN[0]), (260, 300, "blot", NAVY[0]), (820, 420, "blot", ORANGE[0]), (330, 830, "cube", GREEN), (640, 820, "cube", RED), (860, 700, "cube", NAVY), (90, 560, "blot", PURPLE[0]), (700, 230, "blot", YELLOW[1])]
    for k, (x, y, w, c) in enumerate(things):
        t = min(1, max(0, (p - .06 - .08 * k) / .1)) if p < .95 else 0
        if t <= 0:
            continue
        if w == "blot":
            s += at(oval(0, 0, 60, 46, c) + "".join(oval(80 * math.cos(a), 62 * math.sin(a), 15, 13, c) for a in (0, 1.2, 2.3, 3.4, 4.9)) + oval(30, 20, 40, 34, c), x, y, t)
        else:
            s += at(box(-46, -46, 92, 92, 12, c[0]) + box(-28, -28, 56, 56, 8, c[1]), 480 + (x - 480) * t, y - 160 * t * (1 - t), 1, 200 * t)
    up = sin(p, 2)
    kid = who(FAIR, BLACK, "baby", YELLOW, (250 - 10 * up, 520 - 60 * up), (710 + 10 * up, 520 + 60 * up), y=400, z=2.0, sleeve="short", wide=.86, mouth=lips("grin", .9), brow=5, cheeks="#E9967A")
    s += kid + oval(420, 380, 34, 22, RED[0]) + oval(560, 460, 26, 20, NAVY[0]) + oval(500, 700, 60, 40, GREEN[0]) + oval(400, 640, 30, 22, RED[0])
    return s


def make_a_noise(p, m):
    q = p * 3 % 1
    hit = 1 - abs(2 * q - 1)
    s = room(MAKE[1], 1000)
    a = 34 * hit
    drum = oval(480, 640, 230, 60, "#F4EFE4") + fill("M250 640 L270 840 C300 900 660 900 690 840 L710 640 C680 710 280 710 250 640 Z", RED[0]) + line("M262 730 C320 790 640 790 698 730", 14, YELLOW[0])
    b = who(WHEAT, BLACK, "short", GREEN, (240, 560 + 20 * hit), (720, 580 - 20 * hit), y=300, z=1.7, sleeve="short", eyes=(0, 0) if hit > .5 else (1, 1), shut="tight", mouth=lips("grin", 1.2), brow=4)
    sticks = line(f"M240 {560 + 20 * hit:.0f} L{400} {520 + 116 * hit:.0f}", 24, WOOD[0]) + oval(404, 520 + 112 * hit, 24, 22, WOOD[0]) + line(f"M720 {580 - 20 * hit:.0f} L560 {630 - 116 * hit:.0f}", 24, WOOD[0]) + oval(556, 632 - 112 * hit, 24, 22, WOOD[0])
    s += b + drum + sticks + oval(240, 560 + 20 * hit, 44, 44, WHEAT[0]) + oval(720, 580 - 20 * hit, 44, 44, WHEAT[0])
    r = 40 * hit
    for k in (-1, 1):
        for y, d in ((250, -60), (380, 0), (510, 40)):
            s += line(f"M{480 + k * (320 + r):.0f} {y} l{k * 90} {d}", 26, RED[0] if hit > .4 else YELLOW[1])
    return s


def make_a_call(p, m):
    s = room(MAKE[0], 1000)
    w = p * 3 % 1
    s += who(DARK, BLACK, "bun", PURPLE, None, (612, 360, 740, 600), x=440, y=330, z=2.0, mouth=lips("open", .5) if w < .5 else lips("smile", .9), look=(5, 0), extra="earring", tilt=6)
    s += at(box(-34, -80, 68, 160, 16, INK) + box(-24, -64, 48, 122, 6, "#5B8DBD"), 590, 344, 1.05, 10) + "".join(line(f"M632 {372 + 26 * k} L{588} {368 + 26 * k}", 26, DARK[0]) for k in range(3))
    for k in range(3):
        if (p * 3 % 1) * 3.4 > k:
            r = 70 + 50 * k
            s += line(f"M{690 + r * .7:.0f} {290 - r * .7:.0f} A{r} {r} 0 0 1 {690 + r * .7:.0f} {290 + r * .7:.0f}", 20, ORANGE[1])
    return s


def make_a_mistake(p, m):
    t = p > .36
    s = room(MAKE[1], 1000)
    s += who(FAIR, BLACK, "short", NAVY, None, (690, 250, 830, 480) if t else (560, 700, 760, 760), x=560, y=330, z=1.9, eyes=(1.2, 1.2) if t else (1, 1), look=(-6, 6), mouth=mouth("teeth") if t else lips("flat"), brow=8 if t else 0, angry=-1.2 if t else 0)
    sheet = box(-190, -200, 380, 400, 12, PALE)
    for k in range(3):
        y = -140 + 110 * k
        sheet += (oval(-120, y, 34, 34, GREEN[0]) + box(-46, y - 32, 64, 64, 8, YELLOW[0]) + (oval(86, y, 34, 34, GREEN[0]) if k < 2 else poly([(86, y - 38), (124, y + 30), (48, y + 30)], PURPLE[0])))
        if k < 2:
            sheet += line(f"M140 {y} l14 18 l24 -36", 12, GREEN[1])
    if t:
        z = key(p, (.36, 0), (.46, 1.2), (.54, 1), (1, 1))
        sheet += at(ring(0, 0, 78, 14, RED[0]) + line("M-34 -34 L34 34 M34 -34 L-34 34", 18, RED[0]), 86, 84, z)
    return s + at(sheet, 290, 610, 1.15, -7) + ("" if t else oval(560, 700, 44, 44, FAIR[0]) + line("M560 700 L430 720", 16, YELLOW[1]))


def make_a_list(p, m):
    n = min(4.0, max(0, (p - .04) * 5)) if p < .94 else 0
    s = room(MAKE[0], 1000) + at(box(-270, -340, 540, 760, 16, PALE) + box(-270, -340, 540, 60, 16, RED[0]) + "".join(oval(-200 + 80 * k, -340, 12, 24, STEEL2) for k in range(6)), 440, 480)
    for k in range(4):
        y = 260 + 130 * k
        t = min(1, max(0, n - k))
        if t > 0:
            s += box(214, y - 24, 48, 48, 8, "none", f'stroke="{GREEN[0]}" stroke-width="10"') + line(f"M300 {y} L{300 + (330 - 50 * (k % 2)) * t:.0f} {y}", 22, SLATE)
    k = min(3, int(n))
    t = min(1, n - k) if p < .94 else 0
    x, y = 300 + (330 - 50 * (k % 2)) * t, 260 + 130 * k
    h = line("M0 0 L110 -120", 26, YELLOW[0]) + line("M0 0 L20 -22", 26, INK) + line("M160 60 L700 890", 110, WHEAT[0]) + line("M270 230 L700 890", 156, GREEN[0], BUTT) + fill("M50 -60 C90 -110 190 -80 210 0 C220 70 160 110 110 100 C60 90 30 0 50 -60 Z", WHEAT[0]) + line("M80 -90 Q30 -80 40 -30 M80 60 Q20 60 30 14", 42, WHEAT[0])
    return s + shift(h, x, y)


def make_friends(p, m):
    t = key(p, (0, 0), (.34, 1), (.92, 1), (1, 0))
    s = room(MAKE[1], 800)
    a, b = boy(.9, top=GREEN, bottom=NAVY, legs="shorts", big_head=1.25), Person(DARK, BLACK, "braid", YELLOW, RED, sleeve="short", hem=.5, extra="earring", shoe=INK, size=.9, big_head=1.25)
    g = 6 * sin(p, 3) if t > .98 else 0
    s2 = ""
    for who_, k in ((a, 0), (b, 1)):
        w = p * 3 % 1 if t < .98 else 0
        q = gait(w, 20, 30, 14, 12) if t < .98 else dict(th=5, sh=-2, th2=-7, sh2=-10, ua2=6, la2=12)
        x = 100 + 190 * t
        q = stand(who_, {**q}, 810, x)
        if t > .6:
            arm_to(who_, q, (484, 570 + g), "", False)
        s2 += flip(who_.draw(q)) if k else who_.draw(q)
    s += shadow(300, 830, 90, MAKE[1][1]) + s2
    if t > .98:
        z = key(p, (.34, 0), (.48, 1), (1, 1))
        s += rays(480, 520, 90 * z, 180 * z, (235, 258, 282, 305), 18, YELLOW[1]) + star(480, 210 - 10 * sin(p, 2), 1.7 * z) + star(390, 250, .9 * z) + star(570, 250, .9 * z)
    return s


def make_a_wish(p, m):
    s = room(MAKE[0], 1000)
    s += who(BROWN, BLACK, "plaits", PURPLE, (420, 600, 300, 720), (470, 600, 600, 720), x=440, y=400, z=1.9, eyes=(0, 0), shut="up", mouth=lips("smile", .8), sleeve="short", extra="bindi")
    s += box(120, 800, 640, 200, 20, PALE) + "".join(oval(190 + 100 * k, 806, 46, 40, PINK) for k in range(6)) + oval(445, 585, 52, 62, BROWN[0]) + line("M445 536 L445 630", 5, BROWN[1])
    for k in range(5):
        x = 200 + 120 * k
        if k != 2:
            s += box(x - 12, 690, 24, 110, 6, (GREEN[0], RED[0], NAVY[0], ORANGE[0], GREEN[0])[k]) + flame(x, 690, .55, p + k * .2)
    z = key(p, (0, .85), (.5, 1), (1, .85))
    bike = ring(-70, 30, 42, 11, INK) + ring(70, 30, 42, 11, INK) + line("M-70 30 L-26 -34 L48 -34 L10 30 L-70 30 M-26 -34 L10 30 M48 -34 L70 30 M44 -60 L70 -62 M-44 -46 L-12 -46", 10, RED[0])
    return s + thought(760, 240, 330 * z, 240 * z, at(bike, 760, 240, z * 1.05)) + star(620 + 10 * m, 110, 1.2 * z) + star(920, 400, .9 * z)


def make_money(p, m):
    s = room(MAKE[1], 1000)
    s += box(40, 70, 880, 90, 0, RED[0]) + "".join(fill(f"M{40 + 110 * k} 160 h110 q0 62 -55 62 q-55 0 -55 -62 Z", PALE if k % 2 else RED[0]) for k in range(8))
    s += who(FAIR, ORANGE, "turban", GREEN, (250, 640, 200, 700), None, x=360, y=370, z=1.6, extra="black beard moustache", mouth=lips("grin", .7), cheeks="")
    s += table(720, WOOD) + "".join(glass(100 + 90 * k, 720, .6, .8, ORANGE[0]) for k in range(2))
    n = int(p * 7) if p < .95 else 6
    s += box(600, 700, 250, 26, 10, STEEL2)
    for k in range(min(6, n)):
        for j, x in enumerate((660, 790)):
            if j == 0 or k < n - 1:
                s += box(x - 56, 672 - 34 * k, 112, 32, 12, YELLOW[1]) + box(x - 56, 672 - 34 * k, 112, 14, 7, YELLOW[0])
    if n < 6:
        t = p * 7 % 1
        s += coin(480 + 180 * t, 520 - 220 * t * (1 - t) * 2 + (150 - 34 * n) * t, 38)
    return s + money(740, 800, 1.0, -4)


# ---------- do ----------
def do_the_dishes(p, m):
    s = room(DO[0], 640)
    s += box(620, 420, 300, 24, 8, STEEL2) + "".join(at(oval(0, 0, 26, 104, PALE) + oval(6, 0, 16, 80, STONE[0]), 670 + 60 * k, 330, 1, 12) for k in range(4))
    s += line("M250 640 L250 260 Q250 190 320 190 Q380 190 380 250", 34, STEEL2) + box(362, 262, 36, 330, 10, "#8FCBEE")
    s += box(60, 600, 840, 400, 30, STEEL) + box(110, 640, 740, 330, 30, STEEL2) + fill("M110 760 q46 -40 92 0 t92 0 t92 0 t92 0 t92 0 t92 0 t92 0 t92 0 V970 H110 Z", WATER)
    a = 2 * math.pi * p * 2
    s += oval(480, 640, 190, 176, STONE[1]) + oval(480, 632, 190, 176, PALE) + oval(480, 632, 130, 118, "#EDE6D8")
    s += "".join(oval(480 + 100 * math.cos(k * 1.1), 632 + 90 * math.sin(k * 1.1), 22 + 5 * (k % 3), 20 + 5 * (k % 3), "#D6EEFB") for k in range(6))
    x, y = 500 + 56 * math.cos(a), 620 + 46 * math.sin(a)
    s += arm(WHEAT, YELLOW, ((-40, 900), (120, 860), (310, 700)), 96, .66, 60) + box(x - 70, y - 40, 140, 80, 18, YELLOW[0]) + box(x - 70, y + 14, 140, 30, 12, GREEN[0]) + arm(WHEAT, YELLOW, ((1040, 960), (900, 860), (x + 40, y - 20)), 96, .66, 62)
    for k in range(6):
        t = (p + k / 6) % 1
        s += ring(int(160 + 130 * k), int(700 - 330 * t), 14 + 5 * (k % 3), 6, PALE)
    return s


def do_the_laundry(p, m):
    s = room(DO[1], 800) + box(330, 200, 520, 610, 30, PALE) + box(330, 200, 520, 110, 30, STEEL) + oval(760, 254, 28, 28, NAVY[0]) + box(370, 236, 150, 38, 10, STEEL2)
    s += oval(590, 550, 206, 206, STEEL2) + oval(590, 550, 172, 172, "#BFE0EE")
    a = 360 * p
    s += turn(oval(540, 610, 84, 60, RED[0]) + oval(650, 620, 74, 56, YELLOW[0]) + oval(660, 500, 70, 60, NAVY[0]) + oval(530, 490, 66, 56, PURPLE[0]) + line("M490 550 q50 40 100 0 t100 0", 16, PALE), a, 590, 550)
    s += "".join(oval(590 + 130 * math.cos(k * .9 + 6.28 * p), 550 + 130 * math.sin(k * .9 + 6.28 * p), 14, 14, PALE) for k in range(7)) + ring(590, 550, 190, 34, STEEL)
    s += fill("M50 640 L300 640 L276 830 L74 830 Z", WOOD[0]) + "".join(line(f"M{60 + 5 * k} {680 + 46 * k} L{292 - 5 * k} {680 + 46 * k}", 9, WOOD[1]) for k in range(3))
    s += fill("M60 640 C60 560 140 540 170 590 C190 520 290 550 292 640 Z", ORANGE[0]) + fill("M150 640 C160 580 230 580 240 640 Z", PALE) + fill("M80 640 C90 600 140 600 150 640 Z", GREEN[0])
    return s


def do_the_ironing(p, m):
    x = 330 + 250 * m
    s = room(DO[0], 1000) + line("M300 640 L640 960 M660 640 L320 960", 26, STEEL2) + fill("M60 560 L820 560 Q900 570 910 610 Q900 640 820 640 L60 640 Q40 600 60 560 Z", NAVY[0]) + box(60, 548, 820, 30, 15, "#5B8DBD")
    s += fill("M170 556 L190 470 Q196 440 240 446 L640 446 Q700 450 750 556 Z", YELLOW[0]) + fill("M640 446 Q700 450 750 556 L640 556 Z", YELLOW[1])
    for k in range(6):                                                        # the creases go where the iron has been
        cx = 250 + 70 * k
        if cx > x + 60 and p < .5:
            s += line(f"M{cx} 470 q24 20 0 40 t0 36", 10, YELLOW[1])
    s += at(fill("M-150 90 L150 90 Q150 0 40 -14 L-130 -14 Q-150 -10 -150 20 Z", RED[0]) + box(-156, 80, 312, 24, 8, STEEL2) + line("M-110 -20 Q-110 -90 -40 -90 L50 -90 Q90 -90 90 -20", 34, RED[1]) + fist(DARK, (GREEN[0], YELLOW[0]), -10, -92, .82, 190), x, 455)
    return s + steam((x - 180, x - 230) if p < .5 else (x + 190, x + 240), 430, p * 2, w=18, h=56)


def do_homework(p, m):
    s = room(DO[1], 1000) + window(80, 130, 230, 230, "#33475B", PALE, oval(230, 210, 34, 34, LEMON) + star(140, 190, .4) + star(170, 300, .3))
    s += who(FAIR, BLACK, "plaits", RED, (370, 720, 300, 760), (600 + 24 * sin(p, 4), 706 + 8 * sin(p, 2), 720, 740), x=500, y=390, z=1.8, sleeve="short", look=(2, 8))
    s += table(770, WOOD) + poly([(330, 780), (670, 780), (640, 690), (360, 690)], PALE) + line("M500 690 L500 780", 6, STONE[0]) + "".join(line(f"M{380} {712 + 20 * k} L480 {712 + 20 * k}", 8, NAVY[0]) for k in range(3)) + line(f"M520 712 L{560 + 60 * (p < .5) * p * 2:.0f} 712", 8, NAVY[0])
    x, y = 600 + 24 * sin(p, 4), 706 + 8 * sin(p, 2)
    s += line(f"M{x - 34:.0f} {y + 20:.0f} L{x + 40:.0f} {y - 60:.0f}", 16, YELLOW[0]) + oval(x, y, 40, 38, FAIR[0]) + oval(370, 730, 42, 36, FAIR[0])
    s += "".join(box(90 + 8 * (k % 2), 726 - 42 * k, 180, 40, 6, c[0]) + box(100 + 8 * (k % 2), 740 - 42 * k, 162, 10, 0, PALE) for k, c in enumerate((GREEN, ORANGE, NAVY)))
    s += line("M850 770 L850 600 L760 500", 20, SLATE) + fill("M700 460 L800 420 L830 520 L700 560 Z", YELLOW[0]) + fill("M704 556 L830 516 L800 770 L560 770 Z", PALE, 'fill-opacity=".35"')
    return s


def do_exercise(p, m):
    up = m
    w = Person(DARK, BLACK, "short", RED, NAVY, view="front", sleeve="short", legs="shorts", shoe=PALE, size=.98, big_head=1.05)
    s = room(DO[0], 800) + shadow(480, 836, 170 - 60 * up, DO[0][1].replace("A3", "8A")) + box(150, 846, 660, 26, 13, GREEN[0])
    q = dict(x=480, y=530 - 60 * math.sin(math.pi * (p * 2 % 1)), ua=20 + 135 * up, la=24 + 146 * up, th=4 + 24 * up, sh=4 + 26 * up)
    body = w.draw(q, mouth="smile")
    s += body
    for n in ("", "2"):
        x, y = w.at["hand" + n]
        s += box(x - 62, y - 10, 124, 20, 8, SLATE) + box(x - 74, y - 34, 30, 68, 8, INK) + box(x + 44, y - 34, 30, 68, 8, INK) + oval(x, y, 28, 28, DARK[0])
    return s + drop(270, 200 + 60 * m, .8, WATER) + drop(690, 220 + 60 * m, .8, WATER)


def do_the_shopping(p, m):
    s = room(DO[1], 800)
    for y in (180, 330, 480):
        s += box(0, y + 74, 960, 18, 0, WOOD[1]) + "".join(box((90 * k - 90 * 2 * p) % 1080 - 90, y + (k % 2) * 14, 60, 74 - (k % 2) * 14, 8, (RED[0], YELLOW[0], NAVY[0], GREEN[0], ORANGE[0], PURPLE[0])[k % 6]) for k in range(12))
    w = woman(.9)
    q = stand(w, gait(p * 2 % 1, 20, 34, 0, 0), 812, 250)
    arm_to(w, q, (420, 520), "")
    arm_to(w, q, (420, 520), "2")
    s += shadow(480, 834, 330, DO[1][1])
    cart = line("M420 520 L470 520 L520 740 L830 740", 18, SLATE) + fill("M474 540 L850 540 L800 700 L510 700 Z", STEEL3) + "".join(line(f"M{520 + 60 * k} 540 L{540 + 50 * k} 700", 7, STEEL2) for k in range(6)) + line("M474 540 L850 540 L800 700 L510 700 Z M490 620 L826 620", 10, STEEL2) + oval(560, 786, 30, 30, INK) + oval(780, 786, 30, 30, INK) + oval(560, 786, 12, 12, STEEL) + oval(780, 786, 12, 12, STEEL)
    food = "".join(line(f"M700 530 L{690 + 24 * k} 410", 22, GREEN[k % 2]) for k in range(4)) + box(520, 420, 84, 130, 10, RED[0]) + box(520, 450, 84, 34, 0, PALE) + box(610, 440, 60, 110, 10, "#8CC8EE") + oval(800, 520, 44, 40, ORANGE[0]) + at(box(-24, -90, 48, 130, 20, WOOD[0]), 650, 470, 1, 16)
    return s + food + cart + w.draw(q)


def do_your_hair(p, m):
    t = p * 2 % 1
    y = 210 + 330 * ease(t)
    s = room(DO[0], 1000) + oval(480, 480, 420, 450, WOOD[1]) + oval(480, 480, 384, 414, "#E9F5F9") + line("M200 330 L330 170 M210 430 L400 200", 18, PALE)
    s += who(WHEAT, BLACK, "long", ORANGE, None, None, x=450, y=400, z=2.0, look=(5, 0), mouth=lips("smile", 1), tilt=-5, sleeve="short")
    x = 612 + 26 * math.sin(math.pi * t)
    s += line(f"M{566} 330 C620 420 {610} 560 600 680", 64, BLACK[0]) + "".join(line(f"M{576 + 14 * k} 350 C{620 + 10 * k} 440 {610 + 10 * k} 560 {590 + 14 * k} 670", 4, BLACK[1]) for k in range(3))
    s += arm(WHEAT, ORANGE, ((650, 700), (900, 780), (x + 110, y + 10)), 84, .34, 50)
    return s + at(box(-30, -80, 36, 160, 10, RED[0]) + "".join(line(f"M-30 {-66 + 22 * k} L-76 {-66 + 22 * k}", 10, RED[1]) for k in range(7)) + box(0, -20, 130, 40, 18, RED[0]), x, y, 1.1, 6) + oval(x + 110, y + 10, 46, 46, WHEAT[0])


def do_a_puzzle(p, m):
    t = key(p, (0, 0), (.1, 0), (.55, 1), (.85, 1), (1, 0))
    s = room(DO[1], 1000)
    cols = [["#8CC8EE", "#8CC8EE", YELLOW[0]], ["#8CC8EE", RED[0], "#8CC8EE"], [GREEN[0], GREEN[0], GREEN[1]]]

    def piece(c, r, col, edge=PALE):
        x, y = 0, 0
        g = box(-105, -95, 210, 190, 0, col, f'stroke="{edge}" stroke-width="8"')
        if c < 2:
            g += oval(118, 0, 32, 30, col, f'stroke="{edge}" stroke-width="8"') + box(80, -28, 30, 56, 0, col)
        if r < 2:
            g += oval(0, 106, 30, 30, col, f'stroke="{edge}" stroke-width="8"') + box(-26, 70, 52, 30, 0, col)
        return shift(g, x, y)

    s += box(130, 150, 670, 610, 20, WOOD[1])
    for r in (2, 1, 0):
        for c in (2, 1, 0):
            x, y = 255 + 210 * c, 265 + 190 * r
            if (c, r) == (1, 1):
                s += box(x - 105, y - 95, 210, 190, 0, "#7A4B22")
            else:
                s += shift(piece(c, r, cols[r][c]), x, y)
    x, y = 465 + 250 * (1 - t), 455 + 260 * (1 - t)
    s += at(piece(1, 1, RED[0], YELLOW[0] if t > .97 else PALE), x, y, 1, 22 * (1 - t))
    lift = 0 if p < .6 else key(p, (.6, 0), (.72, 1), (1, 1)) * 90
    h = line("M150 130 L460 440", 108, BROWN[0]) + line("M280 260 L520 500", 152, YELLOW[0], BUTT) + fill("M40 20 C80 -40 190 0 200 90 C200 170 120 180 70 140 C30 100 10 60 40 20 Z", BROWN[0]) + line("M70 40 L-10 -10 M60 90 L-20 50", 44, BROWN[0]) + oval(-14, -12, 12, 12, NAIL[BROWN]) + oval(-24, 48, 12, 12, NAIL[BROWN])
    s += shift(h, x + 40 + lift, y + 40 + lift)
    if t > .97:
        s += rays(465, 455, 150, 200, range(0, 360, 45), 14, YELLOW[0])
    return s


def do_the_cleaning(p, m):
    k = sin(p)
    s = room(DO[0], 760) + sofa(560, 700, 380, ORANGE) + window(90, 140, 220, 220)
    w = woman(.9, top=GREEN, bottom=PURPLE)
    q = stand(w, dict(lean=14 + 5 * k, head=6, th=22, sh=4, th2=-14, sh2=-22), 830, 330)
    fx = 610 + 110 * k
    hx, hy = 470 + 40 * k, 510
    arm_to(w, q, (hx, hy), "")
    arm_to(w, q, (hx - 36, hy - 110), "2")
    s += fill("M120 850 L880 850 L880 882 L120 882 Z", "#BFE0EE") + "".join(star(x, y, .7, PALE) for x, y in ((240, 850), (560, 868), (860, 846)))
    mop = line(f"M{hx - 60:.0f} {hy - 180:.0f} L{fx:.0f} 800", 20, WOOD[0]) + "".join(line(f"M{fx:.0f} 790 L{fx - 70 + 28 * j - 20 * cos(p):.0f} 850", 26, PALE if j % 2 else STEEL) for j in range(6)) + box(fx - 40, 770, 80, 34, 12, RED[0])
    bucket = fill("M60 660 L230 660 L210 840 L80 840 Z", RED[0]) + oval(145, 660, 85, 20, WATER)
    return s + bucket + mop + w.draw(q)


def do_the_gardening(p, m):
    s = room((SKY, "#B9834E"), 720) + box(0, 700, 960, 40, 0, GRASS2) + oval(840, 180, 56, 56, YELLOW[0])
    for k, x in enumerate((560, 700, 840)):
        g = 1 + .05 * sin(p + k * .2)
        s += line(f"M{x} 800 L{x} {800 - 170 * g:.0f}", 14, GREEN[1]) + oval(x - 26, 740, 30, 14, GREEN[0]) + oval(x + 26, 720, 30, 14, GREEN[0]) + "".join(oval(x + 36 * math.cos(a), 800 - 190 * g + 36 * math.sin(a), 24, 24, (RED[0], PURPLE[0], PALE)[k]) for a in (0, 1.26, 2.5, 3.77, 5)) + oval(x, 800 - 190 * g, 20, 20, YELLOW[0])
    w = man(.92)
    q = stand(w, dict(lean=10, head=8, th=12, sh=-4, th2=-12, sh2=-20), 830, 210)
    arm_to(w, q, (400, 470), "")
    arm_to(w, q, (330, 430), "2")
    can = fill("M-90 -60 L70 -60 L80 80 L-100 80 Z", GREEN[0]) + line("M74 40 L190 -50", 26, GREEN[1]) + fill("M170 -84 L226 -48 L196 -10 L160 -50 Z", GREEN[1]) + line("M-80 -60 C-60 -150 60 -150 60 -60", 18, GREEN[1])
    s += at(can, 420, 520, .9, 18)
    for k in range(12):
        t = (p * 2 + k * .27) % 1
        x0 = 600 + 7 * k
        s += drop(x0 + 60 * t, 520 + 270 * t, .4, WATER)
    return s + w.draw(q)


TILES = [
    ("make tea", make_tea, ALL, 1 / 3, .5), ("do the dishes", do_the_dishes, ALL, 2 / 3, .1), ("make the bed", make_the_bed, ALL, 1 / 3, .45), ("do the laundry", do_the_laundry, ALL, 2 / 3, .1),
    ("make a mess", make_a_mess, ALL, 1 / 3, .9), ("do the cleaning", do_the_cleaning, ALL, 2 / 3, .2), ("make a list", make_a_list, ALL, 1 / 3, .75), ("do the shopping", do_the_shopping, ALL, 1 / 3, .1),
    ("make a mistake", make_a_mistake, ALL, 1 / 3, .7), ("do homework", do_homework, ALL, 1 / 3, .4), ("make a noise", make_a_noise, ALL, 2 / 3, .17), ("do exercise", do_exercise, ALL, 2 / 3, .5),
    ("make a call", make_a_call, ALL, 1 / 3, .32), ("do your hair", do_your_hair, ALL, 1 / 3, .25), ("make friends", make_friends, ALL, 1 / 3, .7), ("do the ironing", do_the_ironing, ALL, 1 / 3, .25),
    ("make a wish", make_a_wish, ALL, 2 / 3, .5), ("do a puzzle", do_a_puzzle, ALL, 1 / 3, .35), ("make money", make_money, ALL, 1 / 3, .75), ("do the gardening", do_the_gardening, ALL, 2 / 3, .1),
]

if __name__ == "__main__":
    save("make-and-do", TILES)
