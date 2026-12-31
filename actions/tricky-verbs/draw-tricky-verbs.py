#!/usr/bin/env python3
"""Draws the twenty "Tricky verbs" and saves each as a 960 x 960 WebP with no words.

The words come from the verb pages of the app: bring and take, come and go, lend and borrow, look and watch, hear and listen,
remember, remind, forget and leave, lie and lay, lose and find, miss and spend. The girl in yellow is always "me": bring and come
move to her, take and go move away. One key runs through remember, forget, remind, leave, lose and find.
Run: python3 draw-tricky-verbs.py        the grid GIF: python3 ../build-grid-gif.py tricky-verbs
"""
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Tricky verbs"
COLS = 4
COLOURS = 80

A, B, C, D = (SKY, "#A3C6DC"), (MINT, "#9CCBA6"), (CREAM, "#E3C98F"), (LILAC, "#BFA9D3")


def me(size=.86):
    return Person(FAIR, BLACK, "braid", YELLOW, RED, sleeve="short", hem=.5, extra="earring", shoe=INK, size=size, big_head=1.12)


def he(size=.86):
    return boy(size, top=NAVY, bottom=STONE)


def key_(x, y, z=1.0, a=0, c=YELLOW):
    return at(ring(-60, 0, 40, 20, c[0]) + line("M-22 0 L100 0 M66 0 L66 34 M94 0 L94 40", 20, c[0]), x, y, z, a)


def umbrella(x, y, z=1.0, a=0):
    """Closed, held by its handle at x y, point down."""
    return at(line("M0 -40 q0 -40 30 -40 q30 0 30 34", 14, WOOD[1]) + fill("M-34 -30 L34 -30 L6 250 L-6 250 Z", RED[0]) + line("M0 -30 L0 246", 6, RED[1]) + line("M0 240 L0 280", 9, SLATE), x, y, z, a)


def pale(s, k=.72):
    """The same picture washed out, for the person the word is not about."""
    def soft(m):
        r, g, b = (int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4))
        return "#%02X%02X%02X" % tuple(round(v + (w - v) * k) for v, w in zip((r, g, b), (222, 226, 230)))
    return re.sub(r"#([0-9A-Fa-f]{6})", soft, s)


def walk(who_, p, x, ground=812, stride=20, hand=None):
    q = stand(who_, gait(p, stride, 34, 16, 14), ground, x)
    return q


def trail(x0, x1, y=836):
    n = max(0, int((x1 - x0) / 46))
    return "".join(oval(x0 + 46 * k, y, 9, 7, PALE) for k in range(n))


# ---------- to me, away from me ----------
def bring(p, m):
    t = key(p, (0, 0), (.62, 1), (.92, 1), (1, 1)) if p < .94 else 1
    s = room(A)
    g, b = me(), he()
    x = 60 + 390 * t
    q = walk(b, p * 4 % 1 if t < 1 else 0, x) if t < 1 else stand(b, dict(th=5, sh=-2, th2=-7, sh2=-10), 812, x)
    arm_to(b, q, (x + 150, 560), "")
    gq = stand(g, dict(ua2=0), 812, 180)
    arm_to(g, gq, (960 - (690 if t < 1 else 640), 560), "")
    s += trail(40, x - 60) + shadow(760, 834, 90, A[1]) + flip(g.draw(gq)) + b.draw(q)
    return s + umbrella(x + 156, 560, .9)


def take(p, m):
    t = key(p, (0, 0), (.14, 0), (.9, 1), (1, 1))
    s = room(A)
    g, b = me(), he()
    x = 600 - 700 * t
    fq = walk(b, p * 4 % 1, 960 - x) if t > 0 else stand(b, dict(th=5, sh=-2, th2=-7, sh2=-10), 812, 960 - x)
    arm_to(b, fq, (960 - x + 120, 590), "")
    gq = stand(g, dict(), 812, 200)
    if p < .5:
        arm_to(g, gq, (330, 560), "")
    s += shadow(760, 834, 90, A[1]) + flip(g.draw(gq))
    s += "".join(oval(x + 90 + 46 * k, 836, 9, 7, PALE) for k in range(max(0, int((620 - x) / 46)))) + flip(b.draw(fq))
    return s + umbrella(x - 126, 590, .9)


