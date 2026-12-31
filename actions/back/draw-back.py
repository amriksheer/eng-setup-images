#!/usr/bin/env python3
"""Draws the "BACK" phrases and saves each as a 960 x 960 WebP with no words.

Only phrases whose meaning still goes back are here, and one sign runs through the grid: the dotted way that goes out and comes back.
Left out: "push back" and "set back" (a later day lies ahead, not back), "roll back" (an old version cannot be shown without its number)
and "have back" (the same picture as "get back").
Run: python3 draw-back.py        the grid GIF: python3 ../build-grid-gif.py back
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "BACK"
COLOURS = 80

A, B, C, D = ("#D6EDC9", "#A3CB8E"), ("#CDEBDD", "#93C9AE"), ("#E6F0C2", "#BFD086"), ("#DDEBD8", "#A9C6A2")
WAY = "#2F7D4F"


def me(size=.86):
    return Person(FAIR, BLACK, "braid", YELLOW, RED, sleeve="short", hem=.5, extra="earring", shoe=INK, size=size, big_head=1.12)


def he(size=.86, **k):
    return boy(size, top=NAVY, bottom=STONE, **k)


def come_back(q):
    """Out of the house, along the road, round, and home again."""
    s = room(A, 790) + house(20, 800, 250, 330)
    b = he(.82)
    out, home = go(q, .04, .4), go(q, .48, .86)
    x = 200 + 580 * out - 560 * home
    s += there_and_back(320, 830, 130, 250, WAY) if q > .1 else ""
    if q > .96:
        return s
    w = b.draw(two_walk(b, q * 9, x, left=q > .44) if .04 < q < .44 or .48 < q < .86 else still(b, x, left=q > .44))
    return s + shadow(x, 838, 90, A[1]) + (flip(w) if q > .44 else w)


def turn_back(q):
    """The road is closed: up to the barrier, round, and back the same way."""
    s = room(B, 760) + box(0, 760, 960, 200, 0, "#B9BFC6")
    s += box(690, 560, 26, 250, 6, SLATE) + box(890, 560, 26, 250, 6, SLATE) + box(640, 540, 330, 80, 10, PALE) + "".join(fill(f"M{660 + 100 * k} 540 l50 0 l-30 80 l-50 0 Z", RED[0]) for k in range(4)) + oval(800, 440, 78, 78, RED[0]) + box(746, 424, 108, 32, 6, PALE) + box(790, 500, 20, 50, 0, SLATE)
    b = he()
    out, home = go(q, .02, .36), go(q, .5, .92)
    x = 90 + 450 * out - 500 * home
    s += there_and_back(60, 520, 130, 250, WAY)
    left = q > .46
    w = b.draw(two_walk(b, q * 9, x, left=left) if q < .36 or q > .5 else still(b, x, left=left, head=0 if left else -8))
    return s + shadow(x, 838, 90, "#98A0A8") + (flip(w) if left else w)


def _book(x, y, a=6):
    return at(box(-64, -84, 128, 168, 8, RED[0]) + box(-64, -84, 22, 168, 6, RED[1]) + box(-22, -54, 66, 44, 4, PALE), x, y, 1, a)


def give_back(q):
    """He lent her the book; she has read it; now it goes back to him."""
    s = room(C) + shadow(170, 838, 100, C[1]) + shadow(790, 838, 100, C[1])
    b, g = he(.94), me(.94)
    out, home = go(q, .04, .2), go(q, .44, .68)
    x = 330 + 300 * out - 300 * home
    reads = .22 < q < .42
    bq, gq = still(b, 160), still(g, 790, left=True)
    if not reads:
        arm_to(b, bq, (min(470, x - 50), 560), "")
        arm_to(g, gq, (960 - max(490, x + 56), 560), "")
    else:
        arm_to(g, gq, (300, 540), "")
    s += b.draw(bq) + flip(g.draw(gq))
    if reads:
        s += at(fill("M0 60 L-90 40 L-90 -60 L0 -40 L90 -60 L90 40 Z", RED[0]) + fill("M0 46 L-78 28 L-78 -64 L0 -46 L78 -64 L78 28 Z", PALE) + line("M0 -44 L0 46", 5, STONE[1]), 640, 500, .9)
    else:
        s += _book(x, 540)
    return s + (there_and_back(280, 620, 130, 250, WAY) if q > .4 else way("M280 130 L640 130", WAY) + tip(680, 130, 0, WAY))


def _toaster(z=1.0, smoke=0.0, p=0.0, x=0, y=0):
    s = box(-110, -140, 220, 140, 40, STEEL) + box(-110, -60, 220, 60, 20, STEEL2) + box(-70, -150, 140, 20, 8, SLATE) + box(104, -100, 26, 20, 6, INK) + oval(60, -50, 16, 16, RED[0])
    if smoke:
        s += "".join(oval(-30 + 30 * k + 14 * sin(p * 4 + k * .3), -190 - 50 * k, 26 + 9 * k, 22 + 8 * k, "#6E7780") for k in range(3))
        s += line("M-60 -110 L-20 -80 L-40 -60 L0 -20", 9, INK)
    return at(s, x, y, z)


def take_back(q):
    """The toaster from the shop is broken, so it goes back to the shop."""
    s = room(D, 800) + box(590, 300, 400, 510, 0, PALE) + "".join(fill(f"M{570 + 80 * k} 250 l80 0 l0 90 a40 34 0 0 1 -80 0 Z", RED[0] if k % 2 == 0 else PALE) for k in range(6)) + box(570, 214, 420, 44, 6, RED[1])
    s += box(640, 420, 160, 180, 6, "#BFE0EE") + "".join(box(660 + 62 * k, 520, 50, 60, 12, (YELLOW, GREEN)[k][0]) for k in range(2)) + box(840, 420, 130, 390, 6, "#5B4636")
    b = he(.88)
    out, home = go(q, .02, .3), go(q, .48, .84)
    x = 760 - 610 * out + 420 * home
    left = q < .4
    bad = q > .34
    s += there_and_back(500, 130, 130, 250, WAY) if q > .4 else way("M500 130 L150 130", WAY) + tip(110, 130, 180, WAY)
    if q > .95 or q < .03:
        return s
    pose = two_walk(b, q * 9, x, left=left) if q < .3 or .48 < q < .84 else still(b, x, left=left)
    hx = 960 - x if left else x
    for n in ("", "2"):
        arm_to(b, pose, (hx + 130, 610), n)
    w = b.draw(pose) + _toaster(.9, bad, q, hx + 160, 640)
    return s + shadow(x, 838, 110, D[1]) + (flip(w) if left else w)


def put_back(q):
    """A book comes out of its place on the shelf, and goes back into the same gap."""
    t = go(q, .06, .24) - go(q, .5, .76)
    s = box(0, 0, 960, 960, 0, A[0]) + box(40, 120, 880, 40, 0, WOOD[1]) + box(40, 660, 880, 50, 8, WOOD[0]) + box(40, 700, 880, 20, 0, WOOD[1]) + box(20, 100, 40, 820, 8, WOOD[1]) + box(900, 100, 40, 820, 8, WOOD[1])
    for x, w, h, c in ((70, 90, 380, NAVY), (166, 70, 430, YELLOW), (242, 100, 400, GREEN), (510, 80, 420, PURPLE), (596, 96, 380, ORANGE), (698, 72, 430, NAVY), (776, 100, 400, GREEN)):
        s += box(x, 660 - h, w, h, 8, c[0]) + box(x, 660 - h + 50, w, 20, 0, c[1]) + box(x, 600, w, 14, 0, c[1])
    s += box(352, 230, 150, 430, 0, "#7A4526")
    y = 230 + 190 * t
    z = 1 + .16 * t
    s += at(box(-68, 0, 136, 428, 10, RED[0]) + box(-68, 56, 136, 24, 0, PALE) + box(-68, 350, 136, 16, 0, RED[1]) + oval(0, 190, 34, 34, YELLOW[0]), 427, y, z)
    s += at(line("M150 420 L420 900", 112, WHEAT[0]) + line("M260 616 L430 920", 150, NAVY[1], BUTT) + "".join(line(f"M150 {400 + 44 * k} L{40 - 6 * k} {340 + 46 * k}", 46, WHEAT[0]) for k in range(4)) + fill("M80 340 L190 370 L230 500 L120 540 Z", WHEAT[0]), 427, y - 60 + (0 if .06 < q < .84 else 260 * min(1, part(q, .84, .92) if q > .5 else 1 - part(q, 0, .06))), .95)
    return s + (arrow(250, 800, -90, 120, 30, WAY) if .4 < q < .84 else arrow(250, 740, 90, 120, 30, WAY) if q < .3 else "")


def bring_back(q):
    """The ball flies away; the dog runs after it and brings it back to her."""
    s = room(C, 780)
    g = me(.86)
    gq = still(g, 130)
    if q < .14:
        gq["ua"], gq["la"] = 150 - 500 * q, 170 - 500 * q
    elif q > .5:
        arm_to(g, gq, (240, 640), "")
    s += shadow(130, 838, 90, C[1])
    fly = part(q, .08, .3)
    out, home = go(q, .14, .44), go(q, .5, .84)
    x = 330 + 440 * out - 330 * home
    left = q > .46
    s += there_and_back(300, 820, 180, 330, WAY) if q > .44 else ""
    s += shadow(x, 842, 130, C[1])
    has = q > .42
    if not has:
        bx, by = (240 + 620 * fly, 480 - 900 * fly * (1 - fly) + 330 * fly) if q > .08 else (190, 420)
        s += ball(bx, by, 32)
    run = 1 if .14 < q < .44 or .5 < q < .84 else 0
    s += g.draw(gq) + dog(x, FEET + 6 - (10 * abs(sin(q * 10)) if run else 0), .92, q * 10, run, left=left, tail=sin(q * 6), item=ball(0, 0, 34) if has else "")
    return s


def get_back(q):
    """His ball went over the neighbour's wall; it comes back over, and he has it again."""
    s = room(B, 790) + tree(840, 640, .9) + box(560, 420, 130, 400, 0, "#C97B5A") + "".join(line(f"M560 {470 + 60 * k} l130 0", 6, "#A85F41") for k in range(6)) + box(544, 396, 162, 34, 6, "#A85F41")
    b = he(1.0)
    pose = still(b, 210)
    gone, back_ = part(q, .02, .2), part(q, .46, .7)
    have = q > .7 and q < .97
    if q < .4:
        pose["head"] = -8
    if q > .42:
        for n in ("", "2"):
            arm_to(b, pose, (380, 470 if q < .7 else 540), n)
    s += shadow(220, 838, 100, B[1])
    if q <= .2:
        x, y = 330 + 520 * gone, 700 - 1500 * gone * (1 - gone) - 60 * gone
    elif q < .46:
        x = y = None
    else:
        t = back_
        x, y = 850 - 460 * t, 640 - 1420 * t * (1 - t) - 150 * t
        if have:
            x, y = 420, 500
    s += b.draw(pose) + (laugh(b, .9) if have or q > .55 else "")
    if .24 < q < .46:
        s += thought(500, 230, 230, 170, ball(500, 230, 46), (-1, 1))
    if x:
        s += ball(x, y, 50, 200 * q)
    if q > .44:
        s += way("M430 300 C470 130 740 130 800 330", WAY) + tip(420, 350, 104, WAY)
    return s


