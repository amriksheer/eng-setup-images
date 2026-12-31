#!/usr/bin/env python3
"""Draws the nine "OVER" phrases and saves each as a 960 x 960 WebP with no words.

Nine pass, so the grid is 3 x 3. Over a thing (jump, trip), over the edge (boil), over on its side (fall, knock), over the whole of it (cover) and
over to the other side (come, hand, pull). Only four of them have a compass pack: fall, cover, come (with ask over and have over) and hand.
Left out, because the picture would be only the idea and not the small word: "get over" (well again), "go over" and "look over" (read),
"take over", "run over" (late), "start over", "think over", and "over" with a number or a time.
Run: python3 draw-over.py        the grid GIF: python3 ../build-grid-gif.py over
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "OVER"
COLOURS = 80

A, B, C, D = ("#F1ECB8", "#D3CB7C"), ("#F6F0CF", "#DDD295"), ("#E8E9C0", "#C2C684"), ("#F4E8C4", "#D9C58A")
WAY = "#8A4B14"


def he(size=.86, **k):
    return boy(size, top=NAVY, bottom=STONE, **k)


def me(size=.86, view="side"):
    return Person(FAIR, BLACK, "braid" if view == "side" else "plaits", PURPLE, WHITE, view=view, sleeve="short", hem=.5, extra="earring", shoe=INK, size=size, big_head=1.12)


def jump_over(q):
    """Up, over the wall, and down on the other side."""
    b = he(.72)
    run_, fly = part(q, .02, .26), part(q, .28, .62)
    s = room(A, 800)
    s += box(420, 590, 130, 230, 0, "#C97B5A") + "".join(line(f"M420 {632 + 46 * k} l130 0", 6, "#A85F41") for k in range(4)) + box(406, 572, 158, 30, 6, "#A85F41")
    s += way("M230 500 C300 60 670 60 740 500", WAY) + tip(752, 560, 80, WAY) if .3 < q < .97 else ""
    if q < .28 or q > .97:
        x = -40 + 250 * run_ if q < .5 else -40
        return s + shadow(x, 838, 80, A[1]) + b.draw(stand(b, gait(run_ * 1.5 % 1, 44, 100, 56, 84, 16, -8, level=.5), 822, x))
    if fly < 1:
        t = fly
        x, y = 210 + 530 * t, 822 - 216 - 860 * t * (1 - t)
        return s + b.draw(dict(x=x, y=y, lean=14, head=-6, ua=120 - 30 * t, la=150 - 30 * t, ua2=100, la2=130, th=92 - 50 * t, sh=40 - 30 * t, th2=-10 + 40 * t, sh2=-80 + 60 * t))
    r = ease(part(q, .62, .74))
    return s + shadow(740, 838, 90, A[1]) + b.draw(stand(b, dict(lean=26 * (1 - r), ua=50 * (1 - r) + 8, la=70 * (1 - r) + 14, th=5 + 55 * (1 - r), sh=-2 - 40 * (1 - r), th2=-7 + 50 * (1 - r), sh2=-10 - 34 * (1 - r)), 822, 740))


def trip_over(q):
    """A box lies in the way; his foot catches on it and he flies over it."""
    b = he(.84)
    walk_, fly = part(q, .02, .32), part(q, .32, .54)
    s = room(B, 800) + shadow(450, 838, 110, B[1])
    crate_ = at(box(-80, -120, 160, 120, 10, ORANGE[0]) + box(-80, -120, 160, 30, 10, ORANGE[1]) + box(-18, -120, 36, 120, 0, "#F8C9A2"), 450 + (20 * go(q, .32, .4) if q < .97 else 0), 830, 1, 0)
    if q < .32 or q > .97:
        x = 60 + 270 * walk_ if q < .5 else 60
        return s + shadow(x, 838, 80, B[1]) + b.draw(two_walk(b, walk_ * 2.5, x)) + crate_
    up = dict(x=350, y=822 - 250, lean=10, ua=20, la=40, ua2=-20, la2=0, th=30, sh=-10, th2=-20, sh2=-30)
    mid = dict(x=480, y=560, lean=58, head=-26, ua=110, la=124, ua2=80, la2=100, th=-40, sh=-70, th2=-60, sh2=-90, ft=30)
    low = dict(x=600, y=776, lean=80, head=-40, ua=104, la=96, ua2=96, la2=92, th=-88, sh=-100, th2=-84, sh2=-120, ft=60)
    s += way("M330 330 C440 180 640 200 740 430", WAY) + tip(764, 486, 68, WAY)
    return s + crate_ + b.draw(pose_at(fly, (0, up), (.45, mid), (1, low))) + (star(880, 600, .8) + star(920, 680, .5) if fly == 1 else "")


def fall_over(q):
    """He rocks on the back legs of his chair, once too often: chair and boy go over."""
    rock = 9 * abs(sin(q, 4)) if q < .34 else 0
    f = part(q, .34, .54)
    a = rock if q < .34 else 86 * f * f
    if q > .97:
        a = 0
    s = room(C, 800) + shadow(560, 838, 180, C[1])
    s += box(790, 600, 260, 28, 8, WOOD[0]) + line("M820 628 L820 830", 22, WOOD[1])
    ch = line("M10 0 L20 -230 M190 0 L190 -230", 26, WOOD[1]) + box(-8, -250, 220, 34, 10, WOOD[0]) + line("M6 -240 L-20 -480", 30, WOOD[1]) + line("M-8 -450 L-2 -370", 60, WOOD[0])
    b = he(.86)
    k = min(1, a / 60)
    p = dict(x=100, y=-282, lean=-3, head=-8 * k, ua=50 + 70 * k, la=80 + 70 * k, ua2=46 + 90 * k, la2=76 + 80 * k, th=84, sh=6 + 40 * k, th2=82, sh2=2 + 60 * k)
    s += at(ch + b.draw(p), 560, 830 - .3 * min(a, 60), .84, -a)
    if a > 20:
        s += way("M620 250 C500 140 300 190 220 400", WAY) + tip(198, 460, 106, WAY)
    if f == 1 and q < .97:
        s += star(130, 600, .8) + star(190, 550, .5)
    return s


def knock_over(q):
    """She reaches across the table; her sleeve hits the glass; over it goes, and the milk runs out."""
    t = go(q, .04, .34) - go(q, .88, .99)
    f = part(q, .3, .46)
    a = 90 * f * f if q < .97 else 0
    s = room(D, 1000) + box(0, 640, 960, 320, 0, "#9DBFB4") + box(0, 640, 960, 24, 0, "#7BA396")
    s += plate(770, 690, 150, samosa(0, -40, .62) + samosa(60, -20, .5))
    if a > 70:
        u = part(q, .42, .66)
        s += oval(530 + 90 * u, 800, 60 + 210 * u, 14 + 40 * u, ORANGE[0]) + oval(530 + 90 * u, 806, 40 + 160 * u, 8 + 24 * u, "#F4A06E")
    gl = glass(0, 0, 1.05, .72 if a < 20 else .72 * (1 - part(q, .38, .6)), ORANGE[0])
    s += at(gl, 330 + .9 * a, 770 - .62 * a, 1, a)
    hx = 120 + 470 * t
    s += line(f"M-60 330 L{hx - 60:.0f} 520", 150, PURPLE[0], BUTT) + line(f"M{hx - 70:.0f} 516 L{hx + 50:.0f} 552", 84, FAIR[0]) + "".join(line(f"M{hx + 40:.0f} {540 + 26 * k} L{hx + 120 - 10 * k:.0f} {556 + 30 * k}", 34, FAIR[0]) for k in range(3))
    if a > 30:
        s += way("M330 330 C440 210 640 260 700 440", WAY) + tip(716, 500, 76, WAY)
    return s


def boil_over(q):
    """The milk rises in the pan, comes to the edge, and runs over it."""
    t = part(q, .04, .4)
    over = go(q, .4, .7) if q < .97 else 0
    if q > .97:
        t = 0
    s = room(A, 1000) + stove(480, 730, 520, q * 3, 6)
    foam = 1 if t > .2 else 0
    top = 470 - 70 * t - 30 * over
    if t > .55:
        h = 60 * part(t, .55, 1) + 24 * over
        s += fill(f"M262 474 C250 {474 - h:.0f} 330 {440 - h:.0f} 370 {452 - h:.0f} C400 {410 - h:.0f} 480 {414 - h:.0f} 500 {440 - h:.0f} C560 {404 - h:.0f} 620 {420 - h:.0f} 630 {452 - h:.0f} C690 {446 - h:.0f} 712 {474 - h:.0f} 698 474 Z", PALE)
    s += box(250, 460, 460, 270, 26, STEEL) + box(620, 460, 90, 270, 26, STEEL2) + box(236, 446, 488, 34, 14, "#EDF2F4") + box(720, 500, 230, 36, 18, SLATE)
    if over > 0:
        for x, w, k in ((270, 64, 1), (360, 50, .6), (470, 70, .9), (570, 46, .5), (662, 72, 1)):
            h = 262 * k * over
            s += box(x - w / 2, 440, w, 20 + h, w / 2, PALE) + oval(x - w * .12, 440 + h, w * .3, 10, "#F1EADB")
        s += box(230, 430, 500, 44, 22, PALE)
        if over > .8:
            s += oval(270, 740, 60, 16, PALE) + oval(664, 742, 70, 16, PALE)
    s += "".join(oval(300 + 72 * k, (436 if t > .55 else 1200) - 40 * over - 14 * abs(sin(q, 3 + k % 2)), 18, 18, "#F4F0E6") for k in range(6))
    s += steam((380, 580), 330, q * 2, "#C8B98A", 13, 50)
    if over > .1:
        s += way("M150 330 Q90 340 86 470", WAY) + tip(86, 530, 90, WAY)
    return s


def cover_over(q):
    return room(B, 790) + shift(_cover(q), -56, 0)


def _cover(q):
    """He pulls the sheet over the car, from the back to the front, until nothing of it shows."""
    t = go(q, .06, .66) if q < .97 else 0
    s = shadow(460, 846, 390, B[1]) + car(440, 850, 1.55, RED)
    x = 130 + 668 * t
    top = lambda u: 850 - 1.55 * (100 if u < 150 else 100 + 150 * min(1, (u - 150) / 110) if u < 260 else 252 if u < 600 else 252 - 110 * min(1, (u - 600) / 96) if u < 696 else 142)   # noqa: E731
    pts = [(110, 850)] + [(u, top(u) - 6) for u in range(110, int(x) + 1, 14)] + [(x, top(x) - 6), (x + 6, 850)]
    if t > .01:
        s += poly(pts, "#5DA3B8") + "".join(line(f"M{u} {top(u) + 26:.0f} L{u - 10} 836", 9, "#3F8198") for u in range(180, int(x) - 10, 86)) + line(f"M110 850 L{x + 6:.0f} 850", 10, "#3F8198")
    b = he(.84)
    bx = x + 104
    pose = two_walk(b, t * 3, bx, 850, lean=10) if 0 < t < 1 else still(b, bx, 850)
    if q < .74 or q > .97:
        for n, dy in (("", 0), ("2", 50)):
            arm_to(b, pose, (x + 10, min(700, top(x) + 20 + dy)), n, True)
    else:
        pose.update(ua=16, la=30)
    s += b.draw(pose)
    return s + way("M160 260 C300 160 460 150 600 230", WAY) + tip(652, 262, 32, WAY)


def _house(x, c, d):
    return box(x, 470, 210, 250, 0, PALE) + fill(f"M{x - 26} 480 L{x + 105} 350 L{x + 236} 480 Z", c[0]) + box(x + 70, 570, 72, 150, 4, d[0]) + box(x + 20, 520, 40, 44, 4, "#BFE0EE") + box(x + 152, 520, 40, 44, 4, "#BFE0EE")


def come_over(q):
    """She calls from her door on the other side of the road, and he comes over with a box of sweets."""
    t = part(q, .14, .72)
    if q > .97:
        t = 0
    s = box(0, 0, 960, 960, 0, "#DCEBEE") + box(0, 700, 960, 260, 0, GRASS) + fill("M400 700 L560 700 L640 960 L320 960 Z", "#A9AFB6") + "".join(box(472, 720 + 70 * k, 16, 40, 4, PALE) for k in range(3))
    s += _house(40, NAVY, WOOD) + _house(710, RED, GREEN)
    b, g = he(.5), me(.5)
    x = 210 + 440 * t
    y = 830
    gq = still(g, 800, 820, left=True, ua=80, la=110 + 60 * abs(sin(q, 3)))
    s += shadow(800, 828, 50, GRASS2) + flip(g.draw(gq))
    pose = two_walk(b, t * 4, x, y) if 0 < t < 1 else still(b, x, y)
    for n in ("", "2"):
        arm_to(b, pose, (x + 64, 700), n)
    s += b.draw(pose) + box(x + 40, 660, 72, 44, 6, YELLOW[0]) + box(x + 70, 660, 12, 44, 0, RED[0])
    return s + way("M190 300 C330 130 640 130 770 270", WAY, 19) + tip(812, 316, 48, WAY, 1.2)


def hand_over(q):
    """The key of the house goes over the desk, from one hand to the other."""
    t = go(q, .14, .46) - go(q, .95, 1)
    s = room(D, 1000)
    x = 330 + 300 * t
    y = 560 - 60 * math.sin(math.pi * t)
    s += who(FAIR, ORANGE, "turban", GREEN, None, (min(430, x - 40), y + 20, 330, 760), x=190, y=400, z=1.5, extra="black beard moustache", look=(7, 4))
    s += who(BROWN, BLACK, "bun", RED, (max(560, x + 60), 580 if t < .9 else y + 20, 640, 780), None, x=780, y=400, z=1.5, sleeve="short", look=(-7, 4), mouth=lips("grin", .9) if t > .8 else lips("smile", .9), extra="earring bindi")
    s += box(0, 790, 960, 170, 0, WOOD[0]) + box(0, 790, 960, 22, 0, WOOD[1])
    k = ring(0, 40, 30, 14, YELLOW[1]) + line("M0 70 L0 160 M0 128 L28 128 M0 156 L34 156", 16, YELLOW[1]) + fill("M-60 60 L-20 26 L20 60 L20 100 L-60 100 Z", RED[0])
    s += at(k, x + 10, y, 1.05, 8 * sin(q, 3) * (1 - abs(2 * t - 1)))
    return s + way("M330 250 C400 170 560 170 630 250", WAY) + tip(668, 300, 54, WAY)


def _top_car(x, y, a, c, blink=False):
    s = box(-72, -140, 144, 280, 46, c[0]) + box(-56, -70, 112, 54, 16, "#D7EEF6") + box(-54, 70, 108, 36, 14, "#D7EEF6") + box(-56, -14, 112, 80, 10, c[1]) + oval(-46, -130, 14, 10, YELLOW[0]) + oval(46, -130, 14, 10, YELLOW[0])
    if blink:
        s += oval(-66, 128, 20, 16, "#FF8A1F") + oval(66, 128, 20, 16, "#FF8A1F") + oval(-66, -120, 20, 16, "#FF8A1F") + oval(66, -120, 20, 16, "#FF8A1F")
    return at(s, x, y, 1.05, a)


def pull_over(q):
    """From above: the car leaves the middle of the road, goes over to the side, and stops there."""
    t = part(q, .06, .56)
    if q > .97:
        t = 0
    s = box(0, 0, 960, 960, 0, GRASS) + box(180, 0, 620, 960, 0, "#8B939B") + box(560, 0, 10, 960, 0, PALE) + "".join(box(364, 40 + 160 * k, 14, 90, 4, PALE) for k in range(6)) + box(790, 0, 26, 960, 0, "#E5E0D5")
    s += oval(90, 260, 70, 70, GREEN[0]) + oval(80, 700, 80, 80, GREEN[1]) + oval(900, 520, 60, 60, GREEN[0])
    e = ease(t)
    x = 470 + 210 * e
    y = 990 - 580 * t - 40 * math.sin(math.pi * t)
    a = 34 * math.sin(math.pi * t) ** 1.3
    s += way("M470 860 C470 660 680 660 680 470", PALE, 20) if q > .1 and q < .97 else ""
    s += _top_car(x, y, a, RED, t > .3 and q * 10 % 1 < .5)
    return s


TILES = story([
    ("jump over", jump_over, .45), ("trip over", trip_over, .43), ("fall over", fall_over, .66),
    ("knock over", knock_over, .62), ("boil over", boil_over, .74), ("cover over", cover_over, .36),
    ("hand over", hand_over, .3), ("come over", come_over, .42), ("pull over", pull_over, .7)])

if __name__ == "__main__":
    save("over", TILES)
