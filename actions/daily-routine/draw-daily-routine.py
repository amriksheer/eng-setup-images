#!/usr/bin/env python3
"""Draws the twenty "Daily routine" tiles and saves each as a 960 x 960 WebP with no words.

One woman's day from morning to night. The clock on the wall and the light in the window move on from tile to tile.
Run: python3 draw-daily-routine.py        the grid GIF: python3 ../build-grid-gif.py daily-routine
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Daily routine"
COLS = 4
COLOURS = 64

DAWN, DAY, DUSK, NIGHT = "#FAD3A6", SKY, "#F6B48A", "#33456B"
G = 812
NIGHTWEAR = (LILAC, "#C3B2DC")
FACE = (BROWN, BLACK, "bun")
KW = dict(extra="earring bindi", sleeve="short")
REST = dict(th=5, sh=-2, th2=-7, sh2=-10)


def view(x, y, w, h, sky, up=.5):
    """A window with the sun or the moon in it; up is how high it stands."""
    cx, cy = x + w * .7, y + h * (1 - up)
    if sky == NIGHT:
        inner = oval(cx, cy, 34, 34, LEMON) + oval(cx + 16, cy - 9, 30, 30, NIGHT) + star(x + w * .25, y + h * .3, .5, LEMON) + star(x + w * .3, y + h * .75, .4, LEMON)
    else:
        inner = oval(cx, cy, 36, 36, YELLOW[0] if sky != DUSK else RED[0]) + (rays(cx, cy, 48, 66, range(0, 360, 45), 8, YELLOW[0]) if sky == DAY else "")
    return window(x, y, w, h, sky, PALE, inner)


def at_home(c, hour, minute, sky, up=.5, floor=800, cx=830, wx=60, w=200):
    return room(c, floor) + (view(wx, 130, w, 210, sky, up) if w else "") + clock(cx, 200, 92, 30 * hour + minute / 2, 6 * minute, NAVY[0])


def she(size=.9, top=RED, bottom=YELLOW, **k):
    return woman(size, top=top, bottom=bottom, **k)


def lerp(a, b, t):
    return {k: a.get(k, 0) + (b.get(k, 0) - a.get(k, 0)) * t for k in {**a, **b}}


def alarm(x, y, z=1.0, h=180, m=0, a=0, c=RED):
    s = line("M-60 90 L-84 128 M60 90 L84 128", 22, c[1]) + oval(-66, -98, 44, 36, c[1], 'transform="rotate(-36 -66 -98)"') + oval(66, -98, 44, 36, c[1], 'transform="rotate(36 66 -98)"') + line("M0 -110 L0 -146", 12, SLATE) + oval(0, -148, 16, 16, SLATE)
    return at(s + clock(0, 0, 108, h, m, c[0]), x, y, z, a)


def in_bed(p, eyes, m_, over="", arms=(None, None), tilt=0):
    """She lies in bed, seen from above: the pillow, her face, the cover."""
    pillow = box(230, 200, 500, 300, 90, PALE) + box(250, 220, 460, 260, 80, "#EEF2F5")
    b = fill("M150 620 Q480 560 810 620 L830 1000 L130 1000 Z", NAVY[0]) + fill("M150 620 Q480 560 810 620 L814 700 Q480 640 146 700 Z", PALE)
    return who(*FACE, NIGHTWEAR, *arms, y=360, z=1.6, sleeve="short", extra="bindi", eyes=(eyes, eyes), mouth=m_, tilt=tilt, behind=box(110, 120, 740, 900, 40, WOOD[1]) + box(140, 150, 680, 850, 20, "#DCE6EC") + pillow, over=b + over)


def wake_up(p, m):
    e = key(p, (0, 0), (.3, 0), (.5, 1), (1, 1))
    r = p < .55
    s = room((DAWN, "#E3B98A"), 1000)
    up = key(p, (0, 0), (.5, 0), (.72, 1), (.92, 1), (1, .8))
    hands_ = ((250 - 40 * up, 640 - 440 * up, 170, 560 - 60 * up), (710 + 40 * up, 640 - 440 * up, 790, 560 - 60 * up)) if up > .05 else (None, None)
    s += in_bed(p, e, lips("smile", .8) if e < .2 or up < .1 else lips("open", .9 * up), "", hands_)
    return s + alarm(130, 790, .92, 180, 0, 9 * sin(p, 9) if r else 0) + (line("M10 640 q-20 30 -6 60 M250 640 q20 30 6 60", 11, PALE) if r and p * 12 % 2 < 1 else "") + rays(0, 84, 150, 260, (18, 36, 54, 72), 22, YELLOW[0]) + oval(0, 84, 110, 110, YELLOW[0])


def get_up(p, m):
    t = key(p, (0, 0), (.12, 0), (.5, 1), (1, 1))
    s = at_home((CREAM, "#E3C98F"), 6, 10, DAWN, .3, cx=850) + bed(-40, 640, 620)
    b = she(.92, NIGHTWEAR, NIGHTWEAR)
    q0 = dict(x=470, y=612, lean=-4, head=0, ua=30, la=30, ua2=-20, la2=-10, th=88, sh=2, ft=0, th2=84, sh2=-4)
    q1 = stand(b, dict(lean=0, head=0, ua=8 + 150 * max(0, t - .8) * 5 * .9, la=16 + 160 * max(0, t - .8) * 5 * .9, ua2=-6, la2=6, **REST), G, 650)
    q = lerp(q0, q1, t)
    return s + b.draw(q) + arrow(800, 740, -90, 60 + 280 * t, 28, PALE)


def brush_teeth(p, m):
    k = 34 * sin(p, 4)
    s = at_home((SKY, "#A3C6DC"), 6, 30, DAWN, .4, 1000, w=0, cx=850) + box(180, 100, 600, 560, 40, STEEL) + box(204, 124, 552, 512, 26, "#E6F1F6")
    s += who(*FACE, NIGHTWEAR, None, (640 + k, 520, 800, 700), y=350, **KW, mouth=mouth("teeth"), brow=2)
    s += line(f"M{640 + k:.0f} 500 L{470 + k:.0f} 446", 20, GREEN[0]) + box(438 + k, 420, 56, 28, 8, PALE, f'transform="rotate(18 {466 + k:.0f} 434)"') + oval(640 + k, 508, 44, 42, BROWN[0])
    s += "".join(oval(440 + 24 * j, 466 + 6 * (j % 2), 13, 12, PALE) for j in range(4))
    return s + oval(480, 900, 420, 80, PALE) + oval(480, 890, 350, 52, "#DCE6EC") + line("M150 850 L150 740 Q150 690 230 700 L260 716", 28, STEEL2) + drop(262, 760 + 90 * (p * 4 % 1), .7, WATER)


def have_a_bath(p, m):
    k = 26 * sin(p, 2)
    s = at_home((MINT, "#9CCBA6"), 7, 0, DAY, .4, 840)
    s += at(big_front(*FACE, extra="bindi", eyes=(1, 1), mouth=lips("smile", 1.1), cheeks="") + fill("M-74 -46 C-90 -120 90 -120 74 -46 Q0 -76 -74 -46 Z", YELLOW[0]), 440, 470, 1.35)
    s += line(f"M560 640 L700 520 L{620 + k:.0f} {600 + k * .4:.0f}", 50, BROWN[0]) + box(570 + k, 566 + k * .4, 110, 70, 20, ORANGE[0]) + oval(630 + k, 604 + k * .4, 38, 36, BROWN[0])
    s += "".join(oval(180 + 62 * j, 640 + 14 * sin(p + j * .17), 58 - 6 * (j % 3), 50 - 6 * (j % 2), PALE if j % 2 else "#EEF6FA") for j in range(11))
    s += fill("M80 660 L880 660 C880 800 820 860 740 860 L220 860 C140 860 80 800 80 660 Z", PALE) + box(56, 640, 848, 44, 22, STEEL) + "".join(oval(x, 868, 28, 24, STEEL2) for x in (220, 740))
    return s + "".join(oval(x + 14 * sin(p + x / 100), 440 - 220 * ((p + x / 370) % 1), 17, 17, "none", f'stroke="{PALE}" stroke-width="7"') for x in (240, 330, 620, 720))


def _kurta(x, y, z=1.0):
    return at(fill("M-60 -120 L-190 -60 L-160 50 L-116 30 L-130 260 L130 260 L116 30 L160 50 L190 -60 L60 -120 Q0 -70 -60 -120 Z", RED[0]) + line("M-60 -120 Q0 -70 60 -120", 14, RED[1]) + line("M0 -94 L0 20", 8, YELLOW[0]), x, y, z)


def get_dressed(p, m):
    s = at_home((PINK, "#E3A49E"), 7, 20, DAY, .5, 1000, w=0, cx=860) + box(20, 120, 230, 900, 12, WOOD[0]) + box(44, 150, 182, 900, 4, "#6B4A32") + line("M44 220 L226 220", 12, STEEL2)
    s += "".join(at(fill("M-30 0 L-50 24 L-44 210 L44 210 L50 24 L30 0 Z", c), x, 230, 1) for x, c in ((90, GREEN[0]), (150, NAVY[0])))
    if p < .3:
        s += who(*FACE, NIGHTWEAR, (330, 610, 260, 760), (650, 610, 720, 760), x=490, y=330, z=1.6, **KW)
        return s + _kurta(490, 680, .86) + oval(330, 620, 42, 40, BROWN[0]) + oval(650, 620, 42, 40, BROWN[0])
    if p < .62:
        t = ease((p - .3) / .32)
        y = 220 + 420 * t
        s += who(*FACE, NIGHTWEAR, None, None, x=490, y=330, z=1.6, **KW)
        g = _kurta(490, y, 1.3)
        return s + (g if t < .5 else who(*FACE, (RED[0], RED[1]), None, None, x=490, y=330, z=1.6, **KW, chest=line("M490 640 L490 800", 12, YELLOW[0]))) + "".join(line(f"M{490 + d * 170} {y - 60:.0f} L{490 + d * 190} {y - 190:.0f}", 56, BROWN[0]) for d in (-1, 1) if t < .5) + arrow(820, 420, 90, 160, 26, PALE)
    j = 10 * sin(p, 3)
    return s + who(*FACE, (RED[0], RED[1]), (420, 640 + j, 270, 760), (560, 640 - j, 710, 760), x=490, y=330, z=1.6, **KW, chest=line("M490 640 L490 960", 12, YELLOW[0])) + star(270, 200, 1.3) + star(700, 300, 1.0)


def comb_hair(p, m):
    q = p * 2 % 1
    y = key(q, (0, 230), (.7, 620), (1, 230))
    x = 640 + key(q, (0, 0), (.4, 40), (.7, 50), (.85, 110), (1, 0))
    s = room((LILAC, "#BFA9D3"), 1000) + oval(480, 420, 400, 380, WOOD[0]) + oval(480, 420, 364, 346, "#E8E2F2") + clock(870, 190, 80, 30 * 7 + 20, 240, NAVY[0])
    hair_ = "".join(line(f"M{350 - 16 * k} 330 C{318 - 18 * k} 480 {330 - 18 * k} 620 {344 - 14 * k} 740", 26, BLACK[0] if k % 2 else "#3B3140") + line(f"M{610 + 16 * k} 330 C{642 + 18 * k} 480 {630 + 18 * k} 620 {616 + 14 * k} 740", 26, BLACK[0] if k % 2 else "#3B3140") for k in range(4))
    s += who(BROWN, BLACK, "long", RED, None, (x + 84, y + 20, 850, 640), y=340, z=1.7, **KW, behind=hair_, over="")
    comb = box(-84, -18, 190, 36, 14, ORANGE[0]) + "".join(line(f"M{-74 + 18 * k} 10 L{-74 + 18 * k} 52", 8, ORANGE[1]) for k in range(9))
    return s + "".join(line(f"M{612 + 16 * k} 340 C{644 + 18 * k} 480 {632 + 18 * k} 620 {618 + 14 * k} 740", 24, BLACK[0] if k % 2 else "#3B3140") for k in range(4)) + at(comb, x, y, 1.0, 6) + oval(x + 90, y + 6, 46, 44, BROWN[0]) + "".join(line(f"M{x + 60 - 26 * k:.0f} {y - 60:.0f} l0 {-50}", 9, PALE) for k in range(3) if q < .7)


def pray(p, m):
    s = room((LEMON, "#E3C97A"), 1000) + clock(850, 200, 80, 30 * 7 + 25, 300, NAVY[0]) + fill("M90 1000 L90 420 Q240 180 390 420 L390 1000 Z", ORANGE[0]) + fill("M126 1000 L126 440 Q240 260 354 440 L354 1000 Z", "#FFE7B3")
    s += box(100, 760, 290, 40, 8, ORANGE[1]) + fill("M160 700 Q240 780 320 700 Z", WOOD[1]) + flame(240, 710, 1.4, p) + oval(240, 640, 90, 100, YELLOW[0], 'fill-opacity=".25"')
    s += who(*FACE, RED, (566, 640, 420, 830), (594, 640, 770, 830), x=590, y=350, z=1.65, **KW, eyes=(0, 0), mouth=lips("smile", .6), drop_=8 + 6 * sin(p), palms=0)
    s += "".join(fill(f"M580 {760} L{580 + d * 46} 740 C{580 + d * 50} 660 {580 + d * 30} 580 {580 + d * 4} 540 Z", BROWN[0 if d < 0 else 1]) for d in (1, -1))
    return s + steam((130, 350), 640, p, "#E3C97A", 10, 70)


def _eat(p, item, x=480):
    q = p * 2 % 1
    t = key(q, (0, 0), (.35, 1), (.6, 1), (1, 0))
    hx, hy = 640 - 90 * t, 740 - 280 * t
    s = who(*FACE, RED, (300, 780, 250, 760), (hx, hy, 740, 760 - 60 * t), y=330, z=1.6, **KW, mouth=lips("open", .9) if .25 < q < .42 else lips("smile", .8 + .3 * abs(sin(p, 6))) if q > .42 else lips("smile", .8))
    return s, (item(hx - 36, hy - 10) if q < .42 else ""), oval(hx, hy, 40, 38, BROWN[0])


def have_breakfast(p, m):
    s = at_home((CREAM, "#E3C98F"), 8, 0, DAY, .35, 1000)
    a, b, c = _eat(p, lambda x, y: poly([(x - 34, y - 6), (x + 14, y - 34), (x + 20, y + 22)], "#E9C48C"))
    s += a + table(800) + roti(470, 800, 170) + oval(470, 780, 34, 14, YELLOW[0]) + cup(770, 820, .8, GREEN) + steam((750, 790), 680, p, h=34) + banana(200, 800, .5, -10)
    return s + b + c


def _home(sky, open_, up):
    return room((sky, GRASS), 780) + oval(840, 220 + 200 * (1 - up), 62, 62, YELLOW[0] if sky != DUSK else RED[0]) + box(-20, 300, 420, 500, 0, "#F2DFB8") + fill("M-60 310 L190 130 L440 310 Z", NAVY[1]) + (window(30, 410, 120, 120, "#FBE39A" if sky == DUSK else SKY)) + door(210, 450, 150, 340, open_, GREEN, "#FBE39A" if sky == DUSK else "#5B4636") + box(180, 790, 230, 24, 6, STONE[1])


def leave_home(p, m):
    t = key(p, (0, 0), (.9, 1), (1, 1))
    b = she(.82)
    x = 330 + 480 * t
    s = _home(DAWN, 1 - min(1, t * 2.2), .8) + dots([(x - 90 - 46 * k, 850) for k in range(5) if x - 90 - 46 * k > 330], PALE, 13)
    q = stand(b, {**gait(p * 4 % 1, 24, 50, 14, 14)}, 840, x)
    return s + b.draw(q) + bag(x + 20, 640, .34, NAVY) + tree(900, 800, .8) + arrow(560, 170, 0, 170, 28, PALE)


def come_home(p, m):
    t = key(p, (0, 0), (.9, 1), (1, 1))
    x = 840 - 510 * t
    b = she(.82)
    s = _home(DUSK, min(1, max(0, t - .3) * 2), .3) + tree(900, 800, .8) + dots([(x + 90 + 46 * k, 850) for k in range(5) if x + 90 + 46 * k < 940], PALE, 13)
    q = stand(b, {**gait(p * 4 % 1, 24, 50, 14, 14)}, 840, 960 - x)
    return s + group(b.draw(q), "translate(960 0) scale(-1 1)") + bag(x - 20, 640, .34, NAVY) + arrow(730, 170, 180, 170, 28, PALE)


def go_to_work(p, m):
    x = -120 + 780 * key(p, (0, 0), (.95, 1), (1, 1))
    s = room((SKY, "#B9BFC6"), 780) + box(640, 180, 260, 620, 8, NAVY[1]) + "".join(box(668 + 74 * i, 250 + 90 * j, 50, 56, 4, LEMON if (i + j) % 3 else SKY) for i in range(3) for j in range(5)) + box(720, 700, 100, 100, 4, "#E9F5F9") + clock(770, 196, 66, 270, 0, RED[0])
    s += tree(110, 790, .8) + tree(480, 790, .7) + marks(PALE, 0, 860, 200, 100)
    b = she(.72)
    s += dots([(x - 170 - 50 * k, 812) for k in range(4) if x - 170 - 50 * k > 0], PALE, 14)
    sc = oval(-110, 0, 50, 50, INK) + oval(-110, 0, 20, 20, STEEL) + oval(130, 0, 50, 50, INK) + oval(130, 0, 20, 20, STEEL)
    sc += fill("M-170 -40 C-170 -110 -60 -130 -10 -110 L20 -20 L90 -20 L110 -160 L140 -160 L150 -30 L120 -10 L-60 -10 Z", GREEN[0]) + box(-150, -132, 150, 30, 14, INK) + line("M120 -160 L104 -210 L70 -216", 14, INK) + oval(140, -150, 18, 22, LEMON)
    q = dict(x=x - 60, y=640, lean=4, head=0, th=78, sh=6, ft=0, th2=70, sh2=0, ua=50, la=80, ua2=44, la2=74)
    return s + at(sc, x, 800, 1.0) + b.draw(q)


def work(p, m):
    k = 14 * sin(p, 6)
    s = at_home((SKY, "#A3C6DC"), 10, 0, DAY, .75, 1000)
    s += who(*FACE, RED, (390, 770 + k, 260, 800), (570, 770 - k, 700, 800), y=330, z=1.6, **KW, look=(0, 9), mouth=lips("smile", .5))
    s += table(830) + laptop_back(480, 836) + box(120, 800, 170, 16, 3, PALE) + box(114, 782, 170, 16, 3, STONE[0]) + box(124, 764, 160, 16, 3, PALE) + cup(790, 836, .6, YELLOW)
    return s


def laptop_back(x, y):
    return at(box(-190, -230, 380, 230, 20, STEEL2) + box(-190, -230, 380, 22, 10, STEEL) + star(0, -110, 1.1, PALE), x, y)


def have_lunch(p, m):
    s = at_home((SKY, "#A3C6DC"), 1, 0, DAY, .8, 1000)
    a, b, c = _eat(p, lambda x, y: poly([(x - 34, y - 6), (x + 14, y - 34), (x + 20, y + 22)], "#E9C48C") + oval(x - 14, y - 10, 12, 10, GREEN[1]))
    s += a + table(820) + box(40, 786, 250, 26, 10, STEEL2) + box(56, 772, 230, 18, 8, STEEL)
    for x, c_ in ((390, "#E5A13A"), (560, PALE)):
        s += box(x - 78, 750, 156, 76, 14, STEEL2) + oval(x, 752, 78, 22, STEEL) + oval(x, 752, 66, 16, c_)
    s += oval(560, 744, 56, 16, PALE) + roti(790, 816, 110)
    return s + b + c


def drink_tea(p, m):
    t = key(p, (0, 0), (.3, 1), (.62, 1), (1, 0))
    s = at_home((PINK, "#E3A49E"), 6, 0, DUSK, .3, 1000)
    s = s + box(60, 480, 840, 600, 90, PURPLE[0])
    x, y = 560 - 60 * t, 690 - 236 * t
    s += who(*FACE, RED, (440 - 40 * t, 770, 270, 800), (x + 84, y + 10, 770, 740), y=330, z=1.6, **KW, eyes=(1 - t, 1 - t), mouth=lips("smile", .7))
    s += oval(440 - 40 * t, 780, 110, 24, STONE[0]) + oval(440 - 40 * t, 774, 110, 24, PALE) + cup(x, y + 74, .72, GREEN, True, -14 * t) + oval(x + 72, y + 14, 40, 38, BROWN[0])
    return s + steam((x - 30, x + 20), y - 50, p, h=34, w=12) * (1 if t < .6 else 0)


def go_for_a_walk(p, m):
    s = room((DUSK, GRASS), 760) + oval(760, 300, 80, 80, RED[0]) + box(0, 800, 960, 100, 0, "#E8CFA0")
    s += "".join(tree(x - 480 * p, 780, .95) for x in (0, 480, 960, 1440))
    b = she(.96, GREEN, NAVY)
    q = stand(b, {**gait(p * 2 % 1, 26, 50, 30, 30)}, 856, 440)
    return s + dots([(320 - 60 * k, 866) for k in range(5)], PALE, 14) + b.draw(q) + clock(850, 180, 72, 200, 240, NAVY[0]) + line("M850 256 L850 800", 16, SLATE)


def cook_dinner(p, m):
    k = 26 * sin(p, 2)
    s = at_home((MINT, "#9CCBA6"), 8, 0, NIGHT, .6, 1000)
    s += who(*FACE, RED, None, (560 + k, 600, 760, 760), y=330, z=1.6, **KW, look=(0, 9), chest=fill("M370 640 L590 640 L640 980 L320 980 Z", PALE) + line("M400 640 L420 520 M560 640 L540 520", 14, PALE))
    s += steam((360, 480, 600), 560, p, h=44) + line(f"M{560 + k:.0f} 600 L{500 + k:.0f} 760", 20, WOOD[1]) + oval(560 + k, 600, 42, 40, BROWN[0])
    s += oval(480, 742, 230, 34, SLATE) + oval(480, 746, 206, 24, "#D9702F") + "".join(oval(360 + 56 * j, 746 + 5 * sin(p + j * .3, 2), 14, 8, GREEN[1] if j % 2 else YELLOW[0]) for j in range(5)) + fill("M250 746 C260 850 340 860 480 860 C620 860 700 850 710 746 A230 34 0 0 1 250 746 Z", SLATE) + "".join(box(x, 756, 60, 24, 12, INK) for x in (196, 704))
    return s + "".join(flame(x, 900, .6, p + x / 300) for x in (360, 480, 600)) + box(0, 880, 960, 100, 0, "#55616D")


def wash_up(p, m):
    a = 4 * math.pi * p
    s = at_home((SKY, "#A3C6DC"), 9, 0, NIGHT, .6, 1000)
    s += who(*FACE, RED, (350, 690, 260, 780), (540 + 34 * math.cos(a), 640 + 34 * math.sin(a), 740, 780), y=330, z=1.6, **KW, look=(0, 9))
    s += oval(450, 660, 130, 122, STONE[1]) + oval(450, 652, 130, 122, PALE) + oval(450, 652, 88, 82, STONE[0]) + box(496 + 34 * math.cos(a), 610 + 34 * math.sin(a), 90, 56, 14, YELLOW[0]) + oval(560 + 34 * math.cos(a), 644 + 34 * math.sin(a), 42, 40, BROWN[0]) + oval(340, 690, 42, 40, BROWN[0])
    s += "".join(oval(390 + 40 * j, 640 + 26 * ((j * 7) % 4) - 20 * sin(p + j / 5), 15, 15, "#E8F6FD") for j in range(4))
    s += box(0, 800, 960, 200, 0, STEEL2) + box(0, 800, 960, 26, 0, STEEL) + "".join(oval(250 + 62 * j, 806 + 6 * sin(p + j * .2), 44, 36, PALE if j % 2 else "#E8F6FD") for j in range(7)) + "".join(oval(830, 800 - 24 * j, 100, 20, PALE) + oval(830, 796 - 24 * j, 70, 12, STONE[0]) for j in range(5))
    return s + line("M120 810 L120 640 Q120 580 190 590 L220 600", 28, STEEL3) + line(f"M222 612 L222 800", 16, WATER)


def watch_tv(p, m):
    f = int(p * 6) % 3
    s = at_home(("#56618A", "#454E72"), 10, 0, NIGHT, .6, 800, cx=480, wx=-300, w=0)
    s += fill("M330 300 L900 200 L900 860 L330 600 Z", LEMON, 'fill-opacity=".20"')
    s += box(60, 690, 320, 130, 10, WOOD[1]) + box(40, 270, 330, 390, 18, INK) + box(62, 292, 286, 346, 6, (SKY, PINK, LEMON)[f]) + box(170, 656, 70, 40, 0, INK)
    s += (oval(205, 440, 60, 60, YELLOW[0]) + fill("M62 638 L62 560 Q200 500 348 570 L348 638 Z", GREEN[0]), at(big_front(WHEAT, BLACK, "short", mouth=lips("open", .8)), 205, 470, 1.0) + box(120, 590, 170, 48, 20, NAVY[0]), ball(120 + 170 * (p * 6 % 1), 500 - 90 * math.sin(math.pi * (p * 6 % 1)), 40))[f]
    s += sofa(480, 850, 460)
    b = she(.86, NIGHTWEAR, NIGHTWEAR)
    q = dict(x=960 - 740, y=690, lean=-10, head=4, ua=26, la=74, ua2=20, la2=60, th=86, sh=4, ft=0, th2=80, sh2=-4)
    s += group(b.draw(q), "translate(960 0) scale(-1 1)")
    return s


def set_the_alarm(p, m):
    t = key(p, (0, 0), (.7, 1), (.9, 1), (1, 0))
    s = at_home(("#56618A", "#454E72"), 10, 30, NIGHT, .6, 1000, wx=60, cx=2000) + box(0, 800, 960, 300, 0, WOOD[0]) + box(0, 800, 960, 28, 0, "#E2B27C")
    s += alarm(420, 590, 1.65, 60 + 120 * t, 720 * t)
    x, y = 640, 600
    s += oval(620, 600, 24, 46, SLATE) + oval(640, 600, 18, 38 - 12 * abs(sin(p, 3)), STEEL2)
    s += line(f"M1040 860 L{x + 60} {y + 40}", 110, BROWN[0]) + line("M1040 860 L900 760", 158, NIGHTWEAR[1], BUTT) + oval(x + 70, y + 44, 70, 64, BROWN[0]) + line(f"M{x + 60} {y + 10} L{x + 6} {y - 44 + 20 * sin(p, 3):.0f}", 36, BROWN[0]) + line(f"M{x + 60} {y + 60} L{x + 6} {y + 44 - 20 * sin(p, 3):.0f}", 36, BROWN[0])
    return s + '<path d="M740 470 A130 130 0 0 0 620 440" fill="none" stroke="%s" stroke-width="22"/>' % PALE + poly([(590, 440), (634, 408), (634, 474)], PALE)


def go_to_sleep(p, m):
    e = key(p, (0, 1), (.2, .8), (.5, 0), (1, 0))
    dark = key(p, (0, 0), (.45, 0), (.6, 1), (1, 1))
    br = 8 * sin(p, 2)
    s = room(("#56618A", "#454E72"), 1000)
    s += in_bed(p, e, lips("open", .9) if .1 < p < .3 else lips("smile", .6), "", tilt=8 * min(1, 2 * (1 - e)))
    s += alarm(120, 800, .8, 300 + 15, 180) + line("M880 1000 L880 640", 18, WOOD[1]) + fill("M800 650 L960 650 L920 520 L840 520 Z", YELLOW[0] if dark < .5 else "#8F8A6A") + (oval(880, 660, 190, 150, LEMON, 'fill-opacity=".35"') if dark < .5 else "")
    s += oval(850, 200, 66, 66, LEMON) + oval(882, 182, 58, 58, "#56618A")
    s += box(-20, 0, 1000, 1000, 0, "#1F2A4A", f'fill-opacity="{.42 * dark:.2f}"')
    if dark > .5:
        s += oval(850, 200, 66, 66, LEMON) + oval(882, 182, 58, 58, "#414B70") + "".join(star(x, y, .5 + .3 * abs(sin(p + x / 400, 2)), LEMON) for x, y in ((90, 150), (170, 260), (700, 130)))
        s += "".join(oval(600 + 60 * k, 260 - 56 * k + br, 12 + 9 * k, 11 + 8 * k, PALE, 'fill-opacity=".8"') for k in range(3))
    return s


TILES = [
    ("wake up", wake_up, ALL, 1 / 3, .8), ("get up", get_up, ALL, 1 / 3, .34), ("brush teeth", brush_teeth, ALL, 1 / 3, .05), ("have a bath", have_a_bath, ALL, 1 / 3, .2),
    ("get dressed", get_dressed, ALL, 1 / 3, .1), ("comb hair", comb_hair, ALL, 1 / 3, .2), ("pray", pray, ALL, 1 / 3, .1), ("have breakfast", have_breakfast, ALL, 1 / 3, .16),
    ("leave home", leave_home, ALL, 1 / 3, .4), ("go to work", go_to_work, ALL, 1 / 3, .55), ("work", work, ALL, 1 / 3, .1), ("have lunch", have_lunch, ALL, 1 / 3, .16),
    ("come home", come_home, ALL, 1 / 3, .5), ("drink tea", drink_tea, ALL, 1 / 3, .12), ("go for a walk", go_for_a_walk, ALL, 1 / 3, .1), ("cook dinner", cook_dinner, ALL, 1 / 3, .1),
    ("wash up", wash_up, ALL, 1 / 3, .1), ("watch TV", watch_tv, ALL, 1 / 3, .25), ("set the alarm", set_the_alarm, ALL, 1 / 3, .4), ("go to sleep", go_to_sleep, ALL, 1 / 3, .8),
]

if __name__ == "__main__":
    save("daily-routine", TILES)
