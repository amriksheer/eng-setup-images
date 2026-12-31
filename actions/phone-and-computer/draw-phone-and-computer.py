#!/usr/bin/env python3
"""Draws the twenty "Phone and computer" verbs and saves each as a 960 x 960 WebP with no words, on the screens as well.

Run: python3 draw-phone-and-computer.py        the grid GIF: python3 ../build-grid-gif.py phone-and-computer
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Phone and computer"
COLS = 4
COLOURS = 72

A, B, C, D = LEMON, "#D5E6F3", "#D6EBD6", "#E6DDF2"
APPS = (RED[0], YELLOW[0], GREEN[0], NAVY[0], PURPLE[0], ORANGE[0], "#5FA9DC", "#7D8B95", "#E88B9B")


def back(c):
    return box(0, 0, 960, 960, 0, c)


def tip(x, y, skin=WHEAT, cloth=GREEN, z=1.0, two=False):
    """A hand from the lower right whose first finger touches x y."""
    s = line("M250 250 L560 700", 104, skin[0]) + line("M370 425 L620 790", 152, cloth[0], BUTT) + line("M308 470 L436 384", 22, cloth[1])
    s += fill("M90 170 C100 90 200 70 260 130 C320 200 310 290 250 310 C170 320 80 250 90 170 Z", skin[0]) + line("M130 170 Q60 100 6 22", 46, skin[0]) + oval(6, 18, 13, 15, NAIL[skin])
    s += "".join(line(f"M{150 + 6 * k} {190 + 40 * k} L{96 + 8 * k} {188 + 38 * k}", 42, skin[0]) for k in range(3)) + "".join(line(f"M{92 + 6 * k} {208 + 38 * k} L{140 + 6 * k} {210 + 38 * k}", 4, skin[1]) for k in range(2))
    s += line("M150 260 Q80 220 40 150", 42, skin[0]) + oval(38, 146, 12, 13, NAIL[skin]) if two else ""
    return at(s, x, y, z)


def touch(x, y, t):
    """The ring that spreads from a touch, t from 0 to 1."""
    return f'<circle cx="{x}" cy="{y}" r="{20 + 70 * t:.0f}" fill="none" stroke="{NAVY[0]}" stroke-width="10" stroke-opacity="{max(0, 1 - t):.2f}"/>' if 0 < t < 1 else ""


def icons(dx=0, w=264, only=9):
    return "".join(box(-108 + 78 * (k % 3) + dx, -200 + 90 * (k // 3), 58, 58, 16, APPS[k]) for k in range(only))


def clip(inner, name):
    return f'<clipPath id="{name}"><rect x="-132" y="-245" width="264" height="490" rx="18"/></clipPath><g clip-path="url(#{name})">{inner}</g>'


def picture(x, y, w, h, c=SKY):
    return box(x, y, w, h, 10, c) + fill(f"M{x} {y + h} L{x + w * .35:.0f} {y + h * .4:.0f} L{x + w * .55:.0f} {y + h * .7:.0f} L{x + w * .7:.0f} {y + h * .5:.0f} L{x + w} {y + h} Z", GREEN[0]) + oval(x + w * .76, y + h * .26, w * .09, w * .09, YELLOW[0])


def tap_(p, m):
    q = p * 2 % 1
    d = key(q, (0, 1), (.3, 0), (.5, 0), (1, 1))
    on = .3 < q < .9
    s = back(A) + phone(420, 480, 1.35, 0, icons() + (box(-36, -116, 70, 70, 18, GREEN[1]) if on else ""))
    return s + touch(418, 372, (q - .3) / .5) + tip(420 + 40 * d, 384 + 50 * d)


def swipe(p, m):
    t = key(p, (0, 0), (.15, 0), (.5, 1), (.75, 1), (1, 0))
    dx = -264 * t if p < .75 else 0
    s = back(B) + phone(420, 480, 1.35, 0, clip(shift(picture(-120, -200, 240, 260), dx, 0) + shift(box(-120, -200, 240, 260, 10, PINK) + heart(0, -70, 2.0), dx + 264, 0) + box(-60, 120, 120, 14, 7, STONE[0]), "sw") if p < .75 else clip(shift(box(-120, -200, 240, 260, 10, PINK) + heart(0, -70, 2.0), 0, 0) + box(-60, 120, 120, 14, 7, STONE[0]), "sw"))
    x = 560 - 300 * t if p < .75 else 260 + 300 * (1 - t)
    lift_ = 60 * math.sin(math.pi * (p - .75) / .25) if p > .75 else 0
    return s + (dots([(x + 44 + 40 * k, 560) for k in range(int(6 * t))], NAVY[0], 13) if p < .6 else "") + tip(x, 560 + lift_)


def scroll(p, m):
    t = key(p, (0, 0), (.12, 0), (.5, 1), (.7, 1), (1, 0))
    dy = -330 * t
    page = "".join(box(-116, -230 + 165 * k, 232, 148, 12, (PINK, SKY, MINT, SAND, LILAC)[k]) + oval(-84, -200 + 165 * k, 18, 18, APPS[k]) + box(-56, -208 + 165 * k, 120, 14, 7, SLATE) + box(-96, -160 + 165 * k, 190, 12, 6, PALE) + box(-96, -136 + 165 * k, 140, 12, 6, PALE) for k in range(5))
    s = back(C) + phone(420, 480, 1.35, 0, clip(shift(page, 0, dy), "sc"))
    y = 640 - 320 * t
    return s + arrow(170, 640, -90, 260, 26, PALE) + tip(470, y)


def zoom_in(p, m):
    t = key(p, (0, 0), (.15, 0), (.6, 1), (.85, 1), (1, 0))
    z = 1 + 1.5 * t
    s = back(D) + phone(420, 480, 1.35, 0, clip(box(-132, -245, 264, 490, 0, SKY) + at(fill("M-100 120 L0 -30 L100 120 Z", "#9AA9B5") + box(-28, 40, 56, 80, 0, RED[0]) + fill("M-40 44 L0 6 L40 44 Z", RED[1]) + box(-10, 84, 20, 36, 0, WOOD[1]), 0, -20, z), "zo"))
    d = 40 + 120 * t
    c = WHEAT
    x1, y1, x2, y2 = 420 - d, 500 + d * .4, 420 + d, 500 - d
    s += line(f"M760 1040 L640 780", 110, c[0]) + line("M800 1100 L720 940", 156, GREEN[0], BUTT) + oval(620, 740, 90, 84, c[0]) + line(f"M580 760 Q{(x1 + 560) / 2:.0f} {700} {x1:.0f} {y1:.0f}", 52, c[0]) + oval(x1, y1, 14, 14, NAIL[c]) + line(f"M630 690 Q{(x2 + 700) / 2:.0f} 560 {x2:.0f} {y2:.0f}", 46, c[0]) + oval(x2, y2 - 2, 12, 14, NAIL[c])
    return s + (arrow(420, 440, -45, 60 + 40 * t, 16, NAVY[0]) + arrow(390, 520, 158, 60 + 40 * t, 16, NAVY[0]) if 0 < t < 1 else "")


def lock(x, y, z, open_):
    return at((line("M-40 -10 L-40 -56 Q-40 -96 0 -96 Q40 -96 40 -56" + (" L40 -10" if not open_ else ""), 20, STEEL2) if not open_ else line("M-40 -10 L-40 -76 Q-40 -116 0 -116 Q40 -116 40 -84", 20, STEEL2)) + box(-66, -16, 132, 110, 18, YELLOW[0]) + oval(0, 30, 15, 15, INK) + line("M0 34 L0 60", 12, INK), x, y, z)


def unlock(p, m):
    o = p > .5
    s = back(A) + phone(420, 480, 1.35, 0, box(-132, -245, 264, 490, 18, "#BFD9EA" if not o else PALE) + (icons() if p > .72 else lock(0, -90, 1.1, o)) + "".join(f'<circle cx="0" cy="150" r="{r}" fill="none" stroke="{GREEN[0] if o else SLATE}" stroke-width="7"/>' for r in (14, 28, 42)))
    d = 0 if .2 < p < .62 else 1
    return s + touch(420, 682, (p - .24) / .3) + tip(424 + 40 * d, 690 + 40 * d)


def charge(p, m):
    t = key(p, (0, 0), (.08, 0), (.24, 1), (.94, 1), (1, 0))
    n = 0 if p < .24 else min(4, 1 + int((p - .24) / .15))
    lvl = "".join(box(-58, 76 - 48 * k, 116, 38, 8, GREEN[0] if n > 1 else RED[0]) for k in range(max(1, n)))
    s = back(B) + phone(480, 390, 1.25, 0, box(-132, -245, 264, 490, 18, SLATE) + box(-76, -92, 152, 226, 22, "none", f'stroke="{PALE}" stroke-width="12"') + box(-32, -118, 64, 24, 8, PALE) + lvl + (fill("M14 -190 L-34 -156 L-6 -156 L-14 -126 L34 -164 L6 -164 Z", YELLOW[0]) if n else ""))
    y = 850 - 80 * t
    return s + line(f"M480 {y + 60:.0f} L480 1000", 22, PALE) + box(446, y, 68, 90, 12, PALE) + box(460, y - 26, 40, 30, 4, STEEL2) + (line(f"M560 {y + 30:.0f} L700 1000", 100, WHEAT[0]) + oval(560, y + 40, 54, 48, WHEAT[0]) + line(f"M540 {y + 26:.0f} L506 {y + 30:.0f} M540 {y + 56:.0f} L506 {y + 60:.0f}", 30, WHEAT[0]) if p < .4 or p > .92 else "")


def ear(p, skin, cloth, hair, style, up=1.0, talk=True, bg=A, waves_=True, **f):
    """Someone with the phone at the ear."""
    w = p * 3 % 1
    x, y = 612, 380 + 420 * (1 - up)
    s = back(bg) + who(skin, hair, style, cloth, None, (x + 10, y + 20, 760, 660), x=430, y=350, z=2.0, look=(6 * (1 - up), 7 * (1 - up)), mouth=(lips("open", .5) if w < .5 else lips("smile", .9)) if talk else lips("smile", .8), **f)
    s += at(box(-34, -86, 68, 172, 16, INK) + box(-24, -70, 48, 130, 6, "#5B8DBD"), x, y, 1.0, 8) + "".join(line(f"M{x + 40} {y + 8 + 28 * k} L{x - 4} {y + 4 + 28 * k}", 27, skin[0]) for k in range(3))
    return s


def call(p, m):
    s = ear(p, FAIR, RED, BLACK, "short", talk=False, extra="moustache")
    for k in range(3):
        if (p * 3 % 1) * 3.6 > k:
            r = 60 + 52 * k
            s += line(f"M{690 + r * .6:.0f} {330 - r * .75:.0f} A{r} {r} 0 0 1 {690 + r * .6:.0f} {330 + r * .75:.0f}", 20, GREEN[0])
    return s


def handset(x, y, z, a, c):
    return at(fill("M-70 -20 C-90 -60 -40 -80 -20 -44 C-10 -30 10 -30 20 -44 C40 -80 90 -60 70 -20 C40 24 -40 24 -70 -20 Z", c), x, y, z, a)


def buttons(p, accept):
    """The two round call buttons of a ringing phone."""
    return at(big_front(DARK, BLACK, "bun", mouth=lips("smile", .9)), 0, -110, .9) + oval(-66, 150, 44, 44, GREEN[0]) + handset(-66, 156, .42, -45, PALE) + oval(66, 150, 44, 44, RED[0]) + handset(66, 158, .42, 180, PALE)


def answer(p, m):
    ringing = p < .42
    j = 7 * sin(p, 9) if ringing else 0
    face_ = buttons(p, True) if p < .56 else box(-132, -245, 264, 490, 18, GREEN[0]) + at(big_front(DARK, BLACK, "bun", mouth=lips("open", .5) if p * 8 % 1 < .5 else lips("grin", .8)), 0, -60, 1.1)
    s = back(C) + phone(420, 470, 1.3, j, face_)
    if ringing:
        s += "".join(line(f"M{420 + k * (230 + 40 * i)} {330 - 20 * i} q{k * 30} 70 0 {140 + 40 * i}", 16, NAVY[0]) for k in (-1, 1) for i in range(2))
    d = 0 if .4 < p < .54 else min(1, abs(p - .47) * 5)
    return s + touch(334, 665, (p - .42) / .2) + tip(340 + 60 * d, 672 + 60 * d)


def hang_up(p, m):
    done = p > .5
    face_ = (box(-132, -245, 264, 490, 18, "#CFE0D2") + at(big_front(DARK, BLACK, "bun", mouth=lips("smile", .9)), 0, -110, .9) + oval(0, 150, 52, 52, RED[0]) + handset(0, 160, .5, 180, PALE)) if not done else box(-132, -245, 264, 490, 18, SLATE) + handset(0, 0, 1.0, 180, RED[0])
    s = back(D) + phone(420, 470, 1.3, 0, face_)
    d = 0 if .4 < p < .56 else min(1, abs(p - .48) * 5)
    return s + touch(420, 665, (p - .42) / .2) + tip(424 + 60 * d, 672 + 60 * d)


def text(p, m):
    n = p * 5
    msgs = ((-1, 130, 60), (1, 150, 60), (-1, 100, 60), (1, 160, 60))
    s_ = box(-132, -245, 264, 490, 18, "#E7EEF2")
    for k, (side_, w, h) in enumerate(msgs):
        if n > k + .4:
            x = -118 if side_ < 0 else 118 - w
            s_ += box(x, -220 + 80 * k, w, h, 20, PALE if side_ < 0 else "#8FD0A6") + box(x + 18, -198 + 80 * k, w - 36, 9, 4, SLATE) + box(x + 18, -180 + 80 * k, (w - 36) * .6, 9, 4, SLATE)
    s_ += box(-132, 116, 264, 129, 0, STONE[0]) + "".join(box(-120 + 41 * i, 128 + 38 * j, 34, 30, 6, PALE) for i in range(6) for j in range(3))
    s = back(A) + phone(480, 430, 1.35, 0, s_)
    for k in (-1, 1):
        b = 22 * max(0, sin(p + (0 if k > 0 else .08), 6))
        s += line(f"M{480 + k * 330} 1010 L{480 + k * 260} 760", 100, BROWN[0]) + line(f"M{480 + k * 250} 760 Q{480 + k * 200} {660} {480 + k * 70} {680 + b:.0f}", 54, BROWN[0]) + oval(480 + k * 68, 680 + b, 15, 14, NAIL[BROWN]) + line(f"M{480 + k * 340} 1040 L{480 + k * 300} 900", 146, YELLOW[k > 0], BUTT)
    return s


def selfie(p, m):
    f = .42 < p < .54
    s = room(("#F8D9C0", GRASS), 700) + tree(130, 720, 1.0) + who(FAIR, BLACK, "long", PURPLE, (250, 830, 250, 830), (800, 330, 800, 560), x=440, y=390, z=1.9, sleeve="short", mouth=lips("grin", 1.0) if p > .25 else lips("smile", .8), eyes=(1, 1), look=(6, -3), tilt=-5, brow=4)
    s += box(790, 170, 40, 200, 10, INK) + line("M816 330 L780 330 M816 300 L780 296", 28, FAIR[0]) + line("M300 700 L262 560 M300 700 L330 556", 30, FAIR[0]) + oval(300, 720, 46, 44, FAIR[0])
    return s + (rays(780, 230, 40, 150, range(110, 260, 28), 22, PALE) + oval(780, 230, 38, 38, PALE) if f else "")


# ---------- the computer ----------
def screen(inner="", c=PALE, z=1.0, y=0):
    """A desk screen, 640 x 420 inside, with its foot."""
    return box(420, 690, 120, 90, 0, STEEL2) + box(330, 770, 300, 26, 12, STEEL2) + box(130, 170, 700, 530, 26, SLATE) + box(156, 196, 648, 450, 8, c) + inner


def cursor(x, y, z=1.0):
    return at(fill("M0 0 L0 74 L18 58 L32 90 L48 82 L34 52 L58 50 Z", PALE, f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"'), x, y, z)


def folder(x, y, z=1.0, c=YELLOW, a=0):
    return at(box(-70, -56, 70, 40, 8, c[1]) + box(-70, -40, 140, 100, 10, c[0]), x, y, z, a)


def page(x, y, z=1.0, a=0):
    return at(fill("M-52 -70 L24 -70 L52 -42 L52 70 L-52 70 Z", PALE, f'stroke="{SLATE}" stroke-width="7"') + line("M-30 -20 L30 -20 M-30 8 L30 8 M-30 36 L10 36", 9, NAVY[0]), x, y, z, a)


def click(p, m):
    q = p * 2 % 1
    down = .4 < q < .6
    s = back(B)
    s += line("M480 40 C470 140 520 180 490 280", 14, SLATE)
    s += fill("M300 560 C290 360 380 270 480 270 C580 270 670 360 660 560 C670 780 600 860 480 860 C360 860 290 780 300 560 Z", PALE) + line("M480 280 L480 500 M306 510 Q480 560 654 510", 9, STONE[1]) + box(462, 330, 36, 90, 18, SLATE)
    if down:
        s += fill("M308 506 C310 370 390 284 472 278 L472 528 Q390 532 308 506 Z", "#8CC8EE") + rays(390, 300, 80, 150, (190, 222, 254), 20, ORANGE[0])
    y = 14 * down
    c = BROWN
    s += line("M480 1100 L480 860", 150, c[0]) + line("M480 1120 L480 960", 200, RED[0], BUTT) + fill("M340 760 C340 650 620 650 620 760 C630 880 570 930 480 930 C390 930 330 880 340 760 Z", c[0]) + "".join(line(f"M{370 + 74 * k} 740 Q{364 + 74 * k} 600 {376 + 72 * k} {(460 if k < 2 else 520) + (y if k == 0 else 0)}", 56, c[0]) + oval(376 + 72 * k, (456 if k < 2 else 516) + (y if k == 0 else 0), 16, 19, NAIL[c]) for k in range(4)) + line("M350 800 Q270 760 286 660", 50, c[0])
    return s


def type_(p, m):
    s = back(D) + box(90, 330, 780, 330, 26, SLATE)
    hit = int(p * 12) % 12
    keys_ = [(r, c) for r in range(3) for c in range(9)]
    hot = keys_[(hit * 7 + 3) % 27], keys_[(hit * 11 + 14) % 27]
    s += "".join(box(120 + 82 * c, 356 + 72 * r, 70, 60, 10, ORANGE[0] if (r, c) in hot else PALE) for r, c in keys_) + box(270, 574, 420, 58, 10, PALE)
    s += box(200, 110, 560, 170, 14, PALE) + "".join(line(f"M236 {150 + 44 * k} l{max(0, min(1, p * 3.4 - k)) * (480 - 70 * (k % 2)):.0f} 0", 14, NAVY[0]) for k in range(3) if p * 3.4 > k)
    c = FAIR
    for k in (-1, 1):
        s += line(f"M{480 + k * 260} 1050 L{480 + k * 190} 790", 116, c[0]) + line(f"M{480 + k * 270} 1090 L{480 + k * 226} 930", 164, NAVY[0], BUTT) + oval(480 + k * 180, 750, 92, 74, c[0])
        for i in range(4):
            b = 26 * (int(p * 12 + i * 2 + (k > 0)) % 4 == 0)
            s += line(f"M{480 + k * (120 + 42 * i)} 740 Q{480 + k * (110 + 44 * i)} 640 {480 + k * (90 + 50 * i)} {560 + 10 * abs(i - 1) + b}", 40, c[0])
    return s


def drag(p, m):
    t = key(p, (0, 0), (.15, 0), (.6, 1), (.94, 1), (1, 0))
    x, y = 280 + 370 * t, 330 + 170 * t
    s = back(A) + screen(folder(660, 520, 1.6), "#BFD9EA")
    s += page(280, 330, 1.1).replace("<g ", '<g opacity=".35" ', 1) + (dots([(x - 60 - 34 * k, y - 28 - 16 * k) for k in range(int(8 * t))], PALE, 13) if t < 1 else "")
    return s + (page(x, y, 1.1 - .35 * max(0, t - .7) / .3, 4) if p < .66 or p > .95 else "") + cursor(x + 14, y + 10, 1.25)


def delete(p, m):
    t = key(p, (0, 0), (.1, 0), (.5, 1), (.94, 1), (1, 0))
    s = back(B) + screen("", "#F3E1DA")
    x, y = 300 + 330 * t, 320 + 160 * t - 260 * t * (1 - t)
    bin_ = fill("M-90 -70 L90 -70 L74 120 Q72 134 56 134 L-56 134 Q-72 134 -74 120 Z", STEEL2) + "".join(line(f"M{-40 + 40 * k} -40 L{-34 + 34 * k} 104", 12, STEEL) for k in range(3))
    lid = key(p, (0, 0), (.12, 1), (.5, 1), (.6, 0), (1, 0))
    pg = page(x, y, 1.0 - .4 * t, 70 * t) if t < 1 else ""
    return s + pg + at(bin_, 640, 500, 1.0) + at(box(-104, -30, 208, 26, 10, SLATE) + box(-30, -50, 60, 24, 8, SLATE), 640 + 40 * lid, 430 - 70 * lid, 1, 30 * lid) + (cross(270, 330, .8) if p > .6 and p < .93 else "")


def _cloud_move(p, down):
    s = back(C) + screen("", "#DCEBF5") + cloud(480, 300, 1.25)
    t = p * 2 % 1
    y0, y1 = (360, 560) if down else (560, 360)
    n = min(1, p / .85)
    s += box(300, 590, 360, 30, 15, STONE[0]) + box(300, 590, 360 * n, 30, 15, GREEN[0])
    y = y0 + (y1 - y0) * ease(t)
    s += box(462, y - 60 if down else y - 20, 36, 80, 6, NAVY[0]) + (poly([(410, y + 10), (550, y + 10), (480, y + 84)], NAVY[0]) if down else poly([(410, y - 10), (550, y - 10), (480, y - 84)], NAVY[0]))
    return s


def download(p, m):
    return _cloud_move(p, True)


def upload(p, m):
    return _cloud_move(p, False)


def search(p, m):
    n = p * 1.6
    s = back(D) + screen(box(210, 250, 540, 84, 42, PALE, f'stroke="{NAVY[0]}" stroke-width="10"') + ring(690, 288, 20, 9, NAVY[0]) + line("M704 302 L722 320", 10, NAVY[0]) + line(f"M250 292 l{min(1, n * 2) * 330:.0f} 0", 14, SLATE), "#EEF3F6")
    for k in range(3):
        if n > .7 + .18 * k:
            s += box(210, 370 + 88 * k, 90, 70, 8, (PINK, MINT, SAND)[k]) + box(320, 380 + 88 * k, 330, 16, 8, NAVY[0]) + box(320, 412 + 88 * k, 230, 12, 6, STONE[1])
    a = 2 * math.pi * p
    x, y = 620 + 90 * math.cos(a), 520 + 60 * math.sin(a)
    return s + line(f"M{x + 80:.0f} {y + 90:.0f} L{x + 190:.0f} {y + 220:.0f}", 44, WOOD[1]) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="118" fill="#FFFFFF" fill-opacity=".45" stroke="{SLATE}" stroke-width="26"/>' + line(f"M{x - 70:.0f} {y - 40:.0f} Q{x - 46:.0f} {y - 80:.0f} {x:.0f} {y - 84:.0f}", 14, PALE)


def mute(p, m):
    off = p > .45 and p < .95
    s = back(A) + at(box(-60, -160, 120, 230, 60, SLATE if off else NAVY[0]) + "".join(line(f"M-34 {-100 + 40 * k} L34 {-100 + 40 * k}", 9, STEEL2 if off else "#8CC8EE") for k in range(3)) + line("M-110 0 C-110 150 110 150 110 0 M0 116 L0 190 M-70 190 L70 190", 24, SLATE), 400, 420, 1.35)
    if not off:
        w = p * 5 % 1
        s += "".join(line(f"M{400 + k * (170 + 50 * i)} {290 - 24 * i} q{k * 40} 80 0 {160 + 48 * i}", 20, GREEN[0]) for k in (-1, 1) for i in range(2) if w * 2.6 > i)
    else:
        s += line("M210 190 L590 640", 60, A) + line("M210 190 L590 640", 34, RED[0])
    d = 0 if .4 < p < .56 else min(1, abs(p - .48) * 5)
    return s + tip(520 + 100 * d, 560 + 100 * d, FAIR, PURPLE)


def print_(p, m):
    t = p % 1
    h = 250 * min(1, t / .8)
    s = room((B, "#A3C6DC"), 800) + box(340, 170, 280, 230, 6, PALE) + box(200, 370, 560, 260, 34, STEEL2) + box(200, 370, 560, 70, 30, SLATE) + box(250, 560, 460, 40, 10, INK) + oval(690, 490, 18, 18, GREEN[0] if t * 6 % 1 < .5 else YELLOW[0])
    s += f'<clipPath id="pr"><rect x="200" y="582" width="560" height="400"/></clipPath><g clip-path="url(#pr)">' + shift(box(300, 330, 360, 250, 4, PALE) + picture(330, 350, 300, 130) + line("M330 520 L620 520 M330 550 L520 550", 13, SLATE), 0, h) + "</g>"
    return s + arrow(830, 620, 90, 130, 24, PALE)


TILES = [
    ("unlock", unlock, ALL, 1 / 3, .55), ("tap", tap_, ALL, 1, .2), ("swipe", swipe, ALL, 1 / 3, .36), ("scroll", scroll, ALL, 1 / 3, .36),
    ("zoom in", zoom_in, ALL, 1 / 3, .55), ("text", text, ALL, 1 / 3, .8), ("call", call, ALL, 1 / 3, .3), ("answer", answer, ALL, 1 / 3, .3),
    ("hang up", hang_up, ALL, 1 / 3, .47), ("take a selfie", selfie, ALL, 1 / 3, .48), ("charge", charge, ALL, 1 / 3, .6), ("mute", mute, ALL, 1 / 3, .6),
    ("type", type_, ALL, 1 / 3, .6), ("click", click, ALL, 2 / 3, .25), ("drag", drag, ALL, 1 / 3, .4), ("search", search, ALL, 1 / 3, .75),
    ("download", download, ALL, 1 / 3, .3), ("upload", upload, ALL, 1 / 3, .3), ("delete", delete, ALL, 1 / 3, .35), ("print", print_, ALL, 1 / 3, .6),
]

if __name__ == "__main__":
    save("phone-and-computer", TILES)
