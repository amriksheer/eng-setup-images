#!/usr/bin/env python3
"""Draws the "IN" phrases and saves each as a 960 x 960 WebP with no words.

Only phrases whose meaning still goes in are here: into a car, a house, a hole, a socket or a ring of friends, or, in "stay in", not out.
Left out, because the picture would be only the idea and not the small word: "give in" (yield), "take in" (understand), "call in", "roll in",
"get caught in", "keep in touch", "check in" (only a hotel desk), and the uses of "in" with a time, a language or a colour.
Run: python3 draw-in.py        the grid GIF: python3 ../build-grid-gif.py in
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "IN"
COLOURS = 80

A, B, C, D = ("#E0D8F3", "#B7A6DC"), ("#EBDDF4", "#C7A9DC"), ("#DADCF6", "#A9AEE0"), ("#F0E3F1", "#D1B2D4")
WAY = "#5B3E9A"


def he(size=.86, **k):
    return boy(size, top=NAVY, bottom=STONE, **k)


def me(size=.86, view="side"):
    return Person(FAIR, BLACK, "braid" if view == "side" else "plaits", YELLOW, RED, view=view, sleeve="short", hem=.5, extra="earring", shoe=INK, size=size, big_head=1.12)


def get_in(q):
    """The door of the car is open; he bends and gets into the seat; the door shuts."""
    s = room(A, 780)
    walk_, sit, shut = part(q, .02, .3), go(q, .32, .56), go(q, .6, .72)
    if q > .97:
        walk_ = sit = shut = 0
    z = 1.75
    x0, y0 = 560, 850
    P = lambda x, y: (x0 + x * z, y0 + y * z)                                  # noqa: E731
    b = he(.72)
    s += shadow(560, 858, 360, A[1])
    s += at(fill("M-150 -130 C-120 -220 -80 -240 -20 -240 L40 -240 C100 -240 130 -200 160 -130 Z", RED[1]) + fill("M-122 -134 C-104 -196 -70 -214 -14 -214 L-6 -214 L-6 -134 Z M14 -134 L14 -214 L40 -214 C84 -214 104 -186 126 -134 Z", "#F7F1FF")
            + fill("M-216 -60 C-222 -120 -190 -138 -150 -138 L150 -138 C196 -132 222 -110 220 -50 L214 -30 L-210 -30 Z", RED[0]), x0, y0, z)
    s += at(fill("M-128 -138 L-108 -186 Q-92 -214 -14 -216 L4 -216 L4 -34 L-84 -34 Q-90 -80 -128 -90 Z", "#4A2A33") + box(-92, -92, 80, 26, 10, WOOD[0]) + at(box(-14, -84, 26, 92, 12, WOOD[0]), -92, -76, 1, -8) + line("M4 -120 L-24 -136", 8, INK), x0, y0, z)
    out = dict(two_walk(b, walk_ * 2, 0, 836)) if 0 < walk_ < 1 else still(b, 0, 836)
    x = 60 + 170 * walk_
    seat = dict(lean=-6, head=2, ua=50, la=90, th=80, sh=10, x=436, y=742)
    out.update(x=x)
    pose = mix(out, seat, sit) if sit else out
    if 0 < sit < 1:
        pose["lean"] = pose.get("lean", 0) + 34 * math.sin(math.pi * sit)
    w = b.draw(pose)
    leaf = fill("M-128 -138 L-108 -186 Q-92 -214 -14 -216 L4 -216 L4 -34 L-84 -34 Q-90 -80 -128 -90 Z", RED[0]) + fill("M-112 -140 L-96 -184 Q-84 -202 -14 -204 L-6 -204 L-6 -140 Z", "#D7EEF6") + box(-108, -118, 34, 9, 4, RED[1])
    s += w if shut < .4 else ""
    s += at("".join(oval(k, -34, 50, 50, INK) + oval(k, -34, 24, 24, STEEL) for k in (-150, 128)) + oval(206, -92, 14, 16, YELLOW[0]), x0, y0, z)
    if shut > .02:
        s += at(group(leaf, f"translate(4 0) scale({shut:.2f} 1) translate(-4 0)"), x0, y0, z) + at(oval(-150, -34, 50, 50, INK) + oval(-150, -34, 24, 24, STEEL), x0, y0, z)
        if shut > .9:                                                         # he sits behind the glass
            s += '<clipPath id="gi"><path d="M364 605 L392 528 Q413 496 536 493 L550 493 L550 605 Z"/></clipPath><g clip-path="url(#gi)">' + w + "</g>"
    else:
        s += at(fill("M4 -216 L60 -232 L60 -22 L4 -34 Z", RED[1]) + fill("M10 -204 L52 -216 L52 -146 L10 -140 Z", "#D7EEF6"), x0, y0, z)
        s += way("M90 170 Q250 130 330 250", WAY) + tip(350, 300, 66, WAY)
    return s


def come_in(q):
    """The door opens, she beckons, and he steps over the sill into the room."""
    t = part(q, .1, .7)
    s = room(B, 800) + box(0, 0, 330, 800, 0, "#BFE0EE") + box(0, 700, 330, 260, 0, GRASS) + box(330, 0, 40, 330, 0, "#A98BC4") + box(330, 300, 60, 40, 0, "#A98BC4") + box(320, 800, 80, 30, 6, WOOD[1])
    s += fill("M392 330 L480 296 L480 860 L392 812 Z", RED[0]) + oval(462, 590, 10, 13, YELLOW[0])
    b, g = he(.86), me(.86)
    x = 90 + 430 * t
    if q > .97:
        x = 90
    gq = still(g, 830, left=True, ua=74, la=100 + 60 * abs(sin(q, 3)))
    w = b.draw(two_walk(b, t * 3.5, x) if 0 < t < 1 else still(b, x))
    s += shadow(830, 838, 90, B[1]) + flip(g.draw(gq)) + shadow(x, 838, 90, B[1] if x > 330 else GRASS2) + w
    return s + way("M200 160 L520 160", WAY) + tip(570, 160, 0, WAY)


def let_in(q):
    """The dog waits in the rain; she opens the door and lets it in."""
    op = go(q, .18, .34) - go(q, .95, 1)
    t = part(q, .38, .74)
    s = room(C, 800) + box(0, 0, 400, 960, 0, "#7F9DB8") + box(0, 780, 400, 180, 0, "#64839E") + rain(q * 3, "#C9DEEC", 14, 0, 390, 60, 780) + box(400, 0, 46, 300, 0, "#8C8FCB") + box(394, 280, 58, 34, 0, "#8C8FCB")
    x = 190 + 400 * t if q < .96 else 190
    g = me(.9)
    gq = still(g, 840, left=True)
    hx = 420 + 110 * op
    if t < .9:
        arm_to(g, gq, (960 - hx - 70, 570), "")
    s += shadow(840, 838, 90, C[1])
    d = shadow(x, 842, 110, "#56748D" if x < 400 else C[1]) + dog(x, 830, .78, q * 9, 1 if 0 < t < 1 else 0, tail=sin(q, 6), item="")
    s += box(400, 800, 46, 34, 4, WOOD[1])
    leaf = fill(f"M446 314 L{446 + 110 * op:.0f} {314 + 34 * op:.0f} L{446 + 110 * op:.0f} {810 + 46 * op:.0f} L446 810 Z", WOOD[0]) if op > .1 else box(400, 314, 46, 490, 0, WOOD[0])
    s += leaf + flip(g.draw(gq)) + d
    return s + (way("M250 170 L540 170", WAY) + tip(590, 170, 0, WAY) if op > .5 else "")


def put_in(q):
    """A coin goes into the slot of the money box."""
    t = go(q, .3, .52)
    s = room(D, 740) + shadow(460, 838, 290, D[1])
    c = 0 if q > .95 else t
    y = 260 + 250 * c
    if y < 505:
        s += oval(450, y, 78, 78, YELLOW[1]) + oval(450, y, 58, 58, YELLOW[0]) + oval(430, y - 20, 14, 14, PALE)
    pig = line("M300 760 L300 830 M390 780 L390 836 M560 780 L560 836 M640 750 L640 826", 58, "#D98A94") + oval(470, 650, 270, 170, "#F2A9B0") + fill("M660 520 L720 440 L744 560 Z", "#D98A94") + oval(724, 630, 70, 62, "#F2A9B0") + oval(772, 640, 34, 44, "#D98A94") + oval(766, 626, 6, 9, INK) + oval(782, 650, 6, 9, INK) + oval(676, 584, 10, 12, INK) + line("M204 630 q-50 -10 -40 -56 q30 -20 30 16", 14, "#D98A94") + box(366, 484, 170, 22, 11, "#8C4A55") + oval(380, 600, 60, 24, "#F9CDD1")
    s += pig
    h = go(q, .42, .6) - go(q, .94, 1)
    s += shift(line("M540 210 L1000 30", 104, FAIR[0]) + line("M720 136 L1030 16", 144, YELLOW[1], BUTT) + line("M560 190 L476 224", 46, FAIR[0]) + line("M580 236 L500 268", 46, FAIR[0]), 40 * h, 250 * min(c, .55) - 160 * h)
    return s + (way("M290 200 L290 370", WAY) + tip(290, 430, 90, WAY) if q < .97 else "")


def plug_in(q):
    """The two pins go into the socket, and the lamp on the table lights."""
    t = go(q, .1, .36) - go(q, .92, 1)
    lit = .36 < q < .93
    s = room(A, 740)
    # the socket is seen from the side, on the right wall
    s += box(800, 0, 160, 960, 0, "#C9BBE8") + box(744, 380, 60, 260, 12, PALE) + box(760, 442, 60, 26, 0, INK) + box(760, 552, 60, 26, 0, INK) + box(740, 372, 20, 276, 10, STONE[1])
    s += oval(200, 250, 190, 190, "#FFF3C4") if lit else ""
    s += fill("M120 330 L160 180 L240 180 L280 330 Z", YELLOW[0] if lit else "#B9B2C6") + line("M200 330 L200 520", 18, WOOD[1]) + box(130, 516, 140, 30, 12, WOOD[1]) + (rays(200, 260, 150, 200, (180, 215, 250, 290, 325, 0), 16, YELLOW[0]) if lit else "") + box(40, 546, 330, 26, 8, WOOD[0]) + line("M70 572 L70 840 M340 572 L340 840", 24, WOOD[1])
    px = 440 + 146 * t
    s += line(f"M210 530 C330 560 300 700 {px - 60:.0f} 510", 16, INK)
    s += box(px + 80, 446, 84 if t < .9 else 60, 18, 4, STEEL2) + box(px + 80, 556, 84 if t < .9 else 60, 18, 4, STEEL2) + fill(f"M{px - 60:.0f} 480 L{px + 10:.0f} 410 L{px + 84:.0f} 410 L{px + 84:.0f} 612 L{px + 10:.0f} 612 L{px - 60:.0f} 540 Z", SLATE)
    s += line(f"M{px + 10:.0f} 640 L{px - 110:.0f} 1000", 104, WHEAT[0]) + line(f"M{px - 44:.0f} 800 L{px - 120:.0f} 1030", 144, NAVY[1], BUTT) + "".join(line(f"M{px - 34 + 46 * k:.0f} 640 L{px - 26 + 42 * k:.0f} {470 + 10 * abs(k - 1)}", 44, WHEAT[0]) for k in range(3)) + oval(px + 8, 640, 74, 50, WHEAT[0])
    return s + (way("M460 300 L650 300", WAY) + tip(700, 300, 0, WAY) if q < .95 else "")


def hand_in(q):
    """The pupil lays the finished work in the teacher's tray, on top of the others."""
    t = go(q, .14, .44) - go(q, .96, 1)
    s = room(B, 780) + box(300, 120, 420, 240, 12, WOOD[1]) + box(316, 136, 388, 208, 4, GREEN[1]) + line("M360 200 L560 200 M360 250 L500 250", 11, "#BFD9C6")
    tch = Person(FAIR, GREY, "bun", PURPLE, PURPLE, extra="glasses", sleeve="long", size=.9, shoe=INK)
    s += flip(tch.draw(dict(x=100, y=640, lean=4, ua=30, la=80, ua2=20, la2=80, th=80, sh=0)))
    s += box(400, 640, 560, 34, 8, WOOD[0]) + box(430, 674, 510, 220, 0, WOOD[1])
    s += box(470, 596, 260, 44, 8, SLATE) + "".join(box(490 - 4 * k, 584 - 12 * k, 216, 12, 2, (PALE, "#EDE6D8")[k % 2]) for k in range(3))
    b = he(.8)
    pose = still(b, 200)
    hx, hy = 330 + 150 * t, 540 - 30 * math.sin(math.pi * t) + 6 * t
    give = q < .5 or q > .97
    if q < .56 or q > .97:
        arm_to(b, pose, (hx, hy), "")
    s += shadow(200, 838, 90, B[1])
    px, py = (hx + 96, hy) if give else (598, 548)
    s += b.draw(pose) + at(box(-108, -8, 216, 16, 2, PALE) + box(-108, 2, 216, 8, 2, "#CFC6DD"), px, py, 1, -10 * (1 - t)) + at(box(-10, -10, 20, 20, 10, RED[0]), px + 80, py - 4)
    return s + (way("M330 430 Q440 360 560 420", WAY) + tip(590, 456, 50, WAY) if q < .97 else "")