def hold_back(q):
    """The dog pulls forward with all its strength; he leans back and holds it."""
    a = sin(q, 3)
    s = room(D, 790) + shadow(230, 838, 130, D[1]) + shadow(690, 838, 150, D[1])
    m = he(.98)
    pose = stand(m, dict(lean=-24 + 3 * a, head=8, ua=76, la=84, ua2=70, la2=88, th=36, sh=22, th2=12, sh2=-4), FEET, 230)
    body = m.draw(pose)
    hx, hy = m.at["hand"]
    dx = 650 + 10 * a
    s += dog(dx, FEET + 4, 1.0, q * 5, .7, a=-12, tail=a) + at(oval(0, 0, 60, 46, GREY[0]) + oval(50, -34, 30, 28, GREY[0]) + fill("M30 -52 L34 -84 L52 -60 Z M56 -60 L74 -82 L76 -50 Z", GREY[0]) + line("M-56 10 Q-100 0 -96 -50", 16, GREY[0]) + oval(62, -36, 5, 7, INK), 890, 760, .8)
    s += line(f"M{hx:.0f} {hy:.0f} L{dx + 78:.0f} {FEET - 224}", 13, RED[1]) + body
    return s + arrow(700, 220, 180, 260, 34, WAY)


def look_back(q):
    """She walks on, and turns her head to the one who waves behind her."""
    t = go(q, .2, .34) - go(q, .86, .98)
    s = room(A, 790) + house(-120, 700, 230, 220)
    friend = he(.5)
    fq = dict(still(friend, 200, 740), ua=150, la=168 + 20 * sin(q, 4))
    s += shadow(200, 748, 50, A[1]) + friend.draw(fq)
    g = me(.98)
    pose = two_walk(g, .12, 660) if t > .3 else two_walk(g, q * 5, 660)
    s += shadow(660, 838, 110, A[1])
    body = g.draw(pose)
    if t > .5:                                                               # the same body, with the head turned round
        x, y = g.at["head"]
        z = g.size * g.big_head
        from figures import head_side
        old = head_side(g.skin, g.hair, g.style, g.extra)
        body = body.replace(old, group(head_side(g.skin, g.hair, "short", g.extra), "scale(-1 1)") + line("M56 40 C84 80 78 140 66 190", 30, BLACK[0]) + oval(65, 196, 13, 13, RED[0]))
        s += way(f"M{x - 110:.0f} {y + 10:.0f} L300 {470}", WAY) + tip(270, 478, 166, WAY)
    return s + body


