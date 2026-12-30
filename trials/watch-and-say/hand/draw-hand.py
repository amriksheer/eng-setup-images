#!/usr/bin/env python3
"""Draws the twelve "Hand actions" and saves each as a 960 x 960 WebP with no words.

"squeeze" is the kitchen tile from build-grid-gif.py. Run: python3 draw-hand.py
The grid GIF: python3 ../build-grid-gif.py hand
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import (BLACK, BROWN, DARK, FAIR, GREEN, GREY, NAVY, ORANGE, PURPLE, RED, SILVER, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: E402
                     Person, art, box, ease, fill, flip, group, line, oval, pose_at)

spec = importlib.util.spec_from_file_location("grid", os.path.join(os.path.dirname(HERE), "build-grid-gif.py"))
grid = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grid)
shift = art.shift

TITLE = "Hand actions"
COLOURS = 60

# one family of greens; LIME is the green of the squeeze tile
LIME, MINT, SAGE, LEAF = ("#DCEBB4", "#B4CC80"), ("#C2E5CF", "#8FC7A5"), ("#D3E5C2", "#A9C793"), ("#AEDBB4", "#7DBB88")
NAIL = {FAIR: "#F6D5B6", WHEAT: "#EDBE98", BROWN: "#D9A47C", DARK: "#B98663"}


def room(c, floor=800):
    return box(0, 0, 960, 960, 0, c[0]) + box(0, floor, 960, 960 - floor, 0, c[1])


def between(a, b, t):
    return tuple(x + (y - x) * t for x, y in zip(a, b))


def finger(pts, w, c, nail=None):
    """A finger through three points: knuckle, middle joint, tip."""
    (ax, ay), (bx, by), (cx, cy) = pts
    s = line(f"M{ax:.0f} {ay:.0f} Q{bx:.0f} {by:.0f} {cx:.0f} {cy:.0f}", w, c)
    return s + (oval(cx, cy, w * .27, w * .31, nail) if nail else "")


def forearm(x0, y0, x1, y1, skin, cloth, w=108, cuff=.45):
    """A forearm from the edge of the picture (0) to the wrist (1), with a sleeve on the outer part."""
    cx, cy = x0 + (x1 - x0) * cuff, y0 + (y1 - y0) * cuff
    n = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (y1 - y0) / n * (w / 2 + 22), -(x1 - x0) / n * (w / 2 + 22)
    return (line(f"M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}", w, skin) + line(f"M{x0:.0f} {y0:.0f} L{cx:.0f} {cy:.0f}", w + 44, cloth[0], 'style="stroke-linecap:butt"')
            + line(f"M{cx + ux:.0f} {cy + uy:.0f} L{cx - ux:.0f} {cy - uy:.0f}", 20, cloth[1]))


def palm(skin, cloth, bangles=False, w=112, spread=1.0):
    """An open hand with the palm to us, fingers up, centred on the palm; the forearm goes down."""
    c, d = skin
    s = line("M0 70 L0 620", w, c) + line("M0 300 L0 700", w + 44, cloth[0], 'style="stroke-linecap:butt"') + line("M-76 300 L76 300", 20, cloth[1])
    if bangles:
        s += "".join(line(f"M-58 {y} Q0 {y + 18} 58 {y}", 12, k) for y, k in ((190, RED[0]), (212, YELLOW[0]), (234, RED[0])))
    s += line("M70 60 C120 30 140 -10 150 -58", 46, c)
    s += fill("M-86 -40 C-92 50 -74 110 -52 130 L56 130 C84 104 94 40 86 -40 Z", c)
    for a, b, t in ((-64, -64 - 34 * spread, -160), (-22, -22 - 8 * spread, -204), (22, 22 + 12 * spread, -200), (62, 62 + 30 * spread, -152)):
        s += line(f"M{a} -30 L{b} {t}", 43, c)
    s += line("M-60 18 Q0 -10 56 10", 5, d) + line("M56 44 Q14 40 -8 100", 5, d) + line("M-62 48 Q-20 36 30 54", 5, d)
    return s


# ---------- the twelve; p runs 0..1 once per movement, m goes 0-1-0 ----------
def grab(p, m):
    skin = WHEAT
    c, d = skin
    near = ease(p / .3) if p < .3 else 1 if p < .78 else 1 - ease((p - .78) / .22)
    shut = ease((p - .24) / .14) if p < .5 else 1 - ease((p - .7) / .1)
    up = ease((p - .38) / .16) if p < .55 else 1 - ease((p - .58) / .14)
    dx, dy = 190 * (1 - near), -120 * up
    s = room(SAGE, 720) + oval(370, 742, 150 - 40 * up, 20, "#94B47C")
    ball = oval(370, 610, 122, 122, RED[0]) + fill("M370 488 C300 540 300 680 370 732 C440 732 492 680 492 610 C492 540 440 488 370 488 Z", RED[1], 'fill-opacity=".55"')
    ball += line("M340 492 C290 550 290 670 340 728", 7, WHITE[0]) + line("M366 490 C320 550 320 670 366 731", 7, WHITE[0], 'stroke-dasharray="4 16"')
    h = forearm(1040, 330, 700, 520, c, NAVY)
    thumb = finger(((650, 640), between((560, 760), (520, 750), shut), between((440, 780), (430, 700), shut)), 50, c, NAIL[skin])
    h2 = fill("M560 470 C620 420 740 440 770 520 C784 600 730 670 660 676 C590 672 540 600 560 470 Z", c)
    for k, (a, b) in enumerate((((600, 478), (340, 520)), ((596, 520), (318, 572)), ((598, 566), (320, 624)), ((606, 610), (344, 672)))):
        o = (b[0] + 40, b[1] - 110 + 18 * k)
        t = between(o, b, shut)
        h2 += finger((a, ((a[0] + t[0]) / 2, (a[1] + t[1]) / 2 - 34), t), 46, c, NAIL[skin])
    return s + shift(shift(thumb, dx, 0) + shift(ball, 0, 0) + shift(h + h2, dx, 0), 0, dy)


def pinch(p, m):
    skin = BROWN
    c, d = skin
    o = 62 * (1 - m)
    s = room(LIME, 760)
    s += oval(330, 812, 190, 34, STONE[1]) + oval(330, 800, 190, 34, STONE[0])
    for x, y in ((250, 792), (300, 780), (352, 786), (400, 794), (330, 800)):
        s += oval(x, y, 34, 17, WOOD[0]) + line(f"M{x - 16} {y} L{x + 16} {y}", 4, WOOD[1])
    h = forearm(1040, 700, 760, 520, c, PURPLE)
    for y, x in ((640, 640), (600, 620), (556, 606)):
        h += line(f"M750 {y - 40} L{x} {y}", 62, c)
    h += line("M700 612 L640 628", 5, d) + line("M700 570 L626 584", 5, d)
    h += fill("M640 330 C740 320 850 420 840 540 C820 640 700 660 640 580 C600 520 590 400 640 330 Z", c)
    h += finger(((690, 580), (540, 640), (346, 496 + o)), 62, c, NAIL[skin])
    nut = oval(302, 440, 30, 24, WOOD[0]) + oval(262, 440, 30, 24, WOOD[0]) + box(262, 422, 40, 36, 10, WOOD[0]) + line("M246 440 L318 440", 4, WOOD[1])
    h += group(nut, f"translate(44 {6 + o:.0f})")
    h += line(f"M660 380 Q540 250 440 {300 - o:.0f} L345 {404 - o:.0f}", 60, c) + oval(338, 410 - o, 15, 19, NAIL[skin])
    h += line(f"M452 {290 - o:.0f} Q470 {300 - o:.0f} 476 {318 - o:.0f}", 5, d)
    return s + h


def clap(p, m):
    skin = DARK
    apart = 1 - m ** 1.5
    s = room(MINT, 1000)
    left = group(palm(skin, YELLOW, spread=.2), f"translate({430 - 170 * apart:.0f} 500) rotate({20 - 18 * apart:.0f}) scale(-1.12 1.12)")
    right = group(art.open_hand(skin[0], skin[1], NAIL[skin], box(-82, 300, 164, 420, 0, YELLOW[0]) + line("M-76 300 L76 300", 20, YELLOW[1])),
                  f"translate({520 + 190 * apart:.0f} 490) rotate({-20 + 14 * apart:.0f}) scale(1.24)")
    s += left + right
    if m > .8:
        for x0, y0, x1, y1 in ((330, 230, 290, 160), (480, 200, 480, 112), (630, 230, 672, 160), (240, 330, 170, 296), (720, 330, 790, 296)):
            s += line(f"M{x0} {y0} L{x1} {y1}", 20, "#FFFFFF")
    return s


def point(p, m):
    skin = FAIR
    c, d = skin
    s = room(LEAF, 1000)
    sway = 14 * math.sin(2 * math.pi * p)
    kite = line("M0 110 C-30 160 40 200 0 250 C-30 290 20 310 6 340", 7, WHITE[0])
    kite += fill("M0 -110 L84 0 L0 110 L-84 0 Z", RED[0]) + fill("M0 -110 L84 0 L0 0 Z M0 110 L-84 0 L0 0 Z", YELLOW[0])
    s += group(kite, f"translate(800 {250 + sway / 2:.0f}) rotate({24 + sway / 2:.1f})")
    h = line("M-560 60 L-60 20", 112, c) + line("M-700 72 L-330 42", 156, GREEN[0], 'style="stroke-linecap:butt"') + line("M-334 -38 L-324 120", 20, GREEN[1])
    h += fill("M-120 -56 C-60 -92 60 -90 100 -58 L110 60 C90 116 -40 130 -100 84 Z", c)
    h += line("M60 -54 L330 -64", 52, c) + oval(338, -64, 16, 14, NAIL[skin])
    for y, x in ((-4, 126), (44, 120), (88, 100)):
        h += line(f"M20 {y} L{x} {y}", 48, c)
    h += line("M40 -24 L140 -24", 5, d) + line("M34 21 L136 21", 5, d) + line("M30 67 L122 67", 5, d)
    h += line("M-70 -40 Q0 -20 66 -8", 44, c) + oval(72, -6, 13, 11, NAIL[skin]) + line("M-50 -10 Q0 10 60 18", 5, d)
    k = 46 * m
    return s + group(h, f"translate({350 + k * .9:.0f} {560 - k * .45:.0f}) rotate(-26)")


def squeeze(p, m):
    """The kitchen tile, set lower on a square picture."""
    return room(LIME, 780) + shift(grid.squeeze(p, m), 0, 80)


def wave(p, m):
    a = 20 * math.sin(2 * math.pi * p)
    s = room(MINT, 1000)
    for k in (-1, 1):
        for r in (300, 370):
            s += line(f"M{480 + k * r * .82:.0f} {420 - r * .5:.0f} Q{480 + k * r * 1.02:.0f} {420 - r * .1:.0f} {480 + k * r * .92:.0f} {420 + r * .3:.0f}", 18, "#FFFFFF")
    return s + group(palm(WHEAT, RED, bangles=True), f"rotate({a:.1f} 480 900) translate(480 440) scale(1.22)")


def ground(c, c2, p, way):
    """Marks on the floor that slide past, so the person really moves along."""
    s = ""
    for k in range(-1, 5):
        x = k * 260 + way * 260 * p
        s += line(f"M{x:.0f} 872 L{x + 120:.0f} 872", 16, c2)
    return room(c, 812) + s


def push(p, m):
    man = Person(WHEAT, NAVY, "turban", WHITE, STONE, extra="black beard", sleeve="short", shoe="#8A5636", size=.98, arms=1.05)
    man.hair = ORANGE
    a = 30 * math.sin(2 * math.pi * p)
    q = dict(x=280, y=530, lean=26, head=-14, ua=74, la=86, ua2=80, la2=84, th=14 + a, sh=-24 + a * .5, th2=14 - a, sh2=-24 - a * .5, ft=6, ft2=6)
    s = ground(SAGE, "#C1D8AC", p, -1) + oval(490, 832, 400, 20, "#94B47C")
    s += box(604, 400, 330, 424, 12, WOOD[0]) + box(604, 400, 330, 46, 12, "#DDA868") + box(740, 400, 58, 424, 0, WOOD[1], 'fill-opacity=".5"')
    return s + man.draw(q)


def pull(p, m):
    woman = Person(BROWN, BLACK, "braid", PURPLE, YELLOW, extra="earring", sleeve="short", hem=.55, shoe="#5C3420", size=.98, arms=1.05)
    a = 26 * math.sin(2 * math.pi * p)
    q = dict(x=280, y=536, lean=-20, head=20, ua=62, la=84, ua2=76, la2=80, th=26 + a, sh=6 + a * .4, th2=26 - a, sh2=6 - a * .4, ft=-6, ft2=-6)
    body = woman.draw(q)
    hx, hy = woman.at["hand"]
    s = ground(MINT, "#A9D6BC", p, 1) + oval(500, 836, 400, 20, "#76B08E")
    s += line(f"M{hx - 30:.0f} {hy:.0f} L640 640", 16, WHITE[1])
    s += box(620, 560, 310, 200, 14, RED[0]) + box(620, 560, 310, 34, 12, RED[1]) + box(604, 742, 340, 30, 10, STONE[1])
    s += fill("M640 560 C660 500 720 480 770 500 C820 470 890 500 910 560 Z", YELLOW[0]) + oval(720, 540, 32, 26, YELLOW[1]) + oval(820, 530, 32, 26, YELLOW[1])
    for x in (676, 872):
        spin = 360 * p
        s += oval(x, 792, 42, 42, "#33475B") + oval(x, 792, 18, 18, STONE[0]) + group(line("M0 -30 L0 30", 8, STONE[1]), f"translate({x} 792) rotate({-spin:.0f})")
    return s + body


def lift(p, m):
    man = Person(DARK, BLACK, "short", ORANGE, NAVY, extra="moustache", sleeve="short", shoe="#2B1B17", width=1.08)
    low = dict(footx=380, footy=812, lean=46, head=-14, ua=26, la=44, th=98, sh=-26)
    up = dict(footx=400, footy=812, lean=-4, ua=34, la=92, th=2, sh=0)
    q = pose_at(p, (0, low), (.12, low), (.52, up), (.78, up), (1, low))
    man.joints(q)
    hx, hy = man.at["hand"]
    crate = box(hx - 40, hy - 100, 270, 150, 10, WOOD[0]) + line(f"M{hx - 30:.0f} {hy - 48:.0f} L{hx + 220:.0f} {hy - 48:.0f} M{hx - 30:.0f} {hy + 2:.0f} L{hx + 220:.0f} {hy + 2:.0f}", 9, WOOD[1])
    fruit = "".join(oval(hx + x, hy - 104, 42, 36, YELLOW[k % 2]) for k, x in enumerate((8, 66, 124, 182)))
    return room(SAGE, 800) + oval(490, 846, 250, 20, "#94B47C") + man.draw(q, between=fruit + crate)


def drop(p, m):
    skin = FAIR
    c, d = skin
    o = ease((p - .14) / .12) if p < .8 else 1 - ease((p - .84) / .14)
    s = room(LEAF, 740)
    fall = max(0, p - .2) / .32
    y = 440 + 360 * min(1, fall) ** 2
    if fall < 1:
        s += oval(430, 822, 60 + 40 * fall, 14, "#6BA876")
        egg = oval(430, y, 56, 72, "#FFFFFF") + oval(414, y - 24, 14, 20, WHITE[0])
    else:
        egg = fill("M270 822 C280 780 360 790 390 776 C440 752 500 782 560 786 C620 800 610 850 540 852 C470 872 400 860 340 856 C290 856 262 846 270 822 Z", "#FFFFFF")
        egg += oval(436, 812, 62, 32, YELLOW[0]) + oval(420, 802, 18, 8, "#FFFFFF")
        egg += fill("M250 800 L276 746 L302 772 L326 742 L344 794 C320 820 270 822 250 800 Z", WHITE[0]) + fill("M560 796 L584 744 L604 770 L632 748 L640 800 C620 822 580 820 560 796 Z", WHITE[0])
    h = forearm(1000, -40, 660, 200, c, RED)
    back = finger(((520, 230), between((380, 280), (330, 240), o), between((374, 420), (270, 380), o)), 48, c, NAIL[skin])
    h2 = fill("M690 110 C600 80 490 130 470 210 C466 280 540 320 610 300 C680 280 730 210 716 150 Z", c)
    for a, b, t, w in (((640, 270), (560, 380), (470, 470), 0), ((600, 280), (520, 380), (444, 480), 1), ((558, 278), (490, 370), (420, 470), 2)):
        far = (t[0] + 110 - 50 * w, t[1] - 20 + 6 * w)
        e = between(t, far, o)
        h2 += finger((a, ((a[0] + e[0]) / 2 + 20, (a[1] + e[1]) / 2 + 10), e), 46, c, NAIL[skin])
    return s + back + egg + h + h2


def hold(p, m):
    skin = BROWN
    c, d = skin
    s = room(LIME, 1000)
    f = 8 * math.sin(2 * math.pi * p)
    s += oval(480, 300, 190 + 14 * m, 190 + 14 * m, "#F3F3C4")
    flame = fill(f"M480 {150 - 16 * m:.0f} C{520 + f:.0f} 230 552 280 540 330 C530 376 430 376 420 330 C408 280 {446 + f:.0f} 230 480 {150 - 16 * m:.0f} Z", YELLOW[0])
    flame += fill(f"M480 {240 - 10 * m:.0f} C500 280 516 306 508 334 C500 356 460 356 452 334 C444 306 462 280 480 {240 - 10 * m:.0f} Z", RED[0])
    lamp = fill("M300 366 C320 470 400 520 480 520 C560 520 640 470 660 366 C600 400 360 400 300 366 Z", "#C8763A") + oval(480, 370, 180, 34, "#A9692F") + oval(480, 374, 150, 22, YELLOW[1])
    lamp += line("M480 372 L480 334", 14, WHITE[0])
    hands = ""
    for k in (-1, 1):
        X = lambda v: 480 + k * v
        hands += line(f"M{X(430)} 980 L{X(210)} 640", 112, c) + line(f"M{X(500)} 1080 L{X(330)} 820", 156, GREEN[0], 'style="stroke-linecap:butt"') + line(f"M{X(392)} 776 L{X(266)} 862", 20, GREEN[1])
        hands += fill(f"M{X(268)} 470 C{X(300)} 560 {X(280)} 680 {X(190)} 700 C{X(100)} 716 {X(20)} 660 {X(6)} 600 L{X(120)} 470 Z", c)
        hands += line(f"M{X(236)} 590 C{X(262)} 500 {X(250)} 430 {X(212)} 372", 46, c) + oval(X(210), 370, 12, 15, NAIL[skin])
        for j, (a, b, e, g) in enumerate(((190, 520, 0, 504), (196, 566, 0, 552), (190, 612, 0, 600), (176, 656, 14, 644))):
            hands += line(f"M{X(a)} {b} L{X(e)} {g}", 47, c)
        for a, b, e, g in ((150, 540, 10, 524), (152, 586, 8, 572), (146, 632, 14, 619)):
            hands += line(f"M{X(a)} {b} L{X(e)} {g}", 5, d)
    return s + shift(flame + lamp + hands, 0, 40 - 18 * m)


def shake_hands(p, m):
    a, b = FAIR, DARK
    s = room(MINT, 1000)
    dy = 44 * math.sin(2 * math.pi * p)
    r = line("M1020 560 L600 480", 116, b[0]) + line("M1040 566 L800 520", 164, NAVY[0], 'style="stroke-linecap:butt"') + line("M786 600 L816 436", 22, NAVY[1])
    r += fill("M640 408 C560 380 440 410 400 470 C390 540 440 590 520 590 C600 596 660 570 670 530 Z", b[0])
    l = line("M-60 560 L360 480", 116, a[0]) + line("M-80 566 L160 520", 164, WHITE[0], 'style="stroke-linecap:butt"') + line("M174 600 L144 436", 22, WHITE[1])
    l += fill("M320 410 C400 376 500 400 540 440 L560 520 C500 590 380 590 300 540 Z", a[0])
    for x0, y0, x1, y1 in ((490, 440, 640, 494), (476, 484, 626, 540), (456, 526, 596, 582), (430, 560, 556, 616)):
        l += line(f"M{x0} {y0} L{x1} {y1}", 47, a[0]) + oval(x1 + 2, y1, 12, 11, NAIL[a])
    for x0, y0, x1, y1 in ((490, 464, 622, 514), (474, 508, 602, 558), (450, 546, 566, 596)):
        l += line(f"M{x0} {y0} L{x1} {y1}", 5, a[1])
    l += line("M380 410 C440 360 500 350 560 372", 48, a[0]) + oval(566, 374, 13, 11, NAIL[a])
    thumb = line("M640 420 C590 396 520 392 462 414", 46, b[0]) + oval(456, 416, 12, 11, NAIL[b])
    return s + shift(r + l + thumb, 0, dy)


ALL = (0, 84, 960)
TILES = [
    ("grab", grab, (60, 140, 860), 2 / 3, .46), ("pinch", pinch, (120, 180, 840), 1, .5), ("clap", clap, ALL, 4 / 3, .5),
    ("point", point, ALL, 2 / 3, .5), ("squeeze", squeeze, ALL, 2 / 3, 0), ("wave", wave, ALL, 1, .1),
    ("push", push, ALL, 2 / 3, .25), ("pull", pull, ALL, 2 / 3, .25), ("lift", lift, ALL, 1 / 3, .4),
    ("drop", drop, ALL, 1 / 3, .4), ("hold", hold, (110, 130, 740), 1, .1), ("shake hands", shake_hands, (100, 150, 760), 1, 0),
]

if __name__ == "__main__":
    grid.save_stills("hand", TILES, HERE)