def fill_in(q):
    return box(0, 0, 960, 960, 0, D[0]) + shift(_fill(q), 0, 56)


def _fill(q):
    """A hole in the road; spade by spade the earth goes in until it is level."""
    t = part(q, .06, .82)
    if q > .96:
        t = 0
    s = box(0, 620, 960, 340, 0, "#A97C50") + box(0, 620, 960, 30, 0, GRASS) + "".join(oval(x, y, 16, 11, "#8A6038") for x, y in ((80, 720), (200, 830), (860, 740), (780, 850), (120, 900), (900, 900)))
    s += fill("M330 610 C340 800 400 850 500 850 C600 850 660 800 670 610 Z", "#6B4526")
    lv = 850 - 226 * t
    s += '<clipPath id="hole"><path d="M330 610 C340 800 400 850 500 850 C600 850 660 800 670 610 Z"/></clipPath><g clip-path="url(#hole)">' + fill(f"M320 {lv + 24:.0f} Q500 {lv - 40 * (1 - t):.0f} 680 {lv + 24:.0f} L680 900 L320 900 Z", "#C2915C") + "</g>"
    m_ = man(.8)
    a = q * 4 % 1
    dig = math.sin(math.pi * min(1, a / .6))
    pose = stand(m_, dict(lean=14 + 8 * dig, th=16, sh=0, th2=-10, sh2=-14, ua=50 + 20 * dig, la=80 + 20 * dig, ua2=30, la2=60), 626, 170)
    s += m_.draw(pose)
    hx, hy = m_.at["hand"]
    s += line(f"M{hx - 90:.0f} {hy + 30:.0f} L{hx + 100:.0f} {hy + 10 - 30 * dig:.0f}", 16, WOOD[1]) + at(fill("M0 -40 L110 -30 Q130 0 110 30 L0 40 Z", STEEL2) + (oval(56, -26, 50, 28, "#C2915C") if a < .4 else ""), hx + 96, hy + 10 - 30 * dig, 1, 20)
    if t < 1 and q < .84:
        f = (a - .4) / .6
        if f > 0:
            s += "".join(oval(hx + 220 + 30 * k, hy + 30 + (lv - hy - 40) * min(1, f * 1.2 - .08 * k), 26, 20, "#C2915C") for k in range(3) if f * 1.2 - .08 * k > 0)
    s += fill("M730 624 C760 520 820 500 860 510 C920 520 950 580 970 624 Z", "#C2915C")
    return s + (way("M500 250 L500 430", WAY) + tip(500, 490, 90, WAY))