def step_back(q):
    """Too near the edge; the train comes; one step back, behind the yellow line."""
    t = go(q, .28, .46) - go(q, .95, 1)
    s = box(0, 0, 960, 960, 0, B[0])
    p = part(q, .4, .9)
    if .3 < q < .98:
        x = 570 + 700 * (1 - go(q, .3, .5)) + 700 * go(q, .86, .97)            # it stops at the end of its track, and goes out again
        s += box(x, 200, 1300, 600, 60, NAVY[0]) + box(x, 640, 1300, 40, 0, YELLOW[0]) + "".join(box(x + 60 + 250 * k, 290, 180, 180, 20, "#D7EEF6") for k in range(5))
    s += box(0, 800, 960, 160, 0, "#7D8B95") + box(-20, 740, 560, 230, 0, "#D5CFC6") + box(430, 740, 60, 16, 0, YELLOW[0]) + box(520, 740, 20, 230, 0, "#A39D98")
    b = he(.9)
    x = 490 - 240 * t
    a = math.sin(math.pi * part(q, .28, .46))
    pose = stand(b, dict(lean=4 - 12 * a, th=6 - 10 * a, sh=-2, th2=-7 - 30 * a, sh2=-10 - 24 * a, ua=10 + 50 * a, la=20 + 60 * a, ua2=-10, la2=4), 736, x)
    s += b.draw(pose)
    if q > .3:
        s += way("M470 830 L300 830", WAY, 20, 38) + tip(250, 830, 180, WAY, 1.2)
    return s


