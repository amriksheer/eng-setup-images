#!/usr/bin/env python3
"""Draws the twenty "Travel" verbs and saves each as a 960 x 960 WebP with no words.

The same girl and the same red suitcase go all the way from packing to unpacking.
Run: python3 draw-travel.py        the grid GIF: python3 ../build-grid-gif.py travel
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Travel"
COLS = 4
COLOURS = 72

HOME, OUT, PORT, ROAD = (CREAM, "#E3C98F"), (SKY, GRASS), ("#DDE6EC", "#AEBECB"), (SKY, "#B9BFC6")
G = 812
STILL_ = dict(th=5, sh=-2, th2=-7, sh2=-10)


def her(size=.88, **k):
    return Person(FAIR, BLACK, "braid", ORANGE, NAVY, **{**dict(sleeve="short", hem=.4, extra="earring", shoe=INK, size=size, big_head=1.12), **k})


def front_(size=.88):
    return Person(FAIR, BLACK, "plaits", ORANGE, NAVY, view="front", sleeve="short", hem=.4, extra="earring", shoe=INK, size=size, big_head=1.12)


def open_case(x, y, z=1.0, lid=1.0):
    """An open suitcase from the front; its floor is y. lid 1 is open, 0 is shut."""
    s = box(-240, -10 - 200 * lid, 480, 60 + 200 * lid, 26, RED[1]) + (box(-214, 14 - 200 * lid, 428, 200 * lid, 16, "#F3C9B8") if lid > .15 else "") + box(-240, 20, 480, 150, 26, RED[0])
    return at(s + box(-60, 80, 120, 30, 12, RED[1]) + oval(-180, 172, 20, 16, INK) + oval(180, 172, 20, 16, INK), x, y - 180 * z, z)


def shirt(x, y, z, c, a=0):
    return at(fill("M-40 -50 L-96 -20 L-74 34 L-50 20 L-50 80 L50 80 L50 20 L74 34 L96 -20 L40 -50 Q0 -20 -40 -50 Z", c[0]) + line("M-40 -50 Q0 -20 40 -50", 8, c[1]), x, y, z, a)


def _case(p, out):
    s = room(HOME, 700) + box(120, 760, 720, 40, 10, WOOD[0]) + box(160, 800, 40, 160, 0, WOOD[1]) + box(760, 800, 40, 160, 0, WOOD[1])
    things_ = (lambda x, y, z: shirt(x, y, z, GREEN), lambda x, y, z: at(box(-30, -70, 60, 140, 14, "#8CC8EE") + box(-20, -92, 40, 30, 6, PALE), x, y, z), lambda x, y, z: shirt(x, y, z, YELLOW), lambda x, y, z: at(box(-60, -44, 120, 88, 8, PURPLE[0]) + box(-44, -30, 88, 14, 0, PALE), x, y, z))
    lid = key(p, (0, 1), (.8, 1), (.9, 0), (1, 0)) if not out else key(p, (0, 0), (.12, 1), (1, 1))
    back_, front_c = open_case(480, 760, 1.0, lid).split(f'<rect x="-240" y="20"', 1)
    s += back_ + "</g>"
    for i, f in enumerate(things_):
        t = (p - .04 - .18 * i) / .2 if not out else 1 - (p - .16 - .18 * i) / .2
        t = min(1, max(0, t))
        x0, y0 = (150, 330, 640, 830)[i], (250, 190, 190, 270)[i]
        if out and t <= 0 or 0 < t < 1 or (not out and t <= 0):
            x, y = x0 + (400 + 54 * i - x0) * t, y0 + (590 - y0) * t - 150 * t * (1 - t)
            s += f(x, y, 1.0)
        elif t >= 1 and lid > .5:
            s += f(400 + 54 * i, 590, .9)
    return s + f'<g transform="translate(480.0 580.0)"><rect x="-240" y="20"' + front_c


def pack(p, m):
    return _case(p, False)


def unpack(p, m):
    return _case(p, True) + window(700, 120, 170, 170, "#F8CBA0")


def wave_goodbye(p, m):
    s = room(OUT, 780) + box(-20, 260, 380, 540, 0, "#F2DFB8") + fill("M-20 270 L180 130 L400 270 Z", RED[1]) + door(100, 470, 150, 310, 0, GREEN)
    a, b = Person(BROWN, GREY, "bun", PURPLE, WHITE, sleeve="short", hem=.6, extra="earring bindi", shoe=INK, size=.8), her(.84)
    q = stand(a, dict(ua=104, la=166 + 24 * sin(p, 2), ua2=6, la2=14, **STILL_), G, 330)
    s += a.draw(q)
    fq = stand(b, dict(ua=104, la=166 - 24 * sin(p, 2), ua2=20, la2=8, **STILL_), G, 300)
    return s + suitcase(800, 830, .62) + flip(b.draw(fq))


def hail_a_taxi(p, m):
    x = key(p, (0, 1300), (.5, 640), (.9, 640), (1, 1300))
    s = room(ROAD, 730) + box(0, 720, 960, 20, 0, STONE[1])
    b = her(.86)
    q = stand(b, dict(ua=130, la=150 + 16 * sin(p, 3), ua2=10, la2=16, **STILL_), 800, 170)
    car = fill("M-190 -110 C-170 -220 -130 -250 -40 -250 L60 -250 C130 -250 170 -200 190 -110 Z", YELLOW[1]) + fill("M-160 -116 C-144 -200 -110 -226 -20 -226 L-20 -116 Z M4 -226 L50 -226 C110 -226 140 -190 156 -116 L4 -116 Z", "#E9F5F9") + box(-290, -120, 580, 130, 40, YELLOW[0]) + box(-290, -60, 580, 20, 0, INK) + box(-50, -296, 100, 46, 10, INK) + box(-36, -286, 72, 26, 6, YELLOW[0]) + "".join(oval(k, 14, 54, 54, INK) + oval(k, 14, 24, 24, STEEL) for k in (-170, 170)) + oval(-280, -80, 18, 22, PALE)
    s += at(car, x, 800, 1.0) + suitcase(300, 826, .6) + b.draw(q)
    return s


def queue(p, m):
    s = room(PORT, 780) + box(760, 460, 200, 340, 12, NAVY[0]) + box(740, 440, 240, 40, 8, NAVY[1]) + at(big_front(DARK, BLACK, "short", mouth=lips("smile", .9)), 860, 350, .95) + line("M60 700 Q220 760 380 700 T700 700", 14, RED[0]) + "".join(line(f"M{x} 830 L{x} 690", 14, YELLOW[1]) for x in (60, 380, 700))
    step_ = key(p, (0, 0), (.4, 0), (.66, 1), (1, 1))
    ppl = (Person(BROWN, BLACK, "short", GREEN, STONE, sleeve="short", shoe=INK, size=.78), Person(FAIR, RED, "turban", BLUE, WHITE, extra="black beard", shoe=INK, size=.8), her(.78), Person(DARK, BLACK, "bun", YELLOW, PURPLE, sleeve="short", hem=.6, shoe=INK, size=.76), Person(WHEAT, BLACK, "short", RED, NAVY, sleeve="short", shoe=INK, size=.76))
    for i, w in enumerate(ppl[::-1]):
        x = -120 + 180 * i + 180 * step_
        if x > 690:
            continue
        s += w.draw(stand(w, {**(gait(p * 4 % 1, 12, 20, 6, 8) if .4 < p < .66 else dict(ua=6, la=20, **STILL_))}, 826, x)) + (suitcase(x - 76, 836, .42) if i == 2 else "")
    return s


def ticket_(x, y, z=1.0, a=0):
    return at(box(-120, -60, 240, 120, 12, PALE) + box(-120, -60, 240, 30, 12, NAVY[0]) + line("M50 -24 L50 54", 6, STONE[1], 'stroke-dasharray="10 10"') + line("M-96 0 L20 0 M-96 28 L-10 28", 9, SLATE) + "".join(line(f"M{70 + 10 * k} -4 L{70 + 10 * k} 40", 5, INK) for k in range(4)), x, y, z, a)


def show_ticket(p, m):
    t = key(p, (0, 0), (.1, 0), (.36, 1), (.9, 1), (1, 0))
    s = room(PORT, 1000)
    s += who(FAIR, BLACK, "plaits", ORANGE, None, (430 + 40 * t, 720 - 90 * t, 400, 850), x=220, y=430, z=1.55, sleeve="short", look=(8, 0))
    s += who(BROWN, BLACK, "short", NAVY, (640, 660, 600, 840), None, x=770, y=400, z=1.6, look=(-7, 7), extra="moustache", hat=fill("M-78 -44 C-100 -112 -50 -124 0 -124 C50 -124 100 -112 78 -44 Z", NAVY[1]) + box(-74, -60, 148, 24, 6, YELLOW[0]) + fill("M-64 -38 Q0 -56 64 -38 Q0 -10 -64 -38 Z", INK))
    s += ticket_(500 + 30 * t, 660 - 90 * t, 1.1, -8) + oval(430 + 40 * t, 720 - 90 * t, 40, 38, FAIR[0])
    return s + (tick(530, 330, 1.0) if .5 < p < .92 else "")


def check_in(p, m):
    x = key(p, (0, 560), (.2, 560), (.86, 1080), (1, 1080)) if p > .16 else 560
    drop_ = key(p, (0, 0), (.16, 1), (1, 1))
    s = room(PORT, 800) + box(420, 660, 560, 60, 12, SLATE) + "".join(oval(460 + 80 * k, 716, 26, 26, STEEL2) for k in range(7)) + box(440, 740, 520, 80, 0, STEEL2)
    s += box(640, 230, 320, 160, 12, NAVY[0]) + at(plane(0, 0, .34, -16), 800, 320) + suitcase(x, 664 - 120 * (1 - drop_), .9) + at(box(-20, -10, 40, 90, 6, PALE) + oval(0, 6, 7, 7, RED[0]), x - 70, 380 - 120 * (1 - drop_), 1, 14)
    b = her(.92)
    q = stand(b, dict(lean=6, head=4, **STILL_), G + 14, 250)
    arm_to(b, q, (min(480, x - 90), 470 - 90 * (1 - drop_)) if p < .3 else (400, 600), "")
    return s + b.draw(q) + arrow(720, 780, 0, 130, 22, PALE)


def wait(p, m):
    s = room(PORT, 790) + window(80, 150, 800, 300, SKY, PALE, "")
    s += plane(-260 + 1400 * p, 260, .4, -6)
    s += box(200, 660, 560, 34, 12, RED[1]) + box(220, 500, 520, 120, 16, RED[0]) + box(250, 690, 24, 140, 0, SLATE) + box(690, 690, 24, 140, 0, SLATE)
    b = her(.84)
    q = dict(x=430, y=640, lean=-8, head=8, ua=30, la=70 + 6 * sin(p), th=86, sh=4 + 12 * max(0, sin(p, 4)), th2=84, sh2=0, ft=-10 * max(0, sin(p, 4)))
    return s + b.draw(q) + suitcase(760, 836, .66) + clock(480, 170, 80, 360 * p / 12 + 60, 360 * p, NAVY[0])


def board(p, m):
    t = key(p, (0, 0), (.9, 1), (1, 1))
    s = room(PORT, 800) + fill("M400 60 C560 40 1000 40 1000 60 L1000 620 C860 640 520 620 430 560 C360 420 360 200 400 60 Z", PALE) + box(560, 210, 150, 290, 40, SLATE) + "".join(oval(800 + 90 * k, 300, 28, 36, WATER) for k in range(2)) + line("M400 560 C520 620 860 640 1000 620", 14, RED[0])
    s += fill("M100 820 L560 500 L720 500 L720 540 L600 540 L220 820 Z", STEEL2) + "".join(line(f"M{150 + 62 * k} {800 - 43 * k} l56 0", 10, STEEL) for k in range(8))
    b = her(.62)
    x, y = 170 + 440 * t, 790 - 290 * t
    s += dots([(x - 60 * k, y + 40 * k + 10) for k in range(1, 4) if x - 60 * k > 120], PALE, 12)
    q = {**gait(p * 4 % 1, 22, 60, 0, 0, 6), "ua": 20, "la": 30, "ua2": -20, "la2": -14}
    q = stand(b, {k: v for k, v in q.items() if k != "high"}, y, x)
    return s + (b.draw(q) + suitcase(x - 70, y + 10, .34) if t < .97 else "")


def fasten_seat_belt(p, m):
    t = key(p, (0, 0), (.1, 0), (.45, 1), (.92, 1), (1, 0))
    s = room((SKY, "#A3C6DC"), 1000) + box(200, 60, 560, 900, 70, NAVY[0]) + box(300, 80, 360, 200, 50, "#5B8DBD") + box(-40, 150, 170, 260, 60, PALE) + box(-20, 180, 120, 200, 46, "#BFE0EE")
    s += who(FAIR, BLACK, "plaits", ORANGE, None, None, y=330, z=1.75, sleeve="short", look=(0, 7))
    x1, x2 = 300 + 140 * t, 700 - 160 * t
    s += line(f"M250 760 L{x1:.0f} 800", 50, SLATE, BUTT) + line(f"M710 760 L{x2:.0f} 800", 50, SLATE, BUTT) + box(x1 - 10, 764, 90, 72, 12, STEEL) + box(x2 - 60, 770, 80, 60, 10, STEEL2) + oval(x1 - 30, 806, 46, 44, FAIR[0]) + oval(x2 + 46, 806, 46, 44, FAIR[0])
    return s + (rays(485, 800, 80, 124, (200, 235, 270, 305, 340), 14, YELLOW[0]) if .46 < p < .7 else "")


def take_off(p, m):
    t = max(0, p - .3) / .7
    x, y = -80 + 900 * p + 200 * t, 700 - 560 * t * t - 120 * t
    s = room((SKY, GRASS), 760) + box(0, 780, 960, 70, 0, SLATE) + marks(PALE, 0, 815, 200, 100) + box(690, 560, 60, 210, 0, STONE[0]) + box(660, 500, 120, 70, 12, NAVY[0]) + cloud(260, 220, .8)
    s += dots([(x - 330 - 60 * k, y + (30 + 26 * k) * min(1, 3 * t)) for k in range(4)], PALE, 15)
    return s + plane(x, y, .82, -26 * min(1, 2.4 * t), True)


def land(p, m):
    t = min(1, p / .6)
    x, y = 60 + 760 * p, 200 + 500 * ease(t)
    s = room((SKY, GRASS), 760) + box(0, 780, 960, 70, 0, SLATE) + marks(PALE, 0, 815, 200, 100) + box(690, 560, 60, 210, 0, STONE[0]) + box(660, 500, 120, 70, 12, NAVY[0]) + cloud(660, 200, .8)
    s += dots([(x - 330 - 60 * k, y - (40 + 34 * k) * (1 - ease(t))) for k in range(4)], PALE, 15)
    if .56 < p < .8:
        s += "".join(oval(x - 90 - 40 * k, 790 - 10 * k, 24 + 8 * k, 14 + 6 * k, STONE[0]) for k in range(3))
    return s + plane(x, y, .82, 9 * (1 - ease(t)) - (5 if t < 1 else 0) * ease(t), True)


def collect_bags(p, m):
    s = room(PORT, 760) + box(560, 200, 340, 330, 20, STEEL2) + box(590, 260, 280, 270, 0, INK) + "".join(line(f"M{606 + 50 * k} 260 L{606 + 50 * k} 520", 38, "#4A545E") for k in range(6))
    s += box(180, 640, 820, 90, 40, SLATE) + "".join(line(f"M{(240 + 130 * k - 130 * (p * 4 % 1)):.0f} 652 l-30 66", 6, "#55616D") for k in range(7))
    lift_ = key(p, (0, 0), (.5, 0), (.72, 1), (.94, 1), (1, 1))
    for k, c in enumerate((GREEN, None, NAVY)):
        x = 760 + 300 * k - 900 * p
        if c:
            s += suitcase(x, 670, .62, c)
    x = max(430, 1060 - 1260 * p)
    s += suitcase(x - 110 * lift_, 670 + 130 * lift_ - 160 * lift_ * (1 - lift_), .72)
    b = her(.9)
    q = stand(b, dict(lean=16 * (1 - lift_) + 2, head=6, **STILL_), G + 14, 190)
    arm_to(b, q, (min(410, x - 40) if lift_ < .05 and p > .3 else 340 - 20 * lift_ if lift_ > .05 else 360, 540 if lift_ < .05 else 420 + 110 * lift_ + 20), "")
    return s + b.draw(q)


def _step(p, on):
    s = room(ROAD, 760) + shift(bus(0, 0, 1.55, GREEN), 560, 850)
    s += box(250, 430, 150, 400, 10, "#4A3A30") + box(260, 750, 130, 26, 6, STEEL2) + box(260, 800, 130, 22, 6, STEEL2)
    t = key(p, (0, 0), (.86, 1), (1, 1))
    b = her(.8)
    if on:
        x, y = 40 + 280 * t, 840 - 80 * max(0, (t - .55) / .45)
        q = stand(b, {**gait(p * 3 % 1, 22, 50, 16, 14)}, y, x)
        return s + b.draw(q) + dots([(x - 60 - 44 * k, 848) for k in range(4) if x - 60 - 44 * k > 0], PALE, 11) + suitcase(x - 86, y + 14, .4) + (arrow(110, 250, 0, 120, 26, PALE))
    x, y = 320 - 280 * t, 760 + 80 * min(1, t / .45)
    q = stand(b, {**gait(p * 3 % 1, 22, 50, 16, 14)}, y, 960 - x)
    return s + flip(b.draw(q)) + dots([(x + 60 + 44 * k, 848) for k in range(4) if x + 60 + 44 * k < 330], PALE, 11) + suitcase(x + 86, y + 14, .4) + arrow(230, 250, 180, 120, 26, PALE)


def get_on(p, m):
    return _step(p, True)


def get_off(p, m):
    return _step(p, False)


def map_(x, y, z=1.0, a=0):
    return at(box(-190, -130, 380, 260, 6, PALE) + box(-190, -130, 127, 260, 0, "#DDEBC0") + box(64, -130, 126, 260, 0, "#DDEBC0") + line("M-170 80 Q-90 -20 0 30 T170 -70", 13, ORANGE[0]) + line("M-120 -120 L-90 120 M90 -120 L60 120", 9, WATER) + fill("M120 -96 C146 -120 170 -90 140 -50 L130 -36 L118 -52 C98 -80 100 -86 120 -96 Z", RED[0]), x, y, z, a)


def get_lost(p, m):
    s = room((MINT, GRASS), 1000)
    look_ = 9 * sin(p)
    post = line("M820 960 L820 180", 26, WOOD[1])
    for k, (y, d, c) in enumerate(((230, 1, RED), (330, -1, NAVY), (430, 1, YELLOW))):
        post += fill(f"M{820 - 90 * d} {y - 36} L{820 + 60 * d} {y - 36} L{820 + 110 * d} {y} L{820 + 60 * d} {y + 36} L{820 - 90 * d} {y + 36} Z", c[0])
    s += post + who(FAIR, BLACK, "plaits", ORANGE, (200, 730, 170, 820), (610, 730, 640, 820), x=400, y=400, z=1.75, sleeve="short", look=(look_, -2), turn=look_ * 1.2, brow=4, angry=-1.6, mouth=mouth("wavy"), tilt=3 * sin(p))
    s += map_(405, 740, 1.1, 180) + oval(206, 740, 40, 38, FAIR[0]) + oval(604, 740, 40, 38, FAIR[0])
    c = "M-40 40 C-90 -20 -40 -70 10 -50 C60 -30 50 30 6 26 C-30 20 -20 -20 10 -16"
    return s + at(line(c, 15, PURPLE[0]), 160, 230, 1.0, 360 * p) + drop(560, 260 + 40 * p, .8, WATER)


def ask_the_way(p, m):
    a = p < .5
    s = room(OUT, 1000)
    s += who(FAIR, BLACK, "plaits", ORANGE, None, (420, 640, 400, 800), x=230, y=430, z=1.55, sleeve="short", look=(8, 0), mouth=lips("open", .5) if a and p * 8 % 1 < .5 else lips("smile", .8), brow=4)
    s += who(DARK, GREY, "short", BLUE, None, (890, 420, 900, 640) if not a else None, x=700, y=430, z=1.55, look=(-7, 0) if a else (7, 0), extra="glasses moustache", mouth=lips("smile", .9) if a or p * 8 % 1 < .5 else lips("open", .5))
    s += map_(440, 700, .62, -6) + oval(420, 650, 38, 36, FAIR[0])
    if a:
        z = min(1, p * 10)
        s += bubble(430, 200, 230 * z, 170 * z, at(fill("M0 40 C-50 -20 -40 -66 0 -66 C40 -66 50 -20 0 40 Z", RED[0]) + oval(0, -28, 15, 15, PALE), 430, 210, .95 * z), (-.5, 1))
    else:
        z = min(1, (p - .5) * 10)
        s += line("M884 420 L960 392", 28, DARK[0]) + bubble(520, 200, 260 * z, 170 * z, shift(line("M-60 50 L-60 -10 Q-60 -34 -36 -34 L40 -34", 20, GREEN[0]) + poly([(36, -66), (80, -34), (36, -2)], GREEN[0]), 510, 204) if z > .9 else "", (.5, 1))
    return s


def take_a_photo(p, m):
    flash = .44 < p < .56
    s = room((SKY, GRASS), 780) + fill("M430 780 L610 300 L790 780 Z", "#9AA9B5") + fill("M556 440 L610 300 L664 440 L630 410 L606 450 L584 414 Z", PALE) + fill("M640 780 L800 420 L980 780 Z", "#B4C0CA") + fill("M760 510 L800 420 L842 510 L812 490 L790 516 Z", PALE) + oval(860, 210, 54, 54, YELLOW[0])
    b = her(1.0)
    q = stand(b, dict(lean=-2, head=2, **STILL_), G + 10, 210)
    arm_to(b, q, (380, 420), "")
    arm_to(b, q, (370, 440), "2")
    s += b.draw(q) + box(366, 330, 40, 120, 8, INK) + box(372, 340, 6, 100, 2, "#5B8DBD") + oval(384, 440, 24, 26, FAIR[0])
    if flash:
        s += rays(430, 380, 40, 130, range(-70, 80, 28), 20, PALE) + oval(424, 380, 34, 34, PALE)
    if p > .6 and p < .95:
        z = min(1, (p - .6) * 8)
        s += at(box(-120, -90, 240, 180, 8, PALE) + box(-104, -76, 208, 130, 0, SKY) + fill("M-80 54 L0 -60 L80 54 Z", "#9AA9B5") + fill("M-24 -26 L0 -60 L24 -26 L8 -34 Z", PALE), 670, 250, z, 8)
    return s


def camp(p, m):
    s = room(("#33456B", "#3F6B4F"), 720) + "".join(star(x, y, .4 + .2 * abs(sin(p + x / 300)), LEMON) for x, y in ((120, 170), (280, 240), (520, 150), (680, 230), (850, 340))) + oval(820, 180, 56, 56, LEMON) + oval(846, 166, 50, 50, "#33456B")
    s += fill("M60 780 L290 380 L560 780 Z", ORANGE[0]) + fill("M290 380 L560 780 L640 740 L370 366 Z", ORANGE[1]) + fill("M220 780 L290 470 L370 780 Z", "#5A3420") + line("M290 380 L280 350", 12, WOOD[1])
    b = her(.62)
    s += at(line("M-70 0 L70 -14 M-70 -14 L70 0", 26, WOOD[1]), 790, 830) + flame(770, 820, 1.0, p) + flame(815, 820, 1.0, p + .4) + flame(792, 822, 1.4, p + .2)
    q = dict(x=600, y=760, lean=8, ua=60, la=80, th=100, sh=-10, ft=0)
    return s + oval(580, 806, 74, 32, WOOD[1]) + b.draw(q)


def refuel(p, m):
    v = key(p, (0, .05), (.85, 1), (.94, 1), (1, .05))
    s = room(ROAD, 780) + box(80, 300, 220, 500, 20, RED[0]) + box(110, 340, 160, 130, 10, PALE) + fill(f"M126 {456 - 100 * v:.0f} h128 v{100 * v:.0f} h-128 Z", GREEN[0]) + box(70, 780, 240, 40, 8, STONE[1]) + drop(190, 560, 1.4, YELLOW[0])
    car = fill("M430 520 C450 400 490 350 580 346 L760 346 C840 350 880 420 910 520 Z", NAVY[1]) + fill("M470 512 C484 430 520 380 590 376 L650 376 L650 512 Z", "#E9F5F9") + fill("M676 376 L750 376 C810 380 840 430 862 512 L676 512 Z", "#E9F5F9") + box(370, 510, 640, 200, 60, NAVY[0]) + oval(530, 724, 80, 80, INK) + oval(530, 724, 38, 38, STEEL) + oval(860, 724, 80, 80, INK) + oval(860, 724, 38, 38, STEEL) + box(410, 556, 60, 60, 10, INK)
    s += car + f'<path d="M300 420 C420 380 380 700 330 640 C300 590 360 560 430 584" fill="none" stroke="{INK}" stroke-width="18"/>' + box(400, 560, 60, 40, 8, SLATE)
    for k in range(3):
        t = (p * 3 + k / 3) % 1
        s += oval(312 + 60 * math.sin(math.pi * t), 430 + 190 * t, 8, 8, YELLOW[0]) if p < .86 else ""
    return s


TILES = [
    ("pack", pack, ALL, 1 / 3, .5), ("wave goodbye", wave_goodbye, ALL, 2 / 3, .1), ("hail a taxi", hail_a_taxi, ALL, 1 / 3, .7), ("queue", queue, ALL, 1 / 3, .1),
    ("show ticket", show_ticket, ALL, 1 / 3, .7), ("check in", check_in, ALL, 1 / 3, .42), ("wait", wait, ALL, 1 / 3, .4), ("board", board, ALL, 1 / 3, .5),
    ("fasten seat belt", fasten_seat_belt, ALL, 1 / 3, .3), ("take off", take_off, ALL, 1 / 3, .62), ("land", land, ALL, 1 / 3, .3), ("collect bags", collect_bags, ALL, 1 / 3, .45),
    ("get on", get_on, ALL, 1 / 3, .6), ("get off", get_off, ALL, 1 / 3, .55), ("get lost", get_lost, ALL, 1 / 3, .2), ("ask the way", ask_the_way, ALL, 1 / 3, .3),
    ("take a photo", take_a_photo, ALL, 1 / 3, .5), ("refuel", refuel, ALL, 1 / 3, .5), ("camp", camp, ALL, 2 / 3, .1), ("unpack", unpack, ALL, 1 / 3, .55),
]

if __name__ == "__main__":
    save("travel", TILES)
