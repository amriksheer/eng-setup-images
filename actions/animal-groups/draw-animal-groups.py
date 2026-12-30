#!/usr/bin/env python3
"""Draws the twenty "Animal group names", one still picture each, 960 x 960 WebP with no words.

Every tile shows at least three of the animal, so the picture says "a group". Each animal below stands with its feet on 0 0, facing right.
Run: python3 draw-animal-groups.py        the grid: python3 ../build-grid-gif.py animal-groups
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

moves = load("moves", "ways-to-move", "draw-ways-to-move.py")
young = load("young", "baby-animals", "draw-baby-animals.py")

TITLE = "Animal group names"
COLS = 4
STILL = True

SKY, GRASS, GRASS2, SAND, SAND2, SEA, SEA2 = "#CDE9F1", "#B5D898", "#94C072", "#F6E3B8", "#E3C587", "#6DB6DA", "#4F9CC6"


def land(sky_=SKY, ground=GRASS, y=520):
    return box(0, 0, 960, 960, 0, sky_) + box(0, y, 960, 960 - y, 0, ground)


def put(animal, *spots):
    """The same animal at several places: (x, y, size) or (x, y, size, -1) to face left."""
    return "".join(group(animal if isinstance(animal, str) else animal[k % len(animal)], f"translate({s[0]} {s[1]}) scale({s[2] * (s[3] if len(s) > 3 else 1)} {s[2]})") for k, s in enumerate(spots))


def legs(xs, top, w, c, hoof=None, c2=None):
    return "".join(line(f"M{x} {top} L{x} -10", w, (c2 or c) if k % 2 else c) + (line(f"M{x} -10 L{x} -2", w, hoof) if hoof else "") for k, x in enumerate(xs))


def cow(c, spot):
    s = legs((-90, -120, 80, 110), -90, 30, c, INK, "#D9CDBB" if c == "#F4EDE2" else spot) + line("M-160 -190 Q-190 -120 -180 -70", 10, spot) + oval(-180, -58, 11, 20, INK) + fill("M-165 -200 C-160 -230 120 -230 150 -210 L160 -130 C140 -70 -120 -70 -150 -90 C-170 -120 -170 -170 -165 -200 Z", c) + fill("M-90 -215 C-40 -220 -30 -160 -70 -140 C-110 -130 -130 -190 -90 -215 Z M30 -218 C80 -220 100 -170 60 -150 C20 -140 0 -190 30 -218 Z", spot)
    return s + oval(-60, -78, 34, 18, "#F2B7AE") + fill("M130 -220 L200 -280 L250 -230 L262 -190 C262 -160 220 -160 200 -180 L150 -130 Z", c) + oval(250, -186, 24, 22, "#F2B7AE") + line("M196 -276 Q190 -310 214 -316 M216 -272 Q230 -300 246 -300", 10, "#D9CDBB") + fill("M180 -262 L130 -272 L160 -236 Z", spot) + oval(222, -232, 6, 7, INK)


def herd_of_cows():
    return land() + put([cow("#F4EDE2", "#7A4526"), cow("#A8683C", "#7E4A28"), cow("#F4EDE2", "#3A2C2A")], (250, 560, .85), (700, 580, .9, -1), (460, 820, 1.3))


def sheep():
    w = "#FBF7EF"
    return legs((-60, -30, 40, 70), -70, 20, INK) + "".join(oval(x, y, q, q, w) for x, y, q in ((-80, -120, 44), (-40, -160, 48), (20, -166, 48), (70, -130, 44), (-50, -90, 44), (10, -86, 46), (56, -96, 40), (0, -124, 60))) + fill("M80 -180 C110 -200 160 -180 166 -140 C164 -116 130 -116 110 -124 C90 -130 78 -150 80 -180 Z", "#3A2C2A") + oval(100, -184, 28, 24, w) + oval(84, -160, 10, 20, "#3A2C2A") + oval(136, -156, 6, 7, PALE)


def flock_of_sheep():
    return land() + put(sheep(), (180, 560, .9), (440, 530, .85), (720, 560, .95), (300, 720, 1.25), (640, 740, 1.3), (180, 870, 1.35), (490, 880, 1.4), (810, 880, 1.35))


def elephant():
    c, d = "#A9B4C2", "#8794A5"
    s = legs((-100, -60, 60, 100), -100, 54, c, None, d) + oval(-10, -170, 170, 108, c) + line("M-170 -190 Q-196 -150 -186 -100", 9, d) + oval(150, -230, 86, 80, c) + line("M210 -220 C260 -180 250 -90 230 -50 C224 -30 240 -20 256 -34", 34, c) + line("M200 -176 Q230 -150 262 -166", 15, PALE)
    return s + fill("M120 -290 C50 -300 40 -180 90 -150 C130 -140 150 -190 146 -240 Z", d) + oval(186, -246, 7, 8, INK)


def herd_of_elephants():
    return land("#FBE6C4", "#D9C27A") + put(elephant(), (260, 600, .95), (680, 590, .9), (420, 850, 1.45), (800, 850, .75))


def camel():
    c, d = "#D9A45E", "#B9833E"
    return legs((-90, -60, 70, 100), -110, 24, c, INK, d) + fill("M-140 -130 C-150 -200 -100 -220 -60 -210 C-40 -290 40 -290 60 -210 C110 -210 130 -180 130 -140 C110 -100 -110 -100 -140 -130 Z", c) + line("M110 -160 C170 -120 190 -180 190 -290", 40, c) + fill("M170 -320 C200 -340 270 -320 280 -290 C270 -264 220 -270 186 -276 Z", c) + oval(222, -304, 6, 7, INK) + line("M190 -326 L180 -346", 14, d) + line("M-140 -170 Q-164 -130 -156 -100", 9, d) + fill("M-50 -226 C-36 -290 40 -290 54 -226 L70 -150 L-66 -150 Z", RED[0]) + line("M-62 -170 L66 -170", 13, YELLOW[0])


def caravan_of_camels():
    s = box(0, 0, 960, 960, 0, "#FBD9A6") + oval(760, 220, 70, 70, ORANGE[0]) + fill("M-10 480 Q260 340 520 470 T970 440 L970 970 L-10 970 Z", SAND2) + fill("M-10 700 Q300 600 560 690 T970 670 L970 970 L-10 970 Z", SAND)
    return s + line("M250 560 Q320 610 380 580 M560 580 Q630 630 700 590", 7, WOOD[1]) + put(camel(), (170, 740, .98), (480, 760, 1.02), (790, 780, 1.06))


def team_of_horses():
    hs = [moves.horse(p, coat, mane) for p, coat, mane in ((.62, ("#7A4A2E", "#5C3420"), INK), (.6, ("#C98A5B", "#A6683C"), "#F4E3C8"), (.58, ("#A8683C", "#7E4A28"), INK))]
    return land(y=600) + "".join(at(h, x, y, .88) for h, x, y in zip(hs, (540, 480, 420), (420, 520, 620))) + "".join(oval(x, y, 44, 26, "#E9DDBB") for x, y in ((60, 846), (130, 860), (50, 806)))


def wolf(c="#8D97A5", d="#6B7584"):
    return legs((-80, -60, 60, 84), -90, 22, c, None, d) + fill("M-130 -150 C-200 -160 -230 -110 -236 -70 C-200 -80 -160 -90 -120 -110 Z", d) + fill("M-136 -160 C-130 -190 60 -200 110 -210 L120 -120 C100 -80 -100 -80 -130 -100 Z", c) + fill("M70 -200 L130 -270 L140 -320 L166 -286 L186 -316 L196 -270 L262 -226 C256 -204 220 -200 190 -200 L130 -120 Z", c) + fill("M190 -236 L262 -226 C256 -204 220 -200 190 -200 Z", PALE) + oval(256, -228, 11, 9, INK) + oval(196, -252, 7, 6, YELLOW[0]) + fill("M80 -190 L130 -130 L110 -90 L70 -110 Z", PALE)


def pack_of_wolves():
    return box(0, 0, 960, 960, 0, "#3C4C74") + oval(760, 240, 80, 80, "#F6E3A1") + box(0, 560, 960, 400, 0, "#DCE6F0") + "".join(at(fill("M-70 0 L0 -260 L70 0 Z", "#2C3A5C"), x, 570, z) for x, z in ((60, 1.2), (180, .9), (330, 1.1), (560, .8), (900, 1.1))) + put([wolf(), wolf("#6F7A89", "#56606E")], (250, 660, .95), (650, 670, 1.0), (170, 850, 1.2), (560, 870, 1.25))


def lion(mane=True):
    c, d = "#E9B25A", "#C98A3B"
    s = legs((-90, -64, 60, 90), -90, 30, c, None, d) + line("M-140 -160 Q-220 -170 -210 -90", 13, c) + oval(-208, -80, 17, 24, "#8A5636") + fill("M-150 -170 C-140 -200 60 -200 110 -200 L120 -110 C90 -70 -110 -70 -140 -100 Z", c)
    s += (oval(140, -210, 104, 108, "#96562A") if mane else "") + "".join(oval(140 + k * 48, -262, 20, 20, c) for k in (-1, 1)) + oval(140, -206, 66, 64, c) + "".join(oval(140 + k * 25, -216, 8, 9, INK) for k in (-1, 1)) + oval(140, -178, 30, 24, "#FBEBD0") + oval(140, -190, 11, 8, INK) + line("M140 -182 V-172 M128 -168 Q140 -160 152 -168", 4, INK)
    return s


def pride_of_lions():
    return land("#FBE6C4", "#E3C587") + put([lion(False), lion(False), lion(), lion(False)], (230, 600, .9), (740, 600, .9, -1), (400, 840, 1.4), (770, 850, .85, -1))


def troop_of_monkeys():
    c, d, f = "#8E5F37", "#6E4626", "#F0CBA2"
    head = "".join(oval(k * 62, 0, 24, 26, c) + oval(k * 62, 0, 14, 16, f) for k in (-1, 1)) + oval(0, 0, 62, 60, c) + fill("M0 -20 C18 -42 52 -34 48 -4 C46 20 40 44 0 46 C-40 44 -46 20 -48 -4 C-52 -34 -18 -42 0 -20 Z", f) + "".join(oval(k * 22, -4, 8, 10, INK) for k in (-1, 1)) + line("M-16 24 Q0 36 16 24", 5, INK)
    sit = line("M60 -30 C130 -20 150 -90 110 -120", 14, c) + oval(0, -70, 58, 66, c) + oval(0, -60, 36, 46, f) + line("M-46 -100 L-80 -50 L-50 -20 M46 -100 L80 -50 L50 -20", 24, c) + oval(-34, -8, 34, 16, d) + oval(34, -8, 34, 16, d) + at(head, 0, -170, 1)
    hang = line("M40 -60 L60 -260", 24, c) + line("M-40 -50 L-80 20", 24, c) + oval(0, 10, 54, 66, c) + oval(0, 16, 34, 46, f) + line("M-26 60 L-50 130 M26 60 L40 130", 24, c) + line("M0 70 C-90 120 -120 40 -80 0", 13, c) + at(head, -6, -96, 1, -10)
    return box(0, 0, 960, 960, 0, "#DDF0DD") + line("M-20 250 Q480 180 980 260", 44, WOOD[1]) + line("M-20 800 Q480 850 980 780", 50, WOOD[1]) + "".join(at(fill("M0 0 C40 -60 130 -60 190 -10 C130 40 50 40 0 0 Z", GREEN[k % 2]), x, y, 1.0, a) for k, (x, y, a) in enumerate(((40, 200, -30), (300, 190, 160), (820, 200, -20), (600, 170, 200), (60, 830, 40), (900, 810, 130)))) + put(hang, (240, 500, 1.1), (680, 480, 1.1, -1)) + put(sit, (180, 806, 1.1), (470, 822, 1.2, -1), (770, 800, 1.1))


def standalone(fn):
    """A baby animal without its background and shadow."""
    return shift(fn().split("/>", 2)[2], -480, -812)


def litter_of_puppies():
    a = standalone(young.puppy)
    b = a.replace(WOOD[0], "#8A5636").replace(WOOD[1], "#5E3A20").replace("#E8C496", "#C98F64")
    return box(0, 0, 960, 960, 0, "#F9DDD6") + oval(480, 800, 440, 90, NAVY[0]) + oval(480, 780, 410, 74, "#7FA9D6") + put([a, b, a, b], (190, 700, .62), (400, 690, .62), (600, 690, .62), (790, 700, .62)) + put([b, a, b], (290, 840, .74), (500, 850, .74), (710, 840, .74))


def brood_of_chicks():
    c = line("M-14 0 V34 M18 0 V34 M-14 34 h-16 M18 34 h18", 8, ORANGE[0]) + oval(0, -50, 62, 56, YELLOW[0]) + oval(30, -126, 44, 42, YELLOW[0]) + fill("M70 -134 L102 -120 L70 -108 Z", ORANGE[0]) + oval(42, -134, 6, 8, INK) + fill("M-60 -60 C-20 -80 10 -60 6 -30 C-20 -10 -50 -20 -60 -60 Z", YELLOW[1])
    return land("#DDF0DD", GRASS, 480) + put(c, (150, 520, 1.0), (360, 500, 1.0), (590, 510, 1.0), (810, 520, 1.0, -1), (250, 680, 1.35), (520, 670, 1.35, -1), (780, 690, 1.35), (150, 840, 1.5), (430, 840, 1.55), (720, 850, 1.55, -1)) + "".join(oval(x, y, 7, 5, WOOD[1]) for x, y in ((300, 860), (330, 840), (590, 860), (620, 838), (560, 740)))


def flock_of_birds():
    b = fill("M-90 30 L-30 0 L-30 24 Z", NAVY[1]) + fill("M-50 20 C-20 -20 40 -20 70 -6 L96 4 L68 14 C40 40 -20 44 -50 20 Z", NAVY[0]) + fill("M-10 0 C-30 -50 -60 -90 -100 -110 C-40 -110 30 -70 36 -4 Z", NAVY[1]) + fill("M96 4 L68 -4 L68 14 Z", YELLOW[0]) + oval(58, 0, 5, 5, PALE)
    return box(0, 0, 960, 960, 0, "#BFE0F0") + cloud(220, 760, 1.2) + cloud(780, 220, 1.0) + put(b, (760, 480, 1.25), (630, 380, 1.2), (630, 590, 1.2), (490, 290, 1.1), (490, 690, 1.1), (350, 210, 1.0), (350, 780, 1.0), (520, 490, 1.0), (330, 490, .95), (210, 380, .85), (190, 600, .85))


def goose():
    w = "#FBF7EF"
    return line("M-10 -30 V0 h22 M30 -30 V0 h22", 11, ORANGE[0]) + fill("M-130 -110 C-90 -110 -60 -140 0 -140 C70 -140 110 -110 100 -60 C90 -10 -50 -10 -90 -50 Z", w) + line("M76 -90 C120 -130 90 -200 100 -260", 40, w) + oval(108, -268, 34, 30, w) + fill("M134 -280 L186 -262 L134 -250 Z", ORANGE[0]) + oval(116, -274, 5, 6, INK) + fill("M-80 -100 C-30 -120 40 -110 50 -70 C10 -40 -50 -40 -80 -100 Z", STONE[0])


def gaggle_of_geese():
    return land(y=500) + put(goose(), (180, 590, .95), (450, 570, .9), (740, 590, .95, -1), (260, 840, 1.35), (560, 850, 1.4), (840, 840, 1.2, -1))


def murder_of_crows():
    k = line("M-6 -20 V6 M20 -20 V6", 9, "#55505A") + fill("M-150 -10 L-60 -50 C-30 -110 30 -130 70 -130 C90 -170 150 -170 156 -130 L206 -112 L150 -100 C140 -40 60 0 0 -10 C-40 -16 -60 -30 -150 -10 Z", "#2B2B36") + fill("M-90 -30 C-60 -80 0 -100 40 -90 C40 -50 -20 -20 -90 -30 Z", "#454552") + oval(120, -136, 7, 8, PALE)
    tree = line("M480 980 L470 560", 80, "#5C4A3E") + line("M470 640 Q300 560 60 560 M480 600 Q640 480 920 500 M474 580 Q440 380 260 300 M480 560 Q560 380 740 280", 30, "#5C4A3E")
    return box(0, 0, 960, 960, 0, "#D9D3DF") + oval(480, 420, 250, 250, "#F2E6DC") + tree + put(k, (170, 550, .95), (780, 490, .95, -1), (300, 310, .85), (700, 290, .85, -1), (400, 590, .8), (560, 510, .8, -1)) + put(k, (450, 180, .7), (200, 180, .55))


def parliament_of_owls():
    a = standalone(young.owlet)
    b = a.replace("#B9A08A", "#8E6A48").replace("#8E745E", "#6A4A2E")
    return box(0, 0, 960, 960, 0, "#3C4C74") + oval(760, 210, 74, 74, "#F6E3A1") + put([a, b, a], (200, 480, .5), (460, 480, .5), (690, 480, .5)) + put([b, a, b, a], (160, 830, .5), (380, 830, .5), (600, 830, .5), (810, 830, .5)) + "".join(line(f"M-10 {y} H970", 30, WOOD[1]) for y in (486, 836))


def school_of_fish():
    def f(c, d):
        return fill("M-90 0 L-150 -50 L-140 0 L-150 50 Z", d) + fill("M-100 0 C-50 -70 50 -70 110 0 C50 70 -50 70 -100 0 Z", c) + fill("M-20 -52 C0 -90 40 -80 50 -46 Z M-20 52 C0 84 30 76 40 48 Z", d) + line("M50 -36 Q30 0 50 36", 8, d) + oval(76, -10, 9, 10, INK)
    return box(0, 0, 960, 960, 0, SEA) + box(0, 620, 960, 340, 0, SEA2) + put([f(ORANGE[0], ORANGE[1]), f(YELLOW[0], YELLOW[1])], (260, 220, .85), (520, 190, .9), (770, 270, .9), (150, 380, .85), (400, 370, 1.05), (680, 430, 1.1), (240, 560, 1.0), (500, 570, 1.1), (800, 610, 1.0), (180, 740, .9), (400, 760, 1.05), (660, 780, 1.0)) + "".join(ring(x, y, q, 7, "#D6EEF9") for x, y, q in ((880, 180, 18), (900, 440, 13), (90, 240, 14)))


def pod_of_dolphins():
    d = fill("M-190 60 C-240 60 -260 90 -270 110 C-230 110 -200 100 -170 90 C-90 40 0 30 90 50 C140 64 170 60 200 70 L180 40 C190 20 160 -20 110 -40 C80 -54 40 -60 10 -56 L-30 -110 L-60 -40 C-110 -10 -150 30 -190 60 Z", "#5F86A8") + fill("M200 70 L180 40 C120 60 40 20 -60 30 C0 24 60 36 90 50 C140 64 170 60 200 70 Z", "#DCE9F2") + fill("M50 36 C40 70 10 90 -10 100 C0 70 10 50 20 30 Z", "#4A6C8C") + oval(130, 10, 7, 8, INK)
    s = box(0, 0, 960, 960, 0, SKY) + oval(180, 220, 60, 60, YELLOW[0]) + waves(560, SEA, .2, 20, 260)
    return s + at(d, 280, 400, 1.0, -22) + at(d, 670, 340, 1.15, -6) + at(d, 480, 600, 1.05, 4) + waves(690, SEA2, .6, 22, 300) + "".join(oval(x, y, 14, 14, PALE) for x, y in ((90, 560), (130, 530), (60, 610), (470, 480), (440, 520), (260, 700), (290, 680)))


def bee():
    return oval(-10, -44, 30, 46, PALE, 'transform="rotate(-24 -10 -44)" fill-opacity=".9"') + oval(26, -44, 26, 42, "#DFF1F5", 'transform="rotate(20 26 -44)" fill-opacity=".9"') + oval(0, 0, 66, 44, YELLOW[0]) + line("M-24 -34 V34 M8 -38 V38", 17, INK) + oval(56, -4, 28, 28, INK) + oval(64, -10, 6, 7, PALE) + line("M68 -28 Q76 -50 92 -52", 6, INK) + fill("M-64 -8 L-90 0 L-64 8 Z", INK)


def swarm_of_bees():
    hive = "".join(box(300 + d, y, 360 - 2 * d, 82, 41, c) for d, y, c in ((90, 220, YELLOW[1]), (34, 292, "#E3A93A"), (0, 366, YELLOW[1]), (0, 440, "#E3A93A"), (34, 514, YELLOW[1]), (90, 586, "#E3A93A"))) + oval(480, 500, 50, 56, "#5E3A1B")
    s = box(0, 0, 960, 960, 0, "#DDF0DD") + line("M-20 170 Q480 90 980 180", 44, WOOD[1]) + line("M480 130 V230", 26, WOOD[1]) + hive
    return s + put(bee(), (150, 300, 1.0), (810, 320, 1.0, -1), (190, 480, 1.15), (790, 520, 1.15, -1), (130, 680, 1.0), (300, 760, 1.2), (520, 800, 1.2, -1), (720, 730, 1.1, -1), (850, 800, .95, -1), (340, 620, .8), (640, 640, .8, -1))


def army_of_ants():
    a = "".join(line(f"M{x} -30 L{x + d} -50 L{x + 2 * d} 0", 8, INK) for x, d in ((-20, -22), (4, 4), (26, 22))) + oval(-62, -40, 48, 34, "#7A2E1E") + oval(4, -36, 28, 22, "#5C2014") + oval(56, -48, 34, 30, "#7A2E1E") + oval(68, -54, 7, 8, PALE) + line("M76 -72 L100 -106 M64 -76 L72 -112", 7, INK)
    leaf_ = at(fill("M0 0 C30 -50 100 -50 140 -10 C100 34 40 30 0 0 Z", GREEN[0]), -20, -110, .9, -20)
    s = box(0, 0, 960, 960, 0, "#F6E3B8") + fill("M640 330 L960 330 L960 90 L860 60 Z", "#C99B5E") + oval(850, 210, 44, 30, "#5E3A1B")
    rows = [(140 + 190 * k, 420 - 12 * k, .95) for k in range(4)] + [(110 + 200 * k, 620, 1.1) for k in range(5)] + [(150 + 210 * k, 830, 1.25) for k in range(4)]
    return s + put([a + leaf_, a], *rows)


def army_of_frogs():
    c, d = "#7DB356", "#5E9440"
    f = oval(-70, -30, 54, 40, d) + oval(70, -30, 54, 40, d) + oval(0, -50, 84, 58, c) + oval(0, -36, 56, 38, "#D8E8A8") + "".join(oval(k * 42, -112, 28, 28, c) + oval(k * 42, -114, 18, 18, PALE) + oval(k * 42, -112, 9, 11, INK) for k in (-1, 1)) + oval(0, -84, 76, 40, c) + line("M-44 -74 Q0 -48 44 -74", 7, INK) + "".join(line(f"M{k * 40} -20 L{k * 50} 2 M{k * 100} -8 L{k * 112} 4", 15, c) for k in (-1, 1))
    s = box(0, 0, 960, 960, 0, "#8CC8E4")
    spots = ((180, 290, .9), (480, 260, .9), (780, 300, .9), (310, 500, 1.1), (650, 510, 1.1), (170, 740, 1.25), (490, 770, 1.3), (800, 750, 1.25))
    return s + "".join(oval(x, y + 6, 140 * z, 40 * z, GREEN[1]) + oval(x, y, 140 * z, 38 * z, GREEN[0]) for x, y, z in spots) + put(f, *((x, y - 4, z) for x, y, z in spots))


def giraffe():
    c, d = "#F0C060", "#B9742E"
    s = legs((-70, -46, 50, 74), -150, 20, c, "#7A4526", "#D9A544") + line("M-86 -230 Q-110 -190 -104 -150", 8, d) + fill("M-90 -250 C-60 -280 60 -290 90 -290 L90 -170 C60 -140 -60 -140 -90 -170 Z", c) + fill("M40 -270 L110 -560 L160 -550 L100 -200 Z", c) + fill("M110 -590 C130 -610 170 -600 190 -580 L240 -550 C240 -526 200 -526 170 -530 L120 -540 Z", c) + line("M130 -600 L126 -634 M150 -600 L152 -634", 9, d) + oval(126, -638, 8, 8, "#7A4526") + oval(152, -638, 8, 8, "#7A4526") + oval(172, -572, 6, 7, INK) + fill("M112 -586 L74 -600 L104 -562 Z", c)
    return s + "".join(oval(x, y, a, b, d) for x, y, a, b in ((-50, -230, 18, 16), (-10, -250, 18, 14), (34, -240, 18, 16), (-30, -190, 18, 14), (14, -200, 18, 14), (56, -190, 14, 14), (74, -310, 12, 14), (92, -350, 11, 14), (98, -400, 11, 14), (114, -440, 10, 13), (118, -490, 10, 13), (136, -520, 9, 11)))


def tower_of_giraffes():
    return land("#FBE6C4", "#D9C27A", 640) + at(line("M0 0 L0 -160", 24, WOOD[1]) + oval(0, -210, 150, 50, GREEN[1]) + oval(20, -230, 110, 40, GREEN[0]), 840, 680, .9) + put(giraffe(), (200, 760, .9), (420, 800, 1.05), (690, 850, 1.12, -1))


TILES = things(
    ("herd of cows", herd_of_cows), ("flock of sheep", flock_of_sheep), ("herd of elephants", herd_of_elephants), ("caravan of camels", caravan_of_camels),
    ("team of horses", team_of_horses), ("pack of wolves", pack_of_wolves), ("pride of lions", pride_of_lions), ("troop of monkeys", troop_of_monkeys),
    ("litter of puppies", litter_of_puppies), ("brood of chicks", brood_of_chicks), ("flock of birds", flock_of_birds), ("gaggle of geese", gaggle_of_geese),
    ("murder of crows", murder_of_crows), ("parliament of owls", parliament_of_owls), ("school of fish", school_of_fish), ("pod of dolphins", pod_of_dolphins),
    ("swarm of bees", swarm_of_bees), ("army of ants", army_of_ants), ("army of frogs", army_of_frogs), ("tower of giraffes", tower_of_giraffes))

if __name__ == "__main__":
    save("animal-groups", TILES)
