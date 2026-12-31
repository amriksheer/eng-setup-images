#!/usr/bin/env python3
"""Draws the twenty "Reply like a pro" tiles, one still picture each, 960 x 960 WebP with no words.

The picture is the moment, seen through your eyes: a friend in front of you, your own arm in its yellow sleeve, and an empty speech bubble that says it is your turn.
The label is the reply, so it is a sentence and may take two lines (LINES = 2).
Run: python3 draw-reply-like-a-pro.py        the grid: python3 ../build-grid-gif.py reply-like-a-pro
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Reply like a pro"
COLS = 4
STILL = True
LINES = 2

ME, MINE = WHEAT, YELLOW                                                      # your own hand and sleeve


def turn_(x=130, y=770):
    """Your turn to speak: a bubble with three dots; its point goes down, to you."""
    return fill(f"M{x - 10} {y + 50} L{x + 6} {y + 104} L{x + 60} {y + 46} Z", PALE) + box(x - 104, y - 62, 208, 124, 56, PALE) + "".join(oval(x + 52 * k, y, 17, 17, NAVY[0]) for k in (-1, 0, 1))


def mine(x, y, x0, y0, w=96, hand=1.0):
    """Your arm, from x0 y0 to a hand at x y."""
    return line(f"M{x0} {y0} L{x} {y}", w, ME[0]) + line(f"M{x0} {y0} L{x + (x0 - x) * .42:.0f} {y + (y0 - y) * .42:.0f}", w * 1.45, MINE[0], BUTT) + oval(x, y, w * .6 * hand, w * .56 * hand, ME[0])


def flat(x, y, z=1.0, a=0, skin=ME, flip_=1):
    """An open hand, its palm to us, fingers up; the wrist goes down."""
    s = "".join(line(f"M{dx * .72:.0f} 0 L{dx} {-t}", 34, skin[0]) for dx, t in ((-54, 128), (-19, 152), (18, 148), (52, 118))) + box(-68, -46, 136, 140, 50, skin[0]) + line("M40 60 Q92 30 100 -30", 36, skin[0]) + line("M-34 30 Q0 50 40 20", 6, skin[1])
    return at(group(s, f"scale({flip_} 1)"), x, y, z, a)


def gift(x, y, z=1.0, c=RED):
    return at(box(-120, -90, 240, 190, 12, c[0]) + box(-136, -112, 272, 56, 10, c[1]) + box(-22, -112, 44, 212, 0, YELLOW[0]) + oval(-46, -134, 50, 27, YELLOW[0], 'transform="rotate(24 -46 -134)"') + oval(46, -134, 50, 27, YELLOW[0], 'transform="rotate(-24 46 -134)"') + oval(0, -122, 20, 18, YELLOW[1]), x, y, z)


def thanks():
    s = room((MINT, "#9CCBA6"), 1000) + who(DARK, BLACK, "short", NAVY, (330, 660, 230, 820), (630, 660, 730, 820), y=330, z=1.6, extra="moustache", mouth=lips("grin", .9), brow=4)
    return s + gift(480, 640, 1.25) + oval(326, 680, 46, 42, DARK[0]) + oval(634, 680, 46, 42, DARK[0]) + mine(610, 800, 900, 1060) + turn_()


def no_worries():
    s = room((SKY, "#A3C6DC"), 1000) + who(FAIR, BLACK, "plaits", RED, (452, 640, 280, 800), (508, 640, 680, 800), y=340, z=1.6, sleeve="short", palms=0, brow=5, angry=-1.8, mouth=mouth("teeth"), cheeks="#E58A72", tilt=-5)
    s += "".join(fill(f"M480 760 L{480 + d * 46} 745 C{480 + d * 50} 660 {480 + d * 30} 590 {480 + d * 4} 550 Z", FAIR[0 if d < 0 else 1]) for d in (1, -1))
    s += table(770) + fill("M560 800 C620 770 760 780 850 800 C920 830 860 880 760 872 C700 900 600 880 560 850 C520 840 530 812 560 800 Z", "#A8653A")
    return s + at(cup(0, 75, 1.0, GREEN, False), 690, 760, .95, 96) + line("M330 230 q-30 20 -26 56 M640 230 q30 20 26 56", 12, PALE) + turn_()


def happy_to_help():
    s = room((PINK, "#E3A49E"), 1000) + who(BROWN, GREY, "bun", GREEN, (470, 700, 320, 800), None, x=560, y=340, z=1.6, sleeve="short", extra="glasses bindi earring", eyes=(0, 0), shut="up", mouth=lips("smile", 1.2))
    s += heart(380, 240, 1.6) + heart(300, 160, .9) + "".join(line(f"M{430} {680 + 22 * k} l70 -8", 24, BROWN[0]) for k in range(3))
    return s + bag(790, 900, .95, NAVY, apple(-40, -250, .55) + banana(50, -262, .4, 20)) + mine(800, 600, 1060, 640, 84) + turn_()


def come_in():
    s = room((CREAM, "#E3C98F"), 830) + box(330, 90, 400, 750, 0, "#BFE0EE") + box(330, 760, 400, 80, 0, GRASS2)
    s += '<svg x="330" y="84" width="400" height="756" viewBox="330 84 400 756">' + who(FAIR, ORANGE, "turban", BLUE, None, (640, 400, 700, 600), x=500, y=360, z=1.35, extra="beard black", mouth=lips("smile", 1.1), brow=4) + "</svg>"
    s += "".join(box(x, 60, 36, 790, 0, PALE) for x in (300, 724)) + fill("M760 60 L940 20 L940 960 L760 846 Z", RED[0]) + fill("M790 130 L910 110 L910 420 L790 410 Z M790 480 L910 500 L910 820 L790 760 Z", RED[1]) + oval(916, 470, 16, 22, YELLOW[0])
    return s + line("M668 330 l24 -40 M700 370 l40 -20 M650 310 l0 -44", 13, INK) + turn_()


def bless_you():
    s = room((LEMON, "#E3C97A"), 1000) + aside(WHEAT, PURPLE, 560, 500, 2.5, 14, style="bun", eyes=0, shut="tight", mouth="wide", extra="earring")
    s = group(s, "translate(960 0) scale(-1 1)")
    s += "".join(oval(x, y, r, r * .9, WATER if k % 2 else PALE) for k, (x, y, r) in enumerate(((190, 560, 20), (130, 520, 15), (150, 640, 22), (90, 600, 14), (60, 540, 12), (210, 660, 14), (100, 470, 10), (60, 660, 12))))
    return s + line("M210 500 L90 410 M200 720 L110 700", 18, PALE) + turn_(820, 770)


def happy_returns():
    r = (RED[0], YELLOW[0], GREEN[0], NAVY[0], PALE)
    s = room((LILAC, "#BFA9D3"), 1000) + "".join(box(x, y, 26, 16, 3, r[k % 5], f'transform="rotate({40 * k} {x} {y})"') for k, (x, y) in enumerate(((90, 160), (200, 260), (150, 420), (290, 130), (690, 150), (820, 250), (760, 400), (880, 130), (870, 480), (80, 560))))
    s += who(BROWN, BLACK, "short", GREEN, None, None, y=370, z=1.55, sleeve="short", mouth=lips("grin", 1.1), brow=5, hat=poly([(-44, -76), (44, -76), (0, -178)], RED[0]) + line("M-28 -108 L22 -128", 12, YELLOW[0]) + oval(0, -180, 17, 17, YELLOW[0]))
    s += table(820) + cake(500, 830, 1.35) + "".join(box(400 + 66 * k, 560, 16, 70, 4, (YELLOW[0], NAVY[0], GREEN[0], PURPLE[0])[k]) + flame(408 + 66 * k, 562, .42) for k in range(4))
    return s + turn_()


def garland(x, y, z):
    pts = [(-88, -20), (-86, 40), (-70, 100), (-38, 146), (0, 162), (38, 146), (70, 100), (86, 40), (88, -20)]
    return "".join(oval(x + a * z, y + b * z, 30 * z, 28 * z, (ORANGE[0], PALE, RED[0])[k % 3]) for k, (a, b) in enumerate(pts))


def both():
    s = room((LEMON, "#E3C97A"), 1000) + "".join(line(f"M{x} 84 L{x} {y}", 6, GREEN[1]) + "".join(oval(x, 110 + 40 * k, 19, 17, ORANGE[0] if k % 2 else YELLOW[0]) for k in range(int((y - 84) / 40))) for x, y in ((50, 420), (160, 250), (800, 250), (910, 420)))
    s += who(FAIR, RED, "turban", (CREAM, "#E3C98F"), None, None, x=300, y=370, z=1.4, extra="beard black", mouth=lips("smile", 1.2), over=garland(300, 640, 1.25))
    veil = fill("M480 990 C470 700 520 260 560 220 C600 140 760 140 800 220 C840 260 890 700 880 990 Z", RED[1])
    s += who(BROWN, BLACK, "long", RED, None, None, x=680, y=390, z=1.35, extra="earring bindi", mouth=lips("smile", 1.2), behind=veil, over=garland(680, 650, 1.2) + line("M590 296 C600 200 760 200 770 296", 34, RED[1]) + line("M594 306 C610 226 750 226 766 306", 9, YELLOW[0]) + oval(680, 268, 12, 16, YELLOW[0]))
    return s + heart(490, 210, 1.5) + turn_(120, 790)


def get_well():
    s = room((SKY, "#A3C6DC"), 1000) + box(130, 130, 700, 560, 40, WOOD[1]) + box(250, 260, 460, 330, 90, PALE)
    s += who(("#D9A07A", "#B5764E"), BLACK, "short", STONE, None, None, y=430, z=1.6, sleeve="short", eyes=(.55, .55), brow=2, angry=-1.6, mouth=lips("frown", .9), cheeks=RED[0], hat=box(-52, -88, 104, 54, 24, "#8CC8EE") + box(-24, -108, 48, 26, 10, NAVY[0]))
    s += line("M500 520 L620 560", 20, PALE) + line("M590 550 L622 561", 20, RED[0]) + fill("M100 700 Q480 620 860 700 L880 1000 L80 1000 Z", NAVY[0]) + fill("M100 700 Q480 620 860 700 L862 760 Q480 690 98 760 Z", PALE)
    fl = "".join(line(f"M0 60 L{x} {y}", 9, GREEN[1]) + "".join(turn(oval(x, y - 26, 17, 24, c), 60 * k, x, y) for k in range(6)) + oval(x, y, 15, 15, YELLOW[0]) for x, y, c in ((-60, -60, RED[0]), (10, -96, PURPLE[0]), (70, -50, ORANGE[0]))) + poly([(-70, 0), (74, 0), (22, 130), (-20, 130)], PALE)
    return s + at(fl, 770, 700, 1.15, 6) + mine(776, 860, 960, 1080, 84) + turn_()


def safe_trip():
    s = room(("#DDE6EC", "#AEBECB"), 830) + window(70, 120, 820, 330, SKY, PALE, "") + plane(690, 260, .5, -16) + dots([(480 - 50 * k, 330 + 16 * k) for k in range(5)], PALE, 12)
    return s + suitcase(790, 890, 1.05, RED) + who(WHEAT, BLACK, "plaits", GREEN, (190, 380, 180, 620), (770, 580, 700, 760), x=440, y=390, z=1.5, sleeve="short", extra="earring", mouth=lips("grin", .9), brow=3) + line("M110 330 q-24 40 0 80 M262 320 q26 40 4 80", 13, PALE) + oval(780, 484, 40, 36, WHEAT[0]) + line("M700 700 L780 490", 52, WHEAT[0]) + turn_()


def exam():
    paper = box(-150, -110, 300, 240, 8, PALE) + "".join(box(-120, -80 + 56 * k, 30, 30, 5, "none", f'stroke="{SLATE}" stroke-width="7"') + line(f"M-66 {-64 + 56 * k} L{110 - 30 * (k % 2)} {-64 + 56 * k}", 11, "#97A3AA") for k in range(4))
    s = room((MINT, "#9CCBA6"), 1000) + clock(820, 210, 96, 270, 0, NAVY[0]) + who(FAIR, BLACK, "short", ORANGE, (330, 670, 250, 820), (690, 610, 760, 800), y=340, z=1.6, sleeve="short", brow=5, angry=-1.8, mouth=mouth("wavy"), look=(0, 3))
    s += drop(330, 240, 1.0, WATER2) + table(810) + at(paper, 460, 730, 1.0, -4) + line("M600 760 L720 560", 26, YELLOW[0]) + poly([(588, 782), (594, 744), (618, 760)], "#E8C795") + oval(690, 612, 46, 42, FAIR[0]) + oval(330, 690, 46, 42, FAIR[0])
    return s + "".join(box(740, 770 - 40 * k, 200, 40, 6, c) for k, c in enumerate((RED[0], NAVY[0], PURPLE[0]))) + turn_()


def sorry_to_hear():
    s = room((LILAC, "#BFA9D3"), 1000) + who(DARK, BLACK, "bun", YELLOW, None, (600, 560, 740, 700), x=560, y=430, z=1.6, sleeve="short", extra="earring", brow=2, angry=-2.2, mouth=lips("frown", 1.3), look=(0, 5))
    s += "".join(drop(x, y, z, "#4F9FD8") for x, y, z in ((508, 500, .75), (500, 580, .9), (614, 500, .75)))
    crack = line("M-60 -110 L-10 -40 L-50 10 L20 60 L0 120 M-10 -40 L60 -70 M20 60 L80 40", 13, PALE)
    return s + bubble(230, 240, 320, 290, phone(230, 240, .42, 14, "", "#55616D") + at(crack, 230, 240, .8, 14), (.9, .4)) + turn_()


def no_more():
    s = room((CREAM, "#E3C98F"), 1000) + who(BROWN, GREY, "bun", PURPLE, (300, 560, 230, 760), (620, 520, 740, 700), y=340, z=1.6, sleeve="short", extra="bindi earring", brow=6, mouth=lips("grin", .9))
    s += "".join(roti(330, 560 - 16 * k, 140, .22) for k in range(4)) + line("M620 520 L690 470", 24, STEEL2) + oval(560, 556, 90, 40, STEEL2) + oval(560, 548, 78, 28, "#E5A13A") + line("M600 530 L640 500", 24, STEEL2) + oval(636, 506, 42, 38, BROWN[0]) + oval(210, 570, 42, 38, BROWN[0])
    s += table(820) + plate(520, 830, 210, roti(-60, -10, 80, .24) + oval(60, -14, 80, 26, "#E5A13A") + oval(30, -40, 66, 28, PALE) + oval(90, -36, 34, 20, GREEN[1]))
    return s + line("M900 1060 L800 760", 90, ME[0]) + line("M916 1100 L850 900", 134, MINE[0], BUTT) + flat(790, 720, 1.05, -12, ME, -1) + turn_()


def yes_please():
    s = room((PINK, "#E3A49E"), 1000) + who(WHEAT, BLACK, "short", BLUE, (250, 720, 200, 800), (710, 720, 760, 800), y=330, z=1.6, brow=7, mouth=lips("smile", 1.2), extra="moustache")
    s += "".join(cup(x, 720, .95, c) for x, c in ((370, GREEN), (590, RED))) + steam((350, 390, 570, 610), 550, 0, w=13, h=48) + box(190, 710, 580, 40, 18, WOOD[0]) + box(190, 736, 580, 18, 9, WOOD[1])
    return s + oval(212, 730, 46, 42, WHEAT[0]) + oval(748, 730, 46, 42, WHEAT[0]) + mine(660, 790, 900, 1080, 84) + turn_()


def help_you():
    s = room((SKY, "#A3C6DC"), 830)
    b = Person(BROWN, BLACK, "short", RED, NAVY, sleeve="short", shoe=INK, size=1.02, big_head=1.12)
    q = stand(b, dict(lean=-12, head=-6, th=22, sh=-14, th2=-16, sh2=-20), 850, 360)
    arm_to(b, q, (560, 590), "2")
    arm_to(b, q, (540, 610), "")
    s += b.draw(q) + "".join(at(box(-w / 2, -120, w, 120, 8, c) + box(-18, -120, 36, 120, 0, "#F0D9B0"), x, y, 1, a) for x, y, w, a, c in ((580, 612, 250, 3, "#D29A5B"), (600, 486, 220, -7, "#C48A4B"), (566, 360, 200, 9, "#D29A5B")))
    s += "".join(drop(x, y, .8, WATER2) for x, y in ((250, 260), (220, 350), (270, 180))) + line("M730 260 q30 30 10 70 M760 400 q26 30 4 66 M420 240 q-26 -30 0 -60", 13, PALE)
    return s + mine(740, 640, 1040, 960, 90) + turn_()


def after_you():
    s = room((MINT, "#9CCBA6"), 830) + box(420, 100, 330, 740, 0, "#FBE39A") + box(420, 700, 330, 140, 0, "#E3C98F") + "".join(box(x, 74, 30, 772, 0, PALE) for x in (394, 746)) + box(394, 74, 382, 30, 0, PALE) + fill("M776 80 L930 30 L930 960 L776 846 Z", NAVY[0]) + fill("M800 150 L900 124 L900 430 L800 430 Z M800 490 L900 510 L900 850 L800 770 Z", NAVY[1])
    b = woman(1.0, "side", RED, YELLOW)
    q = stand(b, dict(ua=8, la=22, ua2=-8, la2=8, th=5, sh=-2, th2=-7, sh2=-10), 850, 270)
    s += b.draw(q) + dots([(420 + 60 * k, 860) for k in range(4)][::-1], PALE, 14) + arrow(470, 260, 0, 180, 30, GREEN[0])
    return s + mine(846, 520, 1040, 900, 92) + turn_(560, 790)


def my_seat():
    s = room(("#DDE6EC", "#AEBECB"), 830) + "".join(box(x, 150, 270, 230, 30, SKY) for x in (40, 350, 660)) + "".join(tree(x, 380, .62) for x in (150, 800)) + box(-10, 100, 980, 20, 10, YELLOW[0]) + line("M330 110 L330 860", 22, YELLOW[0])
    s += box(560, 400, 260, 270, 40, RED[0]) + box(530, 640, 320, 90, 30, RED[1]) + box(570, 720, 26, 120, 0, SLATE) + box(790, 720, 26, 120, 0, SLATE)
    b = Person(FAIR, GREY, "short", BLUE, STONE, sleeve="long", extra="glasses moustache", shoe=INK, size=.94)
    q = stand(b, dict(lean=16, head=4, th=8, sh=-8, th2=-6, sh2=-14, ua=0, la=0), 850, 200)
    arm_to(b, q, (330, 420), "2")
    arm_to(b, q, (330, 590), "")
    s += line("M340 600 L352 850", 18, WOOD[1]) + line("M340 600 q-34 -26 -50 6", 18, WOOD[1])
    return s + b.draw(q) + arrow(400, 330, 40, 170, 28, GREEN[0]) + turn_(700, 790)


def next_time():
    s = room((SKY, GRASS), 700) + "".join(line(f"M{x} 260 L{x} 700", 4, PALE) for x in range(560, 900, 40)) + "".join(line(f"M540 {y} L900 {y}", 4, PALE) for y in range(300, 700, 40)) + line("M540 710 L540 250 L900 250 L900 710", 24, PALE)
    s += dots([(740 - 44 * k, 150 + 40 * k) for k in range(1, 7)], INK, 11) + oval(780, 140, 48, 48, PALE) + poly([(780, 118), (800, 134), (792, 158), (768, 158), (760, 134)], INK)
    return s + who(BROWN, BLACK, "short", RED, (250, 230, 120, 420), (470, 230, 600, 420), x=360, y=400, z=1.5, sleeve="short", brow=2, angry=-2, mouth=lips("frown", 1.3), eyes=(0, 0), drop_=14) + turn_(130, 800)


def meet_you():
    s = room((CREAM, "#E3C98F"), 1000) + plant(850, 700, 1.5) + who(FAIR, ORANGE, "turban", NAVY, None, (620, 720, 730, 690), x=450, y=350, z=1.65, extra="beard black", mouth=lips("grin", .9), brow=4)
    s += line("M700 700 L600 730", 88, FAIR[0]) + line("M940 1010 L640 770", 92, ME[0]) + line("M960 1060 L800 900", 134, MINE[0], BUTT) + box(530, 690, 150, 116, 44, ME[0]) + "".join(line(f"M{560 + 30 * k} 716 l-8 62", 31, FAIR[0]) for k in range(4)) + "".join(line(f"M{575 + 30 * k} 706 l-8 70", 4, FAIR[1]) for k in range(3)) + line("M560 690 Q600 660 646 690", 34, ME[0])
    return s + "".join(line(f"M{x} {y} q{d} -26 {2 * d} 0", 12, PALE) for x, y, d in ((490, 640, 16), (650, 620, 16))) + turn_()


def well_done():
    s = room((LEMON, "#E3C97A"), 1000) + rays(480, 400, 330, 470, range(-170, 0, 24), 26, PALE)
    s += who(DARK, BLACK, "plaits", GREEN, (270, 620, 250, 800), (690, 330, 760, 560), y=370, z=1.55, sleeve="short", mouth=lips("grin", 1.1), brow=4, chest=line("M390 610 L480 800 L570 610", 30, RED[0]) + coin(480, 810, 62) + star(480, 810, 1.0, PALE))
    cup_ = line("M-70 -60 C-140 -70 -130 30 -50 30 M70 -60 C140 -70 130 30 50 30", 18, YELLOW[1]) + fill("M-80 -90 L80 -90 C80 20 40 60 0 60 C-40 60 -80 20 -80 -90 Z", YELLOW[0]) + box(-14, 56, 28, 50, 0, YELLOW[1]) + box(-56, 100, 112, 30, 8, WOOD[1]) + star(0, -26, 1.1, PALE)
    return s + at(cup_, 700, 260, 1.15, 6) + oval(700, 380, 46, 42, DARK[0]) + turn_()


def sleep_well():
    n = "#33456B"
    s = room(("#56618A", "#454E72"), 1000) + window(620, 120, 260, 240, n, PALE, oval(760, 220, 54, 54, LEMON) + oval(784, 206, 46, 46, n) + star(660, 180, .5, LEMON) + star(680, 300, .4, LEMON))
    s += box(120, 330, 660, 700, 40, WOOD[1]) + box(230, 380, 450, 270, 90, PALE) + who(WHEAT, BLACK, "short", GREEN, None, None, x=450, y=520, z=1.5, sleeve="short", eyes=(.45, .45), mouth=lips("smile", .9), over="")
    s += fill("M100 760 Q450 690 800 760 L820 1000 L80 1000 Z", PURPLE[0]) + fill("M100 760 Q450 690 800 760 L804 810 Q450 745 96 810 Z", PALE) + "".join(star(x, 900 - 20 * (k % 2), .9, YELLOW[0]) for k, x in enumerate((360, 500, 640)))
    bear = "".join(oval(x, -70, 24, 24, WOOD[1]) for x in (-44, 44)) + oval(0, 60, 62, 70, WOOD[1]) + oval(0, -30, 62, 56, WOOD[0]) + oval(-22, -38, 7, 8, INK) + oval(22, -38, 7, 8, INK) + oval(0, -12, 24, 18, "#F0D9B0") + oval(0, -18, 9, 7, INK)
    return s + at(bear, 700, 670, 1.0, 10) + turn_()


TILES = things(
    ("Thank you so much", thanks), ("No worries at all", no_worries), ("Happy to help", happy_to_help), ("Please come in", come_in),
    ("Bless you", bless_you), ("Many happy returns", happy_returns), ("Congratulations to you both", both), ("Get well soon", get_well),
    ("Have a safe trip", safe_trip), ("Good luck with the exam", exam), ("I am sorry to hear that", sorry_to_hear), ("No more for me thank you", no_more),
    ("Yes please", yes_please), ("Let me help you", help_you), ("After you", after_you), ("Please take my seat", my_seat),
    ("Better luck next time", next_time), ("Nice to meet you too", meet_you), ("Well done", well_done), ("Sleep well", sleep_well),
)

if __name__ == "__main__":
    save("reply-like-a-pro", TILES)
