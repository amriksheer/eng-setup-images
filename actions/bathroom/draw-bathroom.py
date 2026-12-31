#!/usr/bin/env python3
"""Draws the twenty "Bathroom" words, one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-bathroom.py        the grid: python3 ../build-grid-gif.py bathroom
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Bathroom"
COLS = 4
STILL = True

AQUA, MINT, CREAM, PINK, LILAC = "#C6E6EC", "#D0EBDC", "#FBEBCB", "#FADCD8", "#E2DCF2"
STEEL, STEEL2, STEEL3, WATER = "#C9D3D9", "#97A3AA", "#EDF2F4", "#5FB0D9"


def on(c, inner, y=800, w=230):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 26, "#000000", 'fill-opacity=".10"') if w else "") + inner


def drop(x, y, z=1.0, c=WATER):
    return at(fill("M0 -40 C30 0 30 34 0 34 C-30 34 -30 0 0 -40 Z", c), x, y, z)


def tap():
    s = box(0, 330, 130, 190, 10, STEEL2) + fill("M120 370 L560 370 C680 370 720 440 720 560 L600 560 C600 510 580 490 540 490 L120 490 Z", STEEL) + fill("M120 450 L560 450 C610 456 640 500 640 560 L600 560 C600 510 580 490 540 490 L120 490 Z", STEEL2) + box(585, 548, 150, 40, 10, STEEL2) + box(330, 270, 60, 110, 8, STEEL2) + box(230, 220, 260, 62, 31, RED[0]) + box(230, 220, 260, 24, 12, "#E9796B") + line("M170 396 L520 396", 18, STEEL3)
    return on(AQUA, s + drop(660, 670, 1.1) + drop(660, 800, 1.3), 0, 0)


def bucket():
    s = f'<path d="M230 330 C250 80 710 80 730 330" fill="none" stroke="{STEEL2}" stroke-width="18"/>' + fill("M210 330 L750 330 L680 800 L280 800 Z", NAVY[0]) + fill("M620 330 L750 330 L680 800 L560 800 Z", "#2F5A85") + oval(480, 330, 270, 66, "#5B8DBD") + oval(480, 336, 238, 50, WATER) + line("M240 460 Q480 520 722 460", 16, "#5B8DBD") + box(420, 108, 120, 44, 20, PALE) + line("M360 330 h120", 10, PALE)
    return on(CREAM, s, 810, 240)


def mug():
    """The plastic bathing mug, tipped over its bucket: a pouring lip, a long open handle, and water, not tea."""
    pail = fill("M60 700 L660 700 L630 980 L90 980 Z", NAVY[0]) + fill("M560 700 L660 700 L630 980 L540 980 Z", "#2F5A85") + oval(360, 700, 300, 62, "#5B8DBD") + oval(360, 706, 268, 46, WATER)
    pour = fill("M244 398 C192 402 176 470 176 560 L176 700 L262 700 L262 560 C262 500 268 452 296 412 Z", WATER) + line("M216 470 L216 690", 12, "#BFE3F5") + f'<ellipse cx="220" cy="706" rx="80" ry="15" fill="none" stroke="#DFF1F5" stroke-width="7"/>'
    cup = f'<path d="M196 -120 L330 -120 Q352 -120 352 -96 L352 110" fill="none" stroke="{GREEN[1]}" stroke-width="50" stroke-linejoin="round" stroke-linecap="round"/>'
    cup += fill("M-200 -190 L200 -190 L176 200 Q172 226 146 226 L-146 226 Q-172 226 -176 200 Z", GREEN[0]) + fill("M96 -190 L200 -190 L176 200 Q172 226 146 226 L66 226 Z", GREEN[1])
    cup += fill("M-196 -206 C-250 -200 -272 -190 -280 -176 C-250 -150 -216 -130 -190 -110 Z", GREEN[0]) + oval(0, -190, 204, 44, "#7DBB88") + fill("M-190 -196 C-230 -196 -262 -190 -280 -178 C-240 -160 -200 -160 -160 -166 Z", "#7DBB88") + oval(-8, -188, 172, 30, GREEN[1]) + fill("M-176 -182 C-120 -160 40 -160 120 -168 C60 -210 -160 -206 -230 -184 Z", WATER)
    cup += "".join(line(f"M{-184 + 6 * k} {-60 + 90 * k} L{184 - 6 * k} {-60 + 90 * k}", 9, "#7DBB88") for k in range(3))
    return on(PINK, pail + pour + at(cup, 540, 380, .92, -38), 0, 0)


def soap():
    s = fill("M150 640 L810 640 C800 750 700 790 480 790 C260 790 160 750 150 640 Z", "#5B8DBD") + oval(480, 640, 330, 60, "#8CC8EE") + fill("M240 520 C240 460 300 440 480 440 C660 440 720 460 720 520 L720 590 C720 650 660 666 480 666 C300 666 240 650 240 590 Z", "#E58FA6") + oval(480, 516, 236, 70, "#F4B3C4") + oval(480, 516, 150, 36, "#E58FA6")
    s += "".join(oval(x, y, q, q, PALE, 'fill-opacity=".85"') + oval(x - q * .3, y - q * .3, q * .25, q * .25, "#8CC8EE") for x, y, q in ((300, 400, 60), (390, 330, 44), (480, 390, 40), (620, 370, 54), (560, 280, 34), (700, 440, 34), (460, 240, 24)))
    return on(MINT, s, 806, 280)


def shampoo():
    s = box(420, 130, 120, 60, 12, STEEL2) + fill("M430 120 L650 120 L650 160 L540 176 L430 170 Z", PALE) + box(456, 180, 48, 60, 4, STEEL) + box(390, 230, 180, 60, 16, PALE) + fill("M330 330 C340 280 620 280 630 330 L650 760 C650 800 620 814 590 814 L370 814 C340 814 310 800 310 760 Z", PURPLE[0]) + fill("M560 292 C600 296 626 306 630 330 L650 760 C650 800 620 814 590 814 L540 814 C590 700 590 420 560 292 Z", PURPLE[1])
    s += box(340, 440, 280, 230, 20, PALE) + fill("M400 640 C390 520 440 470 480 470 C520 470 570 520 560 640 C540 600 520 560 480 556 C440 560 420 600 400 640 Z", INK) + oval(480, 580, 44, 50, WHEAT[0])
    return on(AQUA, s, 820, 200)


def toothbrush():
    s = box(-380, -30, 560, 60, 30, GREEN[0]) + box(-380, -30, 560, 22, 11, "#7DBB88") + box(150, -34, 240, 56, 26, GREEN[0]) + "".join(box(176 + 40 * k, -124, 32, 96, 6, PALE if k % 2 else "#8CC8EE") for k in range(5))
    return on(CREAM, at(s, 470, 520, 1.0, -32), 0, 0)


def toothpaste():
    s = fill("M-330 -120 L170 -76 L170 76 L-330 120 Z", PALE) + fill("M-330 20 L170 14 L170 76 L-330 120 Z", RED[0]) + box(-370, -130, 50, 260, 10, STEEL) + fill("M170 -70 L230 -40 L230 40 L170 70 Z", STEEL) + box(226, -46, 50, 92, 8, STEEL2)
    s += fill("M276 -24 C330 -30 330 -20 360 -10 C390 0 380 40 350 40 C320 44 300 24 276 26 Z", "#8CC8EE") + fill("M-200 -90 C-240 -90 -240 -50 -220 -20 C-210 0 -206 -20 -194 -20 C-182 -20 -180 0 -168 -20 C-150 -50 -150 -90 -190 -84 Z", "#8CC8EE")
    return on(LILAC, at(s, 460, 500, 1.02, 24), 0, 0)


def towel():
    s = box(110, 200, 740, 34, 17, STEEL2) + oval(110, 217, 34, 34, STEEL) + oval(850, 217, 34, 34, STEEL) + fill("M250 196 L710 196 L710 780 L250 780 Z", ORANGE[0]) + fill("M600 196 L710 196 L710 780 L600 780 Z", ORANGE[1]) + box(250, 640, 460, 30, 0, PALE) + box(250, 690, 460, 16, 0, PALE) + "".join(line(f"M{264 + 24 * k} 780 v34", 9, ORANGE[1]) for k in range(19)) + fill("M250 196 L710 196 L710 420 L250 420 Z", "#F6B088") + box(250, 360, 460, 22, 0, PALE)
    return on(AQUA, s, 0, 0)


def mirror():
    s = oval(480, 484, 290, 370, WOOD[1]) + oval(480, 484, 256, 336, "#DFF1F5") + fill("M300 600 L560 210 L640 250 L350 690 Z M400 730 L690 330 L716 390 L450 770 Z", PALE)
    return on(PINK, s, 0, 0)


def comb():
    s = box(120, 300, 720, 110, 40, PURPLE[0]) + box(120, 300, 720, 40, 20, "#B75A93") + "".join(box(140 + 34.5 * k, 390, 18, 250 if 0 < k < 19 else 262, 8, PURPLE[0]) for k in range(20)) + box(120, 390, 40, 262, 14, PURPLE[0]) + box(800, 390, 40, 262, 14, PURPLE[0])
    return on(MINT, turn(s, -20, 480, 484), 0, 0)


def shower():
    s = line("M0 180 L330 180 Q400 180 420 250 L440 300", 44, STEEL2) + fill("M330 390 C340 290 560 270 610 340 Z", STEEL) + turn(box(300, 340, 330, 50, 20, STEEL2), -10, 460, 360)
    s += "".join(line(f"M{x - 20 * (j % 2) + (x - 470) * .24 * j:.0f} {440 + 100 * j - .16 * (x - 330):.0f} l{(x - 470) * .1:.0f} 54", 13, WATER) for x in range(330, 640, 58) for j in range(5))
    return on(CREAM, shift(s, 20, 0), 0, 0)


def washbasin():
    s = line("M480 190 L480 300 M480 200 Q560 170 590 250", 40, STEEL2) + box(400, 280, 160, 34, 12, STEEL2) + fill("M150 330 L810 330 C800 530 680 610 480 610 C280 610 160 530 150 330 Z", PALE) + fill("M680 330 L810 330 C800 530 680 610 480 610 C620 570 690 470 680 330 Z", STONE[0]) + box(120, 306, 720, 50, 24, PALE) + oval(480, 336, 280, 14, STONE[0]) + fill("M400 600 L560 600 L590 860 L370 860 Z", PALE) + fill("M500 606 L560 600 L590 860 L520 860 Z", STONE[0]) + drop(596, 300, .7)
    return on(AQUA, s, 866, 200)


def toilet():
    s = box(250, 150, 460, 240, 26, PALE) + box(236, 130, 488, 50, 20, STONE[0]) + oval(480, 156, 40, 13, STEEL2) + fill("M250 470 C260 640 330 690 350 730 L330 850 L630 850 L610 730 C630 690 700 640 710 470 Z", PALE) + fill("M600 640 C660 600 706 560 710 470 L640 470 C640 580 580 640 560 730 L580 850 L630 850 L610 730 C616 700 610 660 600 640 Z", STONE[0]) + oval(480, 450, 256, 90, "#5B8DBD") + oval(480, 450, 216, 68, STONE[0]) + oval(480, 460, 176, 48, WATER)
    return on(PINK, s, 858, 220)


def toilet_paper():
    s = fill("M300 300 L300 700 C300 740 660 740 660 700 L660 300 Z", PALE) + fill("M600 290 L660 300 L660 700 C660 716 640 724 600 730 Z", STONE[0]) + oval(480, 300, 180, 80, PALE) + oval(480, 300, 180, 80, STONE[0], 'fill-opacity=".45"') + oval(480, 300, 70, 32, WOOD[0]) + oval(480, 304, 50, 22, WOOD[1]) + fill("M300 520 L300 800 Q400 850 480 800 L480 734 Q360 730 300 690 Z", "#F7F4EC") + line("M306 640 Q390 690 480 676", 8, STONE[0], 'stroke-dasharray="16 12"')
    return on(LILAC, s, 820, 230)


def bathtub():
    s = line("M760 420 L760 250 Q760 200 710 200 L690 200", 30, STEEL2) + box(130, 410, 700, 60, 30, PALE) + fill("M150 460 L810 460 C800 660 730 730 640 730 L320 730 C230 730 160 660 150 460 Z", PALE) + fill("M700 460 L810 460 C800 660 730 730 640 730 L560 730 C670 690 710 590 700 460 Z", STONE[0]) + oval(270, 770, 44, 36, YELLOW[1]) + oval(690, 770, 44, 36, YELLOW[1])
    s += "".join(oval(x, y, q, q, "#EAF6FB") + oval(x - q * .3, y - q * .3, q * .22, q * .22, "#8CC8EE") for x, y, q in ((230, 390, 58), (320, 360, 70), (420, 380, 62), (520, 366, 66), (610, 388, 52), (380, 290, 34), (500, 270, 26)))
    return on(MINT, s, 806, 330)


def razor():
    s = box(-44, -60, 88, 400, 40, NAVY[0]) + "".join(line(f"M-24 {80 + 50 * k} L24 {80 + 50 * k}", 12, "#5B8DBD") for k in range(5)) + fill("M-34 -50 L34 -50 L60 -160 L-60 -160 Z", STEEL2) + box(-170, -270, 340, 130, 26, STEEL) + "".join(box(-140, -250 + 32 * k, 280, 14, 5, "#55616D") for k in range(3)) + box(-140, -164, 280, 14, 6, GREEN[0])
    return on(CREAM, at(s, 480, 470, 1.0, 34), 0, 0)


def nail_cutter():
    s = fill("M-300 -26 L200 -56 C260 -56 290 -20 290 10 L250 10 C240 -10 220 -16 190 -14 L-300 20 Z", STEEL) + fill("M-300 30 L200 60 C260 62 290 40 290 14 L250 14 C240 26 220 30 190 28 L-300 6 Z", STEEL2) + line("M-260 -40 L150 -170", 44, STEEL2) + line("M-256 -46 L146 -174", 14, STEEL3) + line("M150 -150 L150 70", 26, "#7D8790") + oval(-270, 0, 20, 20, "#7D8790")
    return on(AQUA, at(s, 480, 540, 1.15, -16), 0, 0)


def geyser():
    s = box(300, 130, 360, 560, 120, PALE) + box(560, 130, 100, 560, 60, STONE[0]) + box(300, 470, 360, 26, 0, "#5B8DBD") + oval(480, 590, 54, 54, STEEL) + line("M480 590 L510 560", 12, RED[0]) + oval(400, 400, 15, 15, RED[0]) + oval(450, 400, 15, 15, GREEN[0]) + line("M400 690 L400 860", 30, "#5B8DBD") + line("M560 690 L560 860", 30, RED[0]) + box(380, 690, 40, 30, 4, STEEL2) + box(540, 690, 40, 30, 4, STEEL2)
    return on(LILAC, s, 0, 0)


def bath_mat():
    s = fill("M200 420 L760 420 L900 740 L60 740 Z", "#5FA88F") + fill("M236 448 L724 448 L838 708 L122 708 Z", "#8CCBB6") + "".join(oval(x, y, 40, 24, PALE) for x, y in ((330, 510), (480, 510), (630, 510), (270, 580), (430, 580), (590, 580), (730, 590), (220, 660), (390, 660), (570, 660), (740, 664))) + "".join(line(f"M{70 + 41 * k} 740 v36", 11, "#5FA88F") for k in range(21))
    return on(PINK, s, 0, 0)


def slippers():
    f = fill("M-110 260 C-120 100 -130 -40 -90 -200 C-60 -300 80 -310 110 -200 C140 -60 110 90 100 260 C90 350 -100 350 -110 260 Z", NAVY[0]) + fill("M-90 250 C-100 100 -108 -40 -70 -190 C-46 -270 66 -280 92 -190 C116 -60 90 90 80 250 C70 322 -80 322 -90 250 Z", "#7FA9D6") + line("M10 -190 C-40 -110 -90 -70 -104 0 M10 -190 C50 -110 90 -70 106 0", 40, RED[0]) + oval(10, -190, 24, 24, RED[1])
    return on(CREAM, at(f, 320, 484, 1.08, -8) + group(at(f, 0, 0, 1.08, -8), "translate(640 484) scale(-1 1)"), 0, 0)


TILES = things(
    ("tap", tap), ("bucket", bucket), ("mug", mug), ("soap", soap), ("shampoo", shampoo), ("towel", towel), ("toothbrush", toothbrush), ("toothpaste", toothpaste),
    ("mirror", mirror), ("comb", comb), ("washbasin", washbasin), ("shower", shower), ("toilet", toilet), ("toilet paper", toilet_paper), ("bathtub", bathtub), ("geyser", geyser),
    ("razor", razor), ("nail cutter", nail_cutter), ("bath mat", bath_mat), ("slippers", slippers))

if __name__ == "__main__":
    save("bathroom", TILES)
