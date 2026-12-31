#!/usr/bin/env python3
"""Draws the twenty words of "Injury vocabulary", one still picture each, 960 x 960 WebP with no words: the hurt itself, not the plaster.

Run: python3 draw-injury-vocabulary.py        the grid: python3 ../build-grid-gif.py injury-vocabulary
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

parts = load("body_parts", "body-parts", "draw-body-parts.py")
foot_side = parts.foot_side

TITLE = "Injury vocabulary"
COLS = 4
STILL = True

AQUA, ROSE, LEAF, STRAW, MAUVE = "#CFE6EC", "#F8DAD4", "#D6EAD2", "#F8E8BF", "#E0D8EE"
BLOOD, BLOOD2, SORE = "#C62F2F", "#8E1F24", "#E0604A"


def back(c):
    return box(0, 0, 960, 960, 0, c)


def bolts(*rows, z=1.2):
    return "".join(at(fill("M0 -46 L20 -8 L3 -8 L17 38 L-19 -2 L0 -2 L-13 -46 Z", SORE), x, y, z, a) for x, y, a in rows)


def glow(x, y, a, b=None):
    b = b or a
    return "".join(oval(x, y, a * k, b * k, SORE, f'fill-opacity="{o}"') for k, o in ((1, .25), (.7, .3), (.4, .35)))


def forearm_(skin, cloth, inner=""):
    """A forearm across the picture, hand at the upper right."""
    s = line("M-60 760 L600 440", 210, skin[0]) + line("M-100 800 L120 680", 270, cloth[0], BUTT) + line("M70 580 L160 820", 26, cloth[1])
    s += at(fill("M-90 -92 C-20 -120 120 -104 170 -60 C190 0 180 80 130 106 C40 122 -60 116 -90 86 Z", skin[0]) + "".join(line(f"M130 {y} L{310 - 16 * abs(k - 1)} {y - 8 + 6 * k}", 46, skin[0]) + oval(320 - 16 * abs(k - 1), y - 8 + 6 * k, 13, 12, NAIL[skin]) for k, y in enumerate((-66, -18, 30, 78))) + line("M-20 -80 Q60 -160 140 -160", 48, skin[0]), 610, 436, 1.0, -26)
    return s + inner


def knee_(skin, cloth, inner=""):
    """A bent knee from the front, big."""
    s = fill("M250 120 L710 120 L690 420 C730 520 700 620 650 680 L640 980 L330 980 L320 680 C260 620 230 520 270 420 Z", skin[0]) + fill("M220 60 L740 60 L716 330 L244 330 Z", cloth[0]) + line("M244 330 L716 330", 28, cloth[1])
    return s + line("M330 440 Q300 520 350 600 M630 440 Q660 520 610 600 M420 640 Q480 670 540 640", 12, skin[1]) + inner


def cut_():
    c = WHEAT
    s = back(AQUA) + line("M250 1000 L330 720", 300, c[0]) + line("M360 640 L590 250", 136, c[0]) + oval(602, 226, 40, 54, NAIL[c], 'transform="rotate(30 602 226)"') + line("M210 700 L120 520", 116, c[0]) + line("M480 760 L560 660 Q600 640 600 700 L520 860", 90, c[0])
    s += fill("M410 420 Q490 400 560 452 Q480 470 410 420 Z", BLOOD) + line("M410 420 Q490 400 560 452", 9, BLOOD2) + line("M500 452 C510 520 480 560 490 610", 22, BLOOD) + oval(490, 622, 17, 20, BLOOD)
    return s + drop(700, 560, 1.5, BLOOD) + drop(720, 720, 1.2, BLOOD) + line("M500 452 L500 460", 20, BLOOD) + bolts((330, 370, -60), (660, 390, 60))


def scratch_():
    s = back(STRAW) + forearm_(FAIR, GREEN, "".join(line(f"M{250 + 62 * k} {520 - 24 * k} C{290 + 62 * k} {570 - 24 * k} {290 + 62 * k} {620 - 24 * k} {330 + 62 * k} {668 - 24 * k}", 11, BLOOD) for k in range(4)))
    paw = oval(0, 0, 100, 84, ORANGE[0]) + "".join(oval(-72 + 48 * k, -70 - 20 * (k in (1, 2)), 32, 38, ORANGE[0]) + fill(f"M{-84 + 48 * k} {-96 - 20 * (k in (1, 2))} l12 -46 l12 46 Z", PALE) for k in range(4)) + line("M0 60 L40 420", 130, ORANGE[0]) + line("M-30 170 L60 160 M-20 260 L76 250", 20, ORANGE[1])
    return s + at(paw, 660, 760, .95, -22)


def graze():
    s = back(LEAF) + knee_(BROWN, NAVY)
    s += fill("M390 440 C440 400 540 410 580 450 C610 510 580 590 530 610 C450 630 390 600 372 540 C366 500 370 460 390 440 Z", SORE) + "".join(line(f"M{400 + 24 * k} {450 + 14 * (k % 3)} L{420 + 22 * k} {590 - 16 * (k % 2)}", 8, BLOOD) for k in range(7)) + "".join(oval(x, y, 9, 7, BLOOD2) for x, y in ((420, 500), (470, 450), (520, 540), (550, 480), (460, 580), (500, 500))) + "".join(oval(x, y, 6, 5, "#5C4632") for x, y in ((440, 540), (490, 470), (540, 570), (560, 520), (404, 470)))
    return s + bolts((290, 440, -60), (690, 450, 60), (700, 580, 100))


def bruise():
    s = back(ROSE) + forearm_(WHEAT, BLUE)
    for r, c in ((1.0, "#B9A46A"), (.8, "#8F7FA0"), (.6, "#6B5591"), (.36, "#463A78")):
        s += fill(f"M{360 - 130 * r:.0f} {590 - 20 * r:.0f} C{360 - 110 * r:.0f} {590 - 100 * r:.0f} {360 + 60 * r:.0f} {590 - 120 * r:.0f} {360 + 120 * r:.0f} {590 - 60 * r:.0f} C{360 + 160 * r:.0f} {590 + 10 * r:.0f} {360 + 70 * r:.0f} {590 + 90 * r:.0f} {360 - 20 * r:.0f} {590 + 90 * r:.0f} C{360 - 90 * r:.0f} {590 + 90 * r:.0f} {360 - 140 * r:.0f} {590 + 50 * r:.0f} {360 - 130 * r:.0f} {590 - 20 * r:.0f} Z", c)
    return s


def black_eye():
    c = FAIR
    ring_ = oval(29, 2, 31, 27, "#7B6A9C") + oval(29, 3, 24, 20, "#4F4380") + oval(38, 20, 12, 7, "#8F6B8F")
    return back(STRAW) + big(c, GREEN, 480, 500, 3.3, 0, style="short", eyes=(1, 0), brow=1, angry=-1, mouth=lips("frown", .9), over=ring_ + line("M16 4 Q29 12 42 2", 6, INK) + line("M16 -4 Q29 -10 42 -5", 5, "#372F60"))


def bump():
    c = WHEAT
    s = back(AQUA) + big(c, RED, 460, 560, 2.9, 0, style="short", eyes=(1, .8), look=(5, -7), **dict(brow=1, angry=-1.5, mouth=lips("frown", 1.1)))
    s += fill("M500 330 C490 200 650 190 650 330 C640 390 520 400 500 330 Z", "#DB7A62") + oval(560, 270, 26, 18, "#F0A48E") + line("M500 340 C530 380 620 380 650 336", 9, c[1])
    s += "".join(star(x, y, z, YELLOW[0]) for x, y, z in ((440, 170, 1.5), (580, 130, 1.8), (720, 190, 1.5)))
    return s + "".join(line(f"M{x} {y} l{a} {b}", 15, SORE) for x, y, a, b in ((690, 270, 60, -14), (690, 330, 56, 18)))


def nosebleed():
    s = back(LEAF) + big(FAIR, STONE, 480, 470, 3.3, -3, style="plaits", eyes=(1, 1), look=(0, 7), brow=4, angry=-1.4, mouth=lips("flat"))
    s += line("M466 560 C462 600 474 620 466 660 C460 690 470 720 462 760", 20, BLOOD) + line("M506 560 C510 590 500 610 506 640", 17, BLOOD) + oval(462, 768, 15, 18, BLOOD) + oval(506, 648, 12, 14, BLOOD) + oval(468, 556, 10, 7, BLOOD2) + oval(504, 556, 10, 7, BLOOD2)
    return s + drop(462, 850, 1.1, BLOOD) + oval(420, 900, 26, 14, BLOOD) + oval(540, 880, 16, 9, BLOOD)


def burn():
    s = back(MAUVE) + forearm_(FAIR, NAVY)
    s += fill("M560 300 C620 270 710 280 730 330 C740 390 700 440 640 450 C580 450 540 420 540 370 C540 340 545 315 560 300 Z", SORE) + fill("M590 330 C630 306 690 316 700 344 C704 384 680 412 640 418 C600 418 574 398 574 370 C574 352 580 338 590 330 Z", BLOOD) + "".join(oval(x, y, r, r * .8, "#F6C2A8") for x, y, r in ((610, 350, 15), (660, 346, 18), (640, 390, 14), (690, 380, 10)))
    return s + flame(760, 900, 2.6) + flame(880, 920, 1.8) + flame(650, 930, 1.6) + "".join(line(f"M{x} {y} q-18 -26 0 -52 t0 -52", 12, PALE) for x, y in ((600, 240), (680, 230)))


def scald():
    s = back(AQUA) + shift(forearm_(BROWN, YELLOW), 0, 180)
    s += fill("M470 610 C520 560 640 520 700 550 C730 600 690 660 620 690 C540 720 480 690 470 640 Z", SORE, 'fill-opacity=".9"') + fill("M520 620 C560 590 640 570 670 590 C670 630 620 660 570 664 C530 664 516 644 520 620 Z", BLOOD, 'fill-opacity=".7"')
    k = prop("kitchen-utensils", "kettle", 640, 250, .62, -34)
    s += k + line("M400 330 C470 380 540 460 566 580", 40, WATER) + line("M404 336 C470 386 536 466 560 570", 10, WATER3)
    s += "".join(drop(x, y, .8, WATER) for x, y in ((470, 560), (660, 510), (440, 620), (740, 590)))
    return s + "".join(line(f"M{x} {y} q-22 -30 0 -60 t0 -60", 15, PALE) for x, y in ((300, 520), (380, 500), (760, 520), (840, 540)))


def sunburn():
    red = ("#E8694F", "#C24A36")
    s = back(STRAW) + oval(840, 180, 90, 90, YELLOW[0]) + rays(840, 180, 116, 170, range(0, 360, 45), 20, YELLOW[0])
    s += at(bust(red, red, wide=1.0), 440, 520, 3.0) + fill("M250 930 L270 822 L330 806 L330 980 L250 980 Z M550 806 L610 822 L630 980 L550 980 Z", FAIR[0])
    s += at(big_front(red, BLACK, "short", eyes=(1, 1), brow=1, angry=-1.3, mouth=lips("frown", 1)), 440, 520, 3.0)
    mask_ = "".join(oval(k * 28, 0, 23, 19, FAIR[0]) for k in (-1, 1)) + line("M-8 -4 L8 -4 M-50 -5 L-62 -8 M50 -5 L62 -8", 6, FAIR[0]) + "".join(oval(k * 28, 0, 14, 13, PALE) + oval(k * 28, 0, 7.5, 8.5, INK) for k in (-1, 1))
    return s + at(mask_, 440, 520, 3.0) + "".join(line(f"M{x} {y} q-22 -30 0 -60 t0 -60", 15, ORANGE[0]) for x, y in ((160, 400), (100, 520), (730, 520)))


def blister():
    c, d = WHEAT
    s = back(ROSE) + foot_side(420, 620, c, d, NAIL[WHEAT], 1.75) + fill("M280 40 L560 40 L560 300 L280 300 Z", GREEN[0]) + line("M280 300 L560 300", 28, GREEN[1])
    s += glow(276, 700, 110) + oval(270, 700, 66, 60, "#EFA28C") + oval(262, 692, 54, 48, "#F9D8C6") + oval(244, 672, 16, 11, PALE) + line("M216 734 Q270 772 326 726", 8, SORE)
    return s + bolts((130, 610, -70), (110, 730, -100), (170, 850, -140))


def splinter():
    c, d = FAIR
    s = back(LEAF) + line("M1020 860 L640 540", 230, c) + line("M640 540 L470 396", 214, c) + oval(456, 386, 108, 104, c) + line("M700 520 Q660 560 640 620 M560 390 Q520 430 510 490", 10, d) + "".join(f'<path d="M{430 - 22 * k} {330 + 8 * k} q-{40 - 6 * k} {50 - 6 * k} -{4} {104 - 16 * k}" fill="none" stroke="{d}" stroke-width="5"/>' for k in range(2))
    s += glow(440, 380, 86) + at(fill("M-190 -12 L30 -14 L56 0 L30 14 L-190 14 L-176 0 Z", WOOD[1]) + line("M-170 -2 L20 -2", 6, WOOD[0]), 380, 330, 1.0, 42) + oval(434, 382, 24, 18, BLOOD) + oval(430, 378, 11, 9, WOOD[1])
    return s + bolts((520, 220, 20), (620, 290, 50), (330, 520, -130))


def sting():
    s = back(STRAW) + shift(forearm_(WHEAT, PURPLE), 0, 120) + glow(400, 670, 120) + oval(400, 660, 66, 50, "#E88A72") + oval(400, 652, 34, 24, "#F4B49E") + oval(400, 652, 8, 7, BLOOD) + line("M400 652 L386 596", 7, INK)
    bee = oval(0, 0, 92, 60, YELLOW[0]) + "".join(line(f"M{x} -{h} L{x} {h}", 24, INK) for x, h in ((-30, 50), (16, 54), (56, 38))) + oval(-94, -6, 40, 38, INK) + oval(-108, -12, 9, 10, PALE) + line("M-110 -40 L-130 -76 M-92 -44 L-96 -84", 8, INK) + oval(-6, -86, 40, 60, PALE, 'transform="rotate(-24 -6 -86)"') + oval(50, -80, 38, 56, PALE, 'transform="rotate(20 50 -80)"') + fill("M88 -14 L128 4 L88 18 Z", INK)
    s += at(group(bee, "scale(-1 1)"), 560, 340, 1.25, 20)
    return s + dots([(620, 210), (680, 170), (750, 180), (800, 240), (860, 220)], INK, 9)


def dog_bite():
    c, d = FAIR
    s = back(MAUVE) + fill("M620 60 L900 60 L870 520 C850 700 820 800 830 980 L640 980 C660 800 620 700 620 520 Z", c) + fill("M590 40 L920 40 L900 300 L604 300 Z", NAVY[0]) + line("M604 300 L900 300", 26, NAVY[1])
    for y, k in ((500, 1), (690, -1)):
        s += "".join(at(oval(0, 0, 15, 20, BLOOD), 740 + 82 * math.cos(math.radians(a)), y + 60 - k * 46 * abs(math.sin(math.radians(a))) - 30, 1) for a in (180, 145, 110, 70, 35, 0))
    s += line("M700 730 L696 800 M776 734 L782 830", 14, BLOOD)
    dog = fill("M-200 -60 C-190 -190 0 -220 80 -140 L250 -100 C290 -90 290 -40 260 -30 L120 0 L250 20 C260 60 230 90 190 90 L40 110 C-40 200 -200 160 -200 -60 Z", WOOD[1]) + fill("M120 0 L262 -28 L250 22 Z", DEEP) + "".join(fill(f"M{140 + 30 * k} {-6 - 6 * k} l12 26 l12 -28 Z", PALE) for k in range(4)) + "".join(fill(f"M{150 + 28 * k} {8 + 3 * k} l10 -20 l10 22 Z", PALE) for k in range(3)) + oval(262, -84, 22, 18, INK) + oval(60, -100, 14, 16, PALE) + oval(64, -98, 8, 10, INK) + line("M20 -146 L80 -124", 14, INK) + fill("M-150 -120 C-240 -140 -260 20 -200 60 C-150 20 -120 -60 -150 -120 Z", "#7D4C22")
    return s + at(dog, 260, 600, 1.15, -6)


def sprain():
    c, d = BROWN
    s = room((AQUA, "#A3C6DC"), 800) + line("M560 -20 L470 500", 150, c) + fill("M430 -40 L700 -40 L650 240 L440 210 Z", RED[0]) + line("M446 212 L648 240", 26, RED[1])
    s += at(fill("M-70 -160 L70 -160 C76 -60 110 -20 190 0 C270 16 300 50 280 86 L-90 86 C-120 40 -90 -40 -70 -160 Z", c) + "".join(oval(250 - 46 * k, 66 - 10 * k, 34, 30, c) + oval(262 - 46 * k, 52 - 11 * k, 13, 9, NAIL[BROWN]) for k in range(3)), 440, 660, 1.35, 28)
    s += glow(450, 600, 150, 130) + oval(450, 600, 96, 84, "#C9664A", 'fill-opacity=".75"')
    s += f'<path d="M250 500 A220 220 0 0 0 290 800" fill="none" stroke="{SORE}" stroke-width="24" stroke-linecap="round"/>' + arrow(280, 790, 36, 40, 24, SORE)
    return s + bolts((610, 520, 60), (630, 620, 90), (310, 560, -70))


def broken_bone():
    s = back(MAUVE) + forearm_(FAIR, ORANGE)
    s += at(box(-250, -130, 500, 260, 26, SLATE) + box(-230, -110, 460, 220, 16, "#22344C"), 330, 590, 1.0, -26)
    bone = "#EDE6D8"
    b = at(line("M-230 -34 L-20 -34 L-4 -46 M-230 40 L-24 34", 36, bone, BUTT) + poly([(-24, -56), (14, -40), (-10, -20), (-24, -14)], bone) + poly([(-26, 16), (10, 30), (-8, 46), (-26, 54)], bone), 330, 590, 1.0, -26)
    b += at(line("M30 -6 L230 -44 M34 60 L230 24", 36, bone, BUTT) + poly([(34, -30), (-6, -14), (22, 4), (36, 14)], bone) + poly([(38, 40), (4, 56), (24, 70), (40, 80)], bone), 330, 590, 1.0, -20)
    return s + b + bolts((250, 380, -30), (340, 360, 0), (430, 370, 30), z=1.4)


def swelling():
    c = WHEAT
    s = back(LEAF) + shift(at(palm(c, YELLOW), 240, 560, 1.0), 0, 0)
    fat = line("M0 70 L0 620", 130, c[0]) + line("M0 300 L0 700", 176, YELLOW[0], BUTT) + line("M-92 300 L92 300", 22, YELLOW[1]) + line("M90 60 C140 30 160 -10 168 -58", 82, "#DB8468") + fill("M-112 -40 C-124 60 -90 140 -56 146 L70 146 C110 116 126 40 112 -40 Z", "#DB8468") + "".join(line(f"M{a} -30 L{b} {t}", 76, "#DB8468") for a, b, t in ((-78, -120, -150), (-28, -40, -196), (28, 44, -190), (78, 122, -140))) + line("M-60 20 Q0 -10 60 12 M-60 60 Q-10 44 40 66", 7, "#B8604A")
    return s + at(fat, 670, 560, 1.12) + "".join(line(f"M{670 + a} {b} l{e} {f}", 16, SORE) for a, b, e, f in ((-240, 420, -50, -20), (-200, 320, -40, -40), (0, 262, 0, -56), (210, 330, 40, -40)))


def broken_tooth():
    c = BROWN
    s = box(0, 0, 960, 960, 0, c[0]) + fill("M100 420 C250 300 380 350 480 380 C580 350 710 300 860 420 C840 700 660 820 480 820 C300 820 120 700 100 420 Z", "#C2413A") + fill("M170 450 C300 390 660 390 790 450 C760 650 640 740 480 740 C320 740 200 650 170 450 Z", DEEP) + oval(480, 700, 160, 60, TONGUE)
    for k in range(7):
        x = 226 + 74 * k
        if k == 3:
            s += fill(f"M{x} 416 L{x + 68} 416 L{x + 68} 470 L{x + 44} 500 L{x + 28} 476 L{x} 520 Z", PALE)
        else:
            s += fill(f"M{x} {420 - 5 * (3 - abs(3 - k))} h68 v{92 + 12 * (3 - abs(3 - k)) - 10} q0 24 -20 24 h-28 q-20 0 -20 -24 Z", PALE)
    s += fill("M560 610 L600 590 L614 630 L588 650 Z", PALE) + bolts((400, 250, -20), (490, 230, 0), (580, 250, 20), z=1.5)
    return s


def scar():
    c = FAIR
    s = back(ROSE) + big(c, BLUE, 470, 500, 3.3, 0, style="short", eyes=(1, 1), mouth=lips("flat"), extra="")
    d = "M540 540 Q640 590 640 700"
    marks_ = "M562 516 l-20 58 M606 540 l-34 48 M648 588 l-50 32 M668 646 l-58 12"
    return s + line(d, 26, "#C98A6A") + line(marks_, 17, "#C98A6A") + line(d, 15, "#F9E3D6") + line(marks_, 9, "#F9E3D6")


def bleeding():
    c = DARK
    s = back(AQUA) + knee_(c, RED)
    s += fill("M380 430 Q480 380 590 440 Q560 520 480 516 Q400 510 380 430 Z", BLOOD2) + fill("M400 440 Q480 404 570 446 Q540 490 480 488 Q420 486 400 440 Z", BLOOD)
    for x, y, w in ((410, 720, 24), (450, 900, 34), (505, 800, 28), (555, 700, 22)):
        s += line(f"M{x} 480 C{x + 10} 560 {x - 12} 640 {x} {y}", w, BLOOD) + oval(x, y + 4, w * .66, w * .8, BLOOD)
    return s + drop(700, 640, 1.3, BLOOD) + drop(250, 720, 1.2, BLOOD) + drop(740, 800, 1.0, BLOOD)


TILES = things(
    ("cut", cut_), ("scratch", scratch_), ("graze", graze), ("bleeding", bleeding), ("bruise", bruise), ("bump", bump), ("black eye", black_eye), ("nosebleed", nosebleed),
    ("burn", burn), ("scald", scald), ("sunburn", sunburn), ("blister", blister), ("splinter", splinter), ("sting", sting), ("dog bite", dog_bite), ("scar", scar),
    ("sprain", sprain), ("swelling", swelling), ("broken bone", broken_bone), ("broken tooth", broken_tooth),
)

if __name__ == "__main__":
    save("injury-vocabulary", TILES)