def come(p, m):
    t = key(p, (0, 0), (.7, 1), (1, 1))
    s = room(B) + door(60, 330, 200, 480, 0, NAVY)
    g, b = me(), he()
    x = 180 + 330 * t
    q = walk(b, p * 4 % 1, x) if t < 1 else stand(b, dict(th=5, sh=-2, th2=-7, sh2=-10), 812, x)
    gq = stand(g, dict(ua=70, la=120 + 50 * abs(sin(p, 2)), ua2=8, la2=16), 812, 170)
    return s + trail(150, x - 50) + shadow(790, 834, 90, B[1]) + flip(g.draw(gq)) + b.draw(q)


def go(p, m):
    t = key(p, (0, 0), (.1, 0), (.85, 1), (1, 1))
    s = room(B) + box(38, 308, 244, 502, 6, PALE) + box(60, 330, 200, 480, 0, SKY) + box(60, 690, 200, 120, 0, GRASS) + oval(210, 400, 26, 26, YELLOW[0])
    g, b = me(), he()
    x = 560 - 400 * t
    fq = walk(b, p * 4 % 1, 960 - x)
    gq = stand(g, dict(ua=150, la=168 + 20 * sin(p, 3), ua2=8, la2=16), 812, 170)
    s += "".join(oval(x + 80 + 46 * k, 836, 9, 7, PALE) for k in range(max(0, int((600 - x) / 46))))
    return s + shadow(790, 834, 90, B[1]) + flip(g.draw(gq)) + flip(b.draw(fq))


# ---------- lend and borrow: the one in colour is the one who does it ----------
def _loan(p, giver):
    s = room(C)
    t = key(p, (0, 0), (.12, 0), (.42, 1), (.9, 1), (1, 0))
    g, b = me(.92), he(.92)
    bx = 360 + 240 * t
    gq = stand(g, dict(th=5, sh=-2, th2=-7, sh2=-10), 812, 190)
    arm_to(g, gq, (min(470, bx - 40), 560), "")
    bq = stand(b, dict(th=5, sh=-2, th2=-7, sh2=-10), 812, 190)
    arm_to(b, bq, (960 - max(500, bx + 50), 560), "")
    a, c = g.draw(gq), flip(b.draw(bq))
    s += shadow(190, 834, 100, C[1]) + shadow(770, 834, 100, C[1])
    s += (a if giver else pale(a)) + (pale(c) if giver else c)
    s += at(box(-60, -80, 120, 160, 8, GREEN[0]) + box(-60, -80, 20, 160, 6, GREEN[1]) + box(-20, -50, 60, 40, 4, PALE), bx, 540, .95, 6)
    if p > .45 and p < .9:                                                    # it goes back one day
        s += f'<path d="M700 250 C620 130 340 130 262 236" fill="none" stroke="{PALE}" stroke-width="16" stroke-dasharray="2 34" stroke-linecap="round"/>' + arrow(290, 200, 128, 60, 16, PALE) + clock(480, 210, 62, 60 + 360 * (p - .45), 720 * (p - .45), ORANGE[1])
    return s


def lend(p, m):
    return _loan(p, True)


def borrow(p, m):
    return _loan(p, False)


# ---------- eyes and ears ----------
def look(p, m):
    t = key(p, (0, 0), (.15, 0), (.32, 1), (.88, 1), (1, 0))
    s = box(0, 0, 960, 960, 0, A[0]) + aside(FAIR, YELLOW, 300, 520, 2.6, 14 - 26 * t, style="braid", mouth="smile" if t > .5 else "shut", brow=5 * t, extra="earring")
    s += line("M640 960 C700 760 640 560 980 420", 30, WOOD[1]) + line("M760 560 L700 440", 16, WOOD[1]) + oval(690, 430, 34, 20, GREEN[0]) + oval(900, 470, 40, 24, GREEN[0])
    s += at(oval(0, 0, 60, 46, RED[0]) + oval(50, -34, 32, 30, RED[0]) + fill("M78 -40 L112 -30 L78 -20 Z", YELLOW[0]) + oval(58, -40, 6, 7, INK) + fill("M-50 0 L-120 20 L-112 -14 Z", RED[1]) + oval(-10, 4, 34, 22, RED[1]) + line("M-6 44 L-6 62 M14 44 L14 62", 7, INK), 800, 420, 1.0).replace("scale(1.000 1.000)", "scale(-1 1)")
    if t > .8:
        s += line("M470 470 L650 430", 12, PALE, 'stroke-dasharray="2 30"')
    return s


