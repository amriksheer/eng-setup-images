#!/usr/bin/env python3
"""Draws the twenty "Quality words", ten pairs of opposites, one still picture each, 960 x 960 WebP with no words.

A pair shares one object, one place and one colour, so that only the quality is different.
Run: python3 draw-quality-words.py        the grid: python3 ../build-grid-gif.py quality-words
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Quality words"
COLS = 4
STILL = True


def gift(x, y, z, c=RED):
    """A present that stands on y, 300 wide."""
    return at(box(-150, -240, 300, 240, 12, c[0]) + box(-28, -240, 56, 240, 0, YELLOW[0]) + box(-168, -286, 336, 66, 12, c[1]) + box(-32, -286, 64, 66, 0, YELLOW[1]) + fill("M0 -286 C-120 -400 -170 -290 0 -286 C120 -400 170 -290 0 -286 Z", YELLOW[0]) + oval(0, -290, 24, 20, YELLOW[1]), x, y, z)


def big_():
    s = room((SKY, "#A3C6DC"), 800) + shadow(600, 826, 280, "#8AB2CB")
    b = boy(.62, big_head=1.25, top=GREEN)
    q = stand(b, dict(head=-24, ua=30, la=60, ua2=20, la2=30, th=4, sh=-2, th2=-8, sh2=-12), 826, 170)
    return s + gift(600, 826, 1.72) + b.draw(q)


def small():
    s = room((SKY, "#A3C6DC"), 800) + shadow(610, 832, 60, "#8AB2CB")
    b = boy(1.0, big_head=1.12, top=GREEN)
    q = stand(b, dict(lean=16, head=16, ua=50, la=96, ua2=20, la2=50, th=16, sh=-20, th2=-4, sh2=-26), 826, 330)
    return s + b.draw(q) + gift(620, 832, .34)


def pencil(x0, x1, y, w=78):
    s = box(x0, y - w / 2, 60, w, 18, "#E88B8B") + box(x0 + 46, y - w / 2, 40, w, 0, STEEL2) + box(x0 + 80, y - w / 2, x1 - x0 - 80, w, 0, YELLOW[0]) + box(x0 + 80, y - w / 2, x1 - x0 - 80, w * .3, 0, "#F8D178") + box(x0 + 80, y + w * .2, x1 - x0 - 80, w * .3, 0, YELLOW[1])
    return s + poly([(x1, y - w / 2), (x1 + 100, y), (x1, y + w / 2)], "#F0D3A2") + poly([(x1 + 66, y - w * .17), (x1 + 100, y), (x1 + 66, y + w * .17)], INK)


def ruler(y):
    return box(40, y, 880, 90, 10, PALE) + "".join(line(f"M{70 + 41 * k} {y + 6} L{70 + 41 * k} {y + (46 if k % 5 == 0 else 28)}", 7, SLATE) for k in range(21))


def long_():
    return box(0, 0, 960, 960, 0, MINT) + ruler(620) + pencil(60, 800, 480)


def short():
    return box(0, 0, 960, 960, 0, MINT) + ruler(620) + pencil(60, 190, 480)


def book(y, h, c=PURPLE):
    """A closed book lying on y, h high."""
    s = box(170, y - h, 620, h, 16, c[1]) + box(200, y - h + 16, 600, h - 32, 4, PALE) + "".join(line(f"M206 {y - h + 16 + (h - 32) * k / max(2, int(h / 22)):.0f} L796 {y - h + 16 + (h - 32) * k / max(2, int(h / 22)):.0f}", 4, STONE[0]) for k in range(1, max(2, int(h / 22))))
    return s + box(170, y - h, 630, 22, 8, c[0]) + box(170, y - 22, 630, 22, 8, c[0]) + fill(f"M176 {y - h} Q140 {y - h / 2} 176 {y} L210 {y} Q180 {y - h / 2} 210 {y - h} Z", c[0])


def gap_hand(y, h):
    """Finger and thumb that measure h."""
    c = BROWN[0]
    s = line(f"M1010 {y - h / 2 + 140} L900 {y - h / 2 + 30}", 110, c) + oval(890, y - h / 2 + 10, 66, 70, c)
    return s + line(f"M880 {y - h / 2 - 20} Q850 {y - h - 70} 760 {y - h - 26}", 40, c) + line(f"M880 {y - h / 2 + 40} Q850 {y + 60} 770 {y + 26}", 42, c)


def thick():
    return room((LILAC, "#BFA9D3"), 700) + shift(book(760, 400), -60, 0) + gap_hand(760, 400)


def thin():
    return room((LILAC, "#BFA9D3"), 700) + shift(book(760, 64), -60, 0) + gap_hand(760, 64)


def heavy():
    s = room((CREAM, "#E3C98F"), 800) + shadow(480, 830, 260, "#CBAE70")
    w = man(.98, view="front", top=RED, bottom=NAVY, turban=GREEN)
    q = stand(w, dict(ua=26, la=4, th=48, sh=-20), 806, 480)
    s += w.draw(q, mouth="open")
    s += parcel(480, 590, 1.45) + "".join(oval(480 + k * 170, 640, 38, 36, FAIR[0]) for k in (-1, 1))
    return s + "".join(drop(480 + dx, y, .9, WATER) for dx, y in ((-150, 290), (150, 280), (-190, 380), (190, 370))) + "".join(line(f"M{480 + k * 250} 520 q{k * 24} 40 0 80", 14, PALE) for k in (-1, 1))


def light():
    s = room((CREAM, "#E3C98F"), 800) + shadow(480, 830, 160, "#CBAE70")
    w = man(.74, view="front", top=RED, bottom=NAVY, turban=GREEN)
    q = stand(w, dict(ua=152, la=176, ua2=24, la2=-40, th=5, sh=3), 812, 440)
    s += w.draw(q)
    x, y = w.at["hand"]
    return s + line(f"M{x:.0f} {y:.0f} L{x:.0f} {y - 40:.0f}", 20, FAIR[0]) + parcel(x, y - 40 - 82, .8, 6) + "".join(line(f"M{x + k * 130:.0f} {y - 160:.0f} q{k * 26} 30 0 60", 13, PALE) for k in (-1, 1))


def shirt(c, d, extra=""):
    s = line("M60 130 L900 130", 12, WOOD[1]) + line("M480 130 Q480 90 510 90 Q540 90 536 116", 13, STEEL2) + line("M330 210 L480 134 L630 210", 16, STEEL2)
    s += fill("M360 190 L200 280 L250 440 L330 400 L330 820 L630 820 L630 400 L710 440 L760 280 L600 190 C570 250 390 250 360 190 Z", c) + line("M360 190 C390 250 570 250 600 190", 14, d) + line("M330 400 L330 800 M630 400 L630 800", 7, d)
    return s + extra


def clean():
    return box(0, 0, 960, 960, 0, "#BFDDEE") + shirt(PALE, "#CBD9E2") + "".join(star(x, y, z, YELLOW[0]) for x, y, z in ((250, 540, 1.3), (560, 330, 1.2), (740, 580, 1.6), (440, 660, 1.0), (820, 250, 1.0)))


def dirty():
    m = "#8A6236"
    blots = "".join(at(oval(0, 0, 60, 46, m) + "".join(oval(74 * math.cos(a), 56 * math.sin(a), 13, 11, m) for a in (.3, 1.6, 2.8, 4.0, 5.2)), x, y, z) for x, y, z in ((420, 380, 1.0), (560, 560, 1.3), (400, 700, .9), (270, 330, .7), (680, 330, .6)))
    fly = "".join(at(oval(0, 0, 16, 11, INK) + oval(-8, -13, 13, 8, STEEL2) + oval(10, -13, 13, 8, STEEL2), x, y, 1.3) for x, y in ((200, 620), (770, 520), (730, 700)))
    return box(0, 0, 960, 960, 0, "#BFDDEE") + shirt("#D9CDB4", "#B5A588", blots) + "".join(line(f"M{x} 780 q-26 -36 0 -72 t0 -72", 14, "#93A35A") for x in (150, 820)) + fly


def towel(c, d):
    return line("M60 170 L900 170", 12, SLATE) + fill("M290 160 L670 160 L670 640 L290 640 Z", c) + box(290, 160, 380, 26, 0, d) + box(290, 520, 380, 30, 0, PALE) + box(290, 570, 380, 16, 0, PALE) + "".join(box(330 + 280 * k, 130, 24, 70, 6, WOOD[0]) for k in range(2))


def wet():
    s = room(("#D3E0E8", "#A9B9C4"), 800) + towel(ORANGE[1], "#A9602C") + oval(480, 840, 270, 34, WATER) + oval(440, 834, 90, 9, WATER3)
    s += "".join(line(f"M{320 + 64 * k} 640 L{320 + 64 * k} {660 + 14 * (k % 3)}", 18, ORANGE[1]) for k in range(6))
    return s + "".join(drop(x, y, z, WATER2) for x, y, z in ((320, 710, 1), (384, 770, 1), (450, 716, 1.1), (512, 780, 1), (576, 720, 1), (640, 760, 1), (360, 420, .8), (600, 380, .8), (470, 300, .8)))


def dry():
    s = room((SKY, "#E9D9A8"), 800) + oval(150, 230, 80, 80, YELLOW[0]) + rays(150, 230, 106, 150, range(0, 360, 45), 18, YELLOW[0])
    t = line("M60 170 L900 170", 12, SLATE) + fill("M330 160 L710 160 C700 300 800 430 770 640 C660 600 560 680 400 640 C420 470 320 320 330 160 Z", ORANGE[0]) + fill("M330 160 L710 160 L708 186 L330 186 Z", ORANGE[1]) + fill("M398 540 C540 580 650 500 780 550 L778 580 C650 530 540 610 400 572 Z", PALE) + "".join(box(370 + 280 * k, 130, 24, 70, 6, WOOD[0]) for k in range(2))
    return s + t + "".join(line(f"M{x} {y} q50 -26 100 0 t90 0", 14, PALE) for x, y in ((90, 480), (130, 580), (60, 670)))


def sharp():
    s = room((PINK, "#E3A49E"), 700) + box(60, 740, 840, 60, 16, WOOD[0]) + box(60, 776, 840, 26, 10, WOOD[1])
    for k in range(5):
        s += at(oval(0, 0, 44, 104, RED[0]) + oval(6, 0, 38, 92, "#F6A08F") + oval(8, -36, 13, 26, "#F9D08A") + oval(8, 36, 13, 26, "#F9D08A"), 130 + 82 * k, 640, 1, -14)
    s += fill("M620 530 C740 520 800 580 796 640 C792 710 730 742 620 740 Z", RED[0]) + oval(620, 635, 44, 105, RED[0]) + oval(614, 635, 38, 92, "#F6A08F") + oval(612, 600, 13, 26, "#F9D08A") + oval(612, 670, 13, 26, "#F9D08A")
    s += at(fill("M0 0 L-330 0 C-330 -60 -260 -110 -160 -112 L0 -112 Z", STEEL) + fill("M0 0 L-330 0 L-322 -28 L0 -28 Z", STEEL3) + box(-6, -120, 240, 72, 28, INK), 560, 400, 1.15, -16)
    return s + star(190, 480, 1.5, PALE) + star(150, 330, .8, PALE)


def blunt():
    s = room((PINK, "#E3A49E"), 700) + box(60, 740, 840, 60, 16, WOOD[0]) + box(60, 776, 840, 26, 10, WOOD[1])
    s += fill("M250 740 C130 730 150 620 260 600 C330 580 360 610 430 616 C500 610 540 580 610 600 C720 620 740 730 620 740 Z", RED[0]) + oval(270, 640, 26, 14, "#F08A7C") + "".join(oval(x, y, r, r * .8, RED[0]) for x, y, r in ((120, 700, 18), (90, 610, 13), (760, 690, 18), (800, 590, 14), (150, 540, 12), (720, 530, 13))) + oval(170, 742, 60, 10, "#F6A08F") + oval(700, 742, 60, 10, "#F6A08F")
    s += at(fill("M0 0 L-300 0 C-340 0 -350 -40 -330 -80 C-310 -110 -280 -112 -240 -112 L0 -112 Z", STEEL2) + "".join(fill(f"M{-60 - 90 * k} 2 l22 -26 l22 26 Z", RED[0]) for k in range(3)) + box(-6, -120, 240, 72, 28, INK), 580, 622, 1.15, 0)
    return s + line("M250 440 L250 380 M430 430 L430 360 M610 440 L610 380", 16, PALE)


def tight():
    c, d = BLUE
    s = box(0, 0, 960, 960, 0, "#F6D7A6") + line("M480 380 L480 480", 84, WHEAT[1]) + fill("M330 560 C300 700 290 800 320 990 L640 990 C670 800 660 700 630 560 Z", WHEAT[0])
    s += line("M310 540 L250 760 L270 960 M650 540 L710 760 L690 960", 74, WHEAT[0]) + line("M312 536 L284 640 M648 536 L676 640", 88, d)
    s += fill("M430 460 Q480 500 530 460 C620 480 670 500 668 580 C650 640 646 690 650 740 Q480 780 310 740 C314 690 310 640 292 580 C290 500 340 480 430 460 Z", c) + line("M430 460 Q480 500 530 460", 12, d)
    s += "".join(line(f"M{480 + k * 150} {y} Q{480 + k * 90} {y + 8} {480 + k * 40} {y + e}", 10, d) for k in (-1, 1) for y, e in ((560, 30), (630, 10), (700, -20))) + oval(480, 830, 13, 18, WHEAT[1]) + box(290, 890, 380, 100, 20, SLATE)
    s += at(big_front(WHEAT, BLACK, "short", eyes=(0, 0), shut="tight", mouth=mouth("teeth"), brow=-3, cheeks="#E27D6A"), 480, 300, 1.6)
    return s + "".join(line(f"M{480 + k * 210} {y} l{k * 60} {e}", 16, RED[0]) for k in (-1, 1) for y, e in ((520, -34), (580, 0)))


def loose():
    c, d = BLUE
    s = box(0, 0, 960, 960, 0, "#F6D7A6") + line("M480 380 L480 500", 84, WHEAT[1]) + fill("M400 470 L560 470 L560 560 L400 560 Z", WHEAT[0])
    s += fill("M380 456 Q480 620 580 456 C700 480 800 560 900 800 L740 880 L700 760 L740 990 L220 990 L260 760 L220 880 L60 800 C160 560 260 480 380 456 Z", c) + line("M380 456 Q480 620 580 456", 16, d)
    s += line("M330 640 C360 760 310 860 320 980 M630 640 C600 760 650 860 640 980 M440 680 C460 780 430 880 440 980 M530 690 C510 790 540 880 530 980 M260 760 L290 640 M700 760 L670 640", 10, d)
    return s + at(big_front(WHEAT, BLACK, "short", look=(0, 7), mouth=lips("flat"), brow=6), 480, 300, 1.6)


def shoe(c, d, old=False):
    s = fill("M150 640 C140 520 160 420 200 380 L380 380 C420 480 540 520 700 550 C820 570 850 610 850 660 L850 690 L150 690 Z", c) + fill("M700 550 C820 570 850 610 850 660 L850 690 L640 690 C640 620 660 580 700 550 Z", d) + box(140, 680, 720, 60, 24, PALE if not old else "#C9BBA0") + line("M150 716 L850 716", 10, RED[0] if not old else "#8A6A4A")
    s += oval(290, 384, 92, 22, INK) + fill("M198 380 L170 330 L220 340 L230 384 Z", d)
    if not old:
        s += "".join(line(f"M{370 + 56 * k} {440 + 26 * k} L{430 + 56 * k} {410 + 34 * k}", 16, PALE) for k in range(4)) + line("M390 420 q-60 -40 -20 -70 q40 0 20 70 q60 -60 80 -20 q0 40 -80 20", 12, PALE)
    return s


def new():
    s = room((SKY, "#A3C6DC"), 760) + box(120, 740, 720, 160, 10, RED[0]) + box(100, 740, 760, 40, 8, RED[1])
    s += shift(shoe(GREEN[0], GREEN[1]), 0, -10) + line("M200 390 L110 470", 8, SLATE) + fill("M60 450 L150 470 L140 580 L50 560 Z", PALE) + oval(100, 486, 9, 9, RED[0]) + line("M74 520 L126 530 M72 544 L110 552", 7, SLATE)
    return s + star(560, 300, 1.8) + star(760, 420, 1.3) + star(680, 220, 1.0)


def old():
    s = room((SKY, "#A3C6DC"), 760) + shadow(500, 770, 380, "#8AB2CB")
    s += shift(shoe("#8FA58F", "#758A75", True), 0, 20)
    s += fill("M760 600 C800 580 860 610 870 660 L880 700 L770 700 Z", "#3A2E28") + oval(836, 672, 40, 26, WHEAT[0]) + oval(858, 664, 13, 14, NAIL[WHEAT]) + line("M752 604 L774 650 L756 700", 9, "#5C6E5C")
    s += box(300, 530, 110, 96, 6, "#B07A4A") + "".join(line(f"M{308 + 24 * k} 522 l0 18 M{308 + 24 * k} 616 l0 18", 7, INK) for k in range(5)) + oval(520, 610, 40, 26, "#3A2E28") + line("M420 480 L440 520 M470 500 L452 540 M330 420 q30 50 -30 90", 12, "#D9CDB4") + line("M170 730 L120 800 M300 760 L290 800", 10, "#758A75")
    return s + "".join(line(f"M{x} 300 q-20 -30 0 -60 t0 -60", 12, "#93A35A") for x in (240, 340))


def big_apple(c, d, extra):
    return at(fill("M0 -150 C140 -250 290 -170 268 10 C250 190 120 260 0 210 C-120 260 -250 190 -268 10 C-290 -170 -140 -250 0 -150 Z", c) + extra, 480, 520, 1.0)


def fresh():
    s = room((MINT, "#9CCBA6"), 740) + shadow(480, 750, 250, "#84B58E")
    return s + big_apple(RED[0], RED[1], oval(-150, -70, 36, 60, "#F08A7C") + line("M0 -150 Q8 -230 50 -270", 24, WOOD[1]) + fill("M30 -216 C90 -300 190 -290 220 -250 C160 -180 90 -180 30 -216 Z", GREEN[0]) + line("M40 -216 L190 -252", 7, GREEN[1])) + drop(400, 420, 1.0, "#F6B9B0") + drop(610, 560, 1.1, "#F6B9B0") + drop(560, 400, .8, "#F6B9B0") + star(180, 300, 1.5, PALE) + star(800, 380, 1.2, PALE)


def rotten():
    s = room((MINT, "#9CCBA6"), 740) + oval(480, 756, 300, 28, "#6E5A2E")
    worm = line("M170 -40 C240 -60 250 -130 310 -120 C350 -112 350 -70 330 -60", 40, "#B7D36A") + oval(330, -74, 28, 28, "#B7D36A") + oval(338, -82, 6, 7, INK) + oval(318, -84, 6, 7, INK)
    a = big_apple("#9A5B35", "#7A4426", oval(-120, 60, 96, 80, "#6B3F22") + oval(-120, 60, 60, 48, "#A9B88A") + oval(80, 120, 56, 40, "#6B3F22") + oval(80, 120, 28, 18, "#A9B88A") + oval(160, -40, 46, 42, "#3A2418") + line("M0 -150 Q-10 -220 -40 -250", 22, "#5C3A22") + fill("M-40 -236 C-110 -250 -150 -200 -140 -170 C-90 -176 -60 -200 -40 -236 Z", "#8A7A3E") + line("M-60 -60 q30 20 60 0 M-20 -20 q30 20 60 0", 9, "#7A4426") + worm)
    fly = "".join(at(oval(0, 0, 18, 12, INK) + oval(-9, -15, 15, 9, STEEL2) + oval(11, -15, 15, 9, STEEL2), x, y, 1.4) + dots([(x + 34, y + 20), (x + 60, y + 14), (x + 84, y + 26)], INK, 5) for x, y in ((180, 280), (620, 190), (140, 520)))
    return s + a + fly + "".join(line(f"M{x} 270 q-26 -36 0 -72 t0 -50", 14, "#93A35A") for x in (330, 760))


TILES = things(
    ("big", big_), ("small", small), ("long", long_), ("short", short), ("thick", thick), ("thin", thin), ("heavy", heavy), ("light", light),
    ("clean", clean), ("dirty", dirty), ("wet", wet), ("dry", dry), ("sharp", sharp), ("blunt", blunt), ("tight", tight), ("loose", loose),
    ("new", new), ("old", old), ("fresh", fresh), ("rotten", rotten),
)

if __name__ == "__main__":
    save("quality-words", TILES)
