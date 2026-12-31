#!/usr/bin/env python3
"""Draws the twenty "At the shop" tiles and saves each as a 960 x 960 WebP with no words.

The same customer and the same shopkeeper all the way, from the shutter that goes up to the shutter that comes down.
Run: python3 draw-at-the-shop.py        the grid GIF: python3 ../build-grid-gif.py at-the-shop
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "At the shop"
COLS = 4
COLOURS = 60

SHOP, STREET = (CREAM, "#E3C98F"), (SKY, "#B9BFC6")
G = 812
SHE = (WHEAT, BLACK, "plaits", PURPLE)                                       # the customer
HE = (DARK, GREY, "short", GREEN)                                            # the shopkeeper
REST = dict(th=5, sh=-2, th2=-7, sh2=-10)
GOODS = (RED[0], YELLOW[0], NAVY[0], GREEN[0], ORANGE[0], PURPLE[0], "#8CC8EE")


def her(size=.86, **k):
    return Person(WHEAT, BLACK, "braid", PURPLE, NAVY, **{**dict(sleeve="short", hem=.4, extra="earring", shoe=INK, size=size, big_head=1.12), **k})


def him(size=.9, **k):
    return Person(DARK, GREY, "short", GREEN, STONE, **{**dict(sleeve="long", extra="moustache", shoe=INK, size=size), **k})


def flip(s):
    return group(s, "translate(960 0) scale(-1 1)")


def lady(x=250, y=400, z=1.5, left=None, right=None, **k):
    return who(*SHE, left, right, x=x, y=y, z=z, sleeve="short", **{**dict(extra="earring"), **k})


def keeper(x=710, y=390, z=1.5, left=None, right=None, **k):
    ap = fill(f"M{x - 80 * z / 1.5:.0f} {y + 260 * z / 1.5:.0f} L{x + 80 * z / 1.5:.0f} {y + 260 * z / 1.5:.0f} L{x + 116 * z / 1.5:.0f} 990 L{x - 116 * z / 1.5:.0f} 990 Z", PALE) + line(f"M{x - 66 * z / 1.5:.0f} {y + 260 * z / 1.5:.0f} L{x - 50 * z / 1.5:.0f} {y + 180 * z / 1.5:.0f} M{x + 66 * z / 1.5:.0f} {y + 260 * z / 1.5:.0f} L{x + 50 * z / 1.5:.0f} {y + 180 * z / 1.5:.0f}", 13, PALE)
    return who(*HE, left, right, x=x, y=y, z=z, chest=ap, **{**dict(extra="moustache"), **k})


def shelf(y, dx=0, z=1.0, x0=0, x1=960, step=112):
    """A shelf with boxes, jars and bottles on it; its board is y."""
    s = box(x0, y, x1 - x0, 22, 0, WOOD[1])
    n = int((x1 - x0) / step) + 3
    for k in range(-1, n):
        j = k + int(dx // step)
        x = x0 + step * k - dx % step + 14
        if x < x0 - 10 or x > x1 - 60:
            continue
        c = GOODS[j * 3 % 7]
        s += (box(x, y - 110 * z, 78, 110 * z, 8, c) + box(x, y - 74 * z, 78, 30 * z, 0, PALE), box(x + 4, y - 86 * z, 70, 86 * z, 18, c) + box(x + 10, y - 104 * z, 58, 24 * z, 6, SLATE), fill(f"M{x + 26} {y - 128 * z} h26 v34 q22 10 22 36 v{58 * z} h-70 v{-58 * z} q0 -26 22 -36 Z", c) + box(x + 10, y - 50 * z, 58, 26 * z, 0, PALE))[j % 3]
    return s


def counter(y=720, c=NAVY):
    return box(-20, y, 1000, 40, 0, c[1]) + box(-20, y + 40, 1000, 300, 0, c[0])


def hand(x, y, skin, cloth, x0, y0, w=96, thumb=-1):
    """A forearm from x0 y0 to a hand at x y that holds something."""
    return line(f"M{x0} {y0} L{x:.0f} {y:.0f}", w, skin[0]) + line(f"M{x0} {y0} L{x + (x0 - x) * .5:.0f} {y + (y0 - y) * .5:.0f}", w * 1.45, cloth[1], BUTT) + oval(x, y, w * .6, w * .56, skin[0])


def open_palm(x, y, skin, cloth, x0, y0):
    """A flat hand, palm up, whose fingers point away from x0."""
    d = 1 if x0 > x else -1
    return line(f"M{x0} {y0} L{x + d * 100:.0f} {y + 30:.0f}", 92, skin[0]) + line(f"M{x0} {y0} L{(x0 + x + d * 100) / 2:.0f} {(y0 + y + 30) / 2:.0f}", 136, cloth[1], BUTT) + line(f"M{x + d * 100:.0f} {y + 34:.0f} Q{x:.0f} {y + 60:.0f} {x - d * 110:.0f} {y + 20:.0f}", 62, skin[0]) + line(f"M{x + d * 80:.0f} {y + 14:.0f} L{x + d * 20:.0f} {y - 22:.0f}", 34, skin[0]) + line(f"M{x + d * 20:.0f} {y + 40:.0f} Q{x - d * 40:.0f} {y + 44:.0f} {x - d * 106:.0f} {y + 14:.0f}", 5, skin[1])


def shirt(x, y, z, c, a=0):
    return at(fill("M-40 -50 L-96 -20 L-74 34 L-50 20 L-50 80 L50 80 L50 20 L74 34 L96 -20 L40 -50 Q0 -20 -40 -50 Z", c[0]) + line("M-40 -50 Q0 -20 40 -50", 8, c[1]), x, y, z, a)


def coins(x, y, n, r=40):
    return "".join(coin(x + (k - (n - 1) / 2) * r * 1.7, y, r) for k in range(n))


def front(t, night=False):
    """The shop from the street; t is how far the shutter is up."""
    sky = ("#56618A", "#454E72") if night else STREET
    s = room(sky, 800) + box(110, 250, 740, 560, 0, "#F2DFB8") + box(170, 330, 620, 470, 0, LEMON if not night else "#F7D98A")
    s += shelf(520, 0, .9, 170, 790) + shelf(690, 230, .9, 170, 790)
    h = 470 * (1 - t)
    s += box(170, 330, 620, h + 10, 0, STEEL2) + "".join(box(170, 330 + 40 * k + (h % 40), 620, 8, 0, SLATE) for k in range(int(h / 40))) + box(170, 330 + h - 6, 620, 22, 4, SLATE)
    s += "".join(fill(f"M{90 + 78 * k} 230 h78 v90 q-39 40 -78 0 Z", RED[0] if k % 2 else PALE) for k in range(10)) + box(90, 180, 780, 56, 8, RED[1])
    return s, 330 + h


def _shutter(p, up):
    t = key(p, (0, 0), (.1, 0), (.7, 1), (1, 1))
    f = t if up else 1 - t
    s, y = front(.06 + .84 * f, not up)
    b = him(.84)
    q = stand(b, dict(lean=4 * (1 - f), head=-6 * f, **REST), 850, 480)
    if y > 470 or f > .5:
        arm_to(b, q, (560, max(360, min(y, 690))), "")
        arm_to(b, q, (570, max(366, min(y, 690))), "2")
    s += b.draw(q) + arrow(890, 640 if up else 380, -90 if up else 90, 190, 30, YELLOW[0])
    if up:
        s += oval(80, 150, 50, 50, YELLOW[0]) + rays(80, 150, 66, 96, range(0, 360, 45), 12, YELLOW[0])
    else:
        s += oval(80, 160, 46, 46, LEMON) + oval(102, 148, 42, 42, "#56618A") + star(170, 140, .6, LEMON) + star(820, 140, .5, LEMON)
    return s


def open_(p, m):
    return _shutter(p, True)


def close(p, m):
    return _shutter(p, False)


def browse(p, m):
    look_ = 10 * sin(p)
    s = room(SHOP, 1000) + shelf(300, 40, 1.1) + shelf(520, 330, 1.1) + shelf(760, 700, 1.1)
    s += lady(480 + 60 * sin(p), 420, 1.7, None, (540 + 60 * sin(p), 640, 730 + 40 * sin(p), 800), look=(look_, -2), turn=look_ * 1.3, tilt=3 * sin(p), mouth=mouth("smirk"), brow=5)
    return s


def ask(p, m):
    a = p < .5
    z = min(1, (p if a else p - .5) * 10)
    s = room(SHOP, 1000) + shelf(330, 100, 1.0, 560, 960)
    s += lady(230, 440, 1.5, None, (400, 610, 420, 800), look=(8, 0), brow=5, mouth=lips("open", .55) if a and p * 10 % 1 < .6 else lips("smile", .8))
    s += keeper(730, 450, 1.45, None, (900, 520, 920, 700) if not a else None, look=(-8, 0) if a else (8, -5), mouth=lips("smile", .8) if a or p * 10 % 1 < .5 else lips("open", .5))
    s += counter(810)
    if a:
        s += bubble(420, 200, 270 * z, 190 * z, shirt(420, 194, 1.0 * z, RED), (-.5, 1))
    else:
        s += line("M900 520 L900 420", 28, DARK[0]) + bubble(500, 200, 270 * z, 180 * z, (shirt(450, 196, .62, RED) + arrow(524, 200, 0, 70, 18, GREEN[0])) if z > .9 else "", (.5, 1))
    return s


def kettle(x, y, z, c):
    return at(fill("M-90 80 C-110 -20 -60 -70 0 -70 C60 -70 110 -20 90 80 Z", c[0]) + '<path d="M-60 -60 C-60 -150 60 -150 60 -60" fill="none" stroke="%s" stroke-width="18"/>' % INK + line("M80 20 L136 -30", 24, c[1]) + oval(0, -74, 34, 12, c[1]) + oval(0, -88, 12, 12, INK) + box(-94, 70, 188, 20, 8, INK), x, y, z)


def compare(p, m):
    k = sin(p)
    look_ = 11 * (1 if k > .15 else -1 if k < -.15 else 0)
    s = room((MINT, "#9CCBA6"), 1000)
    s += lady(480, 330, 1.6, (190, 600 - 26 * max(0, -k), 230, 800), (770, 600 - 26 * max(0, k), 730, 800), look=(look_, 5), turn=look_, brow=3, mouth=mouth("smirk"))
    s += kettle(180, 500 - 26 * max(0, -k), 1.15, RED) + kettle(770, 500 - 26 * max(0, k), 1.15, NAVY) + oval(190, 606 - 26 * max(0, -k), 46, 40, WHEAT[0]) + oval(770, 606 - 26 * max(0, k), 46, 40, WHEAT[0])
    s += box(60, 730, 250, 110, 16, PALE) + coins(185, 785, 3, 38) + box(650, 730, 250, 110, 16, PALE) + coins(775, 785, 2, 38)
    return s + line("M350 170 Q480 90 610 170", 18, PALE, 'stroke-dasharray="2 34"') + arrow(385, 158, 146, 30, 20, PALE) + arrow(575, 158, 34, 30, 20, PALE)


def choose(p, m):
    t = key(p, (0, 0), (.4, 1), (.5, 1), (.75, 2), (.94, 2), (1, 0))
    a, b = min(1, t), max(0, t - 1)
    s = room((PINK, "#E3A49E"), 1000) + box(0, 500, 960, 26, 0, WOOD[1])
    for x, c in ((180, NAVY), (780, YELLOW)):
        s += shirt(x, 340, 1.45, c)
    y = 340 + 230 * b
    s += shirt(480, y, 1.45 + .35 * b, RED)
    hy = 1060 - 600 * a + 250 * b
    s += hand(560, max(430, hy), WHEAT, PURPLE, 760, 1300) + line(f"M560 {max(430, hy):.0f} L{510} {max(430, hy) - 56:.0f}", 38, WHEAT[0])
    return s + (tick(700, 690, 1.3) if b > .7 else "")


def try_on(p, m):
    t = key(p, (0, 0), (.4, 1), (.92, 1), (1, 0))
    s = room((LILAC, "#BFA9D3"), 1000) + box(90, 90, 520, 900, 30, WOOD[0]) + box(124, 124, 452, 900, 14, "#E9F3F8")
    y = -250 * (1 - t)
    cap = lambda x, y_, z: at(fill("M-88 6 C-96 -90 96 -90 88 6 Z", RED[0]) + fill("M-150 20 Q0 -24 150 20 Q0 40 -150 20 Z", RED[1]) + box(-90, -10, 180, 20, 6, YELLOW[0]) + line("M96 14 L128 60", 6, INK) + box(110, 56, 46, 34, 6, PALE), x, y_, z)  # noqa: E731
    s += lady(350, 440, 1.35, None, None, tilt=5 * sin(p, 2) if t == 1 else 0, mouth=lips("smile", 1.0 if t == 1 else .6)) + cap(350, 370 + y * .8, 1.25)
    s += line("M124 700 L300 980", 10, PALE) + line("M124 600 L240 780", 10, PALE)
    for d in (-1, 1):
        s += line(f"M{350 + d * 190} {760 if t < .99 else 800} L{350 + d * 230} 640 L{350 + d * 150} {390 + y * .8:.0f}", 56, WHEAT[0]) if t < .99 else ""
    s += at(line("M0 -260 L0 200 M-90 240 L0 190 L90 240 M0 -200 L-70 -240 M0 -120 L70 -160 M0 -200 L70 -230", 20, WOOD[1]), 780, 640, 1.2) + "".join(at(fill("M-70 6 C-76 -72 76 -72 70 6 Z", c[0]) + fill("M-116 18 Q0 -18 116 18 Q0 34 -116 18 Z", c[1]), x, y_, .8) for x, y_, c in ((690, 340, NAVY), (870, 440, GREEN)))
    return s + (star(180, 220, 1.2) + star(520, 260, 1.0) if t == 1 else "")


def weigh(p, m):
    a = 12 * math.exp(-3.2 * p) * math.cos(p * 18) if p < .94 else 12 * (p - .94) / .06
    s = room(SHOP, 760) + line("M480 760 L480 250", 24, STEEL2) + box(340, 750, 280, 36, 10, SLATE) + oval(480, 240, 26, 26, SLATE)
    r = math.radians(a)
    for d in (-1, 1):
        x, y = 480 + d * 280 * math.cos(r), 250 - d * -280 * math.sin(r)
        s += line(f"M480 250 L{x:.0f} {y:.0f}", 20, SLATE) + line(f"M{x:.0f} {y:.0f} L{x - 130:.0f} {y + 270:.0f} M{x:.0f} {y:.0f} L{x + 130:.0f} {y + 270:.0f}", 8, STEEL2)
        s += ("".join(apple(x + dx, y + dy, .52, RED, dx / 6) for dx, dy in ((-70, 230), (0, 236), (70, 230), (-36, 172), (36, 172))) if d < 0 else box(x - 90, y + 170, 84, 100, 8, SLATE) + box(x - 72, y + 146, 48, 30, 10, SLATE) + box(x + 10, y + 206, 64, 64, 8, "#55616D") + box(x + 24, y + 188, 36, 24, 8, "#55616D"))
        s += fill(f"M{x - 150:.0f} {y + 266:.0f} L{x + 150:.0f} {y + 266:.0f} Q{x:.0f} {y + 370:.0f} {x - 150:.0f} {y + 266:.0f} Z", YELLOW[1]) + box(x - 156, y + 258, 312, 16, 8, YELLOW[0])
    return s + poly([(470, 250), (490, 250), (480 + 90 * math.sin(r * 2), 250 - 90 * math.cos(r))], RED[0])


def measure(p, m):
    t = key(p, (0, 0), (.6, 1), (.92, 1), (1, 0))
    x = 260 + 560 * t
    s = room((SKY, "#A3C6DC"), 1000) + table(620) + box(40, 330, 150, 420, 60, RED[1]) + oval(115, 340, 75, 26, "#F0D9B0") + fill("M110 400 L900 420 Q880 560 910 700 L110 740 Z", RED[0]) + "".join(line(f"M{200 + 110 * k} 416 L{200 + 110 * k} 716", 7, YELLOW[0]) for k in range(6))
    s += box(150, 540, x - 150, 64, 4, YELLOW[0]) + "".join(line(f"M{170 + 24 * k} 540 L{170 + 24 * k} {576 if k % 4 else 590}", 6, INK) for k in range(int((x - 180) / 24)))
    s += hand(150, 580, DARK, GREEN, -80, 1000, 90) + line("M170 560 L214 556", 34, DARK[0]) + hand(x + 40, 580, DARK, GREEN, 1060, 1050, 90) + line(f"M{x + 20:.0f} 560 L{x - 24:.0f} 556", 34, DARK[0])
    return s + arrow(300, 260, 0, 120 + 360 * t, 28, PALE)


def bargain(p, m):
    st = int(p * 4)
    s = room(SHOP, 1000)
    talk = lambda i: lips("open", .6) if st == i and p * 16 % 1 < .6 else lips("smile" if st == 3 else "flat", .7)  # noqa: E731
    s += lady(220, 450, 1.45, None, (420, 660, 440, 820) if st == 3 else (400, 560, 440, 760), look=(8, 0), brow=5 if st == 1 else 0, angry=.8 if st in (0, 1) else 0, mouth=talk(1))
    s += keeper(740, 440, 1.45, (540, 660, 520, 820) if st == 3 else (560, 560, 520, 760), None, look=(-8, 0), brow=5 if st == 0 else 0, mouth=talk(0) if st != 2 else talk(2))
    s += counter(840) + shirt(480, 800, .9, RED)
    z = min(1, (p * 4 % 1) * 5)
    n = (3, 1, 2, 2)[st]
    c = lambda x: coins(x, 196, n, 38 * z)                                    # noqa: E731
    if st in (0, 2):
        s += bubble(560, 196, (260 if n == 3 else 200) * z, 150 * z, c(560), (.6, 1))
    elif st == 1:
        s += bubble(400, 196, 150 * z, 150 * z, c(400), (-.7, 1))
    else:
        s += bubble(480, 196, 200, 140, coins(480, 196, 2, 38), (0, 1)) + tick(650, 196, .9)
    return s + (oval(466, 664, 54, 44, WHEAT[0]) + oval(506, 664, 50, 40, DARK[0]) + "".join(line(f"M478 {644 + 16 * k} l40 4", 12, DARK[1]) for k in range(3)) if st == 3 else "")


def push_a_trolley(p, m):
    s = room(SHOP, 760) + shelf(300, 672 * p, 1.1) + shelf(500, 672 * p + 336, 1.1) + shelf(690, 672 * p, 1.1)
    b = her(.92)
    q = stand(b, {**gait(p * 2 % 1, 24, 46, 0, 0, 8)}, 850, 260)
    arm_to(b, q, (430, 520), "")
    arm_to(b, q, (440, 528), "2")
    tr = line("M430 520 L480 520 L540 740 L830 740", 18, SLATE) + "".join(f(x) for x, f in ((560, lambda x: box(x, 480, 80, 100, 8, YELLOW[0])), (650, lambda x: apple(x + 40, 540, .5)), (730, lambda x: box(x, 460, 70, 120, 8, GREEN[0]))))
    tr += fill("M490 540 L890 540 L840 700 L530 700 Z", STEEL, 'fill-opacity=".55"') + "".join(line(f"M{510 + 62 * k} 540 L{542 + 48 * k} 700", 8, STEEL2) for k in range(7)) + line("M490 540 L890 540 M506 594 L874 594 M520 646 L858 646 M530 700 L840 700", 9, STEEL2) + "".join(oval(k, 800, 32, 32, INK) + oval(k, 800, 13, 13, STEEL) for k in (560, 810)) + line("M560 740 L560 780 M810 740 L810 780", 12, SLATE)
    return s + b.draw(q) + tr


def queue(p, m):
    s = room(SHOP, 780) + shelf(280, 60, 1.0, 0, 640) + box(700, 560, 280, 250, 10, NAVY[0]) + box(684, 540, 300, 34, 6, NAVY[1]) + box(730, 450, 100, 92, 10, SLATE) + at(big_front(DARK, GREY, "short", extra="moustache", mouth=lips("smile", .9)), 890, 400, .9) + fill("M810 560 C810 500 850 480 890 480 C930 480 970 500 970 560 Z", GREEN[0])
    st = key(p, (0, 0), (.4, 0), (.66, 1), (1, 1))
    ppl = (Person(BROWN, BLACK, "short", RED, NAVY, sleeve="short", shoe=INK, size=.76), her(.76), Person(FAIR, ORANGE, "turban", YELLOW, WHITE, extra="black beard", shoe=INK, size=.78), Person(DARK, BLACK, "bun", GREEN, PURPLE, sleeve="short", hem=.6, shoe=INK, size=.74), Person(WHEAT, BLACK, "short", BLUE, STONE, sleeve="short", shoe=INK, size=.76))
    for i, w in enumerate(ppl):
        x = -130 + 180 * i + 180 * st
        if x > 660:
            continue
        s += w.draw(stand(w, {**(gait(p * 4 % 1, 12, 20, 6, 8) if .4 < p < .66 else dict(ua=30, la=70, **REST))}, 836, x)) + box(x + 40, 560, 70, 50, 10, STEEL2) + box(x + 50, 530, 30, 34, 4, GOODS[i]) + '<path d="M%d 560 q25 -40 50 0" fill="none" stroke="%s" stroke-width="7"/>' % (x + 50, SLATE)
    return s


def barcode(x, y, z=1.0):
    return at(box(-80, -50, 160, 100, 6, PALE) + "".join(box(-66 + v, -36, w, 72, 0, INK) for v, w in ((0, 8), (14, 4), (24, 12), (42, 5), (54, 10), (72, 4), (82, 12), (102, 6), (114, 12))), x, y, z)


def scan(p, m):
    on = .3 < p % .5 * 2 < .75
    k = 12 * sin(p, 2)
    gun = box(-20, -60, 260, 100, 40, SLATE) + fill("M130 20 L230 20 L270 260 L170 260 Z", INK) + box(-34, -44, 30, 68, 8, RED[0]) + box(100, 40, 30, 50, 10, RED[0])
    body = room((MINT, "#9CCBA6"), 1000) + counter(740) + box(150, 440, 330, 310, 14, YELLOW[0]) + box(150, 440, 330, 60, 14, YELLOW[1]) + barcode(315, 630, 1.4) + (fill(f"M650 {470 + k:.0f} L650 {500 + k:.0f} L410 690 L220 570 Z", RED[0], 'fill-opacity=".45"') + line("M206 630 L424 630", 14, RED[0]) if on else "")
    body += at(gun, 680, 470 + k, 1.0, -18) + hand(860, 640 + k, DARK, GREEN, 1080, 1010, 110) + "".join(line(f"M{850:.0f} {600 + 34 * j + k:.0f} L{784 + 6 * j} {590 + 34 * j + k:.0f}", 32, DARK[0]) for j in range(3))
    return body + (rays(690, 410 + k, 60, 130, (225, 262, 300), 18, PALE) if on else "")


def pay(p, m):
    t = key(p, (0, 0), (.1, 0), (.5, 1), (.94, 1), (1, 0))
    s = room(SHOP, 1000) + shelf(290, 130, 1.0, 0, 960)
    s += lady(210, 440, 1.45, None, None, look=(8, 3)) + keeper(760, 430, 1.45, None, None, look=(-8, 3)) + counter(790) + bag(860, 800, .6, RED)
    x = 380 + 190 * t
    b = open_palm(620, 690, DARK, HE[3], 900, 840)
    s += b + money(x + 40, 640, 1.0, -10) + money(x + 30, 660, 1.0, 0)
    take_ = t < 1
    return s + line(f"M260 780 L{(x - 60 if take_ else 380):.0f} 680", 74, WHEAT[0]) + oval(x - 60 if take_ else 380, 676, 48, 44, WHEAT[0]) + (line(f"M{x - 60:.0f} 660 L{x - 10:.0f} 640", 28, WHEAT[0]) if take_ else "") + arrow(400, 540, 0, 150, 26, GREEN[0])


def give_change(p, m):
    s = room((LILAC, "#BFA9D3"), 1000) + open_palm(420, 680, WHEAT, PURPLE, -120, 980)
    for k in range(3):
        t = min(1, max(0, (p - .1 - .2 * k) / .22))
        s += coin(390 + 60 * (k - 1), 330 + (330 - 12 * k) * t * t, 46) if t > 0 else ""
        if 0 < t < 1:
            s += dots([(390 + 60 * (k - 1), 330 + 330 * t * t - 70 - 36 * j) for j in range(2)], PALE, 11)
    k = 10 * sin(p, 4) if p < .75 else 0
    s += hand(520, 260 + k, DARK, GREEN, 1060, -60, 104) + "".join(line(f"M{510 + 10 * j} {260 + 20 * j + k:.0f} L{430 + 16 * j} {290 + 22 * j + k:.0f}", 36, DARK[0]) for j in range(3))
    return s + line("M330 690 Q410 730 500 700", 30, WHEAT[0]) + arrow(740, 420, 90, 150, 28, YELLOW[0])


def pack(p, m):
    s = room(SHOP, 1000) + counter(760)
    its = (lambda x, y: apple(x, y, .8), lambda x, y: box(x - 50, y - 70, 100, 140, 8, YELLOW[0]) + box(x - 50, y - 20, 100, 40, 0, PALE), lambda x, y: kettle(x, y, .62, NAVY))
    inner = ""
    for i, f in enumerate(its):
        t = min(1, max(0, (p - .06 - .26 * i) / .24))
        x0 = (160, 800, 900)[i]
        if t < 1:
            x, y = x0 + (480 - x0) * t, 690 + (440 - 690) * t - 260 * math.sin(math.pi * t) * (1 - t * .3) + (180 * max(0, t - .8) * 5)
            inner += f(x, y)
            if t > 0:
                inner += dots([(x + (50 + 44 * k) * (-1 if x0 < 480 else 1), y + 10 + 24 * k) for k in range(3)], PALE, 12)
        else:
            inner += shift(f(0, 0), 400 + 80 * i, 480)
    b = at('<path d="M-60 -230 C-60 -330 60 -330 60 -230" fill="none" stroke="%s" stroke-width="12"/>' % RED[1], 480, 770, 1.35)
    s += b + box(306, 456, 348, 30, 0, RED[1]) + inner + fill("M304 470 L656 470 L680 772 L280 772 Z", RED[0]) + fill("M610 470 L656 470 L680 772 L620 772 Z", RED[1]) + star(460, 620, 2.0, YELLOW[0])
    return s + hand(250, 560, DARK, GREEN, -80, 900, 84) + line("M250 540 L310 520", 32, DARK[0])


def wrap(p, m):
    a = key(p, (0, 0), (.35, 1), (1, 1))
    b = key(p, (0, 0), (.3, 0), (.6, 1), (1, 1))
    c = key(p, (0, 0), (.6, 0), (.8, 1), (1, 1))
    s = room((MINT, "#9CCBA6"), 1000) + table(720)
    pat = lambda x, y, w, h: box(x, y, w, h, 0, PURPLE[0]) + "".join(star(x + 40 + 80 * i, y + 40 + 80 * j, .7, YELLOW[0]) for i in range(int(w / 80)) for j in range(int(h / 80)))  # noqa: E731
    if a < 1 or b < 1:
        s += fill("M60 740 L900 740 L960 800 L0 800 Z", PURPLE[1])
    s += box(300, 440, 360, 310, 8, "#D29A5B") + box(300, 440, 360, 40, 8, "#B97F43")
    if a > 0:
        s += pat(300, 440, 180 * a, 310)
    if b > 0:
        s += pat(660 - 180 * b, 440, 180 * b, 310)
    if a < 1:
        s += poly([(300, 750), (300 + 180 * a, 440 + 300 * (1 - a) - 120 * math.sin(math.pi * a)), (120 + 360 * a, 700 - 260 * a)], PURPLE[1])
    if c > 0:
        s += box(458, 440, 44, 310 * c, 0, YELLOW[0]) + box(300, 572, 360 * c, 44, 0, YELLOW[0])
    if c == 1:
        s += oval(420, 410, 74, 40, YELLOW[0], 'transform="rotate(24 420 410)"') + oval(540, 410, 74, 40, YELLOW[0], 'transform="rotate(-24 540 410)"') + oval(420, 410, 40, 17, YELLOW[1], 'transform="rotate(24 420 410)"') + oval(540, 410, 40, 17, YELLOW[1], 'transform="rotate(-24 540 410)"') + oval(480, 428, 26, 24, YELLOW[1])
    lx, ly = (300 + 180 * a - 20, 560 - 40 * math.sin(math.pi * a)) if c < 1 else (250, 640)
    rx, ry = (660 - 180 * b + 20, 560 - 40 * math.sin(math.pi * b)) if c < 1 else (710, 640)
    return s + hand(lx, ly + 60, DARK, GREEN, 40, 1080, 84) + hand(rx, ry + 60, DARK, GREEN, 920, 1080, 84)


def carry(p, m):
    s = room(STREET, 780) + "".join(box(x - 480 * p, 340, 300, 450, 0, c) + box(x + 40 - 480 * p, 520, 220, 270, 0, "#E9F5F9") + "".join(fill(f"M{x - 10 + 80 * k - 480 * p:.0f} 420 h80 v60 q-40 34 -80 0 Z", RED[0] if k % 2 else PALE) for k in range(4)) for x, c in ((60, "#F2DFB8"), (540, "#D9C8E8"), (1020, "#F2DFB8")))
    b = her(1.0, )
    q = stand(b, {**gait(p * 2 % 1, 24, 46, 4, 4, -3)}, 856, 460)
    y = 640 + 8 * sin(p, 4)
    a1, a2 = bag(400, y + 180, .62, RED), bag(560, y + 180, .62, YELLOW)
    arm_to(b, q, (550, 620 + 8 * sin(p, 4)), "")
    arm_to(b, q, (400, 620 + 8 * sin(p, 4)), "2")
    return s + dots([(310 - 60 * k, 866) for k in range(5)], PALE, 14) + a1 + b.draw(q) + a2


def deliver(p, m):
    t = key(p, (0, 0), (.4, 1), (.94, 1), (1, 1))
    g = key(p, (0, 0), (.5, 0), (.72, 1), (1, 1))
    s = room((SKY, GRASS), 780) + box(600, 200, 380, 600, 0, "#F2DFB8") + fill("M560 210 L820 90 L1000 180 L1000 210 Z", RED[1]) + door(690, 400, 210, 400, 1.0, GREEN, "#FBE39A")
    a, b = Person(BROWN, NAVY, "short", NAVY, (SLATE, INK), sleeve="short", shoe=INK, size=.86), her(.8)
    x = 60 + 330 * t
    q = stand(a, {**gait(p * 5 % 1, 20, 40, 0, 0, 2)} if t < 1 else dict(lean=4, head=0, **REST), 840, x)
    px, py = x + 130 + 100 * g, 500
    arm_to(a, q, (px - 40, 520) if g < 1 else (x + 60, 640), "")
    arm_to(a, q, (px - 44, 530) if g < 1 else (x + 50, 640), "2")
    r = stand(b, dict(lean=0, head=0, **REST), 806, 960 - 770)
    if g > .3:
        arm_to(b, r, (960 - px - 30, 530), "")
    s += a.draw(q) + flip(b.draw(r)) + parcel(px, py, .62)
    return s + dots([(x - 90 - 50 * k, 850) for k in range(4) if x - 90 - 50 * k > 0], PALE, 13) + arrow(330, 230, 0, 170, 28, PALE)


def return_(p, m):
    t = key(p, (0, 0), (.08, 0), (.4, 1), (1, 1))
    u = key(p, (0, 0), (.5, 0), (.85, 1), (1, 1))
    s = room(SHOP, 1000)
    s += lady(190, 420, 1.4, None, None, look=(8, 3), brow=3, mouth=lips("flat", .6) if u < .8 else lips("smile", .9)) + keeper(780, 410, 1.4, None, None, look=(-8, 3), mouth=lips("smile", .7)) + counter(770)
    x = 330 + 320 * t
    hole = fill("M10 -6 l24 -10 l-6 24 l18 16 l-30 4 l-10 22 l-12 -26 l-20 -8 Z", CREAM)
    s += at(shirt(0, 0, 1, RED) + hole, x, 620, 1.35)
    if u > 0:
        s += money(620 - 300 * u, 830, .95, -6) + (dots([(720 - 300 * u + 50 * k, 836) for k in range(3)], YELLOW[0], 12))
    return s + arrow(340, 180, 0, 260, 30, RED[0]) + arrow(620, 270, 180, 260, 30, GREEN[0])


TILES = [
    ("open", open_, ALL, 1 / 3, .45), ("browse", browse, ALL, 1 / 3, .2), ("ask", ask, ALL, 1 / 3, .3), ("compare", compare, ALL, 1 / 3, .2),
    ("choose", choose, ALL, 1 / 3, .85), ("try on", try_on, ALL, 1 / 3, .3), ("weigh", weigh, ALL, 1 / 3, .06), ("measure", measure, ALL, 1 / 3, .7),
    ("bargain", bargain, ALL, 1 / 3, .15), ("push a trolley", push_a_trolley, ALL, 1 / 3, .1), ("queue", queue, ALL, 1 / 3, .1), ("scan", scan, ALL, 1 / 3, .25),
    ("pay", pay, ALL, 1 / 3, .35), ("give change", give_change, ALL, 1 / 3, .4), ("pack", pack, ALL, 1 / 3, .25), ("wrap", wrap, ALL, 1 / 3, .9),
    ("carry", carry, ALL, 1 / 3, .1), ("deliver", deliver, ALL, 1 / 3, .6), ("return", return_, ALL, 1 / 3, .7), ("close", close, ALL, 1 / 3, .5),
]

if __name__ == "__main__":
    save("at-the-shop", TILES)
