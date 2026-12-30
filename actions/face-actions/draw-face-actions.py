#!/usr/bin/env python3
"""Draws the twenty "Face actions" and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-face-actions.py        the grid GIF: python3 ../build-grid-gif.py face-actions
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

hands = load("draw_hand", "hand", "draw-hand.py")
finger, NAIL = hands.finger, hands.NAIL

TITLE = "Face actions"
COLS = 4
COLOURS = 128

LILAC, BLUSH, LEMON, AQUA = "#E3D9F3", "#FADADD", "#FCEBB8", "#CFE8EE"
Z = 3.0


def front(back, skin, cloth, x=480, y=490, z=Z, a=0, extra_front="", **face):
    """A front face with its shoulders; the shoulders stay still while the head turns by a."""
    head = turn(big_front(skin, face.pop("hair", BLACK), **face), a, 0, 80)
    return box(0, 0, 960, 960, 0, back) + at(bust(skin, cloth), x, y, z) + at(head, x, y, z) + extra_front


def side(back, skin, cloth, x=400, y=490, z=Z, a=0, **face):
    head = turn(big_side(skin, face.pop("hair", BLACK), **face), a, -10, 80)
    return box(0, 0, 960, 960, 0, back) + at(bust(skin, cloth, wide=.86), x - 30, y, z) + at(head, x, y, z)


def hold(p, *keys):
    """A number that moves between (moment, value) pairs."""
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if p <= t1:
            return a + (b - a) * ease((p - t0) / (t1 - t0)) if t1 > t0 else b
    return keys[-1][1]


# ---------- the front faces ----------
def smile(p, m):
    t = hold(p, (0, .1), (.15, .1), (.4, 1), (.85, 1), (1, .1))
    return front(LEMON, WHEAT, GREEN, style="plaits", brow=4 * t, cheeks="#E79A7C" if t > .5 else "", mouth=lips("smile", t) if t < .55 else lips("grin", .66 * t))


def laugh(p, m):
    j = abs(sin(p))
    s = front(BLUSH, DARK, YELLOW, y=496 - 16 * j, a=-4, style="short", eyes=(0, 0), shut="up", brow=8, mouth=lips("grin", 1.15 + .25 * j), extra="moustache")
    for k in (-1, 1):
        for y0 in (330, 440):
            s += line(f"M{480 + k * (276 + 10 * j):.0f} {y0} l{k * 70} {-26 if y0 == 330 else 8}", 18, PALE)
    return s


def cry(p, m):
    s = front(AQUA, FAIR, ORANGE, style="short", eyes=(0, 0), shut="down", brow=4, angry=-1.3, mouth=lips("wail"), a=0)
    for k in (-1, 1):
        s += line(f"M{480 + k * 88} 520 Q{480 + k * 104} 640 {480 + k * 100} 742", 30, "#8CC8EE")
        for i in range(3):
            t = (p + i / 3 + (.16 if k > 0 else 0)) % 1
            s += oval(480 + k * (92 + 10 * t), 530 + 330 * t, 17, 23, "#4F9FD8")
    return s


def frown(p, m):
    t = hold(p, (0, 0), (.15, 0), (.4, 1), (.85, 1), (1, 0))
    s = front(LILAC, BROWN, NAVY, style="short", brow=-7 * t, angry=t, eyes=(1 - .3 * t,) * 2, mouth=lips("frown", t) if t > .3 else lips("flat"))
    if t > .6:
        s += line("M468 398 L464 420 M494 398 L498 420", 9, BROWN[1])
    return s


def wink(p, m):
    shut = .28 < p < .72
    s = front(LEMON, FAIR, PURPLE, style="long", eyes=(1, 0 if shut else 1), brow=3, mouth=lips("smile", 1), cheeks="#E9967A", extra="earring")
    if shut:
        s += at(fill("M0 -34 L9 -9 L34 0 L9 9 L0 34 L-9 9 L-34 0 L-9 -9 Z", YELLOW[1]), 772, 420, 1.3)
    return s


def blink(p, m):
    w = [1, 1, 1, .5, 0, .5, 1, .5, 0, .5][int(p * 10) % 10]
    return front(AQUA, BROWN, YELLOW, style="short", eyes=(w, w), brow=2, mouth=lips("smile", .5))


def yawn(p, m):
    t = hold(p, (0, 0), (.1, 0), (.42, 1), (.72, 1), (.95, 0), (1, 0))
    s = front(LILAC, WHEAT, STONE, y=470, a=-7 * t, hair=GREY, style="bun", eyes=(1 - t, 1 - t) if t < .75 else (0, 0), brow=10 * t, mouth=lips("open", 1.5 * t) if t > .1 else lips("flat"), extra="earring bindi")
    c = WHEAT[0]
    y = 330 * (1 - t)
    hand = line("M880 1060 L800 800", 104, c) + line("M900 1130 L846 950", 150, STONE[1], 'style="stroke-linecap:butt"')
    hand += fill("M724 720 C740 650 850 660 868 740 C878 810 830 850 780 844 C740 838 716 780 724 720 Z", c)
    for x1, y1, x0 in ((650, 640, 760), (676, 606, 790), (716, 590, 820)):
        hand += line(f"M{x0} 740 L{x1} {y1}", 42, c) + oval(x1, y1, 11, 13, NAIL[WHEAT])
    return s + shift(hand, 0, y)


def gasp(p, m):
    t = hold(p, (0, 0), (.25, 0), (.36, 1), (.85, 1), (1, 0))
    s = front(BLUSH, WHEAT, RED, y=490 - 14 * t, style="bun", eyes=(1 + .35 * t,) * 2, brow=13 * t, mouth=lips("open", .25 + .75 * t) if t > .1 else lips("flat"), extra="earring")
    if t > .6:
        for x, y, d, e in ((180, 300, -60, -40), (160, 420, -72, 0), (780, 300, 60, -40), (800, 420, 72, 0)):
            s += line(f"M{x} {y} l{d} {e}", 20, PALE)
    return s


def shake_head(p, m):
    t = sin(p)
    s = front(LEMON, DARK, GREEN, style="short", turn=20 * t, brow=1, mouth=lips("frown", .5))
    for k in (-1, 1):
        s += line(f"M{480 + k * 262} 610 Q{480 + k * 330} 560 {480 + k * 340} 470", 22, PALE) + line(f"M{480 + k * 306} 500 L{480 + k * 342} 462 L{480 + k * 374} 506", 22, PALE)
    return s


# ---------- the side faces ----------
def nod(p, m):
    s = side(LEMON, FAIR, NAVY, x=440, a=-10 + 26 * m, style="turban", hair=RED, extra="black beard", mouth="smile")
    return s + line("M800 330 L800 600", 22, PALE) + line("M762 372 L800 328 L838 372 M762 558 L800 602 L838 558", 22, PALE)


def sneeze(p, m):
    a = hold(p, (0, 0), (.1, 0), (.42, -20), (.5, -20), (.58, 18), (.78, 14), (1, 0))
    out = .52 < p < .86
    s = side(AQUA, FAIR, RED, x=350, a=a, eyes=0 if p > .2 and p < .9 else 1, shut="tight" if out else "down", mouth="wide" if p < .5 and p > .2 or out else "shut", style="short")
    if out:
        t = (p - .52) / .34
        for k in range(16):
            ang = math.radians(8 + (k * 37 % 50) - 14)
            r = 150 + (60 + 34 * (k * 7 % 11)) * min(1, t * 1.7)
            s += oval(470 + r * math.cos(ang), 600 + r * math.sin(ang), 13 - 4 * (k % 3), 13 - 4 * (k % 3), PALE if k % 2 else "#8CC8EE")
        for y, dx in ((560, 40), (640, 60), (720, 30)):
            s += line(f"M{620 + dx} {y} l{120 + 60 * t:.0f} {(y - 600) * .3:.0f}", 16, PALE)
    return s


def cough(p, m):
    q = p * 3 % 1 if p < .66 else 1
    j = max(0, 1 - q * 2.2)
    s = side(LILAC, BROWN, WHITE, x=370 + 16 * j, y=490 + 8 * j, a=8 + 8 * j, hair=SILVER, style="bald", eyes=0, shut="tight" if j > .1 else "down", mouth="open", extra="glasses moustache")
    c = BROWN[0]
    s += line("M620 1060 L650 760", 104, c) + line("M600 1130 L634 860", 150, WHITE[1], 'style="stroke-linecap:butt"')
    s += fill("M588 640 C600 600 700 596 730 640 C750 700 730 780 680 790 C610 790 580 720 588 640 Z", c)
    for y in (640, 680, 720, 756):
        s += line(f"M640 {y} L{596 + (y - 640) * .1:.0f} {y + 4}", 40, c)
    s += line("M596 662 L640 660 M598 702 L640 700 M606 740 L644 738", 5, BROWN[1])
    if j > .1:
        for x, y, d, e in ((720, 540, 60, -50), (770, 610, 80, -14), (776, 690, 76, 22)):
            s += line(f"M{x} {y} l{d} {e}", 20, PALE)
    return s


def blow(p, m):
    out = p > .5
    puff = 1 if p < .3 else hold(p, (.3, 1), (.42, 0), (1, 0)) if p < .9 else hold(p, (.9, 0), (1, 1))
    s = side(BLUSH, WHEAT, NAVY, x=290, y=500, a=6, style="braid", mouth="small", puff=puff, extra="earring")
    s += box(640, 760, 290, 200, 20, "#F4C7A0") + box(640, 740, 290, 70, 26, PALE) + "".join(oval(676 + 72 * k, 806, 30, 26, PALE) for k in range(4))
    s += box(766, 560, 40, 190, 8, "#7DBCE3") + line("M770 610 L802 590 M770 670 L802 650 M770 726 L802 706", 9, PALE) + line("M786 560 L786 534", 8, INK)
    blowing = .32 < p < .8
    if blowing:
        for k, y in enumerate((560, 610, 656)):
            x = 566 + 24 * (k % 2)
            s += line(f"M{x} {y} q50 {-20 if k % 2 else 18} 90 0 t70 0", 14, PALE)
    if not out or p > .93:
        lean = 46 * ease((p - .32) / .16) if p < .9 else 0
        s += turn(fill("M786 420 C820 460 826 500 786 536 C746 500 752 460 786 420 Z", YELLOW[0]) + fill("M786 470 C802 490 804 510 786 530 C768 510 770 490 786 470 Z", RED[0]), lean, 786, 536)
    else:
        t = (p - .5) / .43
        s += line(f"M786 524 q-26 -44 0 -84 t0 -84", 14, "#B9A7AC", f'stroke-opacity="{max(0, 1 - t):.2f}"')
    return s


def sip(p, m):
    t = hold(p, (0, 0), (.1, 0), (.35, 1), (.75, 1), (1, 0))
    s = side(LEMON, DARK, PURPLE, x=330, a=-12 * t, eyes=1 if t < .7 else 0, mouth="smile" if t < .5 else "shut", style="bun", hair=GREY, extra="earring")
    c = DARK[0]
    cup = fill("M-100 -70 L100 -70 C100 40 60 84 0 84 C-60 84 -100 40 -100 -70 Z", PALE) + oval(0, -70, 100, 20, "#B9743F") + line("M92 -40 C160 -50 156 40 70 40", 20, PALE) + line("M-88 -10 Q0 14 90 -10", 12, RED[0])
    cup += fill("M150 -70 C200 -80 240 0 200 60 C170 100 110 90 100 40 Z", c) + line("M150 -40 L92 -20 M160 10 L96 22 M150 50 L84 52", 38, c) + line("M190 30 L330 330", 100, c) + line("M250 170 L380 460", 148, PURPLE[0], 'style="stroke-linecap:butt"')
    s += at(cup, 700 - 54 * t, 780 - 168 * t, 1, -32 * t)
    if t < .3:
        for k in (-1, 1):
            s += line(f"M{690 + 36 * k} 660 q{-26 + 10 * sin(p)} -34 0 -66 t0 -60", 13, PALE)
    return s


def bite(p, m):
    near = hold(p, (0, 0), (.1, 0), (.32, 1), (.46, 1), (.6, 0), (1, 0))
    bitten = p > .4
    s = side(AQUA, FAIR, GREEN, x=330, a=-4 + 8 * near, mouth="wide" if p < .36 else "shut", puff=(.5 + .4 * abs(sin(p, 3))) if p > .46 else 0, style="short")
    c = FAIR[0]
    apple = fill("M0 -86 C60 -120 130 -80 120 0 C112 80 50 120 0 96 C-50 120 -112 80 -120 0 C-130 -80 -60 -120 0 -86 Z", RED[0]) + line("M0 -84 Q6 -120 26 -136", 12, WOOD[1]) + fill("M16 -116 C40 -150 80 -146 92 -126 C70 -104 40 -100 16 -116 Z", GREEN[0])
    if bitten:
        apple += fill("M-130 -70 C-90 -76 -74 -50 -66 -34 C-40 -30 -40 0 -58 14 C-54 40 -80 56 -108 50 L-140 20 Z", AQUA) + fill("M-114 -58 C-84 -60 -70 -44 -64 -30 C-38 -26 -38 2 -58 16 C-52 38 -78 52 -102 48 C-84 40 -78 26 -80 10 C-62 0 -66 -18 -84 -24 C-86 -42 -98 -52 -114 -58 Z", "#FBF3D8")
    apple += fill("M60 50 C130 20 180 60 170 120 C160 180 90 190 50 150 Z", c) + line("M80 70 L20 60 M76 106 L16 98", 38, c) + line("M130 130 L280 380", 100, c) + line("M200 250 L340 500", 148, GREEN[0], 'style="stroke-linecap:butt"')
    return s + at(apple, 742 - 100 * near, 660 - 36 * near)


def lick(p, m):
    t = m
    s = side(BLUSH, BROWN, YELLOW, x=320, a=4 - 14 * t, mouth="open", style="braid", extra="earring")
    tongue = at(line(f"M0 0 Q50 {6 - 26 * t:.0f} 92 {10 - 60 * t:.0f}", 44, TONGUE), 512, 648 - 26 * t)
    c = BROWN[0]
    cone = fill("M-70 0 L70 0 L0 250 Z", WOOD[0]) + line("M-46 20 L22 170 M0 10 L44 90 M46 20 L-22 170 M0 10 L-44 90", 7, WOOD[1])
    cone += oval(0, -30, 100, 76, "#F4A9B8") + oval(0, -120, 80, 66, PALE) + oval(0, -186, 20, 20, RED[0]) + box(-100, -24, 200, 34, 17, "#F4A9B8")
    cone += fill("M0 120 C80 90 150 120 146 190 C130 260 40 260 0 220 Z", c) + line("M40 130 L-46 126 M40 168 L-40 168 M40 204 L-28 206", 36, c) + line("M110 210 L260 460", 100, c) + line("M170 310 L320 560", 148, YELLOW[0], 'style="stroke-linecap:butt"')
    return s + at(cone, 700, 640) + tongue


def kiss(p, m):
    t = hold(p, (0, 0), (.1, 0), (.36, 1), (.7, 1), (1, 0))
    s = box(0, 0, 960, 960, 0, LILAC)
    s += at(bust(FAIR, YELLOW, wide=.7), 720, 610, 2.3) + at(big_front(FAIR, BLACK, "baby", eyes=(0, 0) if t > .5 else (1, 1), shut="up", brow=4, cheeks="#E9967A", mouth=lips("smile" if t < .5 else "grin", 1 if t < .5 else .8)), 720, 590, 2.4, 6 * t)
    s += shift(at(bust(WHEAT, GREEN, wide=.8), 250, 480, 2.7) + at(big_side(WHEAT, BLACK, "bun", eyes=1 if t < .5 else 0, mouth="small", extra="earring"), 290, 480, 2.7, 6), 72 * t, 20 * t)
    if t > .8:
        h = "M0 26 C-50 -10 -34 -44 -12 -40 C-4 -38 0 -30 0 -24 C0 -30 4 -38 12 -40 C34 -44 50 -10 0 26 Z"
        for x, y, z in ((560, 240, 1.7), (640, 170, 1.2)):
            s += at(fill(h, RED[0]), x, y - 70 * max(0, p - .4), z)
    return s


def sniff(p, m):
    t = hold(p, (0, 0), (.4, 1), (.65, 1), (1, 0))
    s = side(LEMON, WHEAT, RED, x=330, y=490 - 8 * t, a=4 - 8 * t, eyes=0 if t > .4 else .8, mouth="smile", style="long", brow=5 * t)
    fl = line("M0 0 C10 120 0 220 -10 420", 18, GREEN[1]) + fill("M4 200 C70 130 140 150 150 180 C110 230 50 240 4 200 Z", GREEN[0])
    for k in range(8):
        fl += turn(oval(0, -62, 34, 52, PURPLE[0] if k % 2 else "#B75A93"), 45 * k, 0, 0)
    fl += oval(0, 0, 36, 36, YELLOW[0])
    c = WHEAT[0]
    fl += fill("M-20 300 C60 260 130 290 120 360 C110 430 20 430 -20 390 Z", c) + line("M30 310 L-46 306 M30 350 L-42 350 M30 388 L-32 390", 36, c) + line("M90 370 L220 560", 100, c)
    s += at(fl, 700, 600)
    for k, y in enumerate((540, 580, 620)):
        q = (p * 2 + k / 3) % 1
        if .05 < p < .65:
            s += line(f"M{690 - 90 * q:.0f} {y - 50 * q + (y - 580) * .2:.0f} q-20 {-12 + 12 * k} -44 0", 13, PALE)
    return s


def whisper(p, m):
    s = box(0, 0, 960, 960, 0, AQUA)
    lean = 8 * m
    s += at(bust(DARK, ORANGE, wide=.8), 730, 520, 2.6) + at(big_front(DARK, BLACK, "plaits", eyes=(1, 1), look=(-6, 0), brow=8, mouth=lips("smile", .8)), 730, 520, 2.5, 5)
    s += at(bust(FAIR, NAVY, wide=.8), 210, 520, 2.6) + at(big_side(FAIR, BLACK, "short", mouth="small" if p * 4 % 1 < .5 else "open"), 260 + lean, 500, 2.6, 5)
    c = FAIR[0]
    s += line("M330 1060 L420 800", 100, c) + line("M306 1130 L372 940", 148, NAVY[0], 'style="stroke-linecap:butt"') + fill("M376 720 C400 670 490 680 500 740 C506 810 460 850 410 840 C372 820 362 770 376 720 Z", c)
    for x0, x1, y1 in ((410, 440, 520), (442, 484, 536), (474, 520, 566)):
        s += finger(((x0, 740), (x0 + 6, 640), (x1, y1)), 40, c, NAIL[FAIR])
    for k in range(3):
        t = (p * 2 + k / 3) % 1
        s += oval(486 + 90 * t, 410 - 10 * k, 8 + 3 * k, 8 + 3 * k, PALE)
    return s


def shout(p, m):
    j = 1 if (p * 4) % 1 < .5 else .4
    s = side(BLUSH, BROWN, ORANGE, x=330, y=490, a=-6, eyes=0, shut="tight", mouth="wide", style="short", brow=-6)
    c = BROWN[0]
    s += line("M560 1060 L540 850", 100, c) + line("M566 1140 L552 960", 148, ORANGE[1], 'style="stroke-linecap:butt"')
    s += fill("M486 760 C520 720 590 740 600 790 C600 850 560 880 520 870 C480 860 470 800 486 760 Z", c)
    for x1, y1 in ((640, 700), (656, 736), (650, 776)):
        s += line(f"M560 {y1 + 60} L{x1} {y1}", 40, c)
    for a in (-34, -12, 10, 32):
        r1 = 110 + 60 * j
        x, y = 640 + 60 * math.cos(math.radians(a)), 590 + 170 * math.sin(math.radians(a))
        s += line(f"M{x:.0f} {y:.0f} l{r1 * math.cos(math.radians(a)):.0f} {r1 * math.sin(math.radians(a)):.0f}", 28, RED[0] if j == 1 else YELLOW[1])
    return s


TILES = [
    ("smile", smile, ALL, 1 / 3, .6), ("laugh", laugh, ALL, 4 / 3, .25), ("cry", cry, ALL, 1, .1), ("frown", frown, ALL, 1 / 3, .6),
    ("wink", wink, ALL, 2 / 3, .5), ("blink", blink, ALL, 1, .4), ("yawn", yawn, ALL, 1 / 3, .55), ("gasp", gasp, ALL, 2 / 3, .6),
    ("nod", nod, ALL, 1, .5), ("shake head", shake_head, ALL, 1, .25), ("sneeze", sneeze, ALL, 1 / 3, .66), ("cough", cough, ALL, 2 / 3, .02),
    ("blow", blow, ALL, 1 / 3, .44), ("sip", sip, ALL, 1 / 3, .55), ("bite", bite, ALL, 1 / 3, .3), ("lick", lick, ALL, 1, .4),
    ("kiss", kiss, ALL, 1 / 3, .55), ("sniff", sniff, ALL, 2 / 3, .5), ("whisper", whisper, ALL, 2 / 3, .1), ("shout", shout, ALL, 1, .05),
]

if __name__ == "__main__":
    save("face-actions", TILES)
