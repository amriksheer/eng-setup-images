#!/usr/bin/env python3
"""Draws the second twenty "Jobs", one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-jobs-2.py        the grid: python3 ../build-grid-gif.py jobs-2
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403
from figures import head_back  # noqa: E402

one = load("jobs_1", "jobs-1", "draw-jobs-1.py")
worker, apron, shirt, coat, cap, helmet, tool, hand_ = one.worker, one.apron, one.shirt, one.coat, one.cap, one.helmet, one.tool, one.hand_
CREAM, SKY, MINT, PINK, LILAC, SAND = one.CREAM, one.SKY, one.MINT, one.PINK, one.LILAC, one.SAND
STEEL, STEEL2, STEEL3, DARK_, KHAKI, COAT, BLUE = one.STEEL, one.STEEL2, one.STEEL3, one.DARK_, one.KHAKI, one.COAT, one.BLUE

TITLE = "Jobs 2"
COLS = 4
STILL = True
ROBE = ("#2F3542", "#20242E")


def desk(y=800, c=WOOD):
    return box(0, y, 960, 960 - y, 0, c[0]) + box(0, y, 960, 24, 0, c[1])


def dentist():
    tooth = at(fill("M-120 -110 C-160 -10 -100 40 -90 130 C-84 200 -40 200 -34 120 C-28 60 28 60 34 120 C40 200 84 200 90 130 C100 40 160 -10 120 -110 C80 -170 30 -130 0 -120 C-30 -130 -80 -170 -120 -110 Z", PALE) + fill("M60 -140 C150 -130 140 -30 100 40 C92 90 96 180 60 176 C84 160 70 70 84 20 C110 -50 100 -110 60 -140 Z", STONE[0]), 250, 640, 1.1)
    mirror = line("M650 660 L700 420", 16, STEEL2) + ring(708, 390, 40, 14, STEEL2) + oval(708, 390, 34, 34, "#DFF1F5")
    mask = fill("M-50 22 Q0 6 50 22 L46 62 Q0 88 -46 62 Z", "#8CC8EE") + line("M-50 26 L-66 10 M50 26 L66 10", 4, "#8CC8EE") + line("M-40 38 Q0 28 40 38 M-40 52 Q0 44 40 52", 3, "#5FA9DC")
    return worker(MINT, FAIR, BLACK, "bun", ("#6FC2B4", "#4FA596"), x=500, left=(290, 800, 300, 860), right=(650, 660, 760, 740), sleeve="short", behind="", item=tooth + mirror, hat=mask, extra="")


def chemist():
    """Medicines on every shelf, a green cross on the sign, a bottle and a strip of tablets handed over."""
    bottles = lambda y, row: "".join(box(x, y - h, w, h, 10, c) + box(x + 10, y - h - 20, w - 20, 24, 4, PALE) + box(x + 6, y - h * .62, w - 12, h * .34, 3, PALE) for x, w, h, c in row)
    shelf = box(0, 0, 960, 960, 0, "#BFD9E6") + "".join(box(0, y, 960, 20, 0, STEEL2) for y in (310, 530, 750))
    shelf += bottles(530, ((36, 76, 120, ORANGE[1]), (130, 70, 96, GREEN[0]), (742, 70, 110, RED[0]), (832, 80, 130, ORANGE[1]))) + bottles(750, ((30, 70, 100, RED[0]), (118, 76, 130, BLUE[0]), (770, 72, 126, BLUE[0]), (860, 70, 96, GREEN[0])))
    shelf += bottles(310, ((36, 70, 110, BLUE[0]), (128, 80, 130, ORANGE[1])))
    sign = box(690, 104, 220, 220, 26, PALE) + box(770, 134, 60, 160, 6, GREEN[0]) + box(720, 184, 160, 60, 6, GREEN[0])
    big = box(196, 590, 150, 214, 26, ORANGE[1]) + box(216, 546, 110, 56, 10, PALE) + box(196, 644, 150, 104, 0, PALE) + box(256, 660, 30, 72, 3, GREEN[0]) + box(235, 681, 72, 30, 3, GREEN[0])
    strip = turn(box(610, 600, 200, 130, 14, STEEL) + "".join(oval(646 + 43 * k, 634 + 62 * j, 17, 21, RED[0] if j else PALE) for k in range(4) for j in range(2)), -14, 700, 670)
    return worker(SKY, BROWN, BLACK, "long", COAT, left=(330, 740, 270, 860), right=(650, 740, 740, 860), behind=shelf + sign, chest=coat(inside=RED), item=desk(806, (PALE, STONE[0])) + big + strip, extra="earring")


def vet():
    dog = at(fill("M-90 180 C-110 60 -70 0 0 0 C80 0 110 60 100 180 Z", WOOD[0]) + oval(0, -70, 92, 84, WOOD[0]) + fill("M-90 -120 C-150 -110 -140 0 -104 10 C-80 -10 -66 -70 -60 -120 Z M90 -120 C150 -110 140 0 104 10 C80 -10 66 -70 60 -120 Z", WOOD[1]) + oval(0, -40, 48, 40, PALE) + oval(0, -60, 18, 13, INK) + line("M0 -48 L0 -34 M-16 -28 Q0 -14 16 -28", 6, INK) + oval(-34, -92, 11, 13, INK) + oval(34, -92, 11, 13, INK) + oval(0, 100, 50, 70, PALE), 290, 640, 1.15)
    steth = line("M530 500 C520 620 480 700 420 720 M646 500 C640 640 520 760 420 720", 13, DARK_) + oval(404, 726, 26, 26, STEEL2)
    return worker(MINT, WHEAT, BLACK, "short", ("#5FA88F", "#4A8F78"), x=590, left=(410, 760, 380, 860), right=None, chest=fill("M540 494 L590 580 L640 494 Z", "#4A8F78"), item=desk(850, (STEEL, STEEL2)) + dog + steth, sleeve="short", extra="glasses")


def judge():
    gavel = turn(box(180, 620, 180, 96, 14, WOOD[1]) + box(196, 610, 26, 116, 8, WOOD[0]) + box(318, 610, 26, 116, 8, WOOD[0]) + box(330, 654, 220, 28, 12, WOOD[0]), -22, 270, 668) + oval(270, 830, 120, 26, WOOD[1]) + box(150, 800, 240, 34, 12, WOOD[0])
    bands = fill("M446 500 L480 520 L470 660 L420 650 Z M514 500 L480 520 L490 660 L540 650 Z", PALE)
    return worker(SAND, FAIR, SILVER, "short", ROBE, right=(500, 600, 740, 740), item=desk(830) + gavel, chest=bands + line("M400 520 L380 980 M560 520 L580 980", 16, "#454C5C"), extra="glasses moustache", mouth=lips("flat"))


def clerk():
    """Paper on all sides: a cabinet of drawers behind, files piled up, a register to write in."""
    cabinet = "".join(box(x, 140 + 170 * j, 210, 156, 8, STEEL) + box(x + 60, 176 + 170 * j, 90, 34, 4, PALE) + box(x + 70, 232 + 170 * j, 70, 16, 8, DARK_) for x in (30, 720) for j in range(4))
    pile = lambda x, n, first: "".join(box(x + 12 * ((k + first) % 2), 760 - 46 * k, 236, 40, 6, c) + box(x + 20 + 12 * ((k + first) % 2), 768 - 46 * k, 44, 24, 3, PALE) for k, c in ((k, (RED[0], BLUE[0], YELLOW[0], GREEN[0])[(k + first) % 4]) for k in range(n)))
    book = fill("M480 800 C420 770 340 770 270 790 L230 920 C320 896 420 900 480 926 Z", PALE) + fill("M480 800 C540 770 620 770 690 790 L730 920 C640 896 540 900 480 926 Z", PALE) + line("M480 800 L480 926", 7, STEEL2)
    book += "".join(line(f"M{300 - 9 * k} {816 + 25 * k} Q380 {798 + 25 * k} 450 {820 + 25 * k}", 7, STEEL2) for k in range(4)) + line("M520 822 Q570 806 600 806", 7, STEEL2)
    pen = line("M606 812 L668 690", 17, BLUE[0]) + line("M600 822 L608 806", 9, INK)
    return worker(CREAM, WHEAT, BLACK, "short", WHITE, left=(330, 830, 300, 870), right=(642, 772, 770, 860), behind=cabinet, item=desk(790) + pile(10, 7, 0) + pile(712, 5, 2) + book + pen, chest=shirt(WHITE[1]) + fill("M466 540 L494 540 L506 740 L480 780 L454 740 Z", RED[0]), extra="glasses", look=(0, 5), mouth=lips("flat"))


def cashier():
    till = box(110, 620, 330, 200, 14, DARK_) + box(140, 540, 200, 90, 10, "#4A6078") + box(160, 558, 160, 52, 4, "#BFE6C8") + "".join(box(140 + 52 * k, 650 + 44 * j, 40, 32, 5, YELLOW[0] if k == 5 else STEEL) for k in range(5) for j in range(3)) + box(90, 800, 370, 40, 6, INK)
    notes = "".join(turn(box(560, 620, 230, 110, 6, c) + oval(675, 675, 30, 34, "#F4EFE4") + box(576, 634, 30, 22, 3, "#F4EFE4") + box(744, 694, 30, 22, 3, "#F4EFE4"), a, 640, 740) for a, c in ((-26, "#B59AC9"), (-10, "#D9A46E"), (6, "#8FBF9B")))
    return worker(PINK, BROWN, BLACK, "bun", GREEN, right=(640, 760, 760, 800), x=500, item=desk(830) + till + notes, chest=shirt(GREEN[1], 500), extra="earring bindi")


def receptionist():
    """The front desk of a hotel: the keys behind, a phone at the ear, a bell, and a guest with a suitcase in front."""
    keys = box(430, 104, 500, 400, 14, WOOD[1]) + "".join(box(452 + 118 * k, 126 + 124 * j, 102, 108, 5, "#8A5226") + line(f"M{503 + 118 * k} {140 + 124 * j} v24", 6, STEEL) + box(486 + 118 * k, 164 + 124 * j, 34, 52, 8, YELLOW[0]) for k in range(4) for j in range(3))
    phone = line("M-72 -16 C-104 20 -92 54 -52 66", 28, PALE) + oval(-68, -18, 21, 24, PALE) + oval(-48, 66, 22, 18, PALE)
    top = box(0, 706, 960, 254, 0, WOOD[0]) + box(0, 690, 960, 34, 0, WOOD[1]) + "".join(box(40 + 230 * k, 760, 190, 180, 8, "#DDA868") for k in range(4))
    bell = fill("M400 688 C400 610 540 610 540 688 Z", YELLOW[0]) + oval(470, 624, 15, 13, YELLOW[1]) + box(388, 680, 164, 16, 8, INK)
    guest = fill("M10 980 C10 760 60 690 190 680 C320 690 370 760 370 980 Z", GREEN[0]) + line("M190 600 L190 700", 80, BROWN[1]) + at(head_back(BLACK, "short", BROWN), 190, 520, 1.5)
    case = box(400, 800, 210, 190, 24, YELLOW[0]) + box(434, 800, 24, 190, 0, YELLOW[1]) + box(552, 800, 24, 190, 0, YELLOW[1]) + line("M460 798 V748 H550 V798", 18, INK)
    return worker(LILAC, WHEAT, BLACK, "long", RED, x=690, y=350, z=1.5, left=(586, 440, 500, 620), right=(800, 690, 880, 700), behind=keys, item=at(phone, 690, 350, 1.5), hat="", chest=fill("M646 520 L690 630 L734 520 Q690 560 646 520 Z", PALE), extra="earring", over=top + bell + hand_(800, 690, WHEAT) + case + guest)


def waiter():
    tray = oval(720, 470, 190, 34, STEEL2) + oval(720, 460, 190, 32, STEEL) + fill("M600 452 C600 330 780 330 780 452 Z", STEEL3) + oval(690, 346, 16, 14, STEEL2) + line("M630 430 Q636 380 670 364", 9, PALE) + fill("M810 340 L880 340 L870 456 L820 456 Z", "#DFF1F5") + fill("M814 380 L876 380 L870 456 L820 456 Z", ORANGE[0])
    return worker(CREAM, FAIR, BLACK, "short", COAT, x=400, left=(260, 760, 190, 800), right=(720, 520, 700, 720), item=tray + fill("M200 740 L330 740 L320 950 L210 950 Z", PALE) + line("M210 780 L322 780", 9, RED[0]),
                  chest=fill("M224 636 L350 500 L400 700 L450 500 L576 636 L576 980 L224 980 Z", ROBE[0]) + fill("M354 520 L400 548 L446 520 L446 580 L400 552 L354 580 Z", RED[0]) + oval(400, 550, 13, 13, RED[1]), extra="moustache")


def baker():
    hat = box(-58, -96, 116, 52, 8, PALE) + oval(-36, -112, 40, 32, PALE) + oval(36, -112, 40, 32, PALE) + oval(0, -122, 44, 32, PALE)
    loaf = lambda x, y, a, z=1.0: at(fill("M-150 40 C-170 -40 -110 -80 0 -80 C110 -80 170 -40 150 40 C140 66 -140 66 -150 40 Z", "#D9954A") + fill("M-150 40 C-160 0 -150 -30 -120 -50 C-60 0 80 10 156 0 C160 20 156 34 150 40 C140 66 -140 66 -150 40 Z", "#B97432") + "".join(line(f"M{k} -58 q30 24 20 56", 13, "#F6DDB0") for k in (-90, -30, 30, 90)), x, y, z, a)
    basket = fill("M210 730 L750 730 L700 940 L260 940 Z", WOOD[1]) + "".join(line(f"M{228 + 14 * k} {770 + 48 * k} L{734 - 14 * k} {770 + 48 * k}", 13, WOOD[0]) for k in range(4)) + box(196, 712, 568, 34, 16, WOOD[0])
    return worker(PINK, DARK, BLACK, "short", COAT, y=340, left=(210, 790, 200, 800), right=(750, 790, 760, 800), chest=apron(ORANGE[0], 480, 340), hat=hat, item=loaf(360, 680, -14) + loaf(600, 680, 12) + loaf(480, 640, 0, .9) + basket)


def potter():
    pot = fill("M390 480 L570 480 Q560 520 560 540 C650 600 660 740 560 800 L400 800 C300 740 310 600 400 540 Q400 520 390 480 Z", ORANGE[1]) + oval(480, 480, 92, 20, "#8E4F22") + line("M350 640 Q480 670 610 640 M346 690 Q480 720 614 690", 9, "#A65D2A") + fill("M390 480 Q400 520 400 540 C300 600 310 740 400 800 L440 800 C350 720 360 610 440 545 Z", "#DB8A4B")
    wheel_ = oval(480, 826, 250, 46, "#7D8790") + oval(480, 812, 250, 44, STEEL)
    return worker(SAND, BROWN, RED, "turban", WHITE, y=290, z=1.5, left=(330, 660, 230, 800), right=(630, 660, 730, 800), sleeve="short", item=wheel_ + pot + "".join(line(f"M{480 + k * 280} 790 q{k * 30} 30 0 60", 13, PALE) for k in (-1, 1)), extra="moustache")


def cobbler():
    shoe = fill("M480 640 C540 640 560 660 600 700 C680 740 780 740 800 790 L800 820 L480 820 Z", "#7A3F22") + box(470, 812, 340, 28, 8, INK) + "".join(line(f"M{570 + 26 * k} {680 + 18 * k} l30 -24", 8, CREAM) for k in range(4)) + fill("M480 640 C540 640 550 650 566 664 L500 700 L480 700 Z", "#5E2F18")
    stand_ = line("M620 840 L620 980", 40, DARK_)
    return worker(CREAM, WHEAT, GREY, "short", BLUE, x=420, left=(210, 620, 170, 760), right=(500, 760, 640, 720), sleeve="short", item=stand_ + shoe + tool("hammer", 206, 500, .5, -14), chest=apron(WOOD[1], 420), extra="moustache glasses")


def builder():
    wall = "".join(box(560 + 130 * k - (65 if j % 2 else 0), 600 + 66 * j, 122, 58, 4, RED[1] if (k + j) % 3 else "#C8573F") for j in range(6) for k in range(4))
    trowel = (fill("M-20 -10 L160 -60 L180 0 L160 60 Z", STEEL2) + line("M-20 0 L-70 0 L-70 -30 L-130 -30", 16, DARK_) + line("M-120 -30 L-190 -30", 36, WOOD[1]))
    return worker(SKY, DARK, BLACK, "short", ORANGE, x=350, left=(180, 760, 150, 800), right=(560, 640, 590, 760), sleeve="short", hat=helmet(YELLOW), behind=wall, item=box(120, 700, 130, 62, 4, RED[1]) + at(trowel, 700, 620, .8, -8) + fill("M740 596 q60 -44 130 4 Z", STONE[0]), chest=fill("M250 520 L300 505 L300 980 L230 980 Z M450 520 L400 505 L400 980 L470 980 Z", YELLOW[0]) + line("M230 760 L300 760 M400 760 L470 760", 24, STEEL3), extra="moustache")


def fisherman():
    fish = at(fill("M-150 0 C-90 -90 60 -90 130 -10 L200 -70 L190 0 L200 70 L130 10 C60 90 -90 90 -150 0 Z", "#8FB7CF") + fill("M-150 0 C-90 40 60 60 130 10 C60 90 -90 90 -150 0 Z", "#DDEBF2") + oval(-96, -14, 12, 13, INK) + line("M-60 -46 Q-40 0 -60 40", 8, "#6E9AB5") + "".join(line(f"M{-20 + 44 * k} -30 q16 22 0 44", 7, "#6E9AB5") for k in range(3)), 720, 560, 1.0, 80)
    rod = line("M200 900 L330 110", 14, WOOD[1]) + line("M330 110 Q560 120 716 330 L716 410", 5, INK)
    hat = oval(0, -50, 104, 24, "#8FA04A") + fill("M-60 -54 C-56 -120 56 -120 60 -54 Z", "#A9BB5E")
    return worker(SKY, BROWN, BLACK, "short", YELLOW, x=460, left=(236, 680, 220, 760), right=(700, 430, 690, 640), behind=box(0, 700, 960, 270, 0, "#6DB6DA") + line("M40 780 h140 M760 840 h150 M60 880 h100", 12, "#BFE3F5"), item=rod + fish, hat=hat, chest=line("M460 500 L460 980", 8, YELLOW[1]), extra="beard black")


def pilot():
    plane = at(fill("M-190 10 C-190 -30 -150 -40 -120 -40 L140 -40 C190 -40 230 -10 230 10 C230 34 190 40 140 40 L-130 40 C-170 40 -190 30 -190 10 Z", PALE) + fill("M-20 10 L-90 130 L-40 130 L70 10 Z M-180 -20 L-220 -110 L-170 -110 L-110 -30 Z", RED[0]) + "".join(oval(-80 + 40 * k, -10, 10, 11, "#5FA9DC") for k in range(6)), 750, 260, .8, -18)
    return worker("#A9D8EE", FAIR, BLACK, "short", NAVY, x=440, left=None, right=None, behind=cloud(150, 260, .9) + cloud(790, 420, 1.0) + plane, hat=cap(NAVY[1], INK) + line("M-26 -84 L26 -84", 9, YELLOW[0]), chest=fill("M384 496 L440 700 L496 496 Q440 540 384 496 Z", PALE) + fill("M426 540 L454 540 L466 680 L440 710 L414 680 Z", INK) + line("M380 496 L440 720 L500 496", 12, NAVY[1]) + line("M330 640 L400 640 M330 640 L300 622 M400 640 L424 622", 13, YELLOW[0]) + "".join(line(f"M{440 + k * 176} {526 + 22 * j} L{440 + k * 116} {514 + 22 * j}", 9, YELLOW[0]) for k in (-1, 1) for j in range(3)) + "".join(oval(410, 780 + 60 * k, 10, 10, YELLOW[0]) + oval(470, 780 + 60 * k, 10, 10, YELLOW[0]) for k in range(3)))


def firefighter():
    hat = fill("M-74 -34 C-84 -140 84 -140 74 -34 Z", RED[0]) + fill("M-104 -30 Q0 -70 104 -30 Q0 -6 -104 -30 Z", RED[1]) + fill("M-26 -110 L26 -110 L22 -60 L0 -46 L-22 -60 Z", YELLOW[0]) + box(-6, -128, 12, 30, 4, RED[1])
    hose = line("M150 980 C120 800 260 720 400 700 L620 640", 54, YELLOW[1]) + at(fill("M0 -40 L120 -26 L120 26 L0 40 Z", STEEL2) + box(110, -36, 30, 72, 8, DARK_), 620, 636, 1, -16)
    water = fill("M752 600 L980 430 L980 690 Z", "#8CC8EE") + line("M770 598 L960 480 M770 610 L960 570 M770 618 L960 650", 12, PALE)
    return worker(CREAM, WHEAT, BLACK, "short", ("#D9A233", "#B9821E"), x=420, left=(330, 720, 210, 720), right=(560, 660, 640, 780), hat=hat, item=water + hose, chest=line("M420 500 L420 980", 10, "#B9821E") + box(244, 620, 352, 30, 0, STEEL3) + box(244, 860, 352, 30, 0, STEEL3), extra="moustache", mouth=lips("flat"))


def photographer():
    cam = box(290, 400, 380, 240, 34, INK) + box(400, 360, 150, 60, 14, INK) + box(320, 374, 60, 34, 8, DARK_) + oval(480, 520, 112, 112, "#55616D") + oval(480, 520, 88, 88, DARK_) + oval(480, 520, 56, 56, "#4F86B5") + oval(456, 494, 18, 18, "#CDE9F1") + box(580, 420, 60, 32, 6, "#FBF0B4") + oval(616, 484, 13, 13, RED[0])
    flash = "".join(line(f"M{610 + 70 * math.cos(a):.0f} {400 + 70 * math.sin(a):.0f} L{610 + 130 * math.cos(a):.0f} {400 + 130 * math.sin(a):.0f}", 14, YELLOW[0]) for a in (-1.5, -1.0, -.5, 0))
    return worker(PINK, DARK, BLACK, "short", GREEN, y=290, left=(290, 540, 210, 760), right=(676, 540, 750, 760), item=flash + cam, extra="moustache")


def singer():
    mic = at(box(-24, 0, 48, 220, 18, DARK_) + oval(0, -30, 62, 66, "#7D8790") + "".join(line(f"M-54 {y} L54 {y}", 5, "#55616D") for y in (-60, -36, -12)) + "".join(line(f"M{x} -84 L{x} 22", 5, "#55616D") for x in (-32, 0, 32)) + box(-34, 14, 68, 24, 8, STEEL2), 600, 560, 1.0, 24)
    notes = "".join(at(oval(0, 0, 30, 22, PURPLE[1]) + line("M26 -4 L26 -110 Q62 -100 70 -56", 13, PURPLE[1]), x, y, 1, a) for x, y, a in ((160, 340, -8), (230, 600, 10), (800, 300, 8)))
    return worker("#F9DFA0", FAIR, BLACK, "long", RED, x=440, left=None, right=(560, 690, 720, 780), item=mic + notes, chest=line("M340 560 Q440 660 540 560", 14, YELLOW[0]) + oval(440, 612, 20, 22, YELLOW[0]), mouth=lips("open", 1.0), extra="earring bindi")


def porter():
    case = box(250, 120, 460, 190, 30, BLUE[1]) + box(250, 120, 460, 60, 28, BLUE[0]) + box(330, 120, 34, 190, 0, WOOD[1]) + box(596, 120, 34, 190, 0, WOOD[1]) + line("M430 122 Q480 70 530 122", 18, WOOD[1])
    turban = fill("M-78 -30 C-90 -96 90 -96 78 -30 Q0 -60 -78 -30 Z", RED[0]) + line("M-70 -48 Q0 -84 70 -48", 6, RED[1])
    return worker(SAND, BROWN, BLACK, "short", RED, y=430, z=1.6, left=(276, 260, 240, 520), right=(684, 260, 720, 520), item=case, hat=turban, chest=shirt(RED[1], 480, 430, YELLOW[0]) + box(560, 740, 70, 46, 8, YELLOW[0]), extra="moustache", sleeve="short")


def florist():
    def bloom(x, y, q, c):
        return "".join(oval(x + q * .62 * math.cos(a), y + q * .62 * math.sin(a), q * .46, q * .46, c) for a in (2 * math.pi * k / 7 for k in range(7))) + oval(x, y, q * .4, q * .4, YELLOW[1])
    b = "".join(line(f"M480 860 L{x} {y}", 12, GREEN[1]) for x, y in ((330, 640), (420, 580), (540, 580), (630, 640))) + "".join(at(fill("M0 0 C30 -40 90 -40 120 0 C90 40 30 40 0 0 Z", GREEN[0]), x, y, 1, a) for x, y, a in ((300, 740, -140), (650, 740, -40), (480, 560, -90)))
    b += "".join(bloom(x, y, 74, c) for x, y, c in ((330, 640, RED[0]), (630, 640, PURPLE[0]), (420, 570, PALE), (545, 570, "#F4A9B8"), (480, 680, ORANGE[0]), (390, 730, PURPLE[0]), (575, 730, RED[0])))
    b += fill("M340 760 L620 760 L520 980 L440 980 Z", "#C9A26B") + line("M430 900 L530 900", 22, RED[0])
    return worker(MINT, WHEAT, BLACK, "plaits", PURPLE, y=290, z=1.6, left=(400, 880, 240, 860), right=(560, 880, 720, 860), item=b, extra="earring", chest=apron(GREEN[1], 480, 290))


def vegetable_seller():
    cart = box(60, 700, 840, 50, 8, WOOD[1]) + box(60, 750, 840, 130, 0, GREEN[1]) + box(60, 780, 840, 20, 0, YELLOW[0])
    veg = "".join(oval(x, y, 44, 40, RED[0]) + line(f"M{x - 12} {y - 40} L{x + 12} {y - 40}", 9, GREEN[0]) for x, y in ((120, 660), (200, 664), (280, 660), (160, 600), (240, 600)))
    veg += "".join(at(fill("M-24 -60 Q0 -76 24 -60 L6 80 Q0 90 -6 80 Z", ORANGE[0]) + line("M0 -66 L-14 -110 M0 -66 L14 -112", 11, GREEN[0]), x, 640, 1, a) for x, a in ((370, -16), (420, 6), (470, -8), (520, 14)))
    veg += "".join(at(oval(0, 0, 40, 66, "#5B3A6E") + fill("M-30 -52 Q0 -90 30 -52 Q0 -36 -30 -52 Z", GREEN[1]) + line("M0 -66 L6 -96", 12, GREEN[1]), x, 640, 1, a) for x, a in ((610, -16), (690, 10)))
    veg += oval(810, 630, 84, 76, "#A9D08A") + fill("M740 610 C770 550 850 550 880 610 C850 640 770 640 740 610 Z", "#C9E3AE") + line("M810 570 L810 700 M810 620 L760 650 M810 620 L860 650", 7, "#86B768")
    awning = "".join(fill(f"M{40 + 110 * k} 60 h110 v90 a55 40 0 0 1 -110 0 Z", RED[0] if k % 2 else PALE) for k in range(8)) + line("M80 150 L80 700 M880 150 L880 700", 18, WOOD[1])
    return worker(SKY, DARK, BLACK, "short", YELLOW, y=350, z=1.4, left=(330, 560, 270, 640), right=None, sleeve="short", behind=awning, item=cart + veg, extra="moustache")


TILES = things(
    ("dentist", dentist), ("chemist", chemist), ("vet", vet), ("judge", judge), ("clerk", clerk), ("cashier", cashier), ("receptionist", receptionist), ("waiter", waiter),
    ("baker", baker), ("potter", potter), ("cobbler", cobbler), ("builder", builder), ("fisherman", fisherman), ("pilot", pilot), ("firefighter", firefighter), ("photographer", photographer),
    ("singer", singer), ("porter", porter), ("florist", florist), ("vegetable seller", vegetable_seller))

if __name__ == "__main__":
    save("jobs-2", TILES)
