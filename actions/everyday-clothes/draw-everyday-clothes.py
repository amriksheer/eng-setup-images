#!/usr/bin/env python3
"""Draws the twenty "Everyday clothes", one still picture each, 960 x 960 WebP with no words.

Beside ../winter, with its helpers. Clothes that have their shape only on a body (saree, dupatta, turban) are shown on a person, and only they
have the strong colour. Warm clothes (coat, sweater, scarf, gloves, socks, boots) are in ../winter.
Run: python3 draw-everyday-clothes.py        the grid: python3 ../build-grid-gif.py everyday-clothes
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "Everyday clothes"
COLS = 4
STILL = True


def on(c, inner, y=806, w=0):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 24, "#000000", 'fill-opacity=".09"') if w else "") + inner


def torso(c, d, long=False, hem=780, body=(300, 660)):
    """The front of a shirt with its sleeves; c is the cloth, d its shade."""
    a, b = body
    if long:
        s = fill(f"M390 180 L570 180 C680 200 740 250 760 330 L860 700 L760 730 L{b} 440 L{b} {hem} L{a} {hem} L{a} 440 L200 730 L100 700 L200 330 C220 250 280 200 390 180 Z", c)
    else:
        s = fill(f"M390 180 L570 180 C680 200 740 240 790 320 L860 450 L750 520 L{b} 420 L{b} {hem} L{a} {hem} L{a} 420 L210 520 L100 450 L170 320 C220 240 280 200 390 180 Z", c)
    return s + line(f"M{a} 420 L{a} {hem - 6} M{b} 420 L{b} {hem - 6}", 8, d)


def legs(c, d, top=170, foot=820, wide=1.0, out=0):
    """Trousers from the front."""
    w = 130 * wide
    return fill(f"M320 {top} L640 {top} L{680 + out} {foot} L{680 + out - 2 * w * .75:.0f} {foot} L480 {top + 230} L{280 - out + 2 * w * .75:.0f} {foot} L{280 - out} {foot} Z", c) + line(f"M480 {top + 60} L480 {top + 230}", 8, d)


def shirt():
    s = torso(PALE, STONE[0], True) + fill("M390 180 L480 270 L420 330 L350 210 Z M570 180 L480 270 L540 330 L610 210 Z", STONE[0]) + line("M480 270 L480 776", 7, STONE[0]) + "".join(oval(480, 350 + 88 * k, 11, 11, NAVY[0]) for k in range(5)) + line("M540 430 L620 430 L620 520 L580 546 L540 520 Z", 8, STONE[0])
    s += line("M112 690 L208 722 M752 722 L848 690", 26, STONE[0], BUTT)
    return on("#A9CBE0", s)


def t_shirt():
    s = torso(RED[0], RED[1]) + '<path d="M390 180 Q480 290 570 180" fill="none" stroke="%s" stroke-width="24"/>' % RED[1] + fill("M400 176 Q480 262 560 176 Z", MINT) + star(480, 500, 3.2, YELLOW[0]) + line("M112 440 L208 506 M752 506 L848 440", 12, RED[1])
    return on(MINT, s)


def vest():
    s = fill("M330 170 L390 170 C400 300 430 350 480 350 C530 350 560 300 570 170 L630 170 C640 300 660 380 700 420 L700 800 L260 800 L260 420 C300 380 320 300 330 170 Z", PALE) + '<path d="M390 170 C400 300 430 350 480 350 C530 350 560 300 570 170 M630 170 C640 300 660 380 700 420 M330 170 C320 300 300 380 260 420" fill="none" stroke="%s" stroke-width="14"/>' % STONE[0] + "".join(line(f"M{300 + 45 * k} 440 L{300 + 45 * k} 780", 4, "#E6E0D6") for k in range(9)) + line("M264 780 L696 780", 8, STONE[0])
    return on("#C9B7DE", s)


def jacket():
    s = torso("#4B4F5E", "#343846", True, 760, (290, 670)) + fill("M390 180 L480 300 L570 180 Q480 220 390 180 Z", RED[0]) + fill("M390 180 L350 220 L430 360 L480 300 Z M570 180 L610 220 L530 360 L480 300 Z", "#343846") + line("M480 300 L480 756", 16, STEEL) + line("M480 300 L480 756", 5, "#343846", 'stroke-dasharray="8 8"') + box(466, 420, 28, 54, 8, STEEL3)
    s += line("M340 560 L410 620 M620 560 L550 620", 14, STEEL) + box(290, 720, 380, 44, 8, "#343846") + line("M112 690 L208 722 M752 722 L848 690", 30, "#343846", BUTT) + line("M350 460 L400 420 M610 460 L560 420", 10, "#343846")
    return on(CREAM, s)


def tie():
    s = fill("M420 130 L540 130 L570 230 L510 290 L450 290 L390 230 Z", NAVY[1]) + fill("M450 290 L510 290 L580 720 L480 840 L380 720 Z", NAVY[0]) + f'<clipPath id="ti"><path d="M450 290 L510 290 L580 720 L480 840 L380 720 Z"/></clipPath><g clip-path="url(#ti)">' + "".join(line(f"M340 {420 + 120 * k} L620 {300 + 120 * k}", 34, YELLOW[0]) for k in range(6)) + "</g>"
    c = fill("M250 180 L420 130 L480 260 L360 380 Z M710 180 L540 130 L480 260 L600 380 Z", PALE) + line("M250 180 L360 380 L480 260 L600 380 L710 180", 9, STONE[0])
    return on(PINK, c + s)


def cap():
    s = fill("M200 560 C190 330 330 220 480 220 C640 220 740 330 740 560 Z", GREEN[0]) + fill("M560 236 C680 270 740 380 740 560 L640 560 C650 420 620 300 560 236 Z", GREEN[1]) + line("M400 232 C340 330 330 450 336 556 M540 230 C580 330 580 450 570 556", 8, GREEN[1]) + oval(470, 216, 32, 20, GREEN[1])
    s += fill("M190 540 C340 500 600 500 750 540 C850 560 930 620 920 670 C800 620 640 600 480 610 C360 616 260 620 200 600 Z", "#25603F") + oval(460, 420, 66, 62, PALE) + star(460, 420, 1.3, RED[0])
    return on(SKY, s, 720, 330)


def trousers():
    s = legs("#8B6B4A", "#6C5136") + box(316, 150, 328, 56, 10, "#6C5136") + "".join(box(x, 144, 18, 68, 5, "#A98660") for x in (360, 470, 582)) + line("M350 220 L330 300 M610 220 L630 300", 9, "#6C5136") + line("M384 440 L330 800 M576 440 L630 800", 7, "#A98660") + oval(480, 178, 11, 11, YELLOW[0])
    return on(MINT, s)


def jeans():
    s = legs("#3F6FA3", "#2C4F78") + box(316, 150, 328, 56, 10, "#2C4F78") + "".join(box(x, 144, 18, 68, 5, "#5C8DC2") for x in (360, 582)) + '<path d="M336 210 Q350 290 430 290 L440 208 M624 210 Q610 290 530 290 L520 208" fill="none" stroke="#F0B95A" stroke-width="8" stroke-dasharray="14 8"/>' + line("M300 700 L290 816 M660 700 L670 816 M480 260 Q510 340 480 396", 7, "#F0B95A", 'stroke-dasharray="14 8"') + oval(480, 178, 13, 13, "#F0B95A") + oval(360, 520, 40, 70, "#6E9CCB") + oval(600, 520, 40, 70, "#6E9CCB") + fill("M280 790 L436 790 L430 826 L278 826 Z M680 790 L524 790 L530 826 L682 826 Z", "#9DBCDB")
    return on(CREAM, s)


def shorts():
    s = fill("M290 240 L670 240 L770 650 L520 690 L480 480 L440 690 L190 650 Z", ORANGE[0]) + box(286, 220, 388, 60, 14, ORANGE[1]) + line("M480 290 L480 480", 8, ORANGE[1]) + line("M260 380 L210 630 M700 380 L750 630", 22, PALE) + line("M460 276 C430 340 420 380 440 420 M500 276 C530 340 540 370 520 410", 11, PALE)
    return on(SKY, s)


def pyjamas():
    c, d = "#8FB7DE", "#5F8DBB"
    t = fill("M400 130 L560 130 C640 146 680 180 700 230 L770 420 L690 450 L630 330 L630 500 L330 500 L330 330 L270 450 L190 420 L260 230 C280 180 320 146 400 130 Z", c)
    l = fill("M340 540 L620 540 L650 860 L510 860 L480 670 L450 860 L310 860 Z", c)
    st = "".join(line(f"M{200 + 46 * k} 120 L{200 + 46 * k} 880", 9, PALE) for k in range(13))
    s = '<clipPath id="py"><path d="M400 130 L560 130 C640 146 680 180 700 230 L770 420 L690 450 L630 330 L630 500 L330 500 L330 330 L270 450 L190 420 L260 230 C280 180 320 146 400 130 Z M340 540 L620 540 L650 860 L510 860 L480 670 L450 860 L310 860 Z"/></clipPath>'
    s += t + l + f'<g clip-path="url(#py)">{st}</g>' + fill("M400 130 L480 220 L440 270 L370 160 Z M560 130 L480 220 L520 270 L590 160 Z", d) + line("M480 220 L480 496", 7, d) + "".join(oval(480, 290 + 70 * k, 10, 10, YELLOW[0]) for k in range(3)) + box(336, 526, 288, 34, 8, d) + line("M470 560 q-20 40 -30 60 M490 560 q20 40 30 60", 8, PALE)
    return on("#4A5A86", oval(790, 200, 76, 76, "#FCEBB8") + oval(826, 176, 70, 70, "#4A5A86") + star(150, 220, .8, "#FCEBB8") + star(820, 640, .7, "#FCEBB8") + star(130, 680, .6, "#FCEBB8") + s)


def belt():
    s = fill("M130 420 C130 260 330 200 480 200 C630 200 830 260 830 420 L830 520 C830 380 630 320 480 320 C330 320 130 380 130 520 Z", "#5C3420") + fill("M130 420 C130 560 330 620 480 620 C630 620 830 560 830 420 L830 540 C830 680 630 740 480 740 C330 740 130 680 130 540 Z", "#7A4526") + '<path d="M146 446 C170 570 340 640 480 640 C620 640 790 570 814 446 M146 560 C190 660 340 718 480 718 C620 718 770 660 814 560" fill="none" stroke="#C08A5A" stroke-width="6" stroke-dasharray="16 12"/>'
    s += box(390, 592, 190, 176, 20, YELLOW[1]) + box(424, 624, 122, 112, 8, "#7A4526") + line("M400 680 L560 680", 20, YELLOW[0]) + "".join(oval(620 + 46 * k, 672 - 14 * k, 10, 10, "#3A2012") for k in range(3)) + box(360, 600, 26, 158, 8, "#5C3420")
    return on(LILAC, s, 800, 260)


def shoes():
    k = fill("M-194 -70 C-164 -84 -100 -84 -64 -74 C-30 -44 20 -36 90 -30 C180 -20 220 20 220 60 L-200 60 C-210 0 -210 -60 -190 -110 Z", "#7A4526") + fill("M90 -30 C180 -20 220 20 220 60 L90 60 C60 40 60 0 90 -30 Z", "#5C3420") + box(-206, 56, 432, 28, 10, INK) + box(-206, 80, 110, 26, 6, INK) + "".join(line(f"M{-56 + 36 * j} {-54 + 9 * j} l40 -22", 10, "#E8D3B0") for j in range(3)) + oval(-130, -72, 62, 16, "#3A2012")
    return on(SAND, at(k, 400, 370, 1.25) + at(k, 520, 660, 1.35), 0, 0)


def sandals():
    k = lambda f: at(group(fill("M-70 -300 C0 -340 90 -300 100 -200 C106 -100 60 0 70 120 C80 240 60 320 -10 320 C-90 320 -100 230 -90 120 C-80 20 -130 -100 -120 -200 C-114 -260 -100 -286 -70 -300 Z", "#B9743F") + fill("M-62 -280 C0 -316 76 -280 82 -196 C86 -100 42 0 52 120 C60 226 48 300 -10 300 C-76 300 -84 226 -74 120 C-64 20 -112 -100 -104 -200 C-98 -250 -86 -270 -62 -280 Z", "#E2B27C") + line("M-10 -210 C-40 -150 -90 -110 -100 -60 M-10 -210 C30 -150 70 -110 74 -60", 44, RED[0]) + line("M-86 130 C-60 80 40 80 66 130", 40, RED[0]) + box(-16, 78, 44, 40, 8, YELLOW[0]), "scale(-1 1)" if f else "scale(1 1)"), 330 if not f else 630, 480, 1.05, 6 if f else -6)     # noqa: E731
    return on(MINT, k(False) + k(True))


def kurta():
    s = fill("M390 130 L570 130 C660 150 710 190 730 250 L830 600 L740 630 L650 390 L690 850 L270 850 L310 390 L220 630 L130 600 L230 250 C250 190 300 150 390 130 Z", "#2F8F86") + line("M310 390 L282 846 M650 390 L678 846", 7, "#1F6E67") + line("M300 660 L282 846 M660 660 L678 846", 16, "#1F6E67")
    s += box(446, 150, 68, 300, 8, "#1F6E67") + "".join(oval(480, 210 + 66 * k, 11, 11, YELLOW[0]) for k in range(4)) + '<path d="M390 130 Q480 190 570 130" fill="none" stroke="%s" stroke-width="30"/>' % YELLOW[1] + line("M276 830 L684 830 M146 590 L228 616 M732 616 L814 590", 20, YELLOW[1], BUTT)
    return on(PINK, s)


def salwar():
    c, d = PURPLE
    s = fill("M330 170 L630 170 C700 260 800 420 790 600 C780 700 740 760 690 790 L590 790 C540 700 500 560 480 470 C460 560 420 700 370 790 L270 790 C220 760 180 700 170 600 C160 420 260 260 330 170 Z", c)
    s += "".join(line(d_, 9, d) for d_ in ("M380 240 C320 400 270 560 300 770", "M420 240 C380 420 340 600 330 780", "M330 250 C260 400 210 520 250 720", "M580 240 C640 400 690 560 660 770", "M540 240 C580 420 620 600 630 780", "M630 250 C700 400 750 520 710 720", "M480 240 L480 460"))
    s += box(322, 150, 316, 52, 12, d) + line("M460 200 C430 250 420 290 430 330 M500 200 C530 250 540 280 530 320", 11, YELLOW[0]) + box(262, 780, 116, 50, 10, YELLOW[0]) + box(582, 780, 116, 50, 10, YELLOW[0])
    return on(CREAM, s)


GONE = "#E6E1DA"


def _woman(top, bottom, skin=FAIR):
    p = Person(skin, BLACK, "long", top, bottom, view="front", sleeve="short", size=1.12, big_head=1.05, shoe="#C9BFB2", extra="earring bindi", hem=.55)
    q = dict(x=480, y=560, ua=14, la=8, ua2=14, la2=8, th=3, sh=0)
    return p, q


def dupatta():
    p, q = _woman(("#EDE8E0", "#D9D2C7"), ("#E3DCD0", "#D0C8BB"))
    s = p.draw(q)
    c, d = "#E8447A", "#B92C5C"
    s += fill("M380 330 C390 400 440 440 480 440 C520 440 570 400 580 330 L640 350 C640 470 560 520 480 520 C400 520 320 470 320 350 Z", c)
    s += fill("M322 350 C300 440 290 640 300 830 L400 840 C390 660 390 520 410 430 Z M638 350 C660 440 670 640 660 830 L560 840 C570 660 570 520 550 430 Z", c) + line("M345 420 C330 560 330 700 336 820 M615 420 C630 560 630 700 624 820", 8, d)
    s += "".join(oval(x, y, 9, 9, YELLOW[0]) for x, y in ((360, 520), (352, 620), (356, 720), (600, 520), (608, 620), (604, 720), (420, 478), (480, 486), (540, 478))) + line("M300 814 L402 824 M558 824 L660 814", 20, YELLOW[0], BUTT) + "".join(line(f"M{308 + 18 * k} 836 l0 22 M{566 + 18 * k} 840 l0 20", 7, YELLOW[0]) for k in range(6))
    return on("#D6EAD8", shift(s, 0, -14), 0, 0)


def saree():
    p, q = _woman(YELLOW, (GONE, GONE), BROWN)
    s = p.draw(q)
    c, d = RED[0], RED[1]
    s += fill("M392 540 L568 540 C600 640 630 760 640 868 L320 868 C330 760 360 640 392 540 Z", c) + "".join(line(f"M{440 + 26 * k} 560 L{424 + 34 * k} 850", 7, d) for k in range(4)) + line("M322 846 L638 846", 26, YELLOW[0], BUTT)
    s += fill("M392 560 C380 500 440 430 540 340 L600 330 L618 372 C560 440 560 500 568 560 Z", c) + line("M400 520 C440 450 500 390 566 338", 16, YELLOW[0]) + fill("M560 338 L620 340 C660 460 670 620 660 780 L584 780 C600 620 590 460 560 338 Z", d) + line("M586 766 L660 766", 24, YELLOW[0], BUTT) + "".join(oval(x, y, 8, 8, YELLOW[0]) for x, y in ((470, 500), (520, 460), (420, 640), (560, 640), (400, 740), (590, 740), (620, 480), (630, 600)))
    return on(SKY, shift(s, 0, -10), 0, 0)


def skirt():
    s = fill("M350 230 L610 230 C660 400 740 580 800 740 C700 800 260 800 160 740 C220 580 300 400 350 230 Z", GREEN[0]) + "".join(line(f"M{480 + 40 * k} 290 Q{480 + 60 * k} 500 {480 + 100 * k} {776 - 8 * abs(k)}", 9, GREEN[1]) for k in (-2, -1, 0, 1, 2)) + box(344, 200, 272, 62, 12, GREEN[1]) + '<path d="M178 700 C280 756 680 756 782 700" fill="none" stroke="%s" stroke-width="22"/>' % YELLOW[0] + oval(580, 232, 12, 12, YELLOW[0])
    return on(PINK, s)


def dress():
    s = fill("M370 130 L420 130 Q480 230 540 130 L590 130 C620 180 640 220 690 250 L640 340 L600 320 L590 440 C660 560 720 680 750 800 C650 850 310 850 210 800 C240 680 300 560 370 440 L360 320 L320 340 L270 250 C320 220 340 180 370 130 Z", "#F2B632") + box(364, 420, 232, 44, 10, RED[0]) + fill("M560 440 l70 -30 l0 66 Z M640 440 l-70 -30 l0 66 Z", RED[1])
    s += "".join(oval(x, y, 15, 15, PALE) for x, y in ((420, 280), (480, 330), (540, 280), (430, 380), (530, 380), (360, 560), (450, 530), (540, 560), (620, 590), (310, 680), (410, 660), (500, 670), (600, 700), (690, 760), (260, 770), (360, 780), (470, 790), (570, 790), (680, 670)))
    return on(LILAC, s)


def turban():
    s = at(bust(FAIR, WHITE), 480, 580, 2.5) + at(big_front(FAIR, BLACK, "short", extra="black beard moustache", mouth=lips("smile", .8)), 480, 580, 2.5)
    s += at(fill("M-76 -4 C-100 -100 -52 -140 4 -140 C60 -140 100 -100 76 -4 C52 -44 26 -56 0 -58 C-26 -56 -52 -44 -76 -4 Z", ORANGE[0]) + line("M-72 -30 C-50 -84 0 -112 60 -112 M-76 -10 C-52 -66 0 -92 76 -84 M-70 -56 C-50 -104 0 -128 40 -130 M-30 -52 C0 -66 40 -72 80 -52", 6, ORANGE[1]) + fill("M-14 -58 L0 -92 L16 -58 Z", "#F8C9A2"), 480, 580, 2.55)
    return on("#C6DDE8", s)


TILES = things(("shirt", shirt), ("T-shirt", t_shirt), ("vest", vest), ("jacket", jacket), ("trousers", trousers), ("jeans", jeans), ("shorts", shorts), ("pyjamas", pyjamas),
               ("kurta", kurta), ("salwar", salwar), ("dupatta", dupatta), ("saree", saree), ("skirt", skirt), ("dress", dress), ("turban", turban), ("cap", cap),
               ("tie", tie), ("belt", belt), ("shoes", shoes), ("sandals", sandals))

if __name__ == "__main__":
    save("everyday-clothes", TILES)