def watch(p, m):
    s = room(D) + box(40, 700, 380, 120, 10, WOOD[1]) + box(30, 330, 400, 280, 20, INK) + box(52, 352, 356, 236, 6, GRASS) + line("M230 352 L230 588", 6, PALE) + ring(230, 470, 44, 6, PALE) + box(200, 610, 60, 90, 0, SLATE)
    x, y = 90 + 280 * abs(2 * p - 1), 540 - 90 * abs(sin(p, 1.5))
    s += oval(x, y, 20, 20, PALE) + oval(x, y, 7, 7, INK) + "".join(line(f"M{x + 40 * k:.0f} 500 l0 40 m0 0 l-14 34 m14 -34 l14 34", 10, RED[0]) + oval(x + 40 * k, 486, 12, 12, FAIR[0]) for k in (-1, 1))
    s += sofa(500, 830, 420, ORANGE)
    g = me(.8)
    q = dict(x=960 - 730, y=690, lean=-10, head=6, ua=40, la=80, th=84, sh=8)
    return s + flip(g.draw(q)) + line(f"M560 430 L450 {450 + 20 * sin(p):.0f}", 12, PALE, 'stroke-dasharray="2 30"')


def hear(p, m):
    t = key(p, (0, 0), (.3, 0), (.42, 1), (.85, 1), (1, 0))
    s = room(D, 1000) + window(600, 140, 280, 330, SKY)
    s += at(fill("M-90 0 C-90 -90 -40 -110 0 -110 C40 -110 90 -90 90 0 L110 40 L-110 40 Z", YELLOW[0]) + oval(0, 52, 22, 20, YELLOW[1]), 740, 320, .7, 26 * sin(p, 5) if p > .28 else 0)
    if p > .3:
        for k in range(3):
            if ((p - .3) * 4 % 1) * 3.4 > k:
                r = 70 + 56 * k
                s += line(f"M{640 - r * .8:.0f} {300 - r * .5:.0f} A{r} {r} 0 0 0 {640 - r * .8:.0f} {300 + r * .6:.0f}", 18, PALE)
    s += who(FAIR, BLACK, "plaits", YELLOW, (240, 740, 130, 740), (450, 740, 560, 740), x=340, y=400, z=1.8, sleeve="short", eyes=(1 + .3 * t,) * 2, look=(8 * t, 6 - 10 * t), brow=10 * t, turn=9 * t, mouth=lips("open", .3 * t + .1) if t > .4 else lips("flat"), extra="earring")
    return s + at(box(-150, -90, 300, 180, 10, RED[1]) + box(-140, -84, 136, 164, 4, PALE) + box(4, -84, 136, 164, 4, PALE), 345, 790, .9)


def listen(p, m):
    s = box(0, 0, 960, 960, 0, C[0]) + aside(FAIR, YELLOW, 330, 540, 2.7, 8 + 4 * m, style="braid", eyes=0, shut="down", mouth="smile", brow=4)
    s += at(fill("M-60 60 C-70 -40 -20 -70 10 -40 C30 -10 20 60 -10 90 Z", FAIR[0]), 200, 560, 1.1, -14) + line("M60 1000 L170 660", 92, FAIR[0]) + line("M40 1040 L120 830", 140, YELLOW[1], BUTT) + line("M170 520 L200 440 M200 530 L236 452", 30, FAIR[0])
    s += box(640, 560, 260, 300, 24, WOOD[1]) + oval(770, 720, 90, 90, INK) + oval(770, 720, 56 + 6 * abs(sin(p, 3)), 56 + 6 * abs(sin(p, 3)), STEEL2) + oval(700, 604, 18, 18, YELLOW[0]) + box(740, 594, 130, 20, 8, PALE)
    for k in range(3):
        t = (p + k / 3) % 1
        s += note(800 - 190 * t, 540 - 230 * t + 30 * sin(t), 1.0 * min(1, 6 * t, 6 * (1 - t)), (NAVY, RED, GREEN)[k][0], -10 + 20 * sin(p + k / 3))
    return s


