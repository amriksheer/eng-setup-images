#!/usr/bin/env python3
"""Draws the twenty "Containers and helpings", one still picture each, 960 x 960 WebP with no words.

Every label is "a ... of", and the thing in it is one that is always sold or served that way. Where the word is a part of a whole
(slice, pinch, handful, drop), the hand or the whole is there too.
Run: python3 draw-containers-and-helpings.py        the grid: python3 ../build-grid-gif.py containers-and-helpings
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "Containers and helpings"
COLS = 4
STILL = True


def on(c, inner, y=806, w=230):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 26, "#000000", 'fill-opacity=".09"') if w else "") + inner


def bottle_():
    g = "M420 250 L540 250 C540 330 630 350 630 450 L630 780 Q630 806 600 806 L360 806 Q330 806 330 780 L330 450 C330 350 420 330 420 250 Z"
    s = fill(g, "#DDF1F9") + fill("M330 450 L630 450 L630 780 Q630 806 600 806 L360 806 Q330 806 330 780 Z", WATER3) + oval(480, 450, 150, 20, "#C4E6F3") + box(330, 540, 300, 150, 0, NAVY[0]) + drop(480, 610, 1.5, PALE) + box(404, 170, 152, 86, 16, NAVY[0]) + line("M430 186 L430 240 M480 186 L480 240 M530 186 L530 240", 8, NAVY[1])
    return on(CREAM, s + line("M362 480 L362 770", 14, PALE, 'stroke-opacity=".7"') + f'<path d="{g}" fill="none" stroke="#9CC9DC" stroke-width="10"/>', 810, 180)


def jar():
    s = box(270, 290, 420, 510, 70, "#F3F6F2") + box(290, 380, 380, 400, 56, "#D9862B")
    r = [(340, 440), (440, 420), (560, 440), (620, 520), (330, 540), (450, 530), (550, 560), (360, 650), (480, 640), (600, 660), (400, 740), (530, 740)]
    s += "".join(at(fill("M-44 0 C-40 -40 40 -40 44 0 C30 34 -30 34 -44 0 Z", ("#7DA63A", "#B5442A", "#9DBB4A")[k % 3]), x, y, 1, 37 * k) for k, (x, y) in enumerate(r))
    s += box(250, 190, 460, 110, 26, RED[0]) + "".join(box(280 + 52 * k, 204, 14, 82, 6, RED[1]) for k in range(8)) + line("M312 340 L312 740", 16, PALE, 'stroke-opacity=".75"')
    return on(MINT, s, 806, 250)


def packet():
    s = fill("M150 330 L640 250 L700 660 L210 740 Z", RED[0]) + fill("M150 330 L640 250 L650 320 L160 400 Z", YELLOW[0]) + fill("M196 640 L686 560 L700 660 L210 740 Z", RED[1])
    b = lambda x, y, r=110: oval(x, y, r, r, "#C98A3E") + oval(x, y, r * .86, r * .86, "#E2AE62") + "".join(oval(x + r * .5 * math.cos(a), y + r * .5 * math.sin(a), 8, 8, "#A9692F") for a in (.2, 1.3, 2.5, 3.7, 5)) + oval(x, y, 8, 8, "#A9692F")     # noqa: E731
    s += at(b(0, 0, 118), 420, 495) + fill("M640 250 L664 280 L650 310 L676 340 L660 372 L688 400 L672 434 L698 462 L682 496 L708 526 L692 560 L714 590 L700 660 L760 650 L700 240 Z", LILAC)
    for k in range(3):
        s += at(oval(0, 0, 46, 112, "#C98A3E") + oval(-10, 0, 36, 100, "#E2AE62"), 700 + 44 * k, 440 + 4 * k, 1, -9)
    return on(LILAC, s + b(760, 730, 92), 826, 330)


def tin():
    s = fill("M280 270 L680 270 L680 760 C680 820 280 820 280 760 Z", STEEL) + fill("M280 360 L680 360 L680 680 C680 740 280 740 280 680 Z", GREEN[0]) + oval(480, 560, 120, 110, PALE) + "".join(at(oval(0, 0, 40, 26, "#B5442A") + oval(-10, -8, 12, 6, "#E08A6C"), x, y, 1, a) for x, y, a in ((440, 530, 30), (520, 540, -30), (480, 600, 5)))
    s += oval(480, 270, 200, 50, STEEL2) + oval(480, 276, 176, 40, "#8E3020") + "".join(oval(x, y, 30, 17, "#B5442A") for x, y in ((370, 276), (430, 262), (490, 284), (550, 264), (600, 280), (430, 296), (540, 300)))
    s += at(oval(0, 0, 196, 62, STEEL2) + oval(0, -4, 176, 50, STEEL3) + ring(-50, -8, 34, 12, STEEL2), 640, 170, .9, 38)
    return on(SAND, s, 806, 230)


def bunch():
    f = load("fruits_1b", "fruits-1", "draw-fruits-1.py")
    return f.grapes()


def slice_():
    s = oval(480, 640, 370, 130, STONE[0]) + oval(480, 626, 370, 126, PALE)
    p = lambda a0, a1, dx, dy: fill(f"M{440 + dx} {600 + dy} " + " ".join(f"L{440 + dx + 300 * math.cos(math.radians(a)):.0f} {600 + dy + 104 * math.sin(math.radians(a)):.0f}" for a in range(a0, a1 + 1, 5)) + " Z", "#F3C24B")     # noqa: E731
    s += oval(440, 612, 310, 112, "#B9762A") + oval(440, 600, 310, 108, "#D9963F") + oval(440, 600, 280, 92, "#F3C24B") + "".join(oval(x, y, 32, 14, RED[0]) for x, y in ((260, 590), (340, 640), (350, 560), (470, 656), (440, 540), (240, 620)))
    s += fill("M440 600 L760 520 L770 660 Z", PALE) + fill("M440 600 L758 556 L762 600 L770 660 Z", "#F4EFE4")
    sl = fill("M0 0 L330 -70 Q356 20 330 110 Z", "#D9963F") + fill("M0 0 L296 -60 Q316 20 296 96 Z", "#F3C24B") + oval(200, -10, 36, 26, RED[0]) + oval(250, 50, 34, 24, RED[0]) + oval(130, 20, 30, 20, RED[0]) + oval(180, 46, 12, 9, GREEN[0]) + oval(260, -20, 12, 9, GREEN[0])
    s += at(sl, 440, 420, 1.15, -14) + line("M470 470 L480 560 M560 480 L566 560 M650 470 L650 540", 10, "#F3C24B")
    return on(SKY, s, 760, 0)


def loaf():
    s = fill("M130 480 C90 350 200 300 300 310 L720 310 C850 310 870 420 830 480 L830 740 Q830 780 790 780 L170 780 Q130 780 130 740 Z", "#C98A3E") + fill("M130 480 C90 350 200 290 300 300 C410 300 480 370 450 480 L450 740 Q450 780 410 780 L170 780 Q130 780 130 740 Z", "#A9692F") + fill("M156 474 C130 370 210 326 296 330 C380 330 440 380 424 474 L424 730 Q424 756 400 756 L180 756 Q156 756 156 730 Z", "#F7E3BC")
    s += "".join(line(f"M{540 + 90 * k} 330 Q{590 + 90 * k} 380 {560 + 90 * k} 440", 16, "#E2AE62") for k in range(3)) + "".join(oval(x, y, 9, 6, "#E3C690") for x, y in ((230, 420), (330, 470), (260, 560), (360, 620), (220, 680), (330, 700), (300, 390)))
    return on(MINT, s, 794, 350)


def bar():
    s = ""
    for r in range(3):
        for k in range(4):
            x, y = 210 + 135 * k, 190 + 118 * r
            s += box(x, y, 131, 114, 10, "#6B3E22") + box(x + 14, y + 12, 103, 86, 8, "#8A5430") + line(f"M{x + 22} {y + 22} L{x + 100} {y + 22}", 8, "#A86C42")
    s += fill("M180 470 L240 500 L300 464 L360 504 L420 466 L480 504 L540 464 L600 504 L660 466 L720 502 L780 470 L780 560 L180 560 Z", STEEL3) + fill("M180 530 L780 530 L780 790 L180 790 Z", PURPLE[0]) + box(180, 600, 600, 100, 0, YELLOW[0])
    return on(CREAM, turn(s, -8, 480, 490), 0, 0)


def cup_():
    s = oval(480, 760, 300, 46, STONE[1]) + oval(480, 748, 300, 44, PALE) + line("M660 480 C800 470 800 660 640 650", 44, NAVY[1]) + fill("M270 400 L690 400 C690 640 610 740 480 740 C350 740 270 640 270 400 Z", NAVY[0]) + oval(480, 400, 210, 48, NAVY[1]) + oval(480, 404, 182, 34, "#B26A35") + line("M310 460 C316 560 340 620 370 660", 16, "#8DB4D6")
    return on(PINK, s + steam((420, 540), 330, .1, "#D9A89A", 18, 62), 0, 0)


def spoon():
    s = line("M560 560 L880 250", 44, STEEL2) + line("M566 548 L880 244", 16, STEEL3) + at(oval(0, 0, 220, 130, STEEL2) + oval(0, -8, 200, 112, STEEL), 390, 660, 1, -20)
    s += fill("M200 650 C240 560 320 500 380 480 C450 500 540 560 580 590 C540 690 460 730 350 740 C270 750 210 720 200 650 Z", PALE) + fill("M380 480 C450 500 540 560 580 590 C540 690 460 730 350 740 C470 680 460 560 380 480 Z", "#E9E5DC") + "".join(box(x, y, 13, 13, 2, "#CFC8BA", f'transform="rotate(30 {x} {y})"') for x, y in ((300, 600), (360, 550), (400, 620), (330, 680), (450, 640), (260, 660), (430, 570), (490, 610), (390, 690)))
    return on("#C9DFE9", s, 0, 0)


def pinch():
    c, d = WHEAT
    h = line("M900 60 L640 300", 150, c) + line("M1000 0 L830 130", 190, NAVY[1], BUTT) + fill("M560 220 C660 160 780 260 740 380 C700 450 600 450 550 390 Z", c)
    h += line("M700 380 C660 470 600 480 560 470", 58, d) + line("M690 330 C640 440 570 440 520 420", 58, c)
    h += line("M640 250 C540 250 480 330 470 440", 62, c) + oval(470, 446, 15, 20, NAIL[WHEAT]) + line("M640 380 C560 420 520 460 500 500", 64, c) + oval(494, 508, 18, 15, NAIL[WHEAT])
    s = h + "".join(oval(x, y, 9, 9, PALE) for x, y in ((478, 540), (460, 580), (492, 600), (474, 640), (450, 670), (500, 680), (480, 710), (440, 620), (510, 640)))
    s += oval(480, 760, 260, 46, "#C2413A") + fill("M220 760 C226 850 330 880 480 880 C630 880 734 850 740 760 A260 46 0 0 1 220 760 Z", RED[0]) + oval(480, 764, 232, 34, PALE) + fill("M330 762 Q480 690 630 762 Z", PALE)
    return on("#AFCBB8", shift(s, 0, -10), 0, 0)


def bowl_():
    s = fill("M170 440 L790 440 C790 650 650 770 480 770 C310 770 170 650 170 440 Z", ORANGE[0]) + fill("M650 440 L790 440 C790 650 650 770 480 770 C610 700 660 570 650 440 Z", ORANGE[1]) + box(390, 756, 180, 36, 14, ORANGE[1]) + oval(480, 440, 310, 78, ORANGE[1])
    s += fill("M196 440 C240 330 340 290 480 290 C620 290 720 330 764 440 C700 510 260 510 196 440 Z", "#FBF7EC")
    import random
    r = random.Random(4)
    for k in range(60):
        x = 480 + r.uniform(-250, 250)
        lim = 440 - 140 * math.sqrt(max(0, 1 - ((x - 480) / 290) ** 2))
        y = r.uniform(lim + 14, 474)
        s += at(oval(0, 0, 14, 6, "#E3DBC6"), x, y, 1, r.uniform(-60, 60))
    return on(LILAC, s + steam((400, 480, 560), 270, .2, PALE, 16, 46), 796, 220)


def glass_():
    return on("#BFD9C9", glass(480, 800, 2.1, .78, PALE) + oval(480, 390, 150, 26, "#EDE6D8") + line("M350 430 L386 740", 16, "#DCE8E2"), 806, 190)


def plate_():
    s = plate(480, 660, 380)
    return on(SKY, s + samosa(330, 560, 1.25) + samosa(630, 560, 1.25) + samosa(480, 600, 1.35), 0, 0)


def box_():
    s = fill("M150 480 L810 480 L770 780 L190 780 Z", RED[0]) + fill("M150 480 L810 480 L800 552 L160 552 Z", RED[1]) + box(440, 552, 80, 228, 0, YELLOW[0])
    s += fill("M190 330 L770 330 L810 480 L150 480 Z", "#8E2A20") + "".join(laddoo(260 + 110 * k, 380 + 6 * (k % 2), 54) for k in range(5)) + "".join(laddoo(210 + 108 * k, 450, 58) for k in range(6)) + fill("M150 490 L810 490 L800 560 L160 560 Z", RED[1])
    s += fill("M190 330 L770 330 L810 180 L150 180 Z", RED[0]) + fill("M210 312 L750 312 L780 200 L180 200 Z", YELLOW[0])
    return on(MINT, s, 794, 330)


def bag_():
    s = fill("M250 300 C200 420 170 620 210 760 Q220 800 270 800 L690 800 Q740 800 750 760 C790 620 760 420 710 300 Z", "#D9B27A") + fill("M600 300 L710 300 C760 420 790 620 750 760 Q740 800 690 800 L600 800 C680 640 660 460 600 300 Z", "#C2965A") + "".join(line(f"M{270 + 60 * k} 420 L{260 + 62 * k} 780", 5, "#C2965A") for k in range(8))
    s += oval(480, 300, 240, 64, "#A97C44") + fill("M262 300 C300 210 400 180 480 180 C560 180 660 210 698 300 C640 350 320 350 262 300 Z", "#FBF7EC") + "".join(at(oval(0, 0, 14, 6, "#DDD3B8"), x, y, 1, a) for x, y, a in ((330, 280, 20), (380, 240, -30), (430, 300, 60), (460, 220, 10), (520, 270, -40), (560, 220, 30), (600, 290, 0), (640, 270, 50), (400, 310, -10), (500, 320, 25), (560, 320, -50)))
    s += '<path d="M240 300 A240 64 0 0 0 720 300" fill="none" stroke="#EBCB9A" stroke-width="40" stroke-linecap="round"/>' + at(fill("M0 -60 C10 -20 10 40 0 70 C-10 40 -10 -20 0 -60 Z", GREEN[0]) + "".join(at(oval(0, -16, 9, 20, GREEN[0]), 0, -40 + 26 * k, 1, g * 50) for k in range(4) for g in (-1, 1)), 480, 580, 1.4)
    return on(PINK, s, 806, 300)


def handful():
    c, d = BROWN
    s = line("M180 960 L330 700", 150, c) + line("M130 1010 L230 850", 200, GREEN[1], BUTT) + fill("M250 700 C230 560 330 540 480 560 C640 540 760 520 800 560 C800 700 680 790 520 800 C380 810 270 790 250 700 Z", d)
    n = lambda x, y, a, z=1: at(oval(-34, 0, 44, 36, "#D9A35A") + oval(34, 0, 44, 36, "#D9A35A") + line("M-60 -8 Q0 14 60 -8 M-40 16 L-20 20 M20 20 L44 14", 5, "#B07C38"), x, y, z, a)     # noqa: E731
    s += n(400, 520, 10) + n(520, 510, -20) + n(640, 520, 14) + n(460, 440, 24) + n(580, 436, -10) + n(520, 370, 40) + n(340, 570, -30) + n(700, 570, 30)
    s += fill("M250 690 C260 620 330 610 420 640 C540 660 680 640 780 580 C850 560 860 610 810 650 C760 760 640 820 500 820 C360 820 250 790 250 690 Z", c) + line("M700 640 L820 560 M660 690 L820 630 M600 740 L770 710", 50, c) + line("M690 664 L770 612 M640 716 L760 670", 5, d) + line("M280 690 C240 600 260 540 300 500", 60, c) + oval(304, 494, 18, 22, NAIL[BROWN])
    return on(SKY, s, 0, 0)


def pile():
    cs = (NAVY, YELLOW, RED, GREEN, PURPLE, ORANGE)
    s = ""
    for k, c in enumerate(cs):
        w = (560, 500, 540, 440, 480, 400)[k]
        x = 480 - w / 2 + (0, 26, -20, 14, -26, 8)[k]
        y = 716 - 96 * k
        s += box(x, y, w, 90, 14, c[0]) + box(x + 40, y + 12, w - 40, 66, 4, PALE) + line(f"M{x + 60} {y + 34} L{x + w - 10} {y + 34} M{x + 60} {y + 56} L{x + w - 10} {y + 56}", 5, STONE[0]) + box(x, y, 60, 90, 14, c[1])
    return on(CREAM, s, 812, 330)


def drop_():
    s = box(380, 84, 200, 190, 90, RED[0]) + box(400, 250, 160, 60, 14, RED[1]) + fill("M430 306 L530 306 L510 560 L450 560 Z", "#F1F6F4") + fill("M436 400 L524 400 L510 560 L450 560 Z", "#E0A93A") + line("M452 330 L464 540", 9, PALE)
    s += drop(480, 660, 2.0, "#E0A93A") + oval(462, 680, 9, 16, "#F8DDA0") + oval(480, 850, 170, 26, "#CFA13C") + oval(480, 846, 110, 14, "#E9C160")
    return on(LILAC, s, 0, 0)


def carton():
    s = fill("M300 380 L560 380 L560 810 L300 810 Z", PALE) + fill("M560 380 L700 340 L700 770 L560 810 Z", "#CBD8E2") + fill("M300 380 L340 250 L600 250 L560 380 Z", NAVY[0]) + fill("M560 380 L600 250 L700 340 Z", NAVY[1]) + fill("M336 180 L604 180 L604 254 L336 254 Z", "#5B8DBD") + box(300, 640, 260, 170, 0, NAVY[0]) + fill("M560 640 L700 600 L700 770 L560 810 Z", NAVY[1])
    s += oval(430, 510, 88, 92, SKY) + drop(430, 506, 1.7, PALE) + line("M418 526 q-8 -16 4 -34", 7, STONE[0]) + oval(630, 300, 30, 20, RED[0]) + oval(630, 292, 30, 18, "#E8705F")
    return on(MINT, s, 816, 240)


TILES = things(("a bottle of", bottle_), ("a glass of", glass_), ("a cup of", cup_), ("a carton of", carton), ("a jar of", jar), ("a tin of", tin), ("a packet of", packet), ("a box of", box_),
               ("a bag of", bag_), ("a bowl of", bowl_), ("a plate of", plate_), ("a spoon of", spoon), ("a loaf of", loaf), ("a slice of", slice_), ("a bar of", bar), ("a bunch of", bunch),
               ("a pinch of", pinch), ("a handful of", handful), ("a drop of", drop_), ("a pile of", pile))

if __name__ == "__main__":
    save("containers-and-helpings", TILES)