def bring_in(q):
    """It starts to rain; she takes the washing from the line and carries it in."""
    t = part(q, .16, .84)
    s = box(0, 0, 960, 960, 0, "#A9BCD6") + box(0, 790, 960, 170, 0, GRASS) + cloud(250, 170, 1.3, "#7D8FA8") + rain(q * 3, "#E3EDF7", 14, 0, 560, 230, 800)
    s += line("M40 800 L40 330 M430 800 L430 330 M40 350 Q235 380 430 350", 13, WOOD[1])
    s += box(600, 250, 400, 560, 0, PALE) + fill("M560 260 L800 90 L1010 260 Z", RED[0]) + box(650, 390, 230, 420, 4, "#FCE7A8") + box(630, 370, 270, 26, 0, WOOD[1]) + box(630, 370, 22, 440, 0, WOOD[1]) + box(880, 370, 22, 440, 0, WOOD[1])
    w = woman(.86)
    x = 230 + 540 * t if q < .97 else 230
    has = q > .1 and q < .97
    if not has:
        s += "".join(at(fill("M-46 0 L46 0 L70 30 L48 60 L40 130 L-40 130 L-48 60 L-70 30 Z", c), 130 + 190 * k, 362) for k, c in enumerate((YELLOW[0], GREEN[0])))
    pose = two_walk(w, t * 4, x) if 0 < t < 1 else still(w, x)
    if has:
        for n in ("", "2"):
            arm_to(w, pose, (x + 110, 640), n)
    s += w.draw(pose)
    if has:
        s += oval(x + 70, 570, 66, 44, YELLOW[0]) + oval(x + 130, 566, 60, 40, GREEN[0]) + oval(x + 104, 540, 56, 34, "#F2A9B0") + fill(f"M{x + 6:.0f} 580 L{x + 206:.0f} 580 L{x + 186:.0f} 690 L{x + 26:.0f} 690 Z", WOOD[0]) + line(f"M{x + 14:.0f} 616 L{x + 198:.0f} 616 M{x + 20:.0f} 652 L{x + 192:.0f} 652", 8, WOOD[1])
    return s + (way("M330 852 L540 852", WAY) + tip(590, 852, 0, WAY) if q < .97 else "")