# ---------- the key ----------
def thinker(p, back, inner, bubble_=1.0, left=None, right=None, **f):
    s = room(back, 1000) + who(WHEAT, BLACK, "short", NAVY, left, right, x=340, y=420, z=1.9, **f)
    return s + (thought(720, 260, 340 * bubble_, 250 * bubble_, "") if bubble_ > .05 else "") + inner


def remember(p, m):
    t = key(p, (0, 0), (.2, 0), (.34, 1.15), (.42, 1), (.9, 1), (1, 0))
    up = t > .5
    return thinker(p, B, (key_(720, 262, 1.15 * t, -14) + rays(720, 260, 186, 230, range(-60, 250, 40), 14, YELLOW[0]) if up else ""), max(.0, min(1, t)), None, (600, 560 if up else 800, 620, 740), eyes=(1.1, 1.1), look=(6, -6) if up else (0, 0), brow=9 if up else 0, mouth=lips("grin", 1) if up else lips("flat"), over=line("M600 540 L606 470", 30, WHEAT[0]) if up else "")


def forget(p, m):
    t = 1 - key(p, (0, 0), (.12, 0), (.6, 1), (.94, 1), (1, 0))
    k = f'<g opacity="{max(0, t):.2f}">' + key_(720, 262, 1.15, -14) + "</g>"
    gone = "" if t > .1 else f'<circle cx="720" cy="262" r="62" fill="none" stroke="{STONE[1]}" stroke-width="12" stroke-dasharray="4 26" stroke-linecap="round"/>'
    return thinker(p, C, k + gone, 1.0, None, (478 + 12 * sin(p, 4), 280, 640, 470), eyes=(1, 1), look=(4, -7), brow=3, angry=-1, mouth=mouth("wavy") if t < .5 else lips("flat"), tilt=5)


def remind(p, m):
    t = key(p, (0, 0), (.1, 1), (.9, 1), (1, 0))
    u = key(p, (0, 0), (.42, 0), (.54, 1), (.92, 1), (1, 0))
    s = room(D, 1000)
    s += who(WHEAT, BLACK, "short", NAVY, None, None, x=260, y=520, z=1.6, look=(8, 0), brow=8 * u, eyes=(1 + .15 * u,) * 2, mouth=lips("open", .4) if u > .5 else lips("smile", .6))
    s += who(FAIR, BLACK, "plaits", YELLOW, (590, 660, 640, 820), None, x=740, y=520, z=1.6, sleeve="short", look=(-8, 0), mouth=lips("open", .5) if p * 6 % 1 < .5 and p < .45 else lips("smile", .8), over=line("M590 650 L540 630", 30, FAIR[0]), extra="earring")
    s += bubble(690, 240, 280 * t, 180 * t, key_(690, 242, .9 * t, -10), (.3, 1))
    if u > .05:
        s += oval(260, 340, 15, 14, PALE) + oval(240, 300, 24, 22, PALE) + oval(220, 200, 150 * u, 90 * u, PALE) + key_(222, 202, .8 * u, -10)
    return s


def leave(p, m):
    t = key(p, (0, 0), (.08, 0), (.75, 1), (1, 1))
    s = room(A) + box(658, 288, 244, 522, 6, PALE) + box(680, 310, 200, 500, 0, "#BFE0EE") + box(680, 690, 200, 120, 0, GRASS)
    s += box(60, 600, 300, 26, 8, WOOD[0]) + box(84, 620, 24, 200, 0, WOOD[1]) + box(312, 620, 24, 200, 0, WOOD[1]) + key_(210, 566, .72)
    b = he()
    x = 420 + 420 * t
    q = walk(b, p * 4 % 1, x)
    clip = '<clipPath id="lv"><rect x="0" y="0" width="880" height="960"/></clipPath>'
    s += trail(420, x - 40) + clip + f'<g clip-path="url(#lv)">{b.draw(q)}</g>'
    if .5 < p:
        s += ring(204, 566, 92, 12, RED[0], 'stroke-dasharray="20 16"')
    return s


