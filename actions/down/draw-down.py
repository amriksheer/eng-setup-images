#!/usr/bin/env python3
"""Draws the "DOWN" phrases and saves each as a 960 x 960 WebP with no words.

Only phrases whose meaning still goes down are here: to the ground (fall, put, cut, knock), to a lower place (go, come, sit, lie, take, bring) or to
less, drawn as something that really sinks (the bars of "turn down", the flames of "die down").
Left out, because the picture would be only the idea and not the small word: "let down" (sad), "break down" (a car that smokes), "come down with"
(ill), "write down" (write), "calm down", "shut down", "keep down", and "the sun goes down" (the same words as the stairs).
Run: python3 draw-down.py        the grid GIF: python3 ../build-grid-gif.py down
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "DOWN"
COLOURS = 80

A, B, C, D = ("#C9DDE6", "#93B4C4"), ("#D5E3EE", "#A3BDD2"), ("#CFE3E1", "#98BDB9"), ("#DBE4E8", "#AEC0C9")
WAY = "#1F5673"
LEAF, LEAF2 = GREEN


def he(size=.86, **k):
    return boy(size, top=ORANGE, bottom=NAVY, **k)


def me(size=.86, view="side"):
    return Person(FAIR, BLACK, "braid" if view == "side" else "plaits", YELLOW, RED, view=view, sleeve="short", hem=.5, extra="earring", shoe=INK, size=size, big_head=1.12)


def go_down(q):
    """A boy walks down the stairs, from the top to the bottom."""
    b = Person(BROWN, BLACK, "short", RED, NAVY, size=.62, big_head=1.2, shoe="#F4EFE4")
    n, w, h = 5, 150, 72
    s = room(A, 1000)
    base = 868
    for k in range(n):
        x, y = 60 + (n - 1 - k) * w, base - h * (k + 1)
        s += box(-20, y, x + w - 40, h + 4, 0, WOOD[0] if k % 2 else "#DDA868") + box(-20, y, x + w - 30, 14, 4, WOOD[1])
    s += box(0, base, 960, 100, 0, WOOD[1])
    t = part(q, .04, .8)
    k = t * n
    i, u = min(n - 1, int(k)), k - min(n - 1, int(k))
    x = 74 + w * k
    y = base - h * (n - (i + ease(part(u, .2, .9)))) - 300 * .62 - 14
    c = math.sin(math.pi * u) if 0 < t < 1 else 0
    a = math.sin(math.pi * k)
    near, far = (1, 0) if i % 2 == 0 else (0, 1)
    pose = dict(x=x, y=y, lean=2, head=4, ua=-22 * a, la=-22 * a + 24, ua2=22 * a, la2=22 * a + 24, th=4 + 34 * c * near - 4 * c * far, sh=0 - 8 * c * near - 40 * c * far, th2=-2 + 34 * c * far - 4 * c * near, sh2=-2 - 8 * c * far - 40 * c * near)
    s += line(f"M130 {base - h * n - 200} L{130 + w * (n - 1)} {base - h - 200}", 20, "#A9692F") + "".join(line(f"M{140 + w * j} {base - h * (n - j) - 200} L{140 + w * j} {base - h * (n - j)}", 10, "#C99B5C") for j in range(n))
    if q > .97:
        return s
    return s + b.draw(pose) + way("M560 200 L760 296", WAY) + tip(806, 318, 26, WAY)


def come_down(q):
    """He sits up in the tree; she calls him with her hand; he climbs down to her."""
    t = go(q, .2, .8)
    s = room((B[0], GRASS), 790) + box(170, 100, 130, 720, 16, WOOD[1]) + line("M230 300 L480 260", 50, WOOD[1]) + oval(230, 120, 260, 120, LEAF) + oval(480, 150, 130, 90, LEAF2) + oval(40, 190, 120, 90, LEAF2)
    s += line("M330 830 L370 250 M440 830 L460 250", 18, WOOD[0]) + "".join(line(f"M{336 + 4 * k + 2} {780 - 74 * k} L{440 + 2 * k} {780 - 74 * k}", 14, WOOD[0]) for k in range(8))
    b = Person(WHEAT, BLACK, "short", ORANGE, NAVY, view="front", legs="shorts", size=.6, big_head=1.2, shoe=INK)
    if q > .97:
        t = 0
    k = t * 5
    a = (1 - math.cos(math.pi * k)) / 2
    y = 400 + 246 * t
    s += b.draw(dict(x=400, y=y, ua=112 + 50 * a, la=196 - 12 * a, ua2=162 - 50 * a, la2=184 + 12 * a, th=12 + 40 * (1 - a), sh=-4 - 24 * (1 - a), th2=12 + 40 * a, sh2=-4 - 24 * a), face="back")
    g = me(.84)
    gq = still(g, 760, left=True, ua=70, la=60 + 60 * abs(sin(q, 3)), head=-14 * (1 - t))
    s += shadow(760, 838, 80, GRASS2) + flip(g.draw(gq))
    return s + way("M570 330 L570 560", WAY) + tip(570, 610, 90, WAY)


def sit_down(q):
    """He stands before the chair, bends his knees, and sits."""
    t = go(q, .1, .42) - go(q, .92, 1)
    s = room(C, 790) + shadow(420, 838, 210, C[1])
    s += line("M280 830 L290 600 M470 830 L470 600", 26, WOOD[1]) + box(262, 580, 232, 34, 10, WOOD[0]) + line("M276 590 L250 330", 30, WOOD[1]) + line("M262 380 L268 460", 60, WOOD[0])
    b = he(.98)
    up = dict(x=510, y=822 - 294, lean=0, ua=6, la=14, ua2=4, la2=12, th=4, sh=0, th2=0, sh2=-4)
    mid = dict(x=430, y=590, lean=34, head=-8, ua=40, la=70, ua2=36, la2=66, th=70, sh=-10, th2=66, sh2=-14)
    down = dict(x=378, y=552, lean=-3, ua=26, la=74, ua2=22, la2=70, th=84, sh=4, th2=82, sh2=0)
    s += b.draw(pose_at(t, (0, up), (.5, mid), (1, down)) if q < .92 else mix(up, down, t))
    return s + way("M720 250 L720 460", WAY) + tip(720, 520, 90, WAY)


def lie_down(q):
    """She sits on the bed, swings up her legs, and lies with her head on the pillow."""
    t = go(q, .12, .5) - go(q, .94, 1)
    s = room(D, 800) + window(640, 150, 200, 190, "#5B6E9C", inner=oval(770, 220, 30, 30, "#FCEBB8")) + bed(70, 610, 830, cover=False) + box(116, 540, 200, 76, 34, "#F4EFE4")
    g = Person(FAIR, BLACK, "short", PURPLE, PURPLE, sleeve="long", size=.94, big_head=1.12, shoe=None)
    sit = dict(x=470, y=574, lean=-2, ua=20, la=50, ua2=16, la2=46, th=86, sh=8, th2=84, sh2=6)
    down = dict(x=500, y=580, lean=-86, head=6, ua=70, la=100, ua2=60, la2=100, th=88, sh=90, th2=90, sh2=90, ft=-70)
    s += g.draw(mix(sit, down, t), asleep=t > .9)
    s += box(850, 570, 30, 220, 10, WOOD[1])
    return s + (way("M560 190 Q330 170 250 300", WAY) + tip(226, 350, 114, WAY))


def fall_down(q):
    """A banana skin on the pavement: up go the feet, and he is on the ground."""
    skin_ = lambda x, y, a=0: at(fill("M0 -40 C-20 -10 -80 -6 -110 14 C-70 24 -30 14 -6 4 C-20 24 -30 30 -40 40 C0 36 10 20 10 4 C40 20 80 20 110 8 C70 -10 20 -10 12 -40 Z", YELLOW[0]) + oval(4, -40, 10, 9, WOOD[1]), x, y, .8, a)     # noqa: E731
    s = room(A, 790)
    walk_, slip = part(q, .02, .3), part(q, .3, .5)
    b = he(.88)
    x = 120 + 330 * walk_ if q < .97 else 120
    if q < .3 or q > .97:
        return s + skin_(520, 832) + shadow(x, 842, 90, A[1]) + b.draw(two_walk(b, walk_ * 2.5, x, 826))
    if q < .5:
        u = slip
        s += skin_(520 + 260 * u, 832 - 60 * math.sin(math.pi * u), 90 * u) + shadow(500, 842, 120, A[1])
        return s + b.draw(dict(x=470, y=566 + 190 * u * u - 60 * math.sin(math.pi * u), lean=-10 - 52 * u, head=10, ua=100, la=130, ua2=-80, la2=-110, th=30 + 66 * u, sh=20 + 80 * u, th2=10 + 60 * u, sh2=0 + 70 * u))
    w = 6 * sin(q, 8) if q < .58 else 0
    s += skin_(800, 832, 10) + shadow(480, 846, 210, A[1])
    s += b.draw(dict(x=450, y=782 + w, lean=-26, head=14, ua=-50, la=-20, ua2=-40, la2=-10, th=100, sh=62, th2=84, sh2=84)) + star(300, 470, .8) + star(250, 560, .55) + star(470, 440, .55)
    return s + way("M620 300 L620 520", WAY) + tip(620, 580, 90, WAY)


def put_down(q):
    """The heavy bag comes down from his hand to the floor, and he lets it go."""
    t = go(q, .12, .42) - go(q, .92, 1)
    up = go(q, .5, .66) - go(q, .8, .92)
    b = he(.98)
    s = room(C, 790) + shadow(360, 838, 120, C[1]) + shadow(600, 838, 90 + 40 * t, C[1])
    y = 640 + 184 * t
    hold = max(0, t - up)
    pose = stand(b, dict(lean=4 + 40 * hold, head=6 * hold, th=8 + 22 * hold, sh=-2 - 10 * hold, th2=-8 + 14 * hold, sh2=-10 - 16 * hold, ua2=-10, la2=4), 826, 340 - 30 * hold)
    hx, hy = 600, y - 300 * .8
    if up < .4:
        arm_to(b, pose, (hx, hy), "")
    else:
        pose.update(ua=20, la=40)
    s += b.draw(pose)
    s += bag(600, y, .8, RED)
    return s + way("M800 330 L800 580", WAY) + tip(800, 640, 90, WAY)


def take_down(q):
    """The picture has had its time on the wall: she lifts it off the nail and brings it down."""
    t = go(q, .2, .52) - go(q, .95, 1)
    s = room(D, 790) + shadow(330, 838, 100, D[1])
    s += box(520, 170, 280, 330, 6, "#E9EFF2") + line("M660 180 L660 196", 14, INK)
    g = woman(1.0)
    pose = stand(g, dict(lean=2 + 12 * t, th=5, sh=-2, th2=-7, sh2=-10), 826, 330)
    y = 336 + 260 * t
    x = 660 - 60 * t
    for n, dy in (("", 40), ("2", 80)):
        arm_to(g, pose, (x - 140, y + dy), n)
    pic = box(-140, -165, 280, 330, 8, WOOD[1]) + box(-114, -139, 228, 278, 2, "#BFE0EE") + fill("M-114 139 L-114 40 L-40 -40 L30 50 L70 10 L114 60 L114 139 Z", GREEN[0]) + oval(56, -76, 28, 28, YELLOW[0])
    s += at(pic, x, y, 1, 0) + g.draw(pose)
    return s + way("M870 260 L870 500", WAY) + tip(870, 560, 90, WAY)


def bring_down(q):
    """The medicine brings the fever down: the red column sinks from hot to normal."""
    t = go(q, .2, .7) - go(q, .95, 1)
    hot = 1 - t
    s = box(0, 0, 960, 960, 0, B[0])
    s += box(0, 640, 640, 330, 30, "#F4EFE4") + at(oval(0, 0, 250, 96, PALE), 300, 660)
    c = WHEAT if t > .5 else ("#D9795A", "#B0553A")
    s += at(turn(big_front(c, BLACK, "short", eyes=(1, 1) if t > .55 else (.35, .35), brow=2, angry=-2 * hot, mouth=lips("smile", .9) if t > .55 else mouth("wavy"), cheeks="#E9967A" if t < .5 else ""), -14, 0, 0), 310, 480, 1.9)
    s += fill("M30 700 C200 640 440 640 640 720 L640 960 L0 960 L0 720 Z", NAVY[0]) + ("".join(drop(130 + 40 * k, 330 + 40 * (k % 2) + 20 * (q * 3 % 1), .8) for k in range(2)) if t < .45 else "")
    s += box(712, 120, 130, 600, 65, PALE) + oval(777, 750, 96, 96, PALE) + oval(777, 750, 72, 72, RED[0]) + box(753, 160, 48, 560, 24, "#E6DDD0")
    top = 210 + 330 * t
    s += box(753, top, 48, 740 - top, 20, RED[0]) + "".join(line(f"M812 {200 + 70 * k} l22 0", 8, STONE[1]) for k in range(7))
    s += at(box(-44, -70, 88, 140, 12, "#7A4526") + box(-30, -100, 60, 36, 8, PALE) + box(-44, -30, 88, 60, 0, PALE) + box(-8, -22, 16, 44, 3, RED[0]) + box(-22, -8, 44, 16, 3, RED[0]), 610, 750, 1.1)
    return s + way("M640 230 L640 440", WAY) + tip(640, 500, 90, WAY)


def turn_down(q):
    """The knob goes round, the bars sink, and the loudspeaker is quiet."""
    t = 1 - (go(q, .14, .62) - go(q, .95, 1))
    beat = abs(math.sin(8 * math.pi * q))
    s = room(A, 780) + shadow(490, 846, 440, A[1])
    s += box(60, 330, 300, 510, 30, NAVY[1]) + oval(210, 430, 52, 52, STONE[1]) + oval(210, 430, 24, 24, INK)
    r = 104 + 16 * beat * t
    s += oval(210, 650, 122, 122, STONE[1]) + oval(210, 650, round(r), round(r), INK) + oval(210, 650, round(r * .42), round(r * .42), STONE[0])
    for k in range(6):
        high = 576 - 96 * k
        x = 424 + k * 86
        c = (RED[0], ORANGE[0], YELLOW[0], YELLOW[0], GREEN[0], GREEN[0])[k]
        lit = go((1 - t) * 5, k, k + 1)
        s += box(x, 840 - high, 62, high, 14, B[1])
        h = high * (1 - lit) if k < 5 else high
        if h > 6:
            s += box(x, round(840 - h), 62, round(h), 14, c)
    return s + way("M600 180 L800 380", WAY) + tip(846, 426, 45, WAY)


def cut_down(q):
    """The saw goes through the trunk and the tree comes down."""
    saw = part(q, .02, .36)
    f = part(q, .38, .62)
    a = 84 * f * f if q < .97 else 0
    down = f == 1 and q < .97
    s = room((C[0], GRASS), 790)
    s += shadow(400, 838, 90, GRASS2) + box(362, 640, 76, 190, 8, WOOD[1]) + oval(400, 640, 38, 12, WOOD[0])
    t_ = fill("M-38 0 L-26 -250 L26 -250 L38 0 Z", WOOD[1]) + oval(0, -360, 150, 160, LEAF) + oval(-90, -300, 90, 84, LEAF2) + oval(84, -330, 80, 80, "#5DB37F")
    s += at(t_, 400 + (38 if a else 0) , 636 + 110 * (f * f if q < .97 else 0), .84, a)
    m_ = uncle(.86)
    pull = 24 * sin(saw, 5) if .02 < q < .36 else 0
    pose = stand(m_, dict(lean=22, head=-6, th=26, sh=2, th2=-6, sh2=-14, ua=50, la=86, ua2=40, la2=80), 826, 150 + pull * .5)
    if q > .36:
        pose = stand(m_, dict(lean=0, th=5, sh=-2, th2=-7, sh2=-10, ua=20, la=40), 826, 130)
    s += m_.draw(pose)
    if q < .37 or q > .97:
        hx, hy = m_.at["hand"]
        s += fill(f"M{hx + 10:.0f} {hy - 14:.0f} L{hx + 250:.0f} {hy + 2:.0f} L{hx + 250:.0f} {hy + 22:.0f} L{hx + 10:.0f} {hy + 40:.0f} Z", STEEL2) + box(hx - 30, hy - 30, 56, 80, 14, RED[0])
    if .56 < q < .74:
        s += "".join(oval(660 + 120 * math.cos(k), 800 - 60 * part(q, .56, .74) * (1 + .3 * (k % 2)), 26, 22, PALE, 'fill-opacity=".8"') for k in range(5))
    return s + (way("M600 170 Q850 170 880 400", WAY) + tip(886, 456, 84, WAY) if .36 < q < .97 else "")


def knock_down(q):
    """The big ball swings, and the wall comes down."""
    a = -58 * math.cos(math.pi * part(q, .0, .34)) if q < .34 else 40 * math.cos(math.pi * 2.5 * part(q, .34, 1)) * (1 - part(q, .34, 1)) + 18
    if q > .97:
        a = -58
    hit = part(q, .2, .52)
    hit = hit if q < .97 else 0
    s = room(D, 800)
    r_ = 0
    for i in range(6):
        for j in range(3):
            r_ += 1
            x0, y0 = 560 + 110 * j + (30 if i % 2 else 0), 770 - 74 * i
            if hit > 0 and i > 0:
                u = min(1, max(0, hit * 1.7 - .1 * (5 - i) - .1 * j))
                gx, gy = 520 + (r_ * 67) % 400, 800 - 36 * ((r_ * 5) % 4)
                x, y, b_ = x0 + (gx - x0) * u + 60 * math.sin(math.pi * u), y0 + (gy - y0) * u * u, 200 * u * (1 if r_ % 2 else -1)
            else:
                x, y, b_ = x0, y0, 0
            s += at(box(-53, -35, 106, 70, 8, "#C97B5A" if r_ % 2 else "#B86A4A"), x, y, 1, b_)
    px, py = 330, -40
    bx, by = px + 640 * math.sin(math.radians(a)), py + 640 * math.cos(math.radians(a))
    s += line(f"M{px} {py} L{bx:.0f} {by:.0f}", 12, INK) + oval(bx, by, 88, 88, SLATE) + oval(bx - 28, by - 30, 22, 18, "#7D8B95") + oval(bx, by - 88, 18, 14, INK)
    if .3 < q < .62:
        s += "".join(oval(600 + 70 * k, 790 - 90 * part(q, .3, .62) * (1 + k % 2), 40, 32, PALE, 'fill-opacity=".75"') for k in range(5))
    return s + (way("M880 170 L880 380", WAY) + tip(880, 440, 90, WAY) if q > .3 and q < .97 else "")


def die_down(q):
    """The fire has nothing more to burn: tall flames, small flames, and then only the glow."""
    t = go(q, .06, .72)
    if q > .96:
        t = 0
    s = box(0, 0, 960, 960, 0, "#33475B") + box(0, 740, 960, 220, 0, "#26374A") + oval(470, 640, 380 - 200 * t, 330 - 200 * t, "#47607A")
    z = 3.4 - 2.7 * t
    s += line("M250 830 L690 770 M250 770 L690 830", 54, WOOD[1]) + oval(696, 830, 20, 26, WOOD[0]) + oval(246, 830, 20, 26, WOOD[0])
    s += flame(360, 800, z * .74, q * 2 + .2) + flame(590, 800, z * .7, q * 2 + .6) + flame(470, 806, z * 1.15, q * 2)
    s += oval(400, 806, 30, 12, ORANGE[0]) + oval(520, 812, 40, 12, RED[0])
    return s + way("M800 250 L800 520", PALE) + tip(800, 580, 90, PALE)


TILES = story([
    ("go down", go_down, .4), ("come down", come_down, .5), ("fall down", fall_down, .7),
    ("sit down", sit_down, .27), ("lie down", lie_down, .42), ("put down", put_down, .44),
    ("take down", take_down, .4), ("cut down", cut_down, .54), ("knock down", knock_down, .46),
    ("turn down", turn_down, .4), ("bring down", bring_down, .52), ("die down", die_down, .42)])

if __name__ == "__main__":
    save("down", TILES)
