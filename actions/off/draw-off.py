#!/usr/bin/env python3
"""Draws the "OFF" phrases and saves each as a 960 x 960 WebP with no words.

Only phrases whose meaning still is "off" are here: no longer on a thing (get, fall, take, cut, shake), away from where it was (set, drop, run,
give), kept from it (keep), or no longer running (turn, switch). Four of them undo a tile of ../on: get, put/take, turn and switch.
Left out, because the picture would be only the idea and not the small word: "call off" (cancel), "put off" (later), "tell off" (scold),
"let off" (not punish), "show off", "hold off", "leave off" and "go off" (an alarm rings).
Run: python3 draw-off.py        the grid GIF: python3 ../build-grid-gif.py off
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

on = load("draw_on", "on", "draw-on.py")

TITLE = "OFF"
COLOURS = 80

A, B, C, D = ("#FCD9C4", "#E8A987"), ("#FFE2CF", "#EDB694"), ("#F9CFC4", "#E09C8C"), ("#FBE3C6", "#E3BC8A")
WAY = "#B5382A"


def he(size=.86, **k):
    return boy(size, top=NAVY, bottom=STONE, **k)


def me(size=.86, view="side"):
    return Person(FAIR, BLACK, "braid" if view == "side" else "plaits", YELLOW, RED, view=view, sleeve="short", hem=.5, extra="earring", shoe=INK, size=size, big_head=1.12)


def get_off(q):
    """The bus stands at the stop; she steps down from it and walks away."""
    g = Person(BROWN, BLACK, "braid", YELLOW, NAVY, size=.8, big_head=1.2, shoe="#F4EFE4")
    s = room(A, 800) + box(-90, 176, 560, 590, 46, RED[0]) + box(-90, 640, 560, 40, 0, PALE) + box(-90, 740, 560, 40, 0, RED[1])
    s += box(-20, 256, 130, 180, 16, "#CFE6F2") + oval(30, 786, 88, 88, INK) + oval(30, 786, 40, 40, STONE[0]) + box(170, 236, 218, 560, 12, "#5A2A2A") + box(170, 756, 260, 44, 6, STONE[1]) + box(140, 236, 34, 520, 8, STONE[0]) + box(386, 236, 34, 520, 8, STONE[0])
    s += line("M880 838 L880 330", 18, SLATE) + box(806, 220, 148, 130, 16, NAVY[0]) + bus(880, 312, .19, YELLOW)
    down, off = go(q, .1, .36), part(q, .36, .92)
    x = 280 + 130 * down + 560 * off
    y = 756 + 74 * down
    if q > .97:
        x, y, down, off = 280, 756, 0, 0
    if off:
        pose = two_walk(g, off * 3, x, 830)
    else:
        a = math.sin(math.pi * down)
        pose = stand(g, dict(lean=6 * a, th=5 + 40 * a, sh=-2 - 30 * a, th2=-7 - 6 * a, sh2=-10 - 30 * a, ua=20 * a, la=40 * a), y, x)
    s += g.draw(pose)
    return s + (way("M430 150 L640 150", WAY) + tip(690, 150, 0, WAY) if .1 < q < .97 else "")


def fall_off(q):
    return room(B, 800) + shift(_fall(q), -60, 0)


def _fall(q):
    """The board stops at a stone and he goes on without it."""
    s = fill("M610 810 C610 750 640 730 676 730 C720 730 744 760 744 810 Z", STONE[1])
    b = he(.78)
    ride, fly = part(q, .02, .3), part(q, .3, .52)
    down = q > .52 and q < .97
    x = 100 + 400 * ease(ride) if q < .97 else 100
    bx = x + 10
    s += shadow(bx, 838, 130, B[1])
    skate = lambda x_, a: at(line("M-120 -10 Q-90 14 -60 14 L60 14 Q90 14 120 -10", 22, RED[0]) + oval(-66, 36, 20, 20, INK) + oval(66, 36, 20, 20, INK), x_, 782, 1, a)     # noqa: E731
    s += skate(bx, -16 * math.sin(math.pi * fly))
    if q < .3 or q > .97:
        return s + b.draw(stand(b, dict(lean=12, ua=70, la=80, ua2=-70, la2=-80, th=34, sh=-10, th2=-4, sh2=-30), 780, x))
    if not down:
        t = fly
        px, py = 500 + 300 * t, 560 - 520 * t * (1 - t) + 130 * t
        s += way(f"M520 420 Q640 250 {px:.0f} {py - 40:.0f}", WAY)
        return s + b.draw(dict(x=px, y=py, lean=20 + 60 * t, head=-10, ua=110, la=130, ua2=80, la2=110, th=-10, sh=-50, th2=-40, sh2=-70))
    s += way("M540 440 C600 270 740 270 800 500", WAY) + tip(816, 560, 78, WAY)
    s += shadow(800, 842, 130, B[1])
    w = sin(q, 8) * (1 if q < .6 else 0)
    return s + b.draw(dict(x=760, y=776 + 4 * w, lean=-14, head=6, ua=-50, la=-10, ua2=100, la2=190, th=98, sh=70, th2=78, sh2=60)) + star(860, 330, .7) + star(780, 280, .5)


def take_off(q):
    """The cap that he put on in ON: a hand to it, up, and it is off."""
    b = Person(WHEAT, BLACK, "short", GREEN, NAVY, view="front", size=1.42, big_head=1.12)
    wear, top, low = dict(x=350, y=946, ua=14, la=8, ua2=10, la2=6), dict(x=350, y=946, ua=128, la=212, ua2=10, la2=6), dict(x=350, y=946, ua=66, la=110, ua2=10, la2=6)
    pose = pose_at(q, (0, wear), (.1, wear), (.3, top), (.38, top), (.6, low), (.95, low), (1, wear))
    s = box(0, 0, 960, 960, 0, C[0]) + b.draw(pose, arms=False)
    hx, hy = b.at["hand"]
    x, y = b.at["head"]
    z = b.size * b.big_head
    t = go(q, .34, .5) if q < .96 else 0
    rx, ry = x, y - 38 * z
    ux, uy = hx + 6, hy - 6
    cx, cy = rx + (ux - rx) * t, ry + (uy - ry) * t
    s += b.arm("2") + at(on.cap(), cx, cy, z * .98, 24 * t) + b.arm("")
    if .5 < q < .96:
        s += way("M470 190 Q620 160 680 290", WAY) + tip(692, 340, 78, WAY)
    return s


def turn_off(q):
    """The lamp is on; a finger presses the switch, and it is dark."""
    return on.turn_on((q + .5) % 1)


def switch_off(q):
    """A finger presses the button; the fan stops and its ribbons fall."""
    off = q > .34 and q < .97
    from more_props import fill as f_
    x, y, r = 570, 340, 232
    s = room(D, 740) + shadow(570, 836, 250, "#CFA36C")
    s += box(x - 30, 520, 60, 180, 10, STONE[1]) + box(360, 664, 420, 164, 44, NAVY[0]) + oval(456, 746, 50, 50, NAVY[1]) + oval(456, 746, 38, 38, RED[0] if off else GREEN[0]) + "".join(oval(v, 746, 20, 20, NAVY[1]) for v in (570, 640, 710))
    s += oval(x, y, r, r, NAVY[1]) + oval(x, y, r - 24, r - 24, "#FFF3E2") + (oval(x, y, 184, 184, "#BFD3E8") if not off else "")
    blade = f_("M0 -20 C-80 -54 -98 -168 -27 -180 C44 -186 62 -98 0 -20 Z", NAVY[0])
    spin = 40 + 360 * 4 * (q if not off else .34) + (200 * (1 - (1 - part(q, .34, .6)) ** 2) if off else 0)
    s += at("".join(turn(blade, 120 * k, 0, 0) for k in range(3)), x, y, 1, spin)
    s += "".join(line(f"M{x} {y} L{x + (r - 24) * math.sin(math.pi * k / 4):.0f} {y + (r - 24) * math.cos(math.pi * k / 4):.0f}", 5, STONE[1]) for k in range(8)) + oval(x, y, 42, 42, RED[0])
    d = go(q, .34, .52) if off else 0
    for k, c in enumerate((RED[0], YELLOW[0], GREEN[0])):
        f = 26 * math.sin(16 * math.pi * q + 2 * k) * (1 - d)
        y0 = y - 66 + 66 * k
        if d < .9:
            s += line(f"M{x + 40} {y0} C{x + 140 - 60 * d:.0f} {y0 - 40 + f + 90 * d:.0f} {x + 220 - 140 * d:.0f} {y0 + 40 - f + 120 * d:.0f} {x + 360 - 290 * d:.0f} {y0 - 10 + f + 210 * d:.0f}", 22, c)
        else:
            s += line(f"M{x + 26 + 28 * k} {y0} L{x + 32 + 28 * k} {y0 + 190}", 22, c)
    press = go(q, .16, .34) - go(q, .5, .66)
    return s + pointing(FAIR, YELLOW, 450 - 110 * (1 - press), 750, .8, -4)


def set_off(q):
    """Bags on their backs, out of the gate and away along the road, with the sun just up."""
    s = box(0, 0, 960, 960, 0, D[0]) + "".join(at(line("M0 -78 L0 -100", 15, YELLOW[0]), 700, 340, 1, 45 * k) for k in range(8)) + oval(700, 340, 60, 60, YELLOW[0])
    s += fill("M360 640 C520 380 640 430 720 500 C800 400 900 420 1000 520 L1000 800 L360 800 Z", GREEN[0]) + box(0, 640, 960, 320, 0, GRASS) + fill("M-20 860 C300 860 420 800 560 720 C660 670 700 660 720 640 L770 640 C760 690 700 760 600 820 C500 880 400 930 300 960 L-20 960 Z", "#F1DDB4")
    s += house(-90, 760, 250, 280)
    t = part(q, .04, .94)
    for k, (who_, lag) in enumerate(((he(1), .16), (me(1), 0))):
        u = max(0, min(1, t * 1.16 - lag))
        z = .74 - .5 * u
        x = 210 + 540 * u ** .9
        y = 850 - 200 * u ** 1.15
        who_.size = z
        pose = stand(who_, gait((t * 7 + lag * 3) % 1, 20, 34, 16, 14), y, x)
        w = who_.draw(pose)
        nx, ny = who_.at["neck"]
        bag_ = box(nx - 118 * z, ny + 8 * z, 84 * z, 150 * z, 26 * z, (RED, PURPLE)[k][0]) + box(nx - 118 * z, ny + 90 * z, 60 * z, 50 * z, 12 * z, (RED, PURPLE)[k][1])
        if u < 1 and q < .97:
            s += bag_ + w
    return s + way("M330 210 L560 210", WAY) + tip(610, 210, 0, WAY)


def give_off(q):
    """The stove gives off heat: it leaves the iron in waves on every side, and he warms his hands."""
    s = room(C, 800) + shadow(520, 838, 190, C[1])
    s += box(470, 60, 80, 330, 0, SLATE) + box(360, 380, 300, 60, 14, SLATE) + box(380, 430, 260, 340, 20, "#4A535E") + box(420, 500, 180, 150, 16, INK) + flame(480, 646, .9, q * 2) + flame(545, 646, .75, q * 2 + .3) + line("M410 770 L396 832 M610 770 L624 832", 26, SLATE)
    for k in range(3):
        t = (q * 2 + k / 3) % 1
        o = min(1, 5 * t, 4 * (1 - t))
        for dx, dy, a in ((1, 0, 0), (-1, 0, 180), (.72, -.62, -40), (-.72, -.62, 220)):
            r = 180 + 200 * t
            s += at(line("M0 -58 q24 29 0 58 t0 58", 18, WAY if t < .5 else ORANGE[0], f'stroke-opacity="{o:.2f}"'), 510 + dx * r, 560 + dy * r, 1, a)
    b = he(.8)
    pose = still(b, 110)
    arm_to(b, pose, (250, 560), "")
    arm_to(b, pose, (246, 600), "2")
    return s + shadow(110, 838, 80, C[1]) + b.draw(pose)


def drop_off(q):
    """The car stops at the school gate, the child gets out, and the car drives on without him."""
    s = room(A, 760) + box(0, 760, 960, 200, 0, "#B9BFC6") + box(60, 300, 330, 440, 0, PALE) + fill("M30 310 L225 190 L420 310 Z", RED[0]) + line("M225 200 L225 110", 9, SLATE) + fill("M225 110 l70 22 l-70 22 Z", ORANGE[0]) + "".join(box(90 + 200 * k, 380, 74, 90, 6, "#BFE0EE") for k in range(2)) + box(178, 520, 94, 220, 6, WOOD[1]) + "".join(box(90 + 200 * k, 540, 74, 90, 6, "#BFE0EE") for k in range(2))
    come, away_ = go(q, .0, .26), go(q, .56, .96)
    x = -260 + 780 * come + 760 * away_
    out = q > .36 and q < .98
    k_ = Person(WHEAT, BLACK, "short", YELLOW, NAVY, view="front" if q > .46 else "side", legs="shorts", size=.62, big_head=1.3, shoe=INK)
    if out:
        t = go(q, .36, .5)
        kx = 480 - 150 * t
        pose = dict(x=kx, y=816 - 184, ua=10, la=4, th=4)
        if q > .54:
            pose.update(ua2=140, la2=168 + 22 * sin(q, 7))
        w = k_.draw(pose)
        s += box(kx - 58, 480, 116, 110, 26, RED[0]) + w
    if q > .6 and q < .97:
        s += way(f"M430 850 L{x - 300:.0f} 850", WAY) if x > 760 else ""
    s += car(x, 850, .94, GREEN, seats=at(oval(0, 0, 26, 28, WHEAT[0]) + fill("M-28 -4 C-30 -40 30 -40 28 -4 Q0 -20 -28 -4 Z", BLACK[0]), 60, -166))
    return s


def keep_off(q):
    """A sign on the grass: no feet. He puts out a foot, sees it, and stays on the path."""
    t = go(q, .1, .26) - go(q, .36, .5)
    s = room(B, 740) + box(0, 740, 960, 220, 0, "#E9D3AE") + fill("M430 740 L960 740 L960 960 L350 960 Z", GRASS) + fill("M430 740 L446 740 L372 960 L350 960 Z", GRASS2)
    s += "".join(line(f"M{x} {y} l-12 -36 M{x} {y} l4 -44 M{x} {y} l18 -32", 9, GRASS2) for x, y in ((560, 800), (850, 850), (900, 780), (500, 870), (700, 868)))
    s += line("M690 830 L690 520", 24, WOOD[1]) + oval(690, 370, 176, 176, PALE) + ring(690, 370, 158, 34, RED[0])
    foot = fill("M-60 -96 L10 -96 L14 0 C50 10 100 20 104 60 L104 76 L-64 76 Z", INK) + box(-68, 72, 176, 24, 6, SLATE)
    s += at(foot, 672, 374, .95) + line("M582 262 L798 478", 34, RED[0])
    b = he(.92)
    pose = stand(b, dict(lean=4 - 10 * t, head=6, th=5 + 46 * t, sh=-2 + 20 * t, th2=-7, sh2=-10, ua2=-30 * t, la2=-10 * t, ua=30 * t, la=60 * t), 846, 220)
    pose["y"] = 846 - 296 * .92
    return s + shadow(220, 862, 100, "#CDB287") + b.draw(pose) + (arrow(500, 640, 180, 150, 30, WAY) if .5 < q < .97 else "")


def cut_off(q):
    return box(0, 0, 960, 960, 0, D[0]) + at(_cut(q), 60, 64, .84)


def _cut(q):
    """Scissors through the string: the price falls off the new shirt."""
    snip = go(q, .1, .24) - go(q, .24, .36)
    cut = q > .24 and q < .96
    f = part(q, .24, .5)
    s = fill("M300 120 L520 120 C600 150 700 190 760 260 L660 420 L600 380 L600 700 L200 700 L200 380 L140 420 L40 260 C100 190 210 150 300 120 Z", NAVY[0]) + fill("M320 120 Q410 210 500 120 Z", D[0]) + line("M310 122 Q410 226 510 122", 18, NAVY[1]) + line("M600 390 L600 700 M200 390 L200 700", 8, NAVY[1])
    s += line("M560 660 Q590 700 610 726", 9, INK)
    ty = 0 if not cut else min(96, 700 * f * f)
    ta = 0 if not cut else 34 * min(1, f * 1.6)
    tag = line("M0 -6 L-24 -50", 9, INK) + fill("M0 -20 L52 16 L52 150 L-52 150 L-52 16 Z", PALE) + oval(0, 14, 10, 10, D[0]) + line("M-26 60 L26 60 M-26 92 L10 92 M-26 122 L20 122", 11, RED[0])
    s += at(tag, 632, 746 + ty * .5, 1.15, ta)
    o = 24 * (1 - snip) if q < .5 else 24
    out = 150 * go(q, .36, .5) - 150 * go(q, .96, 1)
    sc = turn(line("M0 0 L-210 0", 30, STEEL2) + line("M0 0 L130 40", 30, STEEL2) + ring(180, 62, 46, 24, RED[0]), o, 0, 0) + turn(line("M0 0 L-210 0", 30, STEEL) + line("M0 0 L130 -40", 30, STEEL) + ring(180, -62, 46, 24, RED[0]), -o, 0, 0) + oval(0, 0, 14, 14, INK)
    s += at(sc, 770 + out, 690, .9, 0)
    return s


def shake_off(q):
    """A wet dog shakes and the water flies off its coat in all directions."""
    on_ = q > .14 and q < .82
    a = 9 * sin(q, 9) if on_ else 0
    s = room(A, 790) + oval(480, 850, 260, 24, WATER3)
    s += dog(470, 830, 1.35, .1, .1, a=a * .5, head=a * 1.6, tail=sin(q, 9) if on_ else -1)
    wet = 1 - go(q, .3, .8) if q < .97 else 1
    if wet > .3:
        s += "".join(drop(x, y + (0 if on_ else 14 * (q * 3 % 1)), .8 * wet, WATER2) for x, y in ((330, 660), (420, 710), (520, 706), (600, 690), (250, 560)))
    if on_:
        for k in range(16):
            ang = math.radians(-178 + 176 * k / 15 + 10 * (k % 3))
            t = (q * 4 + (k * .37)) % 1
            r = 210 + 230 * t
            s += at(drop(0, 0, 1.0 * min(1, 4 * (1 - t)), WATER2), 480 + r * 1.1 * math.cos(ang), 560 + r * math.sin(ang), 1, math.degrees(ang) - 90 + 180)
    return s


def run_off(q):
    """The dog has his shoe, and it runs off with it."""
    s = room(C, 790)
    b = he(.86)
    pose = still(b, 170)
    t = part(q, .16, .92)
    if q > .16:
        pose.update(lean=10, ua=96, la=118 + 10 * sin(q, 4), ua2=70, la2=110 - 10 * sin(q, 4), ft=0)
    s += shadow(170, 838, 90, C[1]) + b.draw(pose) + (laugh(b, 1.1) if q > .16 else "")
    x = 440 + 760 * t
    if q > .97:
        x = 440
    shoe = fill("M-60 -40 L-20 -40 C0 -20 50 -20 60 10 L60 24 L-60 24 Z", RED[0]) + box(-62, 20, 124, 14, 6, PALE)
    if q > .24 and q < .97:
        s += way(f"M330 860 L{min(900, x - 230):.0f} 860", WAY)
    gone = .16 < q < .97
    return s + shadow(x, 842, 130, C[1]) + dog(x, 828 - (14 * abs(sin(q * 9)) if gone else 0), .86, q * 9, 1.2 if gone else 0, item=at(shoe, 24, 10, .95, 14), tail=1)


TILES = story([
    ("get off", get_off, .56), ("take off", take_off, .7), ("fall off", fall_off, .74),
    ("turn off", turn_off, .62), ("switch off", switch_off, .8), ("give off", give_off, .3),
    ("set off", set_off, .3), ("drop off", drop_off, .74), ("run off", run_off, .32),
    ("cut off", cut_off, .5), ("shake off", shake_off, .4), ("keep off", keep_off, .6)])

if __name__ == "__main__":
    save("off", TILES)
