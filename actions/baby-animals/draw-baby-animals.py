#!/usr/bin/env python3
"""Draws the twenty "Baby animals", one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-baby-animals.py        the grid: python3 ../build-grid-gif.py baby-animals
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Baby animals"
COLS = 4
STILL = True

CREAM, SKY, MINT, PINK, LILAC = "#FBEFD2", "#D3E7F2", "#D9EDD3", "#FBE0DA", "#E6DEF3"
BLUSH_, NOSE = "#F2A298", "#4A2E28"


def on(c, inner, y=812, w=230):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 28, "#000000", 'fill-opacity=".10"') if w else "") + inner


def eyes(gap=74, y=0, q=24, c=INK):
    return "".join(oval(k * gap, y, q, q * 1.18, c) + oval(k * gap - q * .3, y - q * .4, q * .36, q * .4, PALE) for k in (-1, 1))


def muzzle(y, c, nose=NOSE, rx=74, ry=54, w=26):
    return oval(0, y, rx, ry, c) + oval(0, y - ry * .42, w, w * .7, nose) + line(f"M0 {y - ry * .2:.0f} L0 {y + ry * .22:.0f} M-24 {y + ry * .22:.0f} Q-12 {y + ry * .5:.0f} 0 {y + ry * .22:.0f} Q12 {y + ry * .5:.0f} 24 {y + ry * .22:.0f}", 7, NOSE)


def cheeks(gap=110, y=50, c=BLUSH_):
    return oval(-gap, y, 24, 16, c) + oval(gap, y, 24, 16, c)


def sitting(c, c2, belly, head, tail="", feet=None):
    """An animal that sits and looks at us; the head is drawn on 0 0, about 300 wide."""
    s = tail + fill("M340 560 C300 660 300 800 380 812 L580 812 C660 800 660 660 620 560 Z", c) + oval(330, 760, 74, 56, c2) + oval(630, 760, 74, 56, c2) + oval(480, 690, 84, 100, belly)
    s += "".join(line(f"M{x} 640 L{x} 790", 62, c) + oval(x, 800, 42, 26, feet or belly) for x in (424, 536))
    return s + at(head, 480, 400, 1.12)


def standing(c, c2, head, hoof=INK, patch="", tail="", leg=170, x=600, y=330, z=.86, body=(230, 128)):
    """An animal that stands sideways, with its face turned to us."""
    top = 800 - leg
    s = "".join(line(f"M{k} {top - 40} L{k} 780", 50, c2) + line(f"M{k} 786 L{k} 800", 50, hoof) for k in (300, 560))
    s += tail + oval(430, top - 70, body[0], body[1], c) + patch
    s += "".join(line(f"M{k} {top - 40} L{k} 780", 54, c) + line(f"M{k} 786 L{k} 800", 54, hoof) for k in (246, 500))
    return s + line(f"M560 {top - 110} L{x} {y + 60}", 120, c) + at(head, x, y, z)


def puppy():
    h = fill("M-120 -130 C-230 -130 -230 60 -170 90 C-120 100 -110 0 -90 -60 Z M120 -130 C230 -130 230 60 170 90 C120 100 110 0 90 -60 Z", WOOD[1]) + oval(0, 0, 152, 146, WOOD[0]) + fill("M20 -140 C120 -140 160 -60 146 20 C120 60 60 60 30 10 C10 -40 0 -100 20 -140 Z", "#E8C496") + eyes(66, -14) + muzzle(66, PALE) + fill("M-14 100 L14 100 L12 136 Q0 150 -12 136 Z", TONGUE)
    return on(MINT, sitting(WOOD[0], WOOD[1], PALE, h, tail=line("M610 760 Q740 740 730 620", 40, WOOD[0])))


def kitten():
    c, d = "#F0A050", "#D67F2C"
    h = "".join(fill(f"M{k * 140} -40 L{k * 150} -210 L{k * 30} -130 Z", c) + fill(f"M{k * 122} -80 L{k * 130} -170 L{k * 66} -126 Z", "#F9C9C0") for k in (-1, 1)) + oval(0, 0, 158, 140, c)
    h += line("M0 -138 L0 -84 M-40 -132 L-34 -88 M40 -132 L34 -88", 15, d) + line("M-154 10 L-110 14 M-150 44 L-108 38 M154 10 L110 14 M150 44 L108 38", 12, d) + eyes(66, -6, 27) + muzzle(58, PALE, "#E27D7D", 62, 42, 16) + line("M-70 56 L-190 40 M-70 70 L-186 84 M70 56 L190 40 M70 70 L186 84", 5, PALE)
    return on(LILAC, sitting(c, d, PALE, h, tail=line("M620 770 Q780 760 740 620 Q720 560 770 530", 38, d)))


def calf():
    c = "#F4EDE2"
    h = "".join(fill(f"M{k * 110} -60 C{k * 180} -120 {k * 250} -70 {k * 220} -20 C{k * 190} 10 {k * 140} 0 {k * 110} -20 Z", "#8A5636") for k in (-1, 1)) + fill("M-124 -90 C-120 -160 120 -160 124 -90 L104 90 C90 150 -90 150 -104 90 Z", c) + fill("M20 -140 C110 -150 130 -80 118 0 C80 30 40 10 30 -30 C10 -80 0 -120 20 -140 Z", "#8A5636") + oval(0, 96, 104, 70, "#F2B7AE") + oval(-40, 86, 13, 18, "#A8625C") + oval(40, 86, 13, 18, "#A8625C") + line("M-30 130 Q0 146 30 130", 7, "#A8625C") + eyes(66, -20, 22)
    patch = fill("M250 500 C330 480 360 560 320 610 C260 640 220 600 230 540 Z", "#8A5636") + fill("M430 440 C500 430 560 470 540 520 C500 560 440 540 420 500 Z", "#8A5636")
    return on(SKY, standing(c, "#D9CDBB", h, NOSE, patch, line("M206 520 Q140 600 160 690", 18, "#D9CDBB") + oval(162, 706, 20, 32, "#8A5636")), 816, 260)


def kid():
    c, d = "#B9784A", "#8A5636"
    h = "".join(fill(f"M{k * 100} -40 C{k * 170} -30 {k * 220} 60 {k * 180} 130 C{k * 130} 110 {k * 100} 40 {k * 90} 0 Z", d) + line(f"M{k * 40} -120 Q{k * 50} -170 {k * 70} -190", 24, "#D9CDBB") for k in (-1, 1)) + fill("M-104 -80 C-100 -150 100 -150 104 -80 L70 110 C54 150 -54 150 -70 110 Z", c) + fill("M-24 -134 L24 -134 L40 60 L-40 60 Z", PALE) + oval(0, 100, 62, 46, PALE) + oval(-20, 88, 8, 12, NOSE) + oval(20, 88, 8, 12, NOSE) + line("M-20 118 Q0 130 20 118", 6, NOSE) + eyes(66, -20, 21) + fill("M-16 146 L0 190 L16 146 Z", d)
    return on(CREAM, standing(c, d, h, INK, fill("M330 470 C420 440 480 500 460 560 C400 600 320 560 330 470 Z", PALE), fill("M206 480 L150 420 L190 530 Z", d), leg=190, body=(210, 108)), 816, 250)


def lamb():
    w = "#F7F2E8"
    fleece = "".join(oval(x, y, q, q, w) for x, y, q in ((250, 560, 84), (330, 490, 90), (430, 470, 92), (530, 500, 86), (580, 570, 76), (300, 630, 84), (410, 640, 90), (520, 630, 84), (420, 560, 130)))
    legs = "".join(line(f"M{x} 660 L{x} 790", 42, INK) for x in (290, 350, 490, 550))
    h = "".join(fill(f"M{k * 80} -20 C{k * 150} -50 {k * 200} -10 {k * 190} 30 C{k * 150} 40 {k * 100} 30 {k * 80} 10 Z", INK) for k in (-1, 1)) + fill("M-90 -60 C-90 -120 90 -120 90 -60 L64 100 C46 140 -46 140 -64 100 Z", "#3A2C2A") + "".join(oval(x, y, q, q, w) for x, y, q in ((-60, -100, 46), (0, -122, 54), (60, -100, 46), (-20, -80, 40), (30, -80, 40)))
    h += "".join(oval(k * 40, 6, 19, 22, PALE) + oval(k * 40, 8, 11, 14, INK) for k in (-1, 1)) + line("M-14 84 L0 94 L14 84 M0 94 L0 108", 7, "#F2B7AE")
    return on(MINT, legs + fleece + at(h, 640, 430, 1.0), 806, 260)


def foal():
    c, d = "#A8683C", "#7E4A28"
    h = "".join(fill(f"M{k * 40} -120 L{k * 90} -210 L{k * 96} -100 Z", c) for k in (-1, 1)) + fill("M-92 -90 C-90 -150 90 -150 92 -90 L66 110 C54 170 -54 170 -66 110 Z", c) + fill("M-22 -130 L22 -130 L16 60 L-16 60 Z", PALE) + oval(0, 118, 66, 50, "#E8C9AE") + oval(-24, 110, 9, 13, NOSE) + oval(24, 110, 9, 13, NOSE) + line("M-20 140 Q0 150 20 140", 6, NOSE) + eyes(62, -26, 21) + fill("M-40 -140 C-30 -200 30 -200 44 -140 C30 -90 0 -100 -10 -70 C-30 -90 -44 -110 -40 -140 Z", INK)
    s = standing(c, d, h, INK, "", line("M220 450 Q130 500 150 640", 44, INK), leg=300, x=620, y=290, z=.8, body=(200, 100))
    return on(SKY, line("M600 330 Q560 380 540 440", 60, INK) + s, 816, 250)


def piglet():
    c, d = "#F5B3AE", "#E58E8A"
    h = "".join(fill(f"M{k * 60} -110 L{k * 150} -170 L{k * 136} -50 Z", d) for k in (-1, 1)) + oval(0, 0, 146, 134, c) + oval(0, 40, 66, 50, d) + oval(-24, 40, 11, 17, "#A8504E") + oval(24, 40, 11, 17, "#A8504E") + eyes(76, -30, 20) + line("M-30 104 Q0 122 30 104", 7, "#A8504E")
    return on(CREAM, standing(c, d, h, "#A8504E", "", f'<path d="M206 540 q-50 -10 -46 -46 q10 -30 36 -10 q10 30 -30 36" fill="none" stroke="{d}" stroke-width="15" stroke-linecap="round"/>', leg=120, x=610, y=480, z=1.0, body=(230, 146)), 816, 260)


def bunny():
    c = "#F3EDE6"
    h = "".join(at(oval(0, 0, 46, 140, c) + oval(0, 10, 24, 104, "#F6BDB8"), k * 66, -210, 1, k * 9) for k in (-1, 1)) + oval(0, 0, 140, 124, c) + eyes(62, -14, 23) + cheeks(96, 40, "#F6BDB8") + fill("M-18 26 L18 26 L0 46 Z", "#E27D7D") + line("M0 46 L0 60 M-22 60 Q-10 76 0 60 Q10 76 22 60", 7, NOSE) + box(-15, 70, 30, 26, 5, PALE)
    s = oval(480, 680, 160, 130, c) + oval(650, 740, 46, 44, PALE) + oval(480, 700, 92, 90, PALE) + oval(390, 800, 70, 32, c) + oval(570, 800, 70, 32, c)
    return on(PINK, s + at(h, 480, 480, 1.05) + line("M436 640 L460 700 M524 640 L500 700", 44, "#E9E0D6"), 820)


def fluffy(c, c2, beak, feet, x=480, y=0):
    s = "".join(line(f"M{k} 740 L{k} 812 M{k} 812 l-30 14 M{k} 812 l30 14 M{k} 812 l0 18", 14, feet) for k in (430, 530))
    s += oval(480, 600, 200, 180, c) + oval(480, 330, 146, 138, c) + fill("M288 560 C230 600 240 700 320 710 C360 680 350 600 330 560 Z", c2) + fill("M672 560 C730 600 720 700 640 710 C600 680 610 600 630 560 Z", c2)
    return s + "".join(oval(480 + k * 62, 316, 20, 24, INK) + oval(480 + k * 62 - 6, 307, 7, 9, PALE) for k in (-1, 1))


def chick():
    s = line("M470 200 q-10 -40 -30 -46 M484 196 q4 -40 20 -54", 12, YELLOW[1]) + fluffy(YELLOW[0], YELLOW[1], ORANGE[0], ORANGE[0]) + fill("M448 350 L512 350 L480 396 Z", ORANGE[0]) + oval(390, 366, 22, 15, "#F4A56B") + oval(570, 366, 22, 15, "#F4A56B")
    egg = fill("M220 700 L280 660 L330 720 L390 664 L450 724 L510 664 L570 720 L630 660 L690 716 L740 680 C740 780 640 850 480 850 C320 850 220 780 220 700 Z", PALE) + fill("M690 716 L740 680 C740 780 640 850 480 850 C600 830 680 780 690 716 Z", STONE[0])
    return on(SKY, s + egg, 846, 250)


def side_bird(c, c2, beak, neck=60, long=0):
    """A young water bird, seen from the side."""
    s = "".join(line(f"M{x} 730 L{x} 812 M{x} 812 L{x + 46} 816", 18, beak) for x in (440, 520))
    s += fill("M210 560 C200 520 180 500 170 470 C230 490 270 500 330 490 C420 440 560 440 640 520 C700 600 660 740 500 750 C330 760 230 690 210 560 Z", c)
    s += line(f"M600 540 Q{640 + long * .2} {470 - long * .4} {620} {360 - long}", 130 - long * .2, c) + oval(630, 320 - long, 112, 104, c)
    s += fill(f"M716 {306 - long} C780 {300 - long} 836 {322 - long} 840 {344 - long} C800 {362 - long} 740 {362 - long} 712 {350 - long} Z", beak) + oval(666, 296 - long, 18, 21, INK) + oval(660, 288 - long, 6, 7, PALE)
    return s + fill("M330 570 C420 520 520 540 560 610 C510 690 380 700 330 640 C346 620 330 600 330 570 Z", c2)


def duckling():
    return on(MINT, side_bird(YELLOW[0], YELLOW[1], ORANGE[0]) + line("M600 224 q-20 -30 -44 -30", 14, YELLOW[1]), 826, 230)


def cygnet():
    return on(LILAC, side_bird("#B4B1AE", "#94908C", "#55505A", long=90) + fill("M714 210 L740 214 L716 262 Z", INK), 826, 230)


def owlet():
    c, d = "#B9A08A", "#8E745E"
    s = oval(480, 580, 210, 236, c) + "".join(fill(f"M{480 + k * 180} 480 C{480 + k * 260} 560 {480 + k * 250} 720 {480 + k * 150} 770 C{480 + k * 130} 680 {480 + k * 130} 560 {480 + k * 180} 480 Z", d) for k in (-1, 1)) + oval(480, 640, 126, 150, "#EDE0CF") + "".join(line(f"M{x} {y} q14 18 28 0", 9, d) for y in (590, 640, 690) for x in (410, 466, 522))
    s += oval(480, 360, 206, 180, c) + "".join(oval(480 + k * 80, 360, 92, 92, "#EDE0CF") + oval(480 + k * 74, 360, 58, 58, YELLOW[0]) + oval(480 + k * 74, 360, 34, 36, INK) + oval(480 + k * 74 - 12, 346, 11, 12, PALE) + fill(f"M{480 + k * 90} 210 L{480 + k * 180} 150 L{480 + k * 170} 270 Z", d) for k in (-1, 1)) + fill("M456 400 L504 400 L480 452 Z", ORANGE[1])
    return on(CREAM, s + line("M200 826 L760 826", 36, WOOD[1]) + "".join(line(f"M{x} 812 v24", 15, ORANGE[1]) for x in (410, 434, 458, 502, 526, 550)), 0, 0)


def fawn():
    c, d = "#C98A4B", "#A66C34"
    h = "".join(fill(f"M{k * 80} -70 C{k * 150} -160 {k * 230} -130 {k * 220} -70 C{k * 180} -30 {k * 120} -30 {k * 86} -40 Z", c) + fill(f"M{k * 110} -74 C{k * 150} -124 {k * 200} -110 {k * 196} -76 C{k * 170} -52 {k * 130} -52 {k * 110} -74 Z", "#F6D9C0") for k in (-1, 1)) + fill("M-104 -70 C-100 -140 100 -140 104 -70 L62 100 C46 142 -46 142 -62 100 Z", c) + oval(0, 90, 52, 42, "#F9EBDA") + oval(0, 72, 22, 16, INK) + line("M0 86 L0 100 M-16 104 Q0 114 16 104", 6, NOSE) + eyes(64, -20, 24)
    spots = "".join(oval(x, y, 15, 13, "#F9EBDA") for x, y in ((300, 420), (360, 390), (430, 400), (330, 470), (400, 450), (470, 440), (270, 480)))
    return on(MINT, standing(c, d, h, INK, spots, fill("M230 420 L170 360 L170 440 Z", PALE), leg=300, x=620, y=290, z=.8, body=(200, 96)), 816, 250)


def cub():
    c, d = "#E9B25A", "#C98A3B"
    h = "".join(oval(k * 118, -100, 56, 54, c) + oval(k * 118, -96, 32, 30, "#F9DDB0") for k in (-1, 1)) + oval(0, 0, 152, 142, c) + eyes(66, -16, 24) + muzzle(62, "#FBEBD0", NOSE, 72, 52, 26) + line("M-30 -130 L-24 -100 M0 -138 L0 -104 M30 -130 L24 -100", 12, d)
    return on(SAND_, sitting(c, d, "#F9DDB0", h, tail=line("M620 780 Q760 780 760 660", 26, c) + oval(760, 640, 34, 42, "#8A5636")))


SAND_ = "#F6E8C8"


def joey():
    c, d = "#C08A5C", "#9A683E"
    s = fill("M200 250 C260 200 700 200 760 250 L800 970 L160 970 Z", c) + oval(480, 640, 260, 250, "#E3BE97") + fill("M250 590 C330 660 630 660 710 590 C730 760 640 860 480 860 C320 860 230 760 250 590 Z", d) + line("M250 590 C330 660 630 660 710 590", 26, "#7E5230")
    h = "".join(at(oval(0, 0, 44, 110, c) + oval(0, 8, 24, 80, "#F6C9B4"), k * 78, -160, 1, k * 16) for k in (-1, 1)) + fill("M-104 -40 C-100 -120 100 -120 104 -40 C100 40 60 110 0 110 C-60 110 -100 40 -104 -40 Z", c) + oval(0, 64, 40, 30, "#F3DCC4") + oval(0, 50, 22, 15, INK) + eyes(56, -20, 20)
    paws = "".join(oval(480 + k * 90, 632, 34, 28, d) for k in (-1, 1))
    mask = fill("M250 590 C330 660 630 660 710 590 C730 760 640 860 480 860 C320 860 230 760 250 590 Z", d)
    return on(PINK, s + at(h, 480, 500, 1.15) + mask + line("M250 590 C330 660 630 660 710 590", 26, "#7E5230") + paws, 0, 0)


def tadpole():
    s = waves(84, "#9CD3E8", .3, 0) + line("M60 700 Q120 560 90 430 M860 860 Q820 700 880 560 M800 860 Q780 760 740 700", 20, "#6FB08A")
    t = lambda z, c, c2: fill("M60 -20 C-80 -10 -150 -80 -240 -40 C-330 0 -340 60 -420 30 C-350 100 -290 70 -230 50 C-150 30 -80 60 60 60 Z", c2) + line("M20 14 C-80 20 -160 -20 -240 6 C-300 30 -330 50 -370 50", 24, c) + oval(130, 20, 130, 106, c) + oval(180, -20, 26, 28, PALE) + oval(188, -20, 14, 16, INK) + line("M206 50 Q230 60 246 40", 8, PALE)
    return s + at(t(1, "#4F5B3A", "#7E8F5A"), 560, 420, 1.0, -8) + at(t(1, "#4F5B3A", "#7E8F5A"), 380, 720, .55, 10) + "".join(ring(x, y, q, 7, PALE) for x, y, q in ((760, 220, 18), (800, 170, 12), (250, 250, 16)))


def caterpillar():
    lf = fill("M40 760 C200 560 700 540 930 700 C760 880 240 900 40 760 Z", GREEN[0]) + line("M60 760 Q480 720 900 704", 12, GREEN[1])
    s = "".join(line(f"M{x} {y + 60} v44", 16, INK) for x, y in ((220, 610), (330, 570), (440, 590), (550, 610)))
    for k, (x, y) in enumerate(((210, 620), (320, 570), (430, 590), (540, 620), )):
        s += oval(x, y, 82, 82, "#A9CF4A" if k % 2 else "#C9DE5E") + oval(x, y - 34, 20, 14, YELLOW[1])
    h = line("M-30 -90 Q-50 -150 -90 -170 M30 -90 Q50 -150 90 -170", 11, INK) + oval(-92, -172, 15, 15, RED[0]) + oval(92, -172, 15, 15, RED[0]) + oval(0, 0, 112, 108, "#A9CF4A") + eyes(42, -14, 21) + line("M-30 40 Q0 66 30 40", 9, INK) + cheeks(76, 26, "#F4C56B")
    return on(SKY, lf + s + at(h, 680, 520, 1.12), 0, 0)


def baby_elephant():
    c, d = "#A9B4C2", "#8794A5"
    s = "".join(line(f"M{x} 640 L{x} 780", 84, d if k % 2 else c) for k, x in enumerate((330, 420, 540, 620))) + oval(470, 590, 240, 170, c) + line("M236 560 Q190 600 196 670", 16, d) + "".join(oval(x + a, 806, 11, 9, "#EDE7DA") for x in (330, 620) for a in (-24, 0, 24))
    h = "".join(fill(f"M{k * 90} -110 C{k * 260} -190 {k * 310} 0 {k * 230} 90 C{k * 170} 120 {k * 110} 80 {k * 90} 40 Z", d) + fill(f"M{k * 120} -80 C{k * 230} -130 {k * 264} 0 {k * 208} 60 C{k * 160} 80 {k * 130} 50 {k * 116} 10 Z", "#E9B9BC") for k in (-1, 1)) + oval(0, -20, 140, 134, c)
    h += line("M0 40 C0 140 10 200 60 210 C110 214 120 170 110 150", 82, d) + line("M0 40 C0 140 10 200 60 210 C110 214 120 170 110 150", 62, "#BCC6D2") + "".join(line(f"M{-24 + 4 * k} {90 + 34 * k} h{44}", 6, d) for k in range(3)) + eyes(66, -26, 21) + line("M-22 -140 Q-30 -180 -46 -186 M6 -150 Q8 -184 22 -190", 8, d) + cheeks(92, 26, "#E9B9BC")
    return on(CREAM, s + at(h, 560, 400, .95), 820, 250)


def baby_monkey():
    c, d, f = "#8E5F37", "#6E4626", "#F0CBA2"
    h = "".join(oval(k * 150, -6, 56, 58, c) + oval(k * 150, -6, 34, 36, f) for k in (-1, 1)) + oval(0, 0, 146, 140, c) + fill("M0 -50 C40 -96 120 -80 112 -10 C108 40 96 100 0 104 C-96 100 -108 40 -112 -10 C-120 -80 -40 -96 0 -50 Z", f) + eyes(52, -10, 22) + oval(-10, 34, 6, 5, NOSE) + oval(10, 34, 6, 5, NOSE) + line("M-34 58 Q0 86 34 58", 8, NOSE) + line("M-20 -136 Q-10 -180 20 -180", 14, c)
    s = line("M600 760 C760 780 800 660 730 600 C690 570 660 610 690 640", 26, c)
    s += oval(480, 680, 130, 140, c) + oval(480, 700, 84, 100, f) + line("M400 620 L300 720 L330 800 M560 620 L660 540 L690 460", 48, c) + oval(330, 806, 32, 26, f) + oval(694, 446, 32, 30, f) + oval(410, 806, 68, 32, d) + oval(550, 806, 68, 32, d)
    banana = at(fill("M-70 -30 C-40 40 50 50 90 -20 L100 -8 C70 90 -60 80 -88 -20 Z", YELLOW[0]) + box(84, -34, 22, 28, 6, WOOD[1]), 720, 410, 1.1, -30)
    return on(MINT, s + banana + at(h, 470, 430, 1.05), 826)


def baby_turtle():
    c, d = "#9CC76A", "#7BA84C"
    s = "".join(fill(p, c) for p in ("M300 700 C200 720 140 790 200 810 C280 820 340 780 360 730 Z", "M560 720 C600 800 700 830 730 790 C720 730 640 690 580 680 Z")) + fill("M250 650 L180 690 L250 700 Z", c)
    s += fill("M230 690 C230 500 340 400 470 400 C600 400 700 500 690 690 Z", "#6B8F3F") + box(210, 672, 500, 54, 27, "#D9C27A") + "".join(fill(p, "#89AE55") for p in ("M400 440 L540 440 L580 540 L470 590 L360 540 Z", "M340 470 L372 456 L330 560 L262 590 C270 540 300 500 340 470 Z", "M600 470 L568 456 L610 560 L676 590 C668 540 640 500 600 470 Z", "M350 580 L450 620 L450 672 L300 672 Z", "M590 580 L490 620 L490 672 L640 672 Z"))
    s += line("M680 660 L740 560", 90, c) + oval(760, 500, 108, 100, c) + "".join(oval(760 + k * 40 + 10, 490, 21, 25, INK) + oval(754 + k * 40 + 10, 480, 7, 9, PALE) for k in (-1, 1)) + line("M740 546 Q770 566 800 546", 8, NOSE) + oval(690, 530, 16, 11, BLUSH_) + oval(850, 530, 16, 11, BLUSH_)
    egg = fill("M60 830 C60 740 110 690 140 720 L170 690 L200 740 L240 700 L260 760 C270 800 260 830 250 850 L80 850 Z", PALE)
    return on(SAND_, box(0, 820, 960, 140, 0, "#E9CF97") + egg + s, 0, 0)


TILES = things(
    ("puppy", puppy), ("kitten", kitten), ("bunny", bunny), ("chick", chick), ("calf", calf), ("kid", kid), ("lamb", lamb), ("foal", foal),
    ("piglet", piglet), ("duckling", duckling), ("cygnet", cygnet), ("owlet", owlet), ("cub", cub), ("fawn", fawn), ("joey", joey), ("tadpole", tadpole),
    ("caterpillar", caterpillar), ("baby elephant", baby_elephant), ("baby monkey", baby_monkey), ("baby turtle", baby_turtle))

if __name__ == "__main__":
    save("baby-animals", TILES)
