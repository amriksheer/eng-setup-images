#!/usr/bin/env python3
"""Draws the twenty "Hand actions" and saves each as a 960 x 960 WebP with no words.

Twelve are the tiles of ../hand/, drawn by its own functions; eight are new.
Run: python3 draw-hand-actions.py        the grid GIF: python3 ../build-grid-gif.py hand-actions
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

old = load("draw_hand", "hand", "draw-hand.py")
LIME, MINT, SAGE, LEAF, NAIL = old.LIME, old.MINT, old.SAGE, old.LEAF, old.NAIL
finger, forearm, between = old.finger, old.forearm, old.between

TITLE = "Hand actions"
COLS = 4
COLOURS = 72


def fist_right(skin, cloth, index=0):
    """A fist that points right, wrist on the left, middle on 0 0; index is how far the first finger sticks out."""
    c, d = skin
    h = line("M-700 40 L-60 20", 116, c) + line("M-760 44 L-300 30", 164, cloth[0], 'style="stroke-linecap:butt"') + line("M-300 -56 L-294 116", 22, cloth[1])
    h += fill("M-120 -56 C-60 -92 60 -90 100 -58 L110 60 C90 116 -40 130 -100 84 Z", c)
    if index:
        h += line(f"M60 -54 L{120 + index} -58", 52, c) + oval(130 + index, -58, 14, 13, NAIL[skin])
    else:
        h += line("M20 -52 L112 -52", 50, c)
    for y, x in ((-4, 128), (44, 122), (88, 102)):
        h += line(f"M20 {y} L{x} {y}", 48, c)
    h += line("M40 -26 L142 -26", 5, d) + line("M34 21 L138 21", 5, d) + line("M30 67 L122 67", 5, d)
    return h + line("M-70 -30 Q0 -4 70 6", 46, c) + oval(76, 8, 13, 12, NAIL[skin])


def knock(p, m):
    q = (p * 2) % 1 if p < .75 else 0                                        # knock, knock, wait
    hit = 1 - abs(2 * q - 1) if p < .75 else 0
    s = room(MINT, 1000) + box(560, 0, 400, 960, 0, WOOD[0]) + box(560, 0, 34, 960, 0, WOOD[1])
    s += box(660, 120, 230, 300, 14, WOOD[1]) + box(676, 136, 198, 268, 8, "#DDA868") + box(660, 520, 230, 330, 14, WOOD[1]) + box(676, 536, 198, 298, 8, "#DDA868")
    s += oval(628, 640, 26, 26, YELLOW[0])
    x = 330 + 92 * ease(hit)
    if hit > .7:
        for a, b, e, f in ((600, 300, 660, 240), (622, 360, 700, 330), (566, 262, 584, 190), (622, 520, 690, 560)):
            s += line(f"M{a} {b} L{e} {f}", 22, PALE)
    return s + at(fist_right(BROWN, RED), x, 420, 1.15, 4 - 10 * (1 - hit))


def press(p, m):
    push = ease(m)
    s = room(LEAF, 1000)
    s += box(210, 170, 300, 400, 34, PALE) + box(232, 192, 256, 356, 24, WHITE[0]) + oval(360, 370, 92, 92, WHITE[1])
    r = 70 - 8 * push
    s += oval(360, 370 + 10 * (1 - push), 70, 70, RED[1]) + oval(360, 370 - 6 * (1 - push), r, r, RED[0])
    if push > .75:
        for k in (-1, 1):
            for g in (0, 1):
                s += line(f"M{360 + k * (190 + 60 * g)} {290 - 20 * g} Q{360 + k * (214 + 66 * g)} 370 {360 + k * (190 + 60 * g)} {450 + 20 * g}", 18, PALE)
    return s + at(group(fist_right(WHEAT, NAVY, 150), "scale(-1 1)"), 640 + 60 * (1 - push), 560 + 66 * (1 - push), 1.0, 38)


def person_ball(x, y, a=0, r=42):
    return at(oval(0, 0, r, r, RED[0]) + line(f"M-8 {-r + 4} Q8 0 -8 {r - 4}", 6, PALE), x, y, 1, a)


def throw(p, m):
    boy = Person(WHEAT, BLACK, "short", YELLOW, NAVY, sleeve="short", shoe="#2B1B17", size=1.0, big_head=1.12, arms=1.05)
    back = dict(lean=-16, ua=-110, la=-190, ua2=80, la2=90, th=34, sh=10, th2=-10, sh2=-22, head=6)
    over = dict(lean=8, ua=-195, la=-190, ua2=40, la2=60, th=30, sh=14, th2=-22, sh2=-40)
    done = dict(lean=24, ua=-300, la=-290, ua2=-20, la2=10, th=30, sh=8, th2=-30, sh2=-54, ft2=30)
    q = pose_at(p, (0, back), (.22, back), (.36, over), (.46, done), (.78, done), (1, back))
    s = room(SAGE, 800) + shadow(330, 836, 190, "#94B47C")
    body = boy.draw(stand(boy, q, 806, 320))
    hx, hy = boy.at["hand"]
    if p < .4 or p > .9:
        return s + body + person_ball(hx, hy)
    t = (p - .4) / .3
    x, y = 480 + 560 * t, 250 - 60 * math.sin(math.pi * min(1, t)) + 80 * t * t
    trail = "".join(oval(x - 74 * k, y + 5 * k, 15 - 3 * k, 15 - 3 * k, PALE) for k in (1, 2, 3)) if t < 1.4 else ""
    return s + body + trail + person_ball(x, y, 400 * t)


def catch(p, m):
    girl = Person(DARK, BLACK, "braid", PURPLE, WHITE, sleeve="short", hem=.5, extra="earring", shoe="#2B1B17", size=1.0, big_head=1.1, arms=1.0)
    ready = dict(lean=8, ua=58, la=100, ua2=74, la2=112, th=26, sh=-14, th2=-8, sh2=-22, head=-4)
    got = dict(lean=-6, ua=26, la=92, ua2=34, la2=96, th=26, sh=-10, th2=-12, sh2=-18, head=8)
    q = pose_at(p, (0, ready), (.42, ready), (.52, got), (.82, got), (1, ready))
    s = room(MINT, 800) + shadow(310, 836, 180, "#76B08E")
    body = girl.draw(stand(girl, q, 806, 300))
    hx, hy = girl.at["hand"][0] + 40, girl.at["hand"][1] - 26
    if p < .46:
        t = p / .46
        x, y = 1010 + (hx - 1010) * t, 60 + (hy - 60) * t - 190 * t * (1 - t)
        s += "".join(oval(x + 70 * k, y - (18 + 22 * t) * k, 15 - 3 * k, 15 - 3 * k, PALE) for k in (1, 2, 3))
        return s + body + person_ball(x, y, -300 * t)
    return s + body + (person_ball(hx, hy) if p < .93 else "")


def pinch_hand(skin, cloth):
    """A hand that comes from the lower left and holds the edge of something on 0 0 between thumb and fingers."""
    c, d = skin
    s = line("M-420 430 L-130 90", 112, c) + line("M-470 490 L-270 254", 160, cloth[0], 'style="stroke-linecap:butt"') + line("M-336 196 L-204 310", 22, cloth[1])
    s += fill("M-200 40 C-190 -50 -110 -96 -50 -80 L-20 70 C-60 140 -150 150 -200 40 Z", c)
    for a, b, e, f in ((-90, 62, 22, 84), (-86, 30, 36, 44), (-84, -8, 34, 0)):
        s += line(f"M{a} {b} L{e} {f}", 46, c)
    s += line("M-70 44 L30 64", 5, d) + line("M-70 10 L34 22", 5, d)
    return s, line("M-110 -56 Q-40 -96 34 -52", 48, c) + oval(40, -48, 13, 12, NAIL[skin])


def tear(p, m):
    t = 0 if p < .1 else ease((p - .1) / .5) if p < .8 else 1 - ease((p - .8) / .2)
    s = room(LIME, 1000)
    edge = [(0, -300), (18, -240), (-16, -180), (16, -120), (-14, -60), (18, 0), (-16, 60), (14, 120), (-12, 180), (10, 250)]
    for k in (-1, 1):
        a = k * 18 * t
        zig = [(x + k * 1, y) for x, y in edge]
        half = poly(zig + [(k * 250, 250), (k * 250, -300)], PALE)
        half += "".join(line(f"M{k * 60} {y} L{k * 200} {y}", 12, STONE[0]) for y in range(-220, 220, 70))
        back, thumb = pinch_hand(FAIR, ORANGE)
        hold = at(back + thumb, -206, -130, 1.0)
        half += hold if k == -1 else group(hold, "scale(-1 1)")
        s += group(half, f"translate({480 + k * 70 * t:.1f} {500 + 14 * t:.1f}) rotate({a:.1f} 0 250)")
    return s


def wring(p, m):
    w = ease(m)
    s = room(SAGE, 1000)
    s += fill("M250 742 L710 742 L680 960 L280 960 Z", NAVY[0]) + box(232, 724, 496, 40, 18, "#5B8DBD")
    for k in range(6):
        t = (p * 2 + k / 6) % 1
        x = 400 + 32 * ((k * 5) % 6)
        y = 480 + 260 * t * t
        if w > .25:
            s += fill(f"M{x} {y - 34:.0f} C{x + 20} {y - 4:.0f} {x + 18} {y + 16:.0f} {x} {y + 16:.0f} C{x - 18} {y + 16:.0f} {x - 20} {y - 4:.0f} {x} {y - 34:.0f} Z", "#5FA9DC")
    thin = 66 - 16 * w
    cloth = fill(f"M80 {400 - 70} L250 {400 - thin * .7:.0f} C400 {400 - thin:.0f} 560 {400 - thin:.0f} 710 {400 - thin * .7:.0f} L880 {400 - 70} L900 480 L880 540 "
                 f"L710 {400 + thin * .7:.0f} C560 {400 + thin:.0f} 400 {400 + thin:.0f} 250 {400 + thin * .7:.0f} L80 540 L60 470 Z", RED[0])
    for k in range(5):
        x = 330 + 74 * k
        cloth += line(f"M{x - 34 * w - 10:.0f} {400 + thin - 12:.0f} Q{x} 400 {x + 34 * w + 10:.0f} {400 - thin + 12:.0f}", 13, RED[1])
    s += cloth
    s += at(grid.fist(*BROWN, NAIL[BROWN], YELLOW[0], YELLOW[1]), 230, 400, 1.1, 18 + 20 * w)
    return s + at(group(grid.fist(*BROWN, NAIL[BROWN], YELLOW[0], YELLOW[1]), "scale(-1 1)"), 730, 400, 1.1, -18 - 20 * w)


def pick(p, m):
    skin = WHEAT
    c, d = skin
    close = ease((p - .1) / .16) if p < .85 else 1 - ease((p - .88) / .12)
    down = ease((p - .34) / .3) if p < .8 else 1
    s = room(LEAF, 1000)
    bend = 26 * min(1, max(0, (p - .3) / .08)) * (1 if p < .42 else max(0, 1 - (p - .42) / .1))
    s += line("M-20 60 C200 40 420 60 700 130", 40, WOOD[1])
    for x, y, a in ((130, 120, 60), (250, 30, -20), (330, 150, 80), (600, 60, -30), (690, 190, 50), (500, 20, -10)):
        s += at(fill("M0 0 C40 -50 120 -50 170 0 C120 44 40 44 0 0 Z", GREEN[0]) + line("M10 0 L150 0", 6, GREEN[1]), x, y, 1, a)
    gone = p > .38
    s += line(f"M440 80 Q444 160 446 {196 + bend:.0f}", 12, GREEN[1])
    if p > .82:                                                               # the next mango is back on the branch
        z = ease((p - .82) / .16)
        s += at(fill("M0 0 C70 -10 112 60 96 140 C80 210 10 236 -44 204 C-104 166 -92 10 0 0 Z", YELLOW[0]) + fill("M60 14 C108 60 104 160 60 200 C96 170 112 60 60 14 Z", ORANGE[0]), 446, 196, z)
        fade = 1
    else:
        fade = 0
    y = bend if not gone else bend + 300 * down
    fruit = fill("M0 0 C70 -10 112 60 96 140 C80 210 10 236 -44 204 C-104 166 -92 10 0 0 Z", YELLOW[0]) + fill("M60 14 C108 60 104 160 60 200 C96 170 112 60 60 14 Z", ORANGE[0])
    fruit += oval(-40, 60, 16, 30, "#FBDC85")
    if fade:
        y = 300 + 420 * ease((p - .8) / .14) if p < .92 else 520 * (1 - ease((p - .92) / .08))
        if p >= .92:
            fruit = ""
    h = forearm(900, 1100, 640, 560, c, GREEN) + fill("M560 430 C600 380 720 400 740 480 C750 560 700 610 640 610 C570 600 540 520 560 430 Z", c)
    back = ""
    for (a, b), o in (((590, 440), (372, 262)), ((580, 480), (352, 316)), ((584, 522), (356, 370))):
        t = between((o[0] + 130, o[1] - 70), o, close)
        back += finger(((a, b), ((a + t[0]) / 2 + 26, (b + t[1]) / 2 + 30), t), 46, c, NAIL[skin])
    thumb = finger(((640, 440), (620, 330), between((640, 250), (536, 300), close)), 48, c, NAIL[skin])
    return s + shift(shift(fruit, 446, 196) + h + back + thumb, 0, y)


def scratch(p, m):
    skin = BROWN
    c, d = skin
    s = room(MINT, 1000)
    a = 5 * sin(p, 2)
    s += at(bust(skin, ORANGE) + big_front(skin, BLACK, "short", eyes=(1, 1), look=(5, -5), brow=5, mouth=lips("flat"), extra="moustache"), 430, 520, 3.1, -5)
    arm = line("M930 1040 L900 560", 150, ORANGE[1], 'style="stroke-linecap:butt"') + line("M905 640 L780 400", 100, c)
    hand = fill("M690 210 C740 150 850 190 870 270 C880 350 820 390 760 370 C700 350 670 280 690 210 Z", c)
    for x, y in ((600, 246), (572, 200), (584, 154), (626, 116)):
        hand += finger(((740, 250 - (246 - y) * .5), ((740 + x) / 2, y - 6), (x, y)), 42, c, NAIL[skin])
    s += arm + group(hand, f"translate({24 * sin(p, 2) - 60:.1f} {14 * sin(p, 2) + 74:.1f}) rotate({a - 8:.1f} 840 330)")
    for x0, y0, x1, y1 in ((400, 150, 380, 100), (470, 140, 474, 88)):
        s += line(f"M{x0} {y0} L{x1} {y1}", 16, PALE)
    return s


TILES = [
    ("grab", old.grab, (60, 140, 860), 2 / 3, .46), ("hold", old.hold, (110, 130, 740), 1, .1), ("drop", old.drop, ALL, 1 / 3, .4), ("pick", pick, ALL, 1 / 3, .3),
    ("push", old.push, ALL, 2 / 3, .25), ("pull", old.pull, ALL, 2 / 3, .25), ("lift", old.lift, ALL, 1 / 3, .4), ("press", press, ALL, 2 / 3, .5),
    ("throw", throw, ALL, 2 / 3, .5), ("catch", catch, ALL, 2 / 3, .3), ("clap", old.clap, ALL, 4 / 3, .5), ("wave", old.wave, ALL, 1, .1),
    ("point", old.point, ALL, 2 / 3, .5), ("knock", knock, ALL, 1, .25), ("pinch", old.pinch, (120, 180, 840), 1, .5), ("squeeze", old.squeeze, ALL, 2 / 3, 0),
    ("wring", wring, ALL, 2 / 3, .5), ("tear", tear, ALL, 1 / 3, .5), ("scratch", scratch, ALL, 1, .1), ("shake hands", old.shake_hands, (100, 150, 760), 1, 0),
]

if __name__ == "__main__":
    save("hand-actions", TILES)