def lose(p, m):
    s = room((SKY, GRASS), 760)
    for k in range(-1, 4):
        s += tree(((k * 360 - 360 * p) % 1440) - 180, 770, .7)
    b = he(.98)
    q = walk(b, p * 3 % 1, 560, 822, 22)
    s += shadow(560, 842, 110, GRASS2) + b.draw(q)
    t = min(1, p / .35)
    y = 600 + 230 * t * t
    x = 500 if p < .35 else 500 - 360 * 2 * (p - .35)
    if p < .3:
        s += dots([(500, y - 40 * k) for k in range(1, 4) if y - 40 * k > 590], PALE, 10)
    return s + key_(x, min(834, y), .62, 70 * (1 - t))


def find(p, m):
    t = key(p, (0, 0), (.3, 1), (.94, 1), (1, 0))
    s = room((SKY, GRASS), 700)
    for x, y, a in ((120, 800, -10), (250, 850, 8), (820, 840, 6), (700, 780, -8), (560, 860, 4), (380, 780, -6)):
        s += line(f"M{x} {y} l-14 -40 M{x} {y} l4 -50 M{x} {y} l20 -36", 10, GRASS2)
    x, y = 640 - 160 * t, 500 + 60 * t
    s += key_(476, 580, .9, -20)
    s += line(f"M{x + 150:.0f} {y + 170:.0f} L{x + 280:.0f} {y + 320:.0f}", 50, WOOD[1]) + f'<clipPath id="fd"><circle cx="{x:.0f}" cy="{y:.0f}" r="176"/></clipPath>' + oval(x, y, 204, 204, SLATE) + oval(x, y, 178, 178, "#D7EFC4") + f'<g clip-path="url(#fd)">' + key_(476, 580 - 10, 1.7, -20) + "</g>" + line(f"M{x - 110:.0f} {y - 70:.0f} Q{x - 70:.0f} {y - 130:.0f} {x:.0f} {y - 130:.0f}", 16, PALE)
    s += arm(WHEAT, NAVY, ((1080, 960), (1000, 960), (x + 270, y + 306)), 100, .7, 66)
    if .34 < p < .94:
        s += rays(x, y, 226, 280, (170, 200, 230, 260, 290, 320), 20, YELLOW[0])
    return s


# ---------- the rest ----------
def lie(p, m):
    s = room(D) + bed(60, 600, 840, cover=False) + box(120, 540, 190, 70, 34, "#F4EFE4")
    b = he(.94)
    q = dict(x=500, y=560 - 3 * m, lean=-88, head=-2, ua=-100, la=-60, ua2=80, la2=110, th=88, sh=88, ft=-70)
    return s + b.draw(q, asleep=False) + window(620, 160, 200, 200, "#BFE0EE")


def lay(p, m):
    t = key(p, (0, 0), (.1, 0), (.5, 1), (.72, 1), (.95, 0), (1, 0))
    s = room(D)
    w = woman(.96)
    q = stand(w, dict(lean=6 + 26 * t, head=8 * t, th=8, sh=-4, th2=-10, sh2=-14), 822, 250)
    hx, hy = 470 + 30 * t, 480 + 120 * t
    arm_to(w, q, (hx, hy), "")
    arm_to(w, q, (hx + 30, hy), "2")
    baby = at(oval(0, 0, 130, 46, PALE) + fill("M-30 -44 C60 -60 140 -30 140 6 C130 40 40 50 -30 44 Z", ORANGE[0]) + at(oval(0, 0, 44, 42, FAIR[0]) + line("M-6 -4 q8 8 16 0 M-20 -4 q-8 8 -14 0", 5, INK) + line("M-10 16 q8 8 16 0", 5, LIP) + line("M-4 -42 q14 -14 18 2", 8, INK), -76, -10), 0, 0)
    by = 0
    held = p < .62 or p > .97
    s += box(430, 640, 460, 34, 10, WOOD[0]) + box(450, 600, 420, 46, 16, "#BFE0EE")
    x, y = (hx + 100, hy - 30) if held else (600, 566)
    s += shift(baby, x, y) + w.draw(q)
    s += box(430, 560, 24, 280, 8, WOOD[1]) + box(866, 470, 24, 370, 8, WOOD[1]) + box(430, 640, 460, 34, 10, WOOD[0]) + "".join(box(490 + 60 * k, 660, 14, 120, 4, WOOD[1]) for k in range(6)) + box(430, 770, 460, 24, 8, WOOD[0])
    return s + (arrow(680, 300, 90, 90, 22, PALE) if p < .5 else "")


