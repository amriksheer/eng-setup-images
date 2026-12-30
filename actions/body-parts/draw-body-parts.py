#!/usr/bin/env python3
"""Draws the twenty "Body parts", one still picture each, 960 x 960 WebP with no words.

A part that is only a place on a bigger one (an elbow, a neck) has a white ring round it.
Run: python3 draw-body-parts.py        the grid: python3 ../build-grid-gif.py body-parts
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

hands = load("draw_hand", "hand", "draw-hand.py")
palm, NAIL = hands.palm, hands.NAIL

TITLE = "Body parts"
COLS = 4
STILL = True

SKY, MINT, CREAM, PINK, LILAC = "#A9D3EA", "#A9DBB9", "#F6D98E", "#F4B8AE", "#C6B8E6"


def on(c, inner):
    return box(0, 0, 960, 960, 0, c) + inner


def mark(x, y, rx, ry=None):
    ry = ry or rx
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#FFFFFF" stroke-width="26"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{RED[0]}" stroke-width="12"/>'


def eye_():
    c, d = WHEAT
    s = box(0, 0, 960, 960, 0, c) + fill("M130 290 C260 170 620 150 840 270 C640 230 320 240 150 340 Z", INK)
    s += fill("M130 540 C270 350 660 330 840 540 C660 710 300 710 130 540 Z", PALE) + oval(480, 530, 138, 138, "#7A4526") + oval(480, 530, 112, 112, "#96632F") + oval(480, 530, 62, 62, INK) + oval(440, 484, 28, 28, PALE)
    s += line("M120 544 C270 340 660 320 846 540", 34, INK) + line("M130 540 C300 716 660 716 840 540", 11, d) + "".join(line(d_, 15, INK) for d_ in ("M190 470 L130 416", "M290 402 L250 336", "M410 368 L396 296", "M540 364 L560 292", "M660 396 L704 330", "M760 452 L820 400"))
    return s


def ear():
    c, d = FAIR
    s = fill("M380 780 C260 720 270 560 300 480 C240 300 330 140 500 140 C690 140 740 330 660 480 C600 590 600 660 540 760 C500 820 430 820 380 780 Z", c)
    s += line("M350 440 C300 300 380 220 490 220 C620 220 650 350 580 450", 30, d) + line("M430 420 C420 330 540 320 540 400 C540 470 450 500 450 580 C450 640 410 650 380 620", 34, d) + oval(420, 730, 14, 16, YELLOW[0]) + ring(420, 760, 26, 9, YELLOW[0])
    return on(LILAC, s)


def nose():
    c, d = BROWN
    s = box(0, 0, 960, 960, 0, c) + "".join(fill(f"M{480 + k * 150} 190 Q{480 + k * 280} 110 {480 + k * 420} 190 Q{480 + k * 280} 270 {480 + k * 150} 190 Z", PALE) + oval(480 + k * 280, 188, 46, 46, INK) for k in (-1, 1))
    s += fill("M430 200 C440 400 380 480 330 560 C290 640 350 700 410 690 C440 720 520 720 550 690 C610 700 670 640 630 560 C580 480 520 400 530 200 Z", "#B9784A") + line("M420 230 C424 400 370 480 326 560 C290 640 350 700 410 690 M540 230 C536 400 590 480 634 560 C670 640 610 700 550 690", 16, d)
    s += oval(410, 652, 40, 22, "#5C3420") + oval(550, 652, 40, 22, "#5C3420") + oval(462, 470, 18, 66, "#C98F64")
    return s + fill("M320 830 Q400 780 480 806 Q560 780 640 830 L640 960 L320 960 Z", LIP)


def lips_():
    s = box(0, 0, 960, 960, 0, FAIR[0]) + fill("M130 470 C260 380 350 290 420 300 C450 304 466 330 480 330 C494 330 510 304 540 300 C610 290 700 380 830 470 C700 500 600 480 480 490 C360 480 260 500 130 470 Z", "#C2334A") + fill("M130 470 C260 500 360 480 480 490 C600 480 700 500 830 470 C740 640 620 700 480 700 C340 700 220 640 130 470 Z", "#D9475C")
    return s + line("M130 470 C260 510 360 484 480 496 C600 484 700 510 830 470", 14, DEEP) + line("M360 600 Q480 640 600 600", 22, "#F08F9B") + line("M430 770 Q480 790 530 770", 14, FAIR[1])


def teeth():
    s = box(0, 0, 960, 960, 0, WHEAT[0]) + fill("M110 340 C300 270 660 270 850 340 C850 620 680 760 480 760 C280 760 110 620 110 340 Z", LIP) + fill("M164 380 C320 330 640 330 796 380 C780 580 650 700 480 700 C310 700 180 580 164 380 Z", DEEP)
    s += "".join(box(x, 356 + abs(x + w / 2 - 480) * .06, w, h, 22, PALE) for x, w, h in ((186, 70, 104), (260, 78, 124), (342, 66, 134), (412, 66, 144), (482, 66, 144), (552, 66, 134), (622, 78, 124), (704, 70, 104)))
    return s + "".join(box(x, 590 + (12 if abs(x - 450) < 100 else 0), 58, 76, 18, PALE) for x in (330, 392, 454, 516, 578)) + fill("M164 380 C320 330 640 330 796 380 L796 360 C640 310 320 310 164 360 Z", "#E58A8A")


def tongue():
    s = box(0, 0, 960, 960, 0, DARK[0]) + fill("M150 300 C300 220 660 220 810 300 C820 480 680 600 480 600 C280 600 140 480 150 300 Z", LIP) + fill("M200 330 C330 270 630 270 760 330 C750 460 640 550 480 550 C320 550 210 460 200 330 Z", DEEP) + fill("M240 320 C360 280 600 280 720 320 L700 370 C600 340 360 340 260 370 Z", PALE)
    return s + fill("M310 480 C330 420 630 420 650 480 L660 700 C660 880 300 880 300 700 Z", "#EE8A93") + line("M480 480 L480 740", 18, "#D46A76")


def hair():
    s = fill("M480 130 C250 130 200 330 200 500 L180 970 L780 970 L760 500 C760 330 710 130 480 130 Z", BLACK[0]) + line("M480 140 L480 330", 9, "#6B4A40")
    s += "".join(line(f"M{480 + 20 * k} {180 + 6 * abs(k)} C{480 + 46 * k} 400 {480 + 44 * k} 700 {480 + 40 * k} 970", 9, BLACK[1]) for k in range(-6, 7) if k) + "".join(line(d, 24, "#6B4A40") for d in ("M330 270 C280 380 276 480 270 600", "M620 260 C670 360 690 460 690 560"))
    return on(PINK, s)


def person_bust(skin, cloth, hair_, style="short", x=480, y=260, z=1.7, neck_w=80, extra=""):
    return line(f"M{x} {y + 90} L{x} {y + 260}", neck_w, skin[0]) + at(big_front(skin, hair_, style, mouth=lips("smile", .8), extra=extra), x, y, z)


def neck():
    c, d = FAIR
    s = fill("M120 980 C130 780 250 720 390 690 L390 480 L570 480 L570 690 C710 720 830 780 840 980 Z", c) + fill("M390 520 Q480 640 570 520 L570 600 Q480 690 390 600 Z", d) + fill("M120 980 C130 830 210 760 310 720 Q480 900 650 720 C750 760 830 830 840 980 Z", GREEN[0])
    return on(CREAM, s + at(big_front(FAIR, BLACK, "bun", mouth=lips("smile", .8), extra="earring"), 480, 330, 2.1) + mark(480, 600, 160, 104))


def shoulder():
    c, d = BROWN
    s = line("M420 380 L420 560", 110, d) + fill("M100 980 C100 700 160 610 300 580 L540 580 C680 600 750 660 770 780 L800 980 Z", c) + fill("M230 980 L250 590 L310 580 C330 680 500 680 530 580 L590 590 L600 980 Z", PALE) + line("M690 980 C680 880 670 830 640 780", 12, d)
    return on(MINT, s + at(big_front(BROWN, BLACK, "short", mouth=lips("smile", .8), extra="moustache"), 420, 300, 1.85) + mark(690, 660, 126, 118))


def arm_():
    c, d = WHEAT
    s = line("M130 720 L420 560 L640 380", 128, c) + fill("M640 320 C700 270 770 270 790 310 L830 400 C820 460 740 480 690 450 Z", c)
    s += "".join(line(f"M{a} {b} L{e} {f}", 42, c) + oval(e, f, 10, 10, NAIL[WHEAT]) for a, b, e, f in ((770, 310, 850, 200), (800, 330, 900, 250), (810, 366, 920, 316), (800, 400, 900, 384))) + line("M690 320 L700 220", 44, c)
    s += line("M20 780 L240 660", 176, RED[0], 'style="stroke-linecap:butt"') + line("M196 580 L286 744", 26, RED[1])
    return on(SKY, s + line("M440 600 Q470 590 480 566", 10, d))


def elbow():
    c, d = DARK
    s = line("M250 200 L480 640", 130, c) + line("M480 640 L780 330", 112, c) + oval(486, 640, 76, 76, c) + line("M452 676 Q490 700 530 670", 12, d) + line("M190 80 L320 330", 180, YELLOW[0], 'style="stroke-linecap:butt"') + line("M240 380 L398 296", 26, YELLOW[1])
    s += fill("M740 330 C740 260 830 230 870 280 C890 330 850 390 800 390 Z", c) + "".join(line(f"M{a} {b} L{e} {f}", 40, c) for a, b, e, f in ((800, 280, 790, 170), (836, 280, 850, 176), (860, 300, 900, 210), (770, 310, 700, 250)))
    return on(LILAC, s + mark(490, 640, 140))


def hand_open():
    return on(CREAM, at(palm(WHEAT, NAVY), 480, 540, 1.5))


def fist_up(skin, cloth, up="finger"):
    """A fist with one finger, or the thumb, held up."""
    c, d = skin
    s = line("M0 120 L0 620", 124, c) + line("M0 330 L0 700", 170, cloth[0], 'style="stroke-linecap:butt"') + line("M-88 330 L88 330", 24, cloth[1])
    s += box(-104, -60, 208, 220, 70, c)
    if up == "finger":
        s += line("M-62 -20 L-66 -270", 56, c) + oval(-66, -280, 15, 20, NAIL[skin]) + "".join(line(f"M{x} -40 L{x} 40", 52, c) for x in (-8, 44, 90)) + "".join(line(f"M{x} -46 L{x} 40", 6, d) for x in (18, 68, -36)) + line("M-104 60 Q-40 90 40 60", 50, c) + oval(46, 58, 15, 13, NAIL[skin])
    return s


def finger_():
    return on(SKY, at(fist_up(FAIR, PURPLE), 520, 540, 1.25) + mark(438, 300, 84, 200))


def thumb():
    c, d = BROWN
    s = line("M-60 90 L-520 150", 130, c) + line("M-240 114 L-560 156", 180, GREEN[0], 'style="stroke-linecap:butt"') + line("M-248 20 L-226 204", 24, GREEN[1]) + fill("M-90 0 C-60 -60 100 -70 130 -20 L140 190 C100 240 -60 230 -90 170 Z", c)
    s += line("M-20 0 C0 -60 -10 -120 0 -200", 72, c) + oval(4, -206, 18, 24, NAIL[BROWN]) + "".join(line(f"M40 {y} L148 {y}", 56, c) for y in (-14, 42, 98, 152)) + "".join(line(f"M44 {y} L160 {y}", 6, d) for y in (14, 70, 125))
    return on(PINK, at(s, 480, 560, 1.35) + mark(484, 390, 104, 160))


def stomach():
    c, d = WHEAT
    s = fill("M250 60 L710 60 L720 400 C770 560 740 760 700 980 L260 980 C220 760 190 560 240 400 Z", c) + fill("M180 60 L780 60 L760 330 Q480 400 200 330 Z", RED[0]) + line("M200 330 Q480 400 760 330", 28, RED[1]) + fill("M236 800 Q480 860 724 800 L700 980 L260 980 Z", NAVY[0]) + line("M236 800 Q480 860 724 800", 24, NAVY[1])
    s += oval(480, 620, 20, 26, d) + line("M440 590 Q480 570 520 590", 9, d) + line("M130 60 L110 640 L250 720", 84, c) + line("M830 60 L850 640 L710 720", 84, c) + line("M128 60 L118 330", 116, RED[1]) + line("M832 60 L842 330", 116, RED[1])
    return on(MINT, s)


def back():
    c, d = BROWN
    s = line("M480 250 L480 400", 120, d) + fill("M170 980 C150 700 130 500 230 440 C320 410 420 400 480 400 C540 400 640 410 730 440 C830 500 810 700 790 980 Z", c) + line("M210 560 L190 980 M750 560 L770 980", 14, d)
    s += line("M480 450 L480 860", 12, d) + line("M340 520 Q400 560 390 660 M620 520 Q560 560 570 660", 12, d) + fill("M250 850 L710 850 L720 980 L240 980 Z", NAVY[0]) + line("M250 850 L710 850", 26, NAVY[1])
    return on(CREAM, s + at(head_back_(BLACK, BROWN), 480, 230, 1.75))


def head_back_(hair_, skin):
    return oval(-64, 6, 11, 17, skin[0]) + oval(64, 6, 11, 17, skin[0]) + oval(0, 30, 50, 50, skin[0]) + fill("M-68 20 C-84 -60 -50 -96 0 -96 C50 -96 84 -60 68 20 C50 60 -50 60 -68 20 Z", hair_[0])


def foot_side(x, y, c, d, nail, z=1.0):
    s = fill("M-70 -160 L70 -160 C76 -60 110 -20 190 0 C270 16 300 50 280 86 L-90 86 C-120 40 -90 -40 -70 -160 Z", c) + "".join(oval(250 - 46 * k, 66 - 10 * k, 34, 30, c) + oval(262 - 46 * k, 52 - 11 * k, 13, 9, nail) for k in range(3)) + line("M-70 10 Q-50 30 -56 60", 8, d)
    return at(s, x, y, z)


def knee():
    c, d = FAIR
    s = line("M-60 330 L560 320", 160, c) + line("M560 320 L520 690", 124, c) + oval(556, 332, 88, 88, c) + line("M-60 334 L300 326", 220, NAVY[0], 'style="stroke-linecap:butt"') + line("M300 214 L300 438", 26, NAVY[1]) + foot_side(520, 744, c, d, NAIL[FAIR], .8)
    return on(PINK, box(-20, 432, 300, 540, 20, WOOD[1]) + s + line("M520 290 Q570 268 610 308 M540 388 Q580 398 606 374", 11, d) + mark(564, 330, 146))


def leg():
    c, d = DARK
    s = line("M430 260 L460 520", 130, c) + line("M460 520 L430 740", 104, c) + foot_side(440, 780, c, d, NAIL[DARK], .8) + fill("M330 60 L560 60 L556 330 L360 340 Z", ORANGE[0]) + line("M360 334 L556 324", 24, ORANGE[1]) + line("M440 530 Q470 550 500 530", 10, d)
    return on(SKY, s)


def foot():
    c, d = WHEAT
    return on(MINT, foot_side(400, 600, c, d, NAIL[WHEAT], 1.6) + fill("M280 60 L520 60 L520 300 L280 300 Z", NAVY[0]) + line("M280 300 L520 300", 28, NAVY[1]))


def toes():
    c, d = BROWN
    s = fill("M300 980 C290 700 240 560 270 420 C330 360 620 380 690 470 C710 640 660 760 660 980 Z", c)
    for x, y, q, h in ((324, 330, 76, 96), (446, 330, 52, 82), (540, 352, 48, 74), (624, 392, 44, 66), (698, 446, 40, 58)):
        s += line(f"M{x} {y + h} L{x} {y}", q * 1.7, c) + oval(x, y - q * .3, q * .5, q * .46, NAIL[BROWN])
    return on(LILAC, s + mark(500, 372, 290, 170))


TILES = things(
    ("hair", hair), ("eye", eye_), ("ear", ear), ("nose", nose), ("lips", lips_), ("teeth", teeth), ("tongue", tongue), ("neck", neck),
    ("shoulder", shoulder), ("arm", arm_), ("elbow", elbow), ("hand", hand_open), ("finger", finger_), ("thumb", thumb), ("back", back), ("stomach", stomach),
    ("leg", leg), ("knee", knee), ("foot", foot), ("toes", toes))

if __name__ == "__main__":
    save("body-parts", TILES)