def call_back(q):
    """Her call finds nobody; later he picks up the phone and the call goes back to her."""
    s = box(0, 0, 480, 960, 0, C[0]) + box(480, 0, 480, 960, 0, D[0]) + box(474, 0, 12, 960, 0, PALE)
    first, second = q < .36, q > .44
    talk = second and q < .97
    s += who(FAIR, BLACK, "plaits", YELLOW, None, (340, 470, 400, 640) if first or q > .62 else None, x=220, y=460, z=1.5, sleeve="short", mouth=lips("open", .5) if q > .66 and q * 12 % 1 < .5 else lips("smile", .8) if q > .6 else lips("flat"), item=box(318, 400, 44, 130, 12, INK) if first or q > .62 else "", extra="earring")
    if second:
        s += who(WHEAT, BLACK, "short", NAVY, (610, 470, 550, 640), None, x=740, y=460, z=1.5, mouth=lips("open", .5) if q * 12 % 1 >= .5 else lips("smile", .8), item=box(598, 400, 44, 130, 12, INK))
    else:
        s += box(560, 700, 340, 30, 8, WOOD[0]) + box(590, 730, 24, 240, 0, WOOD[1]) + box(850, 730, 24, 240, 0, WOOD[1]) + at(box(-60, -26, 120, 26, 8, INK), 730, 700, 1.3, 4 * sin(q, 14) if first else 0)
        if first:
            s += "".join(line(f"M{730 + g_ * (90 + 40 * k)} {640 - 20 * k} q{g_ * 26} -40 0 -80", 14, "#7A8C4A") for g_ in (-1, 1) for k in range(1 + int(q * 14) % 2))
    if first:
        s += way("M330 190 L640 190", STONE[1]) + tip(680, 190, 0, STONE[1])
    elif q < .44:
        s += cross(730, 560, .8)
    if second:
        s += way("M640 190 L330 190", WAY, 20) + tip(290, 190, 180, WAY, 1.2)
    return s