def move_in(q):
    """A new house: the van is at the gate, and the sofa and the lamp go in through the door."""
    t = part(q, .04, .9)
    s = room(C, 790) + box(560, 220, 420, 590, 0, PALE) + fill("M510 236 L780 60 L1000 236 Z", RED[0]) + box(620, 380, 240, 430, 4, "#6B4E63") + box(600, 360, 280, 26, 0, WOOD[1])
    s += box(-150, 440, 330, 340, 16, YELLOW[0]) + box(150, 470, 30, 300, 0, "#8A6A2A") + oval(40, 800, 52, 52, INK) + oval(40, 800, 24, 24, STEEL)
    a, b = he(.74), man(.76)
    x = 250 + 420 * t if q < .95 else 250
    clip = '<clipPath id="mv"><path d="M0 0 H860 V960 H0 Z"/></clipPath><g clip-path="url(#mv)">'
    p1, p2 = two_walk(b, t * 4, x - 20), two_walk(a, t * 4 + .5, x + 330)
    for n in ("", "2"):
        arm_to(b, p1, (x + 70, 640), n)
        arm_to(a, p2, (x + 260, 640), n, True)
    s += clip + b.draw(p1) + a.draw(p2) + at(sofa(-160, 0, 320, PURPLE), x + 160, 700, .72) + "</g>"
    s += box(860, 380, 20, 430, 0, WOOD[1])
    return s + way("M250 170 L450 170", WAY) + tip(500, 170, 0, WAY)


