#!/usr/bin/env python3
"""Draws the first twenty "Fruits", one still picture each, 960 x 960 WebP with no words.

A round fruit is shown with a cut half beside it, so an orange cannot be taken for a sweet lime.
Run: python3 draw-fruits-1.py        the grid: python3 ../build-grid-gif.py fruits-1
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Fruits 1"
COLS = 4
STILL = True

CREAM, SKY, MINT, PINK, LILAC = "#FBF0D3", "#D6EAF3", "#DCEFD9", "#FBE1DC", "#E9E1F4"
STALK = WOOD[1]


def on(c, inner, y=790, w=230):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 26, "#000000", 'fill-opacity=".09"') if w else "") + inner


def leaf(x, y, a=0, z=1.0, c=GREEN):
    return at(fill("M0 0 C40 -60 130 -60 190 -10 C130 40 50 40 0 0 Z", c[0]) + line("M10 -2 Q90 -20 170 -10", 6, c[1]), x, y, z, a)


def shine(x, y, rx=24, ry=44, a=30, c=PALE):
    return at(oval(0, 0, rx, ry, c, 'fill-opacity=".45"'), x, y, 1, a)


def citrus(x, y, r, rind, pith, flesh, n=9, line_c=None):
    """A cut half of a citrus fruit."""
    s = oval(x, y, r, r, rind) + oval(x, y, r * .92, r * .92, pith)
    for k in range(n):
        a, b = 2 * math.pi * (k + .07) / n, 2 * math.pi * (k + .93) / n
        q = r * .84
        s += fill(f"M{x + r * .08 * math.cos((a + b) / 2):.0f} {y + r * .08 * math.sin((a + b) / 2):.0f} L{x + q * math.cos(a):.0f} {y + q * math.sin(a):.0f} A{q:.0f} {q:.0f} 0 0 1 {x + q * math.cos(b):.0f} {y + q * math.sin(b):.0f} Z", flesh,
                  f'stroke="{flesh}" stroke-width="6" stroke-linejoin="round"')
    return s


def mango():
    s = fill("M470 210 C640 180 800 330 790 500 C780 680 600 790 430 760 C270 730 170 620 210 500 C240 410 330 400 370 330 C400 280 410 220 470 210 Z", YELLOW[0])
    s += fill("M470 210 C640 180 800 330 790 500 C784 610 716 694 620 736 C700 620 720 420 600 300 C560 262 510 238 440 232 C450 218 460 212 470 210 Z", ORANGE[0])
    return on(MINT, s + line("M470 214 Q466 170 490 140", 20, STALK) + leaf(486, 160, -10, 1.3) + shine(330, 560, 30, 70, 40))


def banana():
    s = ""
    for a, c, d in ((-26, YELLOW[1], "#C27F16"), (-4, "#F7C64E", YELLOW[1]), (18, YELLOW[0], YELLOW[1])):
        s += turn(fill("M300 220 C300 460 420 640 700 660 C740 664 750 700 716 716 C420 780 210 560 244 230 Z", c) + fill("M270 226 C270 500 420 690 716 700 L716 716 C420 780 210 560 244 230 Z", d) + fill("M700 658 L742 670 L740 704 L712 716 Z", INK), a, 280, 220)
    return on(SKY, s + box(236, 130, 76, 120, 20, WOOD[1]), 810)


def apple():
    s = fill("M480 300 C560 220 760 240 770 440 C776 640 620 800 540 780 C500 768 460 768 420 780 C340 800 184 640 190 440 C200 240 400 220 480 300 Z", RED[0]) + fill("M600 256 C690 262 764 320 770 440 C776 640 620 800 540 780 C680 700 720 420 600 256 Z", RED[1])
    return on(CREAM, s + fill("M410 292 Q480 340 550 292 Q520 330 480 330 Q440 330 410 292 Z", "#8E2A20") + line("M480 316 Q480 230 520 180", 22, STALK) + leaf(500, 250, -30, 1.1) + shine(290, 430, 32, 74, 14))


def orange():
    s = oval(390, 480, 240, 236, "#F08A2C") + fill("M500 268 C600 310 640 420 624 520 C604 640 500 716 390 716 C540 660 600 430 500 268 Z", "#D97316") + "".join(oval(x, y, 7, 7, "#D97316") for x, y in ((290, 420), (340, 380), (270, 500), (330, 560), (400, 600), (380, 460), (300, 610)))
    return on(MINT, s + leaf(396, 256, -24, 1.0) + oval(390, 256, 18, 14, GREEN[1]) + citrus(670, 610, 176, "#F08A2C", "#FCE3BC", "#F6A443") + shine(270, 360, 24, 50, 40), 796, 340)


def grapes():
    s = line("M480 260 L480 130 M480 170 Q540 120 590 150", 20, STALK) + leaf(470, 230, 200, 1.35) + leaf(500, 220, -20, 1.2)
    rows = ((300, 5), (384, 6), (466, 5), (548, 4), (630, 3), (712, 2), (776, 1))
    for y, n in rows:
        for k in range(n):
            x = 480 + (k - (n - 1) / 2) * 92
            s += oval(x, y, 54, 56, "#7A3B86" if (k + y) % 2 else "#91509E") + oval(x - 16, y - 18, 12, 15, "#C79AD0")
    return on(CREAM, s, 830, 150)


def guava():
    s = fill("M380 250 C520 230 640 350 630 520 C620 680 520 760 390 760 C250 760 150 660 150 510 C150 360 250 260 380 250 Z", "#B9CF5A") + fill("M480 270 C590 310 640 400 630 520 C620 680 520 760 390 760 C540 690 580 440 480 270 Z", "#9DB83F") + line("M384 254 L390 200", 20, STALK) + leaf(384, 230, -20, 1.0)
    s += oval(660, 620, 180, 172, "#B9CF5A") + oval(660, 620, 164, 156, "#F7E7DD") + oval(660, 620, 122, 116, "#EC8A8A") + "".join(oval(660 + r * math.cos(a), 620 + r * .94 * math.sin(a), 8, 8, "#F7E7DD") for r, n in ((30, 5), (62, 9), (92, 13)) for a in (2 * math.pi * k / n for k in range(n)))
    return on(SKY, s + shine(260, 400, 24, 54, 34), 800, 330)


def papaya():
    s = fill("M480 130 C620 150 720 400 700 580 C690 720 600 830 480 830 C360 830 270 720 260 580 C240 400 340 150 480 130 Z", "#E8A33B") + fill("M480 160 C600 180 690 410 672 580 C662 700 580 800 480 800 C380 800 298 700 288 580 C270 410 360 180 480 160 Z", "#F47F3E")
    s += fill("M480 290 C550 310 600 470 590 580 C580 670 540 720 480 720 C420 720 380 670 370 580 C360 470 410 310 480 290 Z", "#D9622A") + "".join(oval(480 + x, y, 21, 25, INK) + oval(474 + x, y - 7, 6, 7, "#7D8790") for y, xs in ((370, (0,)), (430, (-34, 34)), (490, (-58, 0, 58)), (550, (-62, 0, 62)), (610, (-56, 0, 56)), (664, (-30, 30))) for x in xs)
    return on(MINT, turn(s, 24, 480, 484), 0, 0)


def pineapple():
    s = "".join(at(fill("M-40 0 C-60 -90 -20 -190 0 -230 C20 -190 60 -90 40 0 Z", GREEN[k % 2]), 480, 350, z, a) for k, (a, z) in enumerate(((-62, .8), (62, .8), (-38, 1.0), (38, 1.0), (-16, 1.12), (16, 1.12), (0, 1.0))))
    s += oval(480, 580, 200, 260, "#E8A33B")
    clip = ""
    for k in range(-5, 7):
        for f in (1, -1):
            xs = []
            for t in range(0, 41):
                y = 330 + 12.5 * t
                x = 480 + f * ((y - 580) * .62 + 74 * k)
                if ((x - 480) / 196) ** 2 + ((y - 580) / 256) ** 2 < 1:
                    xs.append((x, y))
            if len(xs) > 1:
                clip += line(path(xs[0], xs[-1]), 9, "#B97424")
    dots = "".join(oval(480 + 37 * i, 580 + 59.7 * j, 9, 9, "#FBD98A") for i in range(-5, 6) for j in range(-4, 5) if (i + j) % 2 == 0 and (37 * i / 180) ** 2 + (59.7 * j / 236) ** 2 < 1)
    return on(PINK, s + clip + dots, 846, 170)


def watermelon():
    s = oval(400, 430, 290, 250, GREEN[1]) + "".join(line(f"M{400 + x} {186 + abs(x) * .25:.0f} Q{400 + x * 1.7:.0f} 430 {400 + x} {674 - abs(x) * .25:.0f}", 26, "#7DBB88") for x in (-160, -80, 0, 80, 160))
    s += fill("M420 560 L900 560 C890 740 790 840 660 840 C530 840 430 740 420 560 Z", GREEN[1]) + fill("M444 560 L876 560 C866 716 776 808 660 808 C544 808 454 716 444 560 Z", "#E9F2C9") + fill("M462 560 L858 560 C848 700 766 786 660 786 C554 786 472 700 462 560 Z", RED[0])
    return on(CREAM, s + "".join(oval(x, y, 11, 17, INK) for x, y in ((530, 610), (600, 640), (660, 600), (720, 644), (790, 610), (630, 710), (700, 716))), 850, 330)


def pomegranate():
    s = fill("M390 230 L350 130 L420 180 L470 120 L500 184 L560 146 L530 240 C660 280 700 400 680 520 C660 680 560 750 440 750 C300 750 190 650 190 500 C190 350 280 250 390 230 Z", "#C2314A") + fill("M530 240 C660 280 700 400 680 520 C660 680 560 750 440 750 C600 680 640 420 530 240 Z", "#9E2238")
    s += oval(660, 620, 186, 178, "#9E2238") + oval(660, 620, 168, 160, "#FBE8C8")
    for k in range(6):
        a = math.pi / 3 * k + .3
        for dx, dy in ((0, 0), (34, 12), (-32, 14), (6, 40), (0, -36), (-28, -22), (30, -22)):
            s += oval(660 + 98 * math.cos(a) + dx * .8, 620 + 94 * math.sin(a) + dy * .8, 16, 18, "#D9283F")
    return on(MINT, s + "".join(line(f"M660 620 L{660 + 164 * math.cos(math.pi / 3 * k + .82):.0f} {620 + 156 * math.sin(math.pi / 3 * k + .82):.0f}", 12, "#F3D9AE") for k in range(6)) + shine(280, 400, 26, 60, 24), 806, 330)


def coconut():
    s = oval(360, 440, 250, 240, "#7A4F28") + "".join(line(f"M{150 + 34 * k} {360 + 20 * (k % 3)} q30 {60 + 10 * (k % 4)} 10 {130}", 7, "#96632F") for k in range(12)) + oval(330, 300, 22, 26, "#3E2612") + oval(400, 290, 22, 26, "#3E2612") + oval(372, 350, 22, 26, "#3E2612")
    s += oval(650, 610, 220, 210, "#5E3A1B") + oval(650, 604, 200, 190, "#96632F") + oval(650, 604, 184, 174, PALE) + oval(650, 610, 128, 120, "#E6EEF1") + oval(650, 626, 118, 100, "#D5E3E8")
    return on(SKY, s, 826, 340)


def lemon():
    s = fill("M130 520 C150 470 170 470 200 430 C260 330 380 290 480 320 C580 350 620 420 640 470 C660 500 690 500 700 540 C680 570 660 570 630 600 C570 690 460 720 360 700 C270 680 220 620 196 580 C176 556 146 556 130 520 Z", "#F6DC3C") + fill("M640 470 C660 500 690 500 700 540 C680 570 660 570 630 600 C570 690 460 720 360 700 C520 670 600 580 600 440 Z", "#E2C01F")
    return on(LILAC, turn(s, -14, 420, 500) + leaf(210, 420, -70, .9) + citrus(690, 620, 162, "#F6DC3C", "#FFFBE3", "#F9E97A", 8) + shine(330, 420, 24, 54, 64), 800, 340)


def pear():
    s = fill("M480 190 C560 190 590 270 600 360 C612 450 720 500 710 630 C700 770 600 820 480 820 C360 820 260 770 250 630 C240 500 348 450 360 360 C370 270 400 190 480 190 Z", "#C5D14A") + fill("M530 206 C580 240 592 300 600 360 C612 450 720 500 710 630 C700 770 600 820 480 820 C640 740 600 540 540 440 C520 380 550 280 530 206 Z", "#A8B52F")
    return on(PINK, s + line("M480 200 Q476 140 510 110", 22, STALK) + leaf(492, 160, -10, 1.0) + shine(360, 600, 26, 70, 14), 830)


def cherry():
    s = line("M330 580 C350 400 440 250 560 150 M640 620 C640 440 610 280 560 150", 18, GREEN[1]) + leaf(556, 160, 20, 1.6)
    for x, y in ((320, 640), (640, 670)):
        s += oval(x, y, 150, 142, "#C2213A") + fill(f"M{x + 40} {y - 136} C{x + 190} {y - 90} {x + 190} {y + 110} {x + 10} {y + 142} C{x + 120} {y + 60} {x + 110} {y - 60} {x + 40} {y - 136} Z", "#97152B") + shine(x - 66, y - 50, 20, 40, 30)
    return on(CREAM, s, 826, 330)


def strawberry():
    s = fill("M480 270 C620 200 780 300 750 460 C720 640 580 780 480 830 C380 780 240 640 210 460 C180 300 340 200 480 270 Z", RED[0]) + fill("M600 236 C740 240 776 340 750 460 C720 640 580 780 480 830 C640 660 700 440 600 236 Z", RED[1])
    s += "".join(oval(480 + x, y, 9, 15, "#FBE08A") for y, xs in ((380, (-170, -60, 60, 170)), (450, (-200, -110, 0, 110, 200)), (520, (-160, -56, 56, 160)), (590, (-110, 0, 110)), (660, (-56, 56)), (730, (0,))) for x in xs)
    s += "".join(at(fill("M-30 0 C-50 70 -20 130 0 160 C20 130 50 70 30 0 Z", GREEN[k % 2]), 480, 250, 1, a) for k, a in enumerate((-86, 86, -46, 46, 0))) + line("M480 250 Q480 180 520 140", 22, GREEN[1])
    return on(SKY, s, 0, 0)


def litchi():
    s = line("M480 130 L480 260 M480 200 L330 330 M480 200 L620 320", 18, STALK) + leaf(470, 190, 200, 1.0) + leaf(490, 180, -20, 1.0)
    for x, y, q in ((330, 480, 160), (520, 430, 140)):
        s += oval(x, y, q, q, "#D94F5C") + "".join(oval(x + r * q * math.cos(a), y + r * q * math.sin(a), 13, 13, "#B93447") for r, n in ((.25, 5), (.55, 10), (.82, 15)) for a in (2 * math.pi * k / n + r for k in range(n)))
    s += oval(660, 640, 160, 158, "#F3EDE6") + oval(620, 590, 30, 40, PALE) + fill("M500 640 C500 760 600 806 660 800 C740 800 820 740 820 640 C780 690 740 650 700 690 C660 650 620 700 580 660 C550 690 520 670 500 640 Z", "#D94F5C") + "".join(oval(x, y, 11, 11, "#B93447") for x, y in ((560, 720), (620, 750), (690, 746), (750, 720), (786, 680), (650, 710)))
    return on(MINT, s, 818, 320)


def plum():
    s = oval(360, 500, 220, 230, "#6B3F8E") + fill("M400 274 C520 280 590 390 580 510 C570 650 470 730 360 730 C500 640 520 400 400 274 Z", "#523070") + line("M350 280 C300 400 300 560 350 720", 9, "#523070") + line("M360 280 L370 200", 20, STALK) + leaf(366, 220, -16, 1.0)
    s += oval(670, 610, 178, 180, "#6B3F8E") + oval(670, 610, 160, 162, "#F3B24A") + oval(670, 616, 70, 90, "#96632F") + oval(654, 594, 20, 30, "#B9834C")
    return on(CREAM, s + shine(240, 420, 22, 56, 20), 800, 330)


def peach():
    s = fill("M470 250 C640 220 760 340 750 510 C740 690 610 780 480 780 C340 780 210 690 210 510 C210 340 320 220 470 250 Z", "#F7A277") + fill("M600 250 C710 290 758 390 750 510 C740 690 610 780 480 780 C660 690 690 420 600 250 Z", "#EE7F62") + line("M470 256 C400 360 390 600 460 776", 12, "#DB6A4E")
    return on(LILAC, s + line("M476 256 L486 190", 22, STALK) + leaf(484, 210, -24, 1.3) + leaf(478, 214, 196, 1.0) + shine(300, 460, 26, 64, 16), 800)


def kiwi():
    s = oval(370, 470, 250, 200, "#8A6A3B") + "".join(line(f"M{160 + 38 * k} {440 + 46 * (k % 3)} l12 26", 6, "#A6844E") for k in range(12))
    s += oval(640, 580, 220, 210, "#8A6A3B") + oval(640, 580, 200, 190, "#8CBF3F") + oval(640, 580, 170, 160, "#A5D155") + "".join(line(f"M{640 + 70 * math.cos(a):.0f} {580 + 66 * math.sin(a):.0f} L{640 + 164 * math.cos(a):.0f} {580 + 154 * math.sin(a):.0f}", 7, "#C5E38A") for a in (2 * math.pi * k / 16 for k in range(16)))
    return on(PINK, s + oval(640, 580, 60, 56, "#F0F5D8") + "".join(oval(640 + 92 * math.cos(a), 580 + 87 * math.sin(a), 9, 14, INK) for a in (2 * math.pi * (k + .5) / 16 for k in range(16))), 806, 330)


def fig():
    s = fill("M370 180 C400 180 410 230 420 280 C520 330 590 420 580 540 C570 680 480 750 370 750 C250 750 160 680 156 540 C150 420 230 330 330 280 C340 230 340 180 370 180 Z", "#5B3A6E") + fill("M420 280 C520 330 590 420 580 540 C570 680 480 750 370 750 C510 650 500 420 420 280 Z", "#46295A")
    s += "".join(line(f"M{374 + 4 * k} 300 C{374 + 60 * k} 400 {374 + 70 * k} 600 {374 + 30 * k} 740", 7, "#7A5890") for k in (-2, -1, 1))
    s += fill("M670 370 C690 370 696 410 704 440 C790 480 846 540 840 640 C832 750 760 810 670 810 C580 810 510 750 504 640 C500 540 556 480 640 440 C646 410 650 370 670 370 Z", "#5B3A6E") + fill("M670 460 C770 480 822 560 818 640 C810 736 750 790 670 790 C590 790 532 736 526 640 C522 560 576 480 670 460 Z", "#F4E3C8")
    s += oval(672, 650, 108, 112, "#D9576A") + "".join(oval(672 + r * math.cos(a), 650 + r * math.sin(a), 8, 8, "#F9D9A0") for r, n in ((28, 5), (58, 10), (86, 15)) for a in (2 * math.pi * k / n for k in range(n)))
    return on(CREAM, s + shine(250, 480, 20, 54, 20), 822, 320)


TILES = things(
    ("mango", mango), ("banana", banana), ("apple", apple), ("orange", orange), ("grapes", grapes), ("guava", guava), ("papaya", papaya), ("pineapple", pineapple),
    ("watermelon", watermelon), ("pomegranate", pomegranate), ("coconut", coconut), ("lemon", lemon), ("pear", pear), ("cherry", cherry), ("strawberry", strawberry), ("litchi", litchi),
    ("plum", plum), ("peach", peach), ("kiwi", kiwi), ("fig", fig))

if __name__ == "__main__":
    save("fruits-1", TILES)
