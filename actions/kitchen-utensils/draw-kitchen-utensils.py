#!/usr/bin/env python3
"""Draws the twenty "Kitchen utensils", one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-kitchen-utensils.py        the grid: python3 ../build-grid-gif.py kitchen-utensils
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Kitchen utensils"
COLS = 4
STILL = True

STEEL, STEEL2, STEEL3, DARK_ = "#C9D3D9", "#97A3AA", "#EDF2F4", "#3A424C"
CREAM, SKY, MINT, PINK, LILAC = "#FBEBC8", "#CFE4F0", "#D2EAD4", "#F9D9D0", "#E2D9F0"


def on(c, inner, y=800, w=230):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 26, "#000000", 'fill-opacity=".10"') if w else "") + inner


def plate():
    return on(SKY, oval(480, 496, 330, 316, STEEL2) + oval(480, 484, 330, 316, PALE) + oval(480, 484, 292, 278, "#D94F3D") + oval(480, 484, 276, 262, PALE) + oval(480, 484, 214, 202, STONE[0]) + oval(480, 490, 206, 194, "#F7F4EC"), 0, 0)


def bowl():
    s = fill("M190 420 L770 420 C770 640 640 760 480 760 C320 760 190 640 190 420 Z", NAVY[0]) + fill("M620 420 L770 420 C770 640 640 760 480 760 C600 690 640 560 620 420 Z", "#2F5A85") + oval(480, 420, 290, 76, "#5B8DBD") + oval(480, 426, 256, 58, "#2F5A85") + box(380, 744, 200, 40, 14, "#2F5A85") + line("M236 560 Q480 650 724 560", 16, PALE)
    return on(CREAM, s)


def spoon():
    s = line("M0 -40 L0 330", 44, STEEL2) + line("M-8 -40 L-8 330", 16, STEEL3) + oval(0, 330, 34, 40, STEEL2) + oval(0, -200, 122, 170, STEEL2) + oval(0, -206, 100, 146, STEEL) + oval(-34, -240, 26, 62, STEEL3)
    return on(PINK, at(s, 480, 470, 1.0, 38), 0, 0)


def fork():
    s = line("M0 20 L0 340", 44, STEEL2) + line("M-8 20 L-8 340", 16, STEEL3) + oval(0, 340, 34, 40, STEEL2) + fill("M-112 -180 L112 -180 C112 -60 60 30 0 40 C-60 30 -112 -60 -112 -180 Z", STEEL2) + "".join(line(f"M{x} -170 L{x} -350", 36, STEEL2) + line(f"M{x - 6} -170 L{x - 6} -350", 10, STEEL3) for x in (-94, -31, 31, 94))
    return on(MINT, at(s, 480, 480, .98, 38), 0, 0)


def knife():
    s = fill("M-50 60 L60 60 L60 -240 C60 -330 10 -390 -50 -420 Z", STEEL) + fill("M-50 60 L-10 60 L-10 -400 L-50 -420 Z", STEEL2) + box(-60, 50, 130, 40, 8, STEEL2) + box(-52, 80, 112, 300, 34, INK) + "".join(oval(4, y, 13, 13, STEEL2) for y in (140, 220, 300))
    return on(LILAC, at(s, 480, 490, .98, 38), 0, 0)


def glass():
    s = fill("M290 180 L670 180 L620 800 L340 800 Z", PALE, 'fill-opacity=".7"') + fill("M303 340 L657 340 L620 790 L340 790 Z", "#7CC4EE") + oval(480, 340, 177, 32, "#A9DBF6") + f'<ellipse cx="480" cy="180" rx="190" ry="36" fill="none" stroke="#FFFFFF" stroke-width="14"/>' + line("M340 230 L380 760", 18, PALE, 'stroke-opacity=".8"') + box(340, 780, 280, 26, 10, PALE)
    return on(CREAM, s, 812)


def cup():
    s = line("M650 400 C820 380 820 610 640 610", 44, RED[0]) + fill("M220 330 L680 330 C680 560 600 690 450 690 C300 690 220 560 220 330 Z", RED[0]) + fill("M560 330 L680 330 C680 560 600 690 450 690 C540 640 580 500 560 330 Z", RED[1]) + oval(450, 330, 230, 56, "#E9796B") + oval(450, 336, 200, 42, "#A8653A") + oval(450, 740, 330, 50, STONE[1]) + oval(450, 728, 330, 48, PALE) + oval(450, 722, 150, 20, STONE[0])
    return on(SKY, s + "".join(line(f"M{x} 270 q-30 -36 0 -72 t0 -72", 15, PALE) for x in (390, 510)), 780, 300)


def jug():
    s = line("M640 330 C840 300 850 640 660 640", 46, STEEL2) + fill("M290 210 L230 170 L300 160 L640 180 C630 300 640 360 680 480 C720 640 640 780 560 790 L380 790 C290 780 220 640 260 480 C300 360 300 300 290 210 Z", STEEL) + fill("M560 176 L640 180 C630 300 640 360 680 480 C720 640 640 780 560 790 L500 790 C620 640 600 420 560 176 Z", STEEL2) + fill("M230 170 L300 160 L640 180 Q470 236 290 210 Z", DARK_) + line("M330 420 C300 520 300 620 340 700", 22, STEEL3)
    return on(PINK, s)


def frying_pan():
    s = box(560, 440, 400, 74, 34, INK) + box(560, 440, 380, 26, 13, "#55616D") + oval(900, 477, 16, 16, MINT) + oval(360, 484, 290, 280, DARK_) + oval(360, 484, 256, 246, "#55616D") + oval(360, 490, 236, 226, "#2A3038")
    s += fill("M250 420 C300 350 430 360 480 430 C540 500 480 600 400 590 C340 640 230 600 220 520 C210 480 230 450 250 420 Z", PALE) + oval(360, 480, 64, 60, YELLOW[0]) + oval(342, 460, 18, 14, "#FBE08A")
    return on(MINT, shift(turn(s, -18, 480, 484), -10, 20), 0, 0)


def pot():
    s = "".join(line(f"M{480 + k * 270} 480 C{480 + k * 370} 470 {480 + k * 370} 570 {480 + k * 270} 560", 34, STEEL2) for k in (-1, 1)) + fill("M210 400 L750 400 L730 720 C720 770 690 790 640 790 L320 790 C270 790 240 770 230 720 Z", STEEL) + fill("M640 400 L750 400 L730 720 C720 770 690 790 640 790 L560 790 C630 740 650 580 640 400 Z", STEEL2)
    s += box(190, 372, 580, 46, 20, STEEL2) + fill("M210 372 C230 270 730 270 750 372 Z", STEEL3) + fill("M640 306 C710 320 744 344 750 372 L620 372 C640 350 646 326 640 306 Z", STEEL) + box(440, 240, 80, 60, 20, INK) + line("M280 460 L294 700", 20, STEEL3)
    return on(CREAM, s, 804, 290)


def pressure_cooker():
    s = box(620, 366, 320, 66, 30, INK) + fill("M170 420 L650 420 L640 720 C636 770 610 790 570 790 L250 790 C210 790 184 770 180 720 Z", STEEL) + fill("M560 420 L650 420 L640 720 C636 770 610 790 570 790 L500 790 C560 720 570 560 560 420 Z", STEEL2) + box(150, 376, 520, 58, 20, STEEL2) + fill("M180 378 C200 300 620 300 640 378 Z", STEEL3) + box(360, 270, 40, 56, 6, STEEL2) + box(340, 200, 80, 80, 14, INK) + line("M380 200 L380 170", 14, STEEL2) + oval(520, 320, 20, 16, RED[0]) + box(90, 430, 90, 44, 16, INK)
    return on(SKY, s + "".join(line(f"M{x} 150 q{d} -22 0 -46", 14, PALE) for x, d in ((350, -20), (410, 20))), 804, 280)


def kettle():
    s = f'<path d="M300 350 C300 130 660 130 660 350" fill="none" stroke="{INK}" stroke-width="40"/>' + line("M290 600 C190 580 190 460 110 400", 66, "#D9883B") + oval(100, 392, 44, 28, "#B96F28") + fill("M260 420 C280 330 680 330 700 420 L760 700 C760 770 700 790 640 790 L320 790 C260 790 200 770 200 700 Z", ORANGE[0]) + fill("M600 354 C650 366 690 386 700 420 L760 700 C760 770 700 790 640 790 L560 790 C680 720 660 500 600 354 Z", ORANGE[1])
    s += oval(480, 356, 150, 34, ORANGE[1]) + oval(480, 340, 130, 26, "#F6B088") + oval(480, 300, 30, 26, INK) + line("M300 480 L268 680", 22, "#F9C7A8")
    return on(MINT, s, 804, 290)


def ladle():
    s = line("M0 -360 L0 160", 34, STEEL2) + line("M-7 -360 L-7 160", 12, STEEL3) + line("M0 -360 C0 -410 70 -410 70 -360", 30, STEEL2) + fill("M-150 150 L170 150 C170 260 100 320 10 320 C-80 320 -150 260 -150 150 Z", STEEL) + fill("M90 150 L170 150 C170 260 100 320 10 320 C80 280 100 220 90 150 Z", STEEL2) + oval(10, 150, 160, 40, STEEL2) + oval(10, 152, 136, 28, YELLOW[0])
    return on(LILAC, at(s, 470, 520, .98, 16), 0, 0)


def spatula():
    s = line("M0 -60 L0 120", 32, STEEL2) + box(-40, 90, 80, 290, 36, RED[0]) + box(-40, 90, 28, 290, 14, "#E9796B") + fill("M-120 -360 L120 -360 L96 -70 Q0 -20 -96 -70 Z", STEEL2) + "".join(box(x, -320, 26, 210, 12, CREAM) for x in (-76, -13, 50))
    return on(CREAM, at(s, 480, 484, .98, 38), 0, 0)


def tongs():
    s = ""
    for k in (-1, 1):
        s += line(f"M0 -340 C{k * 60} -200 {k * 120} 0 {k * 90} 240", 44, STEEL2 if k > 0 else STEEL) + fill(f"M{k * 112} 220 L{k * 50} 220 L{k * 10} 330 L{k * 20} 380 L{k * 70} 370 Z", STEEL2 if k > 0 else STEEL)
    return on(PINK, at(s + oval(0, -350, 50, 44, RED[0]), 480, 470, .98, 24), 0, 0)


def rolling_pin():
    s = line("M-420 0 L420 0", 48, WOOD[1]) + oval(-420, 0, 40, 36, WOOD[1]) + oval(420, 0, 40, 36, WOOD[1]) + box(-290, -84, 580, 168, 60, WOOD[0]) + box(-270, -66, 540, 40, 20, "#E9C08C") + box(-290, 40, 580, 44, 22, "#C2884A")
    return on(SKY, at(s, 480, 484, .95, -32), 0, 0)


def grater():
    s = f'<path d="M400 200 C400 100 560 100 560 200" fill="none" stroke="{RED[0]}" stroke-width="36"/>' + fill("M350 190 L610 190 L700 800 L260 800 Z", STEEL) + fill("M560 190 L610 190 L700 800 L600 800 Z", STEEL2) + box(336, 176, 288, 40, 14, RED[0]) + box(246, 780, 468, 36, 12, RED[0])
    for r in range(8):
        y, w = 280 + 62 * r, 90 + 13 * r
        n = 4 if r % 2 else 3
        s += "".join(oval(450 - w + 2 * w * (k + .5) / n, y, 21, 15, DARK_) + line(f"M{450 - w + 2 * w * (k + .5) / n - 18:.0f} {y + 8} q18 16 36 0", 6, STEEL3) for k in range(n))
    return on(MINT, s, 822, 260)


def peeler():
    s = box(-50, 60, 100, 320, 44, GREEN[0]) + box(-50, 60, 34, 320, 17, "#7DBB88") + oval(0, 340, 16, 16, LILAC) + line("M0 80 L0 0 M0 0 C-130 0 -130 -80 -130 -250 M0 0 C130 0 130 -80 130 -250", 34, STEEL2) + box(-150, -330, 300, 80, 30, STEEL) + box(-110, -306, 220, 18, 9, DARK_)
    return on(LILAC, at(s, 480, 470, .95, 34), 0, 0)


def strainer():
    s = line("M600 360 L880 250", 48, RED[0]) + fill("M130 390 L650 390 C640 600 540 710 390 710 C240 710 140 600 130 390 Z", STEEL) + "".join(line(f"M{130 + 52 * k} 400 Q{260 + 26 * k} 600 {390} 706", 6, STEEL2) for k in range(11)) + "".join(line(f"M{146 + 26 * k} {450 + 50 * k} Q390 {520 + 52 * k} {634 - 26 * k} {450 + 50 * k}", 6, STEEL2) for k in range(5)) + f'<ellipse cx="390" cy="390" rx="270" ry="66" fill="{STEEL3}" stroke="{STEEL2}" stroke-width="28"/>'
    return on(CREAM, shift(s + line("M130 400 L80 400", 26, STEEL2), 30, 20), 790, 200)


def chopping_board():
    s = box(120, 260, 640, 460, 50, WOOD[1]) + box(120, 240, 640, 460, 50, WOOD[0]) + box(740, 400, 150, 140, 40, WOOD[0]) + oval(836, 470, 32, 32, SKY) + "".join(line(d, 9, "#C2884A") for d in ("M180 330 Q440 350 700 326", "M180 450 Q400 430 690 456", "M180 610 Q440 630 700 604"))
    s += "".join(oval(x, y + 6, 56, 50, RED[1]) + oval(x, y, 56, 50, RED[0]) + oval(x, y, 40, 35, "#F2A298") + "".join(oval(x + 20 * math.cos(a), y + 17 * math.sin(a), 6, 8, YELLOW[0]) for a in (0, 1.57, 3.14, 4.71)) for x, y in ((300, 480), (400, 520), (510, 470)))
    return on(SKY, s, 0, 0)


TILES = things(
    ("plate", plate), ("bowl", bowl), ("glass", glass), ("cup", cup), ("spoon", spoon), ("fork", fork), ("knife", knife), ("jug", jug),
    ("frying pan", frying_pan), ("pot", pot), ("pressure cooker", pressure_cooker), ("kettle", kettle), ("ladle", ladle), ("spatula", spatula), ("tongs", tongs), ("rolling pin", rolling_pin),
    ("grater", grater), ("peeler", peeler), ("strainer", strainer), ("chopping board", chopping_board))

if __name__ == "__main__":
    save("kitchen-utensils", TILES)