def bounce_back(q):
    """A push knocks the round-bottomed man flat; he swings straight back up."""
    hit = part(q, .1, .24)
    if q < .1:
        a = 0
    elif q < .3:
        a = 78 * ease(part(q, .1, .26))
    else:
        t = part(q, .34, .9)
        a = 78 * math.cos(2 * math.pi * 2 * t) * (1 - t) ** 2.2
    s = room(A, 790) + shadow(500, 838, 170, A[1])
    d = fill("M0 0 C-150 0 -170 -110 -150 -190 C-130 -270 -60 -290 0 -290 C60 -290 130 -270 150 -190 C170 -110 150 0 0 0 Z", RED[0]) + fill("M-154 -170 Q0 -120 154 -170 L156 -130 Q0 -76 -156 -130 Z", YELLOW[0])
    d += oval(0, -380, 104, 100, "#F3D3B0") + oval(-36, -390, 9, 12, INK) + oval(36, -390, 9, 12, INK) + line("M-34 -346 Q0 -316 34 -346", 9, LIP) + oval(-62, -356, 16, 11, "#E9967A") + oval(62, -356, 16, 11, "#E9967A") + fill("M-90 -430 C-70 -510 70 -510 90 -430 Q0 -470 -90 -430 Z", NAVY[0]) + oval(0, -500, 22, 20, YELLOW[0])
    s += at(d, 470 + a * .5, 826 - abs(a) * .4, 1.0, a)
    f = go(q, .02, .12) - go(q, .16, .3)
    if q < .3:
        s += arm(BROWN, GREEN, ((-120, 560), (20, 520), (110 + 230 * f, 470)), 84, .7, 70)
    if .3 < q < .97:
        s += f'<path d="M850 560 A390 390 0 0 0 610 250" fill="none" stroke="{WAY}" stroke-width="18" stroke-dasharray="1 38" stroke-linecap="round"/>' + tip(560, 236, 196, WAY, 1.1)
    return s


TILES = story([
    ("come back", come_back, .66), ("give back", give_back, .56), ("take back", take_back, .62),
    ("put back", put_back, .6), ("bring back", bring_back, .66), ("get back", get_back, .62),
    ("turn back", turn_back, .66), ("look back", look_back, .5), ("step back", step_back, .6),
    ("hold back", hold_back, .1), ("call back", call_back, .74), ("bounce back", bounce_back, .42)])

if __name__ == "__main__":
    save("back", TILES)
