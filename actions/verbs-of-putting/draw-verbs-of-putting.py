#!/usr/bin/env python3
"""Draws the twenty "Verbs of putting" and saves each as a 960 x 960 WebP with no words.

The same pair of hands in the same yellow sleeves in every tile, so what changes is only how and where the thing is put: loosely or with care, flat,
in a heap or in a tower, round, over, into, behind.
Run: python3 draw-verbs-of-putting.py        the grid GIF: python3 ../build-grid-gif.py verbs-of-putting
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "Verbs of putting"
COLS = 4
COLOURS = 80

A, B, C, D, E = (SKY, "#A3C6DC"), (MINT, "#9CCBA6"), (CREAM, "#E3C98F"), (LILAC, "#BFA9D3"), (PINK, "#E3AFA2")
SKIN, SLEEVE = FAIR, YELLOW


def reach(x, y, fx, fy, open_=1.0, n=3):
    """A hand whose finger tips are at x y; the arm comes from fx fy. open_ spreads the fingers."""
    d = math.hypot(x - fx, y - fy) or 1
    u, v = (x - fx) / d, (y - fy) / d
    px, py = -v, u
    P = lambda a, b: (x + u * a + px * b, y + v * a + py * b)                 # noqa: E731
    far = max(320, d)
    cuff = -max(300, min(far - 40, 330))
    s = poly([P(-far, -56), P(-150, -42), P(-150, 42), P(-far, 56)], SKIN[0]) + poly([P(-far, -80), P(cuff, -64), P(cuff, 64), P(-far, 80)], SLEEVE[0]) + line("M%.0f %.0f L%.0f %.0f" % (*P(cuff, -58), *P(cuff, 58)), 18, SLEEVE[1])
    mx, my = P(-112, 0)
    s += at(oval(0, 0, 66, 58, SKIN[0]), mx, my, 1, math.degrees(math.atan2(v, u)))
    tips = []
    for j in range(n):
        b = (j - (n - 1) / 2) * 34
        tips.append((P(-96, b), P(-12 * abs(j - (n - 1) / 2), b * (.8 + .4 * open_))))
    for (a, b) in tips:
        s += line(f"M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}", 38, SKIN[0]) + oval(b[0], b[1], 9, 9, NAIL[SKIN])
    for (a, b), (c, e) in zip(tips, tips[1:]):                                # soft creases between the fingers
        s += line(f"M{(a[0] + c[0]) / 2:.0f} {(a[1] + c[1]) / 2:.0f} L{(b[0] + e[0]) / 2 - u * 26:.0f} {(b[1] + e[1]) / 2 - v * 26:.0f}", 5, SKIN[1])
    return s


def pinch(x, y, fx, fy):
    """The same hand closed on the edge of something at x y."""
    return reach(x, y, fx, fy, -.6, 3)


def there(p, a, b, c, d):
    """0, up to 1 between a and b, back between c and d."""
    return go(p, a, b) - go(p, c, d)


def put(p, m):
    t, off = there(p, .08, .36, .94, 1), there(p, .44, .62, .84, .94)
    s = room(A, 1000) + table(700)
    y = 480 + 220 * t
    s += box(150, 660, 200, 40, 6, GREEN[0]) + box(170, 624, 180, 38, 6, RED[0])
    s += cup(580, y, 1.25, NAVY, False)
    return s + pinch(700 + 160 * off, y - 130 - 160 * off, 1080, y - 420 - 160 * off)


def place(p, m):
    """Slowly, with both hands, exactly in the middle: the last piece on the top of the cake."""
    t, off = there(p, .06, .5, .94, 1), there(p, .56, .72, .86, .94)
    s = room(E, 1000) + table(760) + cake(480, 756, 1.35)
    y = 300 + 190 * t
    s += line("M480 120 L480 480", 8, E[1], 'stroke-dasharray="4 22"')
    f = fill("M0 60 C-50 30 -56 -20 -30 -40 C-14 -50 14 -50 30 -40 C56 -20 50 30 0 60 Z", RED[0]) + fill("M-34 -40 L0 -30 L34 -40 L16 -62 L0 -50 L-16 -62 Z", GREEN[0]) + "".join(oval(a, b, 4, 6, "#F8CF7A") for a, b in ((-20, -14), (0, 0), (20, -14), (-10, 22), (12, 22)))
    s += at(f, 480, y, 1.35)
    for g in (-1, 1):
        s += reach(480 + g * (64 + 130 * off), y - 60 * off, 480 + g * 560, y - 330 - 60 * off, -.6, 2)
    return s


def lay(p, m):
    """Bricks in rows: one more is laid flat in its bed."""
    t, off = there(p, .06, .38, .94, 1), there(p, .5, .66, .86, .94)
    s = room(B, 830)
    br = lambda x, y, c="#C97B5A": box(x, y, 230, 96, 8, c) + box(x, y + 70, 230, 26, 8, "#B0623F")      # noqa: E731
    s += box(20, 520, 380, 330, 0, "#D8D2C6") + box(0, 618, 960, 240, 0, "#D8D2C6")
    for r, y in enumerate((734, 628)):
        s += "".join(br(-90 + 246 * k + (123 if r else 0), y, ("#C97B5A", "#BD6D4C")[(k + r) % 2]) for k in range(5))
    s += "".join(br(-90 + 246 * k, 522, ("#C97B5A", "#BD6D4C")[k % 2]) for k in range(2))
    x, y, a = 402 + 60 * (1 - t), 522 - 240 * (1 - t), 14 * (1 - t)
    s += at(box(-115, -48, 230, 96, 8, "#D98A66") + box(-115, 22, 230, 26, 8, "#BD6D4C"), x + 115, y + 48, 1, a)
    return s + pinch(x + 130 + 120 * off, y - 14 - 140 * off, 1000 + 100 * off, y - 420 - 100 * off)


def set_(p, m):
    """The table is set: fork, then knife, then spoon, each in its place."""
    s = box(0, 0, 960, 960, 0, "#8FB9C9") + "".join(box(0, 90 + 160 * k, 960, 10, 0, "#A6CAD7") for k in range(6)) + oval(444, 500, 236, 236, PALE) + oval(444, 500, 160, 160, "#EDE6D8")
    fork = box(-14, -30, 28, 250, 12, STEEL) + box(-44, -150, 88, 60, 20, STEEL) + "".join(box(x, -220, 16, 120, 8, STEEL) for x in (-44, -8, 28)) + box(-12, -100, 24, 90, 0, STEEL)
    knife = box(-16, 20, 32, 200, 12, SLATE) + fill("M-16 30 L-16 -200 Q30 -190 26 -80 L22 30 Z", STEEL)
    spoon_ = box(-13, -40, 26, 260, 12, STEEL) + oval(0, -140, 48, 80, STEEL) + oval(-4, -144, 30, 58, STEEL3)
    rows = ((fork, 124, .02), (knife, 760, .3), (spoon_, 866, .58))
    for th, x, a in rows:
        t = go(p, a, a + .18) if p < .95 else 1 - go(p, .95, 1)
        if t > 0:
            yy = 500 + 380 * (1 - t)
            s += at(th, x, yy, 1.05)
            if a + .02 < p < a + .27:
                off = go(p, a + .2, a + .27)
                s += reach(x + 10, yy + 150 + 200 * off, x + (120 if x > 480 else -60), 1300, -.5, 3)
    return s


def hang(p, m):
    t, off = there(p, .08, .42, .94, 1), there(p, .52, .68, .86, .94)
    s = room(D, 1000) + line("M480 200 L480 216", 20, INK) + oval(480, 200, 13, 13, INK)
    y = 520 - 130 * t
    a = 7 * math.sin(6 * math.pi * part(p, .5, .8)) * (1 - part(p, .5, .8))
    pic = line("M-110 -150 L0 -186 L110 -150", 9, INK) + box(-200, -150, 400, 330, 10, WOOD[1]) + box(-166, -116, 332, 262, 2, "#BFE0EE") + fill("M-166 146 L-166 60 L-60 -50 L30 60 L90 10 L166 80 L166 146 Z", GREEN[0]) + oval(90, -60, 34, 34, YELLOW[0])
    s += turn(at(pic, 480, y), a, 480, 210)
    for g in (-1, 1):
        s += reach(480 + g * (196 + 200 * off), y + 120 + 160 * off, 480 + g * 420, 1240, -.4, 3)
    return s


def stick(p, m):
    """A note is pressed on the door of the fridge, and it stays there when the hand has gone."""
    t, off = there(p, .08, .32, .94, 1), there(p, .56, .72, .84, .94)
    s = box(0, 0, 960, 960, 0, C[0]) + box(130, -40, 700, 1040, 40, PALE) + box(130, 560, 700, 10, 0, STONE[0]) + box(740, 250, 26, 200, 12, STEEL2) + box(740, 640, 26, 240, 12, STEEL2)
    s += at(box(-60, -60, 120, 120, 4, "#A9D3AC") + line("M-36 -20 L36 -20 M-36 14 L16 14", 8, GREEN[1]), 270, 220, 1, -6)
    x, y = 430 + 170 * (1 - t), 360 + 130 * (1 - t)
    s += at(box(-120, -120, 240, 240, 4, "#F7D64A") + fill("M120 120 L60 120 L120 60 Z", YELLOW[1]) + heart(0, 10, 2.0) + box(-60, -140, 120, 40, 4, "#E9D9B0", 'fill-opacity=".9"'), x, y, 1, 4 + 10 * (1 - t))
    push = 1 if .34 < p < .54 else 0
    s += reach(x + 20 + 220 * off, y - 60 + 60 * off + 10 * push * abs(sin(p, 12)), 1080, 900, 0, 3)
    return s


def insert(p, m):
    """The card goes into the slot of the machine."""
    t = there(p, .1, .46, .88, .98)
    s = box(0, 0, 960, 960, 0, "#5B8DBD") + box(90, 60, 420, 330, 24, INK) + box(116, 86, 368, 278, 8, "#BFE0EE") + arrow(180, 224, 0, 190, 34, NAVY[0]) + "".join(box(120 + 92 * (k % 3), 470 + 92 * (k // 3), 74, 74, 12, STEEL3) for k in range(9))
    s += box(590, 420, 300, 130, 24, SLATE) + box(620, 470, 240, 26, 13, GREEN[0] if p * 6 % 1 < .5 or t > .9 else "#1F5B38")
    x, y = 740, 800 - 190 * t
    c = box(-105, -150, 210, 330, 18, RED[0]) + box(-70, -150, 44, 330, 0, INK) + box(10, 50, 62, 50, 8, YELLOW[0])
    s += '<clipPath id="ins"><rect x="600" y="484" width="280" height="500"/></clipPath><g clip-path="url(#ins)">' + at(c, x, y, 1.0) + "</g>"
    return s + pinch(x + 20, y + 130, x + 130, 1400)


def pile(p, m):
    """Anyhow, one on the other: the clothes land in a heap."""
    s = room(E, 780) + shadow(460, 850, 330, E[1])
    cs = (NAVY, GREEN, RED, PURPLE, ORANGE, YELLOW)
    spots = ((330, 800, -10), (590, 806, 12), (450, 730, 4), (340, 690, -22), (570, 690, 20), (460, 620, -6))
    cl = lambda c: fill("M-190 30 C-200 -50 -120 -60 -80 -50 C-40 -100 60 -96 90 -50 C150 -70 210 -30 190 40 C120 70 -120 70 -190 30 Z", c[0]) + line("M-120 0 Q-40 -30 20 10 M40 -30 Q100 -30 130 20", 12, c[1])     # noqa: E731
    n = p / .86 * 6 if p < .94 else 6
    for k, (x, y, a) in enumerate(spots):
        u = n - k
        if u <= 0 and p < .94:
            continue
        f = min(1, u / .8)
        s += at(cl(cs[k]), x + 260 * (1 - f), y - 560 * (1 - f * f) if f < 1 else y, 1, a + 90 * (1 - f))
    return s


def stack(p, m):
    """Neatly, one exactly on the other: the boxes become a tower."""
    s = room(A, 790) + shadow(400, 838, 190, A[1])
    cs = (NAVY, YELLOW, RED, GREEN)
    n = p / .84 * 3 if p < .94 else 3 * (1 - (p - .94) / .06)
    H = 160
    bx = lambda c: box(-150, -H, 300, H - 4, 12, c[0]) + box(-150, -H, 300, 36, 12, c[1]) + box(-24, -H, 48, H - 4, 0, c[1])      # noqa: E731
    s += at(bx(cs[0]), 400, 830)
    for k in range(1, 4):
        u = n - (k - 1)
        if u <= 0:
            continue
        f = ease(min(1, u / .7))
        x, y = 400 + 420 * (1 - f), 830 - H * k - 60 * math.sin(math.pi * f)
        s += at(bx(cs[k]), x, y)
        if u < 1 and p < .94:
            off = max(0, (u - .74) / .26)
            s += reach(x + 160 + 200 * off, y - 80 - 40 * off, 1300, y + 160, -.4, 3)
    return s


def spread(p, m):
    """The knife goes to and fro and the butter covers the whole slice."""
    t = part(p, .06, .8) if p < .94 else 1 - part(p, .94, 1)
    s = box(0, 0, 960, 960, 0, B[0]) + oval(440, 560, 400, 330, PALE) + oval(440, 560, 330, 264, "#E9F0EA")
    b = "M200 420 C160 330 260 280 340 310 C420 270 500 270 560 310 C660 290 720 360 680 430 L680 760 Q680 800 640 800 L240 800 Q200 800 200 760 Z"
    s += fill(b, "#C98A3E") + at(fill(b, "#F4DDB0"), 440, 550, .92).replace("scale(0.920 0.920)", "scale(0.92 0.92) translate(-440 -550)")
    x1 = 230 + 420 * t
    s += f'<clipPath id="sp"><path d="{b}" transform="translate(440 550) scale(.86) translate(-440 -550)"/></clipPath><g clip-path="url(#sp)">' + fill(f"M180 280 L{x1:.0f} 280 q40 60 0 120 t0 120 t0 120 t0 180 L180 820 Z", "#F8D34A") + "".join(line(f"M{250 + 80 * k} 340 q-30 200 0 420", 9, "#FBE48C") for k in range(int((x1 - 230) / 80))) + "</g>"
    y = 540 + 150 * sin(p, 5)
    kn = box(-24, 150, 48, 260, 20, RED[0]) + fill("M-22 160 L-22 -170 Q50 -160 44 -20 L30 160 Z", STEEL)
    s += at(kn, x1 + 30, y, 1, -24)
    return s + pinch(x1 + 110, y + 190, 1180, 1160)


def wrap(p, m):
    """The paper comes round the box from the left and from the right, and there is the present."""
    l, r, bow = go(p, .06, .3), go(p, .32, .56), go(p, .6, .72)
    if p > .94:
        l = r = bow = 0
    s = box(0, 0, 960, 960, 0, D[0])
    dots_ = lambda x0, w: "".join(oval(x0 + 40 + 80 * (k % max(1, int(w / 80))), 330 + 90 * (k // max(1, int(w / 80))), 13, 13, YELLOW[0]) for k in range(max(1, int(w / 80)) * 5))      # noqa: E731
    s += box(40 + 260 * l, 270, 880 - 260 * l - 260 * r, 460, 10, "#F1A7A0")
    s += box(290, 290, 380, 420, 8, WOOD[0]) + box(290, 290, 380, 60, 8, WOOD[1])
    if l > .02:
        w = 260 - 520 * l
        s += fill(f"M296 270 L{296 - w * 1.1:.0f} {270 - 50 * math.sin(math.pi * l):.0f} L{296 - w * 1.1:.0f} {730 + 50 * math.sin(math.pi * l):.0f} L296 730 Z", RED[0]) + (dots_(310, 240) if l == 1 else "")
    if r > .02:
        w = 260 - 520 * r
        s += fill(f"M664 270 L{664 + w * 1.1:.0f} {270 - 50 * math.sin(math.pi * r):.0f} L{664 + w * 1.1:.0f} {730 + 50 * math.sin(math.pi * r):.0f} L664 730 Z", RED[0]) + (dots_(420, 240) if r == 1 else "")
    if bow > 0:
        s += box(290, 480, 380, 40, 0, GREEN[0]) + box(460, 270, 40, 460, 0, GREEN[0]) + at(fill("M0 0 C-60 -90 -170 -80 -150 0 C-170 80 -60 90 0 0 Z M0 0 C60 -90 170 -80 150 0 C170 80 60 90 0 0 Z", GREEN[0]) + oval(0, 0, 34, 34, GREEN[1]), 480, 490, bow)
    if 0 < l < 1:
        w = 260 - 520 * l
        s += reach(296 - w * 1.1, 560, -200, 1000, -.4)
    if 0 < r < 1:
        w = 260 - 520 * r
        s += reach(664 + w * 1.1, 560, 1160, 1000, -.4)
    return s


def tie(p, m):
    """The two ends of the lace go over each other, are pulled, and there is the bow."""
    t = go(p, .06, .34)
    bow = go(p, .4, .62)
    if p > .94:
        t = bow = 0
    s = box(0, 0, 960, 960, 0, C[0])
    s += fill("M250 1000 L250 560 C250 330 340 200 480 200 C620 200 710 330 710 560 L710 1000 Z", RED[0]) + fill("M380 1000 L390 560 C400 440 430 400 480 400 C530 400 560 440 570 560 L580 1000 Z", PALE) + fill("M250 640 C250 330 340 200 480 200 C620 200 710 330 710 640 C680 420 600 320 480 320 C360 320 280 420 250 640 Z", RED[1])
    s += "".join(line(f"M350 {700 + 90 * k} L610 {760 + 90 * k} M610 {700 + 90 * k} L350 {760 + 90 * k}", 24, STEEL3) for k in range(3)) + "".join(oval(x, 700 + 90 * k, 16, 16, SLATE) for x in (350, 610) for k in range(3))
    q = 40 * sin(p, 6) if .62 < p < .72 else 0
    lx, rx = 170 + 90 * t - 30 * bow, 790 - 90 * t + 30 * bow
    ly = 470 + 40 * t
    s += line(f"M480 610 Q{420 - 60 * t:.0f} 520 {lx:.0f} {ly:.0f} M480 610 Q{540 + 60 * t:.0f} 520 {rx:.0f} {ly:.0f}", 26, STEEL3) if bow < .5 else ""
    if bow > 0:
        z = bow
        s += at(line("M0 0 C-60 -150 -260 -130 -230 -10 C-210 80 -80 50 0 0 M0 0 C60 -150 260 -130 230 -10 C210 80 80 50 0 0 M0 0 L-120 170 M0 0 L120 170", 26, STEEL3) + oval(0, 0, 38, 34, STEEL2), 480, 600, z)
        lx, rx = 480 - 225 * z - abs(q) * .4, 480 + 225 * z + abs(q) * .4
        ly = 590
    off = there(p, .74, .84, .9, .96) * 200
    return s + pinch(lx - off, ly, -160, 900) + pinch(rx + off, ly, 1120, 900)


def fold(p, m):
    """Half of the towel comes over on to the other half, and then once more."""
    a, b_ = go(p, .06, .36), go(p, .46, .72)
    if p > .94:
        a = b_ = 0
    s = box(0, 0, 960, 960, 0, "#C9A77A") + "".join(line(f"M0 {150 + 180 * k} L960 {150 + 180 * k}", 6, "#B99263") for k in range(5))
    c, d = "#5DA3B8", "#3F8198"
    w = 340
    y0, y1 = 250, 740
    if b_ == 0:
        s += box(480 - w, y0, w, y1 - y0, 10, c) + line(f"M{480 - w + 40} {y0} L{480 - w + 40} {y1}", 20, PALE, BUTT)
        k = math.cos(math.pi * a)
        lift = 70 * math.sin(math.pi * a)
        x = 480 + w * k
        s += fill(f"M480 {y0} L{x:.0f} {y0 - lift:.0f} L{x:.0f} {y1 + lift:.0f} L480 {y1} Z", c if a < .5 else d) + line(f"M{480 + (w - 40) * k:.0f} {y0 - lift * .9:.0f} L{480 + (w - 40) * k:.0f} {y1 + lift * .9:.0f}", 20, PALE, BUTT)
        hx, hy = x, 560
    else:
        mid = 495
        s += box(480 - w, y0, w, mid - y0, 10, d) + line(f"M{480 - w + 40} {y0} L{480 - w + 40} {mid}", 20, PALE, BUTT)
        k = math.cos(math.pi * b_)
        lift = 50 * math.sin(math.pi * b_)
        yy = mid + 245 * k
        s += fill(f"M{480 - w} {mid} L{480 - w - lift:.0f} {yy:.0f} L{480 + lift:.0f} {yy:.0f} L480 {mid} Z", d if b_ < .5 else c) + (line(f"M{520 - w - lift:.0f} {yy:.0f} L{520 - w} {mid}", 20, PALE, BUTT))
        hx, hy = 400, yy
    off = 200 * there(p, .76, .86, .92, .96)
    s += line(f"M480 {y0} L480 {y1}", 5, "#3F8198", 'stroke-dasharray="14 12"') if a < .4 and b_ == 0 else ""
    return s + (pinch(hx + off, hy + off, 1160, 1080))


def bury(p, m):
    """The dog digs, the bone goes into the hole, and the earth goes over it."""
    dig, drop_, cover = part(p, .02, .3), go(p, .32, .46), go(p, .5, .84)
    if p > .95:
        dig = drop_ = cover = 0
    s = room((A[0], "#A97C50"), 620) + box(0, 612, 960, 26, 0, GRASS)
    depth = 200 * dig
    hole = f"M560 612 C570 {612 + depth * 1.1:.0f} 620 {612 + depth * 1.25:.0f} 700 {612 + depth * 1.25:.0f} C780 {612 + depth * 1.25:.0f} 830 {612 + depth * 1.1:.0f} 840 612 Z"
    s += fill(hole, "#6B4526") if depth > 4 else ""
    bone = at(line("M-60 0 L60 0", 34, PALE) + "".join(oval(x, y, 24, 24, PALE) for x in (-66, 66) for y in (-16, 16)), 0, 0, .95, 12)
    if p > .32 and p < .95:
        s += shift(bone, 700 - 60 * (1 - drop_), 420 + 340 * drop_)
    if cover > 0:
        s += f'<clipPath id="bu"><path d="{hole}"/></clipPath><g clip-path="url(#bu)">' + fill(f"M540 {870 - 270 * cover:.0f} Q700 {830 - 270 * cover:.0f} 860 {870 - 270 * cover:.0f} L860 900 L540 900 Z", "#C2915C") + "</g>"
        if cover > .9:
            s += fill("M560 616 Q700 560 840 616 Z", "#C2915C")
    hold = p <= .32 or p > .95
    busy = .02 < p < .3 or .5 < p < .84
    s += dog(330, 616, 1.05, p * 14, .8 if busy else 0, a=10 if p < .5 else 4, item=shift(at(bone, 0, 0, .62), 20, 10) if hold else "", tail=sin(p, 6), head=14 if busy else 0)
    if busy:
        s += "".join(oval((520 - 60 * ((p * 9 + k * .3) % 1) if p < .4 else 560 + 90 * ((p * 9 + k * .3) % 1)), 600 - 130 * math.sin(math.pi * ((p * 9 + k * .3) % 1)), 16, 13, "#C2915C") for k in range(4))
    return s


def hide(p, m):
    """She has a present for him; he comes; behind her back it goes."""
    t = go(p, .26, .42) - go(p, .92, 1)
    come = go(p, .2, .42) - go(p, .9, .98)
    s = room(E, 790)
    b, g = boy(.86, top=NAVY, bottom=STONE), girl(.94, top=YELLOW, bottom=RED)
    x = 1120 - 330 * come
    s += shadow(330, 838, 110, E[1]) + shadow(x, 838, 80, E[1]) + flip(b.draw(two_walk(b, p * 6, x, left=True) if .2 < p < .42 or .9 < p < .98 else still(b, x, left=True)))
    q = still(g, 330)
    hx, hy = 500 - 330 * t, 540 + 90 * math.sin(math.pi * t) + 40 * t
    gift = at(box(-60, -50, 120, 100, 8, GREEN[0]) + box(-12, -50, 24, 100, 0, RED[0]) + box(-60, -14, 120, 22, 0, RED[0]) + fill("M0 -50 C-40 -100 -70 -70 -50 -50 Z M0 -50 C40 -100 70 -70 50 -50 Z", RED[0]), hx, hy, 1.0)
    for n in ("", "2"):
        arm_to(g, q, (hx + (-40 if t < .5 else 40), hy + 20), n)
    body = g.draw(q)
    return s + (gift + body if t > .4 else body + gift)


def post(p, m):
    """The letter goes into the mouth of the red box."""
    t = there(p, .1, .46, .95, 1)
    off = there(p, .5, .66, .9, .98)
    s = room(B, 830) + shadow(330, 846, 230, B[1])
    s += box(140, 190, 380, 640, 30, RED[0]) + fill("M120 210 C120 90 540 90 540 210 Z", RED[1]) + box(120, 196, 420, 40, 12, RED[1]) + box(200, 300, 260, 44, 14, INK) + box(180, 280, 300, 26, 10, RED[1]) + box(210, 430, 240, 200, 8, PALE) + line("M236 470 L424 470 M236 510 L380 510 M236 550 L410 550", 12, STONE[1]) + box(120, 800, 420, 40, 8, RED[1])
    e = box(-150, -96, 300, 192, 8, PALE) + line("M-146 -90 L0 20 L146 -90", 9, STONE[1]) + box(92, 30, 40, 48, 2, GREEN[0])
    x, y = 640 - 310 * min(1, t / .6), 480 - 60 * min(1, t / .6)
    k = max(0, (t - .6) / .4)                                                 # it goes in at the mouth: its lower edge comes up to it
    if t < 1:
        s += at(e, x, 324 + (y - 324) * (1 - k), .84, 0, .84 * (1 - .9 * k))
    return s + reach(x + 130 + 230 * off, (y + 20) - 70 * k + 60 * off, 1240, 760, -.5)


def pack(p, m):
    """Shirt, book, sandals: one after another they go into the suitcase."""
    s = box(0, 0, 960, 960, 0, D[0]) + box(120, 100, 720, 300, 40, RED[1]) + box(150, 130, 660, 250, 24, "#F1A7A0") + box(120, 440, 720, 400, 40, RED[0]) + box(154, 474, 652, 330, 24, "#F9D9D0")
    its = [(at(box(-130, -110, 260, 220, 20, NAVY[0]) + fill("M-50 -110 L0 -50 L50 -110 Z", PALE) + line("M0 -50 L0 110", 7, NAVY[1]), 0, 0), 320, 640), (box(-90, -110, 180, 220, 10, GREEN[0]) + box(-90, -110, 34, 220, 10, GREEN[1]) + box(-30, -70, 90, 54, 4, PALE), 580, 640), (box(-46, -100, 92, 200, 46, YELLOW[0]) + line("M0 -50 L-30 0 M0 -50 L30 0", 16, RED[0]), 740, 640)]
    n = p / .84 * 3 if p < .94 else 0
    for k, (th, x, y) in enumerate(its):
        u = n - k
        if u <= 0:
            continue
        f = ease(min(1, u / .7))
        yy = y + 420 * (1 - f)
        s += at(th, x, yy, 1 + .25 * (1 - f), 14 * (1 - f))
        if u < 1:
            off = max(0, (u - .74) / .26)
            s += reach(x + 30, yy + 70 + 260 * off, x + 160, 1500, -.4)
    return s


def load(p, m):
    """Box after box goes up into the back of the lorry."""
    s = room(A, 790) + box(0, 790, 960, 200, 0, "#B9BFC6")
    s += fill("M700 420 L860 420 C900 430 930 520 940 600 L940 780 L700 780 Z", GREEN[0]) + box(770, 450, 110, 110, 10, "#D7EEF6")
    s += box(230, 230, 480, 520, 10, STONE[1]) + box(262, 262, 420, 460, 4, "#5A646D") + box(230, 740, 720, 40, 0, SLATE) + "".join(oval(x, 800, 62, 62, INK) + oval(x, 800, 28, 28, STEEL) for x in (330, 480, 830))
    spots = ((600, 640), (450, 640), (600, 500))
    n = p / .88 * 3 if p < .95 else 0
    for k, (x, y) in enumerate(spots):
        u = n - k
        if u <= 0:
            continue
        f = ease(min(1, u / .72))
        xx, yy = -60 + (x + 60) * f, 700 + (y - 700) * f - 70 * math.sin(math.pi * f)
        s += at(box(-68, -66, 136, 132, 8, WOOD[0]) + box(-14, -66, 28, 132, 0, "#F0D9B0") + box(-68, -66, 136, 26, 8, WOOD[1]), xx, yy, 1.0)
        if u < 1:
            off = max(0, (u - .74) / .26)
            s += reach(xx - 40 - 260 * off, yy + 40, -400, 760, -.4)
    return s


def plant(p, m):
    """The young tree goes into the hole, and the earth is pressed round it."""
    t = there(p, .06, .36, .95, 1)
    pat = .5 < p < .84
    s = room((B[0], "#A97C50"), 600) + box(0, 592, 960, 24, 0, GRASS)
    s += fill("M330 592 C340 760 400 800 480 800 C560 800 620 760 630 592 Z", "#6B4526")
    y = 640 - 200 * (1 - t)
    tr = line("M0 0 L0 -330", 22, WOOD[1]) + "".join(at(fill("M0 0 C40 -50 110 -50 150 0 C110 40 40 40 0 0 Z", GREEN[k % 2]), 0, -120 - 56 * k, .9, a) for k, a in enumerate((-30, 210, -40, 220))) + at(fill("M0 0 C40 -50 110 -50 150 0 C110 40 40 40 0 0 Z", GREEN[0]), 0, -320, .8, -90) + fill("M-80 0 L80 0 C90 90 40 130 0 130 C-40 130 -90 90 -80 0 Z", "#8A5226") + line("M-40 100 l-20 50 M0 120 l0 46 M40 100 l20 50", 8, "#C2915C")
    s += at(tr, 480, y)
    c = go(p, .4, .6) if p < .95 else 0
    if c > 0:
        s += '<clipPath id="pl"><path d="M330 592 C340 760 400 800 480 800 C560 800 620 760 630 592 Z"/></clipPath><g clip-path="url(#pl)">' + box(300, 810 - 214 * c, 380, 240, 0, "#C2915C") + "</g>" + (fill("M340 600 Q480 550 620 600 Z", "#C2915C") if c > .9 else "") + line(f"M480 {y - 10:.0f} L480 {y - 120:.0f}", 22, WOOD[1])
    if p < .42 or p > .95:
        s += pinch(500, y - 60, 1160, y - 330)
    elif pat:
        k = 20 * abs(sin(p, 9))
        s += reach(600, 580 - k, 1160, 360 - k, 0) + reach(360, 580 - (20 - k), -200, 360, 0)
    return s


def lean(p, m):
    """The ladder is not fixed and not laid down: it is put against the wall, at a slant."""
    t = there(p, .08, .46, .94, 1)
    a = 4 + 18 * t
    s = box(0, 0, 960, 960, 0, C[0]) + box(660, 0, 300, 960, 0, "#C97B5A") + "".join(line(f"M660 {60 + 80 * r} L960 {60 + 80 * r}", 6, "#A85F41") + "".join(line(f"M{700 + 120 * k + 60 * (r % 2)} {60 + 80 * r} l0 80", 6, "#A85F41") for k in range(3)) for r in range(11)) + box(0, 830, 960, 140, 0, C[1])
    l = line("M-52 0 L-52 -700 M52 0 L52 -700", 26, WOOD[1]) + "".join(line(f"M-52 {-70 - 96 * k} L52 {-70 - 96 * k}", 20, WOOD[0]) for k in range(7))
    s += at(l, 370 , 836, 1.0, a)
    rad = math.radians(a)
    hx, hy = 370 + 330 * math.sin(rad) - 52, 836 - 330 * math.cos(rad)
    off = there(p, .56, .72, .84, .94) * 230
    s += reach(hx - off, hy, -300, hy + 330, -.3)
    if t == 1:
        s += "".join(line(f"M{640 - 10 * k} {110 + 40 * k} l-46 {-20 + 30 * k}", 10, SLATE) for k in range(2)) if p < .56 else ""
    return s


TILES = [
    ("put", put, ALL, 1 / 3, .3), ("place", place, ALL, 1 / 3, .36), ("lay", lay, ALL, 1 / 3, .26), ("set", set_, ALL, 1 / 3, .46),
    ("hang", hang, ALL, 1 / 3, .44), ("stick", stick, ALL, 1 / 3, .42), ("lean", lean, ALL, 1 / 3, .5), ("insert", insert, ALL, 1 / 3, .34),
    ("stack", stack, ALL, 1 / 3, .7), ("pile", pile, ALL, 1 / 3, .74), ("spread", spread, ALL, 1 / 3, .5), ("fold", fold, ALL, 1 / 3, .3),
    ("wrap", wrap, ALL, 1 / 3, .46), ("tie", tie, ALL, 1 / 3, .66), ("pack", pack, ALL, 1 / 3, .5), ("load", load, ALL, 1 / 3, .46),
    ("plant", plant, ALL, 1 / 3, .24), ("bury", bury, ALL, 1 / 3, .56), ("hide", hide, ALL, 1 / 3, .6), ("post", post, ALL, 1 / 3, .2),
]

if __name__ == "__main__":
    save("verbs-of-putting", TILES)