def miss(p, m):
    s = room((SKY, "#B9BFC6"), 760) + marks(PALE, p * 2, 870, 380, 170)
    x = key(p, (0, 640), (.2, 640), (.95, 1250), (1, 1250))
    s += bus(x, 790, 1.0, RED) + "".join(oval(x - 350 - 40 * k, 760 - 14 * k + 6 * sin(p, 3), 26 - 5 * k, 20 - 4 * k, STONE[0]) for k in range(3))
    s += line("M60 800 L60 330", 16, SLATE) + box(20, 270, 130, 90, 12, NAVY[0]) + box(44, 296, 82, 36, 8, PALE)
    b = he(.86)
    q = stand(b, {**gait(p * 4 % 1, 40, 80, 30, 60, 14, -4)}, 826, 200)
    if p > .2:
        q["ua"], q["la"] = 110, 140 + 16 * sin(p, 4)
    return s + b.draw(q)


def spend(p, m):
    s = room(C, 1000)
    n = p * 4
    k = int(n)
    t = n - k
    left_ = 4 - k
    s += box(560, 640, 360, 320, 16, GREEN[1]) + box(540, 600, 400, 50, 12, GREEN[0]) + box(640, 580, 200, 40, 8, SLATE) + bag(740, 580, 1.0, RED) + bag(870, 590, .7, PURPLE)
    for j in range(left_ - (1 if t > .1 else 0)):
        s += money(260 + 14 * j, 470 - 26 * j, 1.15, -80 + 5 * j)
    if t > .1 and p < 1:
        u = ease((t - .1) / .8)
        x, y = hop_((270, 440), (720, 610), u)
        s += money(x, y, 1.0, -80 + 80 * u)
    s += fill("M90 500 L450 500 L450 800 Q450 830 420 830 L120 830 Q90 830 90 800 Z", WOOD[1]) + fill("M90 540 L450 540 L450 800 Q450 830 420 830 L120 830 Q90 830 90 800 Z", "#8A5226") + line("M114 566 L426 566 M114 804 L426 804", 6, WOOD[0], 'stroke-dasharray="16 12"') + box(380, 640, 90, 60, 20, WOOD[1]) + oval(424, 670, 13, 13, YELLOW[0])
    s += line("M-20 960 L120 800", 100, FAIR[0]) + line("M110 800 L170 740 M130 820 L200 780 M150 850 L216 820", 40, FAIR[0])
    return s


def hop_(a, b, t, up=150):
    return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - 4 * up * t * (1 - t)


TILES = [
    ("bring", bring, ALL, 1 / 3, .4), ("take", take, ALL, 1 / 3, .35), ("come", come, ALL, 1 / 3, .45), ("go", go, ALL, 1 / 3, .5),
    ("lend", lend, ALL, 1 / 3, .6), ("borrow", borrow, ALL, 1 / 3, .6), ("look", look, ALL, 1 / 3, .6), ("watch", watch, ALL, 1 / 3, .3),
    ("hear", hear, ALL, 1 / 3, .52), ("listen", listen, ALL, 1 / 3, .2), ("remember", remember, ALL, 1 / 3, .6), ("forget", forget, ALL, 1 / 3, .42),
    ("remind", remind, ALL, 1 / 3, .7), ("leave", leave, ALL, 1 / 3, .62), ("lose", lose, ALL, 1 / 3, .26), ("find", find, ALL, 1 / 3, .6),
    ("lie", lie, ALL, 2 / 3, .2), ("lay", lay, ALL, 1 / 3, .4), ("miss", miss, ALL, 1 / 3, .42), ("spend", spend, ALL, 1 / 3, .35),
]

if __name__ == "__main__":
    save("tricky-verbs", TILES)