def fit_in(q):
    """One piece is missing in the puzzle; this piece goes into the gap and fits."""
    t = go(q, .12, .44) - go(q, .95, 1)
    s = box(0, 0, 960, 960, 0, A[0]) + box(110, 190, 600, 600, 20, "#A48FD0")
    cols = ((RED[0], YELLOW[0]), (GREEN[0], NAVY[0]))
    knob = lambda x, y, c: oval(x, y, 44, 44, c)                               # noqa: E731
    s += box(130, 210, 280, 280, 8, cols[0][0]) + box(410, 210, 280, 280, 8, cols[0][1]) + box(130, 490, 280, 280, 8, cols[1][0])
    s += knob(428, 350, cols[0][0]) + knob(270, 508, cols[0][0])
    s += box(410, 490, 280, 280, 8, "#D9CFEE") + knob(550, 474, "#D9CFEE") + knob(394, 630, "#D9CFEE")
    c = NAVY[0]
    x, y, a = 190 * (1 - t), 130 * (1 - t), 18 * (1 - t)
    s += at(box(-140, -140, 280, 280, 8, c) + oval(0, -156, 42, 42, c) + oval(-156, 0, 42, 42, c), 550 + x, 630 + y, .99, a)
    s += line(f"M{690 + x:.0f} {690 + y:.0f} L1020 1000", 110, BROWN[0]) + "".join(line(f"M{690 + x:.0f} {660 + y + 26 * k:.0f} L{600 + x + 10 * k:.0f} {620 + y + 44 * k:.0f}", 44, BROWN[0]) for k in range(3)) + line(f"M{800 + x:.0f} {800 + y:.0f} L1040 1020", 150, GREEN[1], BUTT)
    if .46 < q < .95:
        s += tick(800, 280, 1.0)
    return s


