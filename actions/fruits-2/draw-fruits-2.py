#!/usr/bin/env python3
"""Draws the second twenty "Fruits", one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-fruits-2.py        the grid: python3 ../build-grid-gif.py fruits-2
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

one = load("fruits_1", "fruits-1", "draw-fruits-1.py")
on, leaf, shine, citrus, STALK = one.on, one.leaf, one.shine, one.citrus, one.STALK
CREAM, SKY, MINT, PINK, LILAC = one.CREAM, one.SKY, one.MINT, one.PINK, one.LILAC

TITLE = "Fruits 2"
COLS = 4
STILL = True


def spread(n, seed=1):
    """n points spread evenly over a circle of radius 1."""
    return [(math.sqrt((k + .5) / n) * math.cos(k * 2.39996 + seed), math.sqrt((k + .5) / n) * math.sin(k * 2.39996 + seed)) for k in range(n)]


def muskmelon():
    s = oval(370, 450, 250, 230, "#E5B96A") + "".join(line(f"M{370 + x} {226 + abs(x) * .3:.0f} Q{370 + x * 1.8:.0f} 450 {370 + x} {674 - abs(x) * .3:.0f}", 9, "#B9A04E") for x in (-140, -70, 0, 70, 140))
    s += "".join(line(f"M{370 + a * 220:.0f} {450 + b * 200:.0f} l{24 if k % 2 else -20} {16 if k % 3 else -18}", 5, "#F6E3B4") for k, (a, b) in enumerate(spread(60))) + line("M372 226 L380 170", 24, "#8FA04A")
    s += fill("M440 560 C470 740 580 830 700 820 C820 806 890 700 890 540 C840 640 760 690 670 690 C570 690 490 640 440 560 Z", "#E5B96A") + fill("M452 580 C500 660 580 706 670 706 C760 706 836 660 884 570 C870 690 800 780 700 790 C590 800 494 720 452 580 Z", "#F7A95B") + fill("M520 640 C570 690 620 706 670 706 C720 706 780 690 826 650 C790 720 730 736 680 736 C620 736 560 710 520 640 Z", "#F3D08A")
    return on(MINT, s, 836, 340)


def custard_apple():
    s = fill("M470 210 C660 190 790 340 760 520 C730 690 600 800 470 800 C340 800 210 690 180 520 C150 340 290 190 470 210 Z", "#7D9E4A")
    rows = ((270, 3, 110), (350, 5, 118), (440, 5, 124), (530, 5, 122), (620, 5, 108), (704, 4, 92), (766, 2, 84))
    for i, (y, n, gap) in enumerate(rows):
        for k in range(n):
            x = 470 + (k - (n - 1) / 2 + (0 if n % 2 or i > 4 else 0)) * gap
            s += oval(x, y, gap * .56, 54, "#5F8038") + oval(x - 5, y - 8, gap * .47, 42, "#A9C56C") + oval(x - 14, y - 20, 18, 12, "#C9DD98")
    return on(PINK, s + line("M470 220 L480 140", 26, STALK) + leaf(478, 180, -20, 1.1), 816)


def jackfruit():
    s = line("M420 90 L440 220", 34, STALK) + leaf(430, 150, -10, 1.2)
    b = oval(0, 0, 230, 320, "#A9A03A") + "".join(poly([(a * 214 - 15, c * 300 + 12), (a * 214, c * 300 - 17), (a * 214 + 15, c * 300 + 12)], "#7F7A24" if k % 3 else "#D3C95E") for k, (a, c) in enumerate(spread(190)))
    s += at(b, 400, 500, .98, 8)
    s += fill("M560 700 C560 610 640 560 720 570 C820 580 880 650 870 730 C860 800 790 840 710 836 C620 830 560 780 560 700 Z", "#7F7A24") + fill("M580 700 C584 630 650 584 720 592 C806 600 856 660 848 726 C840 786 780 818 712 814 C634 810 580 766 580 700 Z", "#FBF0C6")
    s += "".join(at(oval(0, 0, 44, 58, YELLOW[0]) + oval(0, 6, 20, 30, "#C98A4B"), x, y, 1, a) for x, y, a in ((650, 670, -30), (730, 650, 10), (800, 700, 40), (670, 750, 30), (756, 750, -20)))
    return on(SKY, s, 846, 330)


def dates():
    s = line("M480 110 C480 200 480 260 480 330", 20, YELLOW[1])
    pts = ((330, 380, 40), (470, 420, 4), (620, 380, -36), (260, 560, 50), (400, 610, 20), (560, 610, -16), (690, 560, -46))
    for x, y, a in pts:
        s += line(f"M480 {260 + abs(x - 480) * .1:.0f} Q{(x + 480) / 2:.0f} {y - 160} {x} {y - 80}", 12, YELLOW[1])
    for x, y, a in pts:
        s += at(oval(0, 0, 70, 116, "#6E3B1C") + oval(-10, -6, 50, 96, "#8E5129") + line("M-24 -60 Q-36 0 -20 60 M10 -76 Q4 0 14 70", 7, "#6E3B1C") + oval(-30, -44, 10, 24, "#D9A06B") + box(-24, -122, 48, 24, 12, YELLOW[1]), x, y + 20, 1, a * .5)
    return on(CREAM, s, 800, 260)


def jamun():
    s = line("M250 160 Q480 120 700 170 M400 150 L370 330 M520 144 L560 280 M620 156 L700 380", 18, STALK) + leaf(250, 160, 160, 1.0) + leaf(690, 170, 10, 1.1) + leaf(460, 140, -50, .9)
    for x, y, a in ((360, 460, 10), (560, 420, -8), (710, 530, -20), (470, 650, 16)):
        s += at(oval(0, 0, 92, 136, "#3B2150") + oval(-14, -8, 66, 108, "#54306F") + oval(-36, -52, 14, 34, "#A98BC0") + oval(0, -132, 26, 14, GREEN[1]), x, y, 1, a)
    return on(MINT, s, 830, 260)


def chikoo():
    s = oval(360, 480, 230, 220, "#A9774A") + "".join(oval(360 + 210 * a, 480 + 200 * b, 6, 6, "#8E5F37") for a, b in spread(70)) + box(330, 236, 60, 34, 14, STALK) + line("M360 240 L360 200", 18, STALK)
    s += oval(650, 610, 196, 186, "#8E5F37") + oval(650, 610, 178, 168, "#D99A62") + oval(650, 610, 150, 140, "#E5AC76") + "".join(at(oval(0, 0, 22, 60, INK) + line("M-8 -36 L-8 30", 6, "#6B5A55"), 650 + 48 * k, 610, 1, 14 * k) for k in (-1, 1))
    return on(LILAC, s + shine(260, 400, 22, 48, 30), 806, 340)


def star_fruit():
    def star(x, y, q, c, c2):
        return poly([(x + (q if k % 2 == 0 else q * .46) * math.sin(math.pi * k / 5), y - (q if k % 2 == 0 else q * .46) * math.cos(math.pi * k / 5)) for k in range(10)], c, f'stroke="{c2}" stroke-width="26" stroke-linejoin="round"')
    s = at(fill("M-250 0 C-200 -120 -80 -160 60 -140 C180 -120 260 -60 290 0 C260 60 180 120 60 140 C-80 160 -200 120 -250 0 Z", "#D9B92B") + fill("M-250 0 C-160 -60 160 -70 290 0 C160 60 -160 60 -250 0 Z", "#F3D94A") + fill("M-230 -30 C-160 -120 -40 -150 60 -140 C180 -120 250 -70 280 -20 C140 -90 -100 -100 -230 -30 Z", "#EBCB38") + line("M-250 0 L-300 -6", 22, "#8FA04A"), 400, 330, 1, -18)
    s += star(620, 610, 200, "#FBF0A6", "#D9B92B") + "".join(at(oval(0, -46, 11, 26, "#B98A2E"), 620, 610, 1, 72 * k) for k in range(5)) + "".join(line(f"M620 610 L{620 + 160 * math.sin(2 * math.pi * k / 5):.0f} {610 - 160 * math.cos(2 * math.pi * k / 5):.0f}", 6, "#EBCB38") for k in range(5))
    return on(SKY, s, 836, 250)


def dragon_fruit():
    s = "".join(at(fill("M-44 0 C-50 -70 -10 -130 30 -160 C40 -100 50 -50 44 0 Z", "#8FBF4F") + fill("M-44 0 C-46 -40 -30 -70 -10 -96 C10 -60 30 -30 44 0 Z", "#D93C7B"), 370 + 200 * math.sin(math.radians(a)), 470 - 220 * math.cos(math.radians(a)), .85, a) for a in range(-150, 170, 40))
    s += oval(370, 480, 214, 244, "#D93C7B") + "".join(at(fill("M-40 20 C-40 -40 0 -70 20 -100 C36 -50 44 -20 40 20 Z", "#B92A64") + fill("M10 -62 L20 -100 L30 -60 Z", "#8FBF4F"), x, y, .9, (x - 370) * .2) for x, y in ((280, 400), (390, 350), (470, 450), (330, 540), (440, 600), (260, 640)))
    s += oval(660, 600, 190, 210, "#D93C7B") + oval(660, 600, 166, 186, PALE) + "".join(oval(660 + 150 * a, 600 + 168 * b, 7, 9, INK) for a, b in spread(60))
    return on(CREAM, s, 826, 340)


def apricot():
    s = oval(350, 500, 210, 206, "#F4A63C") + fill("M400 300 C500 320 566 400 560 510 C552 640 460 706 350 706 C470 620 480 420 400 300 Z", "#E58A2B") + line("M352 298 C310 400 310 580 350 704", 9, "#D9782A") + line("M352 300 L360 240", 18, STALK) + leaf(356, 264, -20, .95)
    s += oval(660, 610, 184, 178, "#E58A2B") + oval(660, 610, 168, 162, "#FBC56B") + oval(660, 614, 74, 88, "#8E5F37") + oval(660, 610, 58, 74, "#A9774A") + line("M660 544 L660 680", 6, "#8E5F37")
    return on(MINT, s + shine(240, 430, 22, 50, 24, PALE), 798, 330)


def berry(cx, cy, pts, q, c, c2, c3):
    return "".join(oval(cx + x, cy + y, q, q, c if k % 2 else c2) + oval(cx + x - q * .3, cy + y - q * .35, q * .26, q * .26, c3) for k, (x, y) in enumerate(pts))


def crown(x, y, z=1.0, n=5):
    return at("".join(at(fill("M-24 0 C-34 50 -14 100 0 124 C14 100 34 50 24 0 Z", GREEN[k % 2]), 0, 0, 1, a) for k, a in enumerate((-90, 90, -50, 50, 0)[:n])) + line("M0 0 Q0 -60 30 -90", 18, GREEN[1]), x, y, z)


CONE = [(x, y) for y, xs in ((-150, (-90, 0, 90)), (-84, (-138, -46, 46, 138)), (-14, (-150, -76, 0, 76, 150)), (58, (-120, -40, 40, 120)), (126, (-76, 0, 76)), (184, (-34, 34))) for x in xs]


def blackberry():
    return on(PINK, berry(480, 510, CONE, 54, "#2F2340", "#443358", "#9C8BB4") + crown(480, 330, 1.25), 806, 150)


def raspberry():
    s = fill("M320 330 C280 460 380 740 480 760 C580 740 680 460 640 330 Z", "#C22F55") + berry(480, 510, CONE, 52, "#E4506F", "#D93C5F", "#F8B9C6")
    return on(SKY, s + crown(480, 330, 1.25), 800, 150)


def mulberry():
    s = ""
    for x, y, a, c, c2 in ((340, 470, 10, "#5A1F3E", "#74294F"), (620, 500, -10, "#A92B4B", "#C23C5D")):
        pts = [(X, Y) for Y, xs in ((-190, (-34, 34)), (-140, (-60, 0, 60)), (-84, (-76, -26, 26, 76)), (-28, (-84, -30, 30, 84)), (28, (-84, -30, 30, 84)), (84, (-76, -26, 26, 76)), (138, (-54, 0, 54)), (186, (-26, 26))) for X in xs]
        s += turn(line(f"M{x} {y - 200} Q{x} {y - 270} {480} 140", 14, GREEN[1]) + berry(x, y, pts, 36, c, c2, "#E9A9BB"), a * .4, x, y)
    return on(CREAM, s + leaf(480, 150, 10, 1.5) + leaf(480, 150, 170, 1.4), 780, 260)


def blueberry():
    s = leaf(560, 330, -30, 1.4) + leaf(400, 330, 210, 1.2)
    for x, y, q in ((330, 420, 140), (610, 410, 146), (470, 620, 164)):
        s += oval(x, y, q, q, "#40599C") + oval(x - q * .14, y - q * .12, q * .78, q * .78, "#5B77BC") + poly([(x + (q * .36 if k % 2 == 0 else q * .2) * math.sin(math.pi * k / 5), y - q * .1 - (q * .36 if k % 2 == 0 else q * .2) * math.cos(math.pi * k / 5)) for k in range(10)], "#2B3C70") + oval(x - q * .55, y - q * .5, q * .1, q * .16, "#B9C9EA")
    return on(MINT, s, 800, 250)


def sweet_lime():
    s = oval(360, 480, 236, 230, "#A8BF3A") + fill("M470 276 C580 320 620 420 600 520 C580 640 480 710 360 710 C520 640 560 430 470 276 Z", "#8AA22A") + "".join(oval(360 + 200 * a, 480 + 190 * b, 6, 6, "#8AA22A") for a, b in spread(24)) + leaf(362, 260, -24, 1.0) + oval(360, 256, 18, 12, GREEN[1])
    return on(PINK, s + citrus(660, 610, 182, "#A8BF3A", "#FBFBE3", "#F2EDA0", 10) + shine(250, 390, 22, 48, 34), 800, 340)


def avocado():
    def half(c1, c2):
        return fill("M0 -290 C80 -290 110 -200 140 -80 C190 0 210 60 200 130 C180 240 90 290 0 290 C-90 290 -180 240 -200 130 C-210 60 -190 0 -140 -80 C-110 -200 -80 -290 0 -290 Z", c1) + (fill("M0 -262 C64 -262 90 -180 118 -70 C166 6 184 60 174 126 C156 222 78 264 0 264 C-78 264 -156 222 -174 126 C-184 60 -166 6 -118 -70 C-90 -180 -64 -262 0 -262 Z", c2) + fill("M0 -230 C48 -230 72 -160 96 -56 C140 20 152 64 144 118 C130 198 66 234 0 234 C-66 234 -130 198 -144 118 C-152 64 -140 20 -96 -56 C-72 -160 -48 -230 0 -230 Z", "#E9E79A") if c2 else "")
    s = at(half("#3F5B2F", None), 330, 460, 1.0, -14) + at(half("#3F5B2F", "#A9C75A") + oval(0, 100, 92, 94, "#7A4F28") + oval(-26, 70, 24, 28, "#A9774A"), 620, 520, 1.0, 12)
    return on(LILAC, s + shine(230, 420, 18, 60, 10), 816, 330)


def gooseberry():
    s = line("M170 180 Q480 120 800 200 M400 150 L390 300 M600 156 L620 330", 16, STALK) + leaf(180, 180, 150, .8) + leaf(790, 200, 20, .8) + leaf(500, 146, -60, .8)
    for x, y, q in ((360, 440, 158), (640, 470, 164)):
        s += oval(x, y, q, q * .96, "#C6D86A") + "".join(line(f"M{x} {y - q * .94:.0f} Q{x + k * q * .55:.0f} {y} {x} {y + q * .94:.0f}", 7, "#A3B84A") for k in (-2.2, -1.1, 0, 1.1, 2.2)) + shine(x - q * .55, y - q * .35, 14, 34, 26) + oval(x, y - q * .94, 18, 10, "#8FA04A")
    s += oval(500, 700, 120, 114, "#C6D86A") + "".join(line(f"M500 590 Q{500 + k * 66} 700 500 810", 6, "#A3B84A") for k in (-2.2, -1.1, 0, 1.1, 2.2))
    return on(CREAM, s, 826, 260)


def tamarind():
    d = "M0 0 C40 60 30 110 60 160 C100 220 90 280 130 330 C170 380 220 390 270 430"
    pod = line(d, 118, "#8E5F37") + line("M10 -10 C50 60 44 100 74 150 C114 210 104 262 146 312 C180 350 230 366 276 404", 36, "#A9774A") + line("M0 -20 L-20 -90", 14, STALK)
    s = at(pod, 250, 300, .95, -14) + leaf(230, 200, -10, .8)
    q = line("M0 0 C50 60 50 130 90 190 C130 250 200 280 260 300", 116, "#8E5F37") + "".join(oval(x, y, 50, 46, "#5E3017") + oval(x - 12, y - 12, 18, 14, "#7A4526") for x, y in ((16, 30), (56, 120), (110, 206), (200, 262))) + line("M-10 0 C36 70 40 140 80 200 C120 262 190 300 250 316", 8, "#D9B58A")
    s += at(q, 520, 250, 1.0, 8)
    return on(MINT, s, 0, 0)


def olive():
    s = line("M200 170 Q500 150 780 280", 18, STALK) + "".join(at(fill("M0 0 C50 -36 150 -36 220 0 C150 34 50 34 0 0 Z", "#7E9A62" if k % 2 else "#5F7D49"), x, y, 1.0, a) for k, (x, y, a) in enumerate(((260, 160, -40), (360, 160, 220), (480, 170, -50), (640, 220, -20), (700, 246, 60), (240, 176, 120))))
    for x, y, a in ((380, 420, 14), (590, 460, -10)):
        s += line(f"M{x} {y - 120} L{x + (500 - x) * .3:.0f} 190", 10, "#5F7D49") + at(oval(0, 0, 106, 146, "#8FA04A") + oval(-14, -10, 80, 116, "#A9BB5E") + oval(-44, -56, 14, 32, "#DDE6B0"), x, y, 1, a)
    s += at(oval(0, 0, 100, 136, "#8FA04A") + oval(-12, -8, 76, 108, "#A9BB5E") + oval(0, 90, 34, 26, RED[0]) + oval(-40, -50, 13, 30, "#DDE6B0"), 480, 690, .9, 96)
    return on(PINK, s, 800, 200)


def passion_fruit():
    s = oval(350, 470, 226, 226, "#5E2A4E") + oval(320, 440, 176, 176, "#743A62") + leaf(352, 256, -26, 1.0) + line("M350 250 L346 200", 18, GREEN[1]) + shine(250, 380, 22, 50, 34)
    s += oval(650, 600, 204, 200, "#5E2A4E") + oval(650, 600, 184, 180, "#F6E4EC") + oval(650, 600, 146, 142, "#F2A51F") + "".join(oval(650 + 122 * a, 600 + 118 * b, 25, 27, "#F9CF5C") + oval(650 + 122 * a, 600 + 118 * b, 11, 15, INK) for a, b in spread(19))
    return on(SKY, s, 816, 340)


def wood_apple():
    s = oval(350, 460, 230, 226, "#C9B65E") + "".join(oval(350 + 206 * a, 460 + 202 * b, 9, 7, "#A3924A") for a, b in spread(50)) + line("M350 240 L356 180", 24, STALK) + leaf(354, 220, -20, .9)
    s += oval(650, 600, 214, 204, "#A3924A") + oval(650, 600, 192, 182, "#F0E2B0") + oval(650, 600, 172, 162, "#EE9A3A")
    s += "".join(oval(650 + 96 * math.cos(a), 600 + 90 * math.sin(a), 32, 30, "#D97F22") + "".join(oval(650 + 96 * math.cos(a) + dx, 600 + 90 * math.sin(a) + dy, 7, 9, "#FBE9C2") for dx, dy in ((-10, -6), (10, -6), (0, 12))) for a in (2 * math.pi * k / 8 for k in range(8))) + oval(650, 600, 36, 34, "#F4B25E")
    return on(CREAM, s, 816, 340)


TILES = things(
    ("muskmelon", muskmelon), ("custard apple", custard_apple), ("jackfruit", jackfruit), ("sweet lime", sweet_lime), ("dates", dates), ("jamun", jamun), ("chikoo", chikoo), ("tamarind", tamarind),
    ("gooseberry", gooseberry), ("wood apple", wood_apple), ("apricot", apricot), ("olive", olive), ("star fruit", star_fruit), ("dragon fruit", dragon_fruit), ("passion fruit", passion_fruit), ("avocado", avocado),
    ("mulberry", mulberry), ("blackberry", blackberry), ("raspberry", raspberry), ("blueberry", blueberry))

if __name__ == "__main__":
    save("fruits-2", TILES)