def join_in(q):
    """Four children dance in a ring; the ring opens and the fifth goes in."""
    t = go(q, .14, .5) - go(q, .95, 1)
    s = room(B, 560) + oval(560, 740, 330, 120, "#D9BDE6")
    cs = ((RED, BROWN), (GREEN, FAIR), (ORANGE, DARK), (NAVY, WHEAT))
    spots = []
    for k in range(5):
        ang = math.radians(180 + 72 * k)
        spots.append((560 + 280 * math.cos(ang), 700 + 90 * math.sin(ang)))
    order = []
    hop = 16 * abs(sin(q, 3))
    for k in range(1, 5):
        x, y = spots[k]
        order.append((y, x, cs[k - 1], "smile", hop))
    x5, y5 = spots[0]
    nx, ny = 90 + (x5 - 90) * t, 740 + (y5 - 740) * t
    order.append((ny, nx, (YELLOW, FAIR), "open" if t > .6 else "smile", hop if t > .9 else 0))
    for y, x, (top, skin), mouth_, h in sorted(order, key=lambda o: o[0]):
        c = Person(skin, BLACK, "plaits" if top in (YELLOW, GREEN) else "short", top, NAVY, view="front", legs="shorts", size=.52, big_head=1.3, shoe=INK)
        up_ = 90 if (top != YELLOW or t > .7) else 40
        s += shadow(x, y + 24, 60, "#BF9BD2", 12) + c.draw(dict(x=x, y=y + 20 - 156 - h, ua=up_, la=up_ + 14, th=8, sh=2 + h), mouth=mouth_)
    if q < .97:
        s += way("M60 330 Q190 230 300 330", WAY) + tip(338, 376, 52, WAY)
    return s


def stay_in(q):
    """It pours outside; he stays in the house, warm, with tea and a book."""
    s = box(0, 0, 960, 960, 0, "#7F93B5") + rain(q * 3, "#D5E2F0", 26, 0, 960, 60, 900) + box(0, 830, 960, 130, 0, "#5F7596")
    s += fill("M60 330 L480 60 L900 330 Z", RED[0]) + box(130, 326, 700, 510, 0, "#FCE7B8") + box(130, 790, 700, 50, 0, WOOD[1]) + box(110, 326, 24, 514, 0, PALE) + box(826, 326, 24, 514, 0, PALE)
    s += sofa(230, 800, 330, PURPLE)
    b = he(.72)
    pose = dict(x=390, y=690, lean=-8, head=8, ua=30, la=96, ua2=36, la2=92, th=84, sh=6)
    s += b.draw(pose) + at(fill("M0 40 L-70 24 L-70 -44 L0 -30 L70 -44 L70 24 Z", GREEN[0]) + fill("M0 28 L-60 14 L-60 -48 L0 -34 L60 -48 L60 14 Z", PALE), 520, 560, .9)
    s += box(640, 690, 130, 18, 6, WOOD[0]) + line("M705 700 L705 800", 18, WOOD[1]) + cup(700, 690, .5, RED) + steam((690,), 600, q * 2, "#CDA86A", 9, 34)
    s += line("M700 326 L700 400", 6, INK) + fill("M640 460 L670 396 L730 396 L760 460 Z", YELLOW[0])
    return s


TILES = story([
    ("get in", get_in, .5), ("come in", come_in, .42), ("let in", let_in, .56),
    ("put in", put_in, .36), ("plug in", plug_in, .6), ("fill in", fill_in, .5),
    ("bring in", bring_in, .4), ("move in", move_in, .5), ("hand in", hand_in, .34),
    ("fit in", fit_in, .3), ("join in", join_in, .32), ("stay in", stay_in, .3)])

if __name__ == "__main__":
    save("in", TILES)
