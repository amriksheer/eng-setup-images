#!/usr/bin/env python3
"""Draws the twenty "Hospital" words, one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-hospital.py        the grid: python3 ../build-grid-gif.py hospital
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Hospital"
COLS = 4
STILL = True

AQUA, MINT, CREAM, PINK, LILAC = "#C9E4EE", "#CFE9D8", "#FAEBCD", "#F9DAD6", "#E0DAF1"
STEEL, STEEL2, STEEL3, DARK_, BLUE = "#C9D3D9", "#97A3AA", "#EDF2F4", "#33475B", ("#5B8DBD", "#3C6E9F")


def on(c, inner, y=800, w=230):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 26, "#000000", 'fill-opacity=".10"') if w else "") + inner


def cross(x, y, q, c=RED[0]):
    return box(x - q, y - q * .34, 2 * q, q * .68, 4, c) + box(x - q * .34, y - q, q * .68, 2 * q, 4, c)


def hospital():
    s = box(0, 800, 960, 160, 0, "#A9D08A") + box(120, 380, 720, 430, 8, PALE) + box(300, 170, 360, 640, 8, STEEL3) + box(120, 380, 180, 24, 0, STEEL2) + box(660, 380, 180, 24, 0, STEEL2) + box(290, 160, 380, 28, 6, STEEL2) + oval(480, 270, 72, 72, PALE) + cross(480, 270, 48)
    s += "".join(box(x, y, 66, 66, 6, "#8CC8EE") for x in (154, 224, 670 + 6, 746 + 6) for y in (440, 550)) + "".join(box(x, y, 66, 66, 6, "#8CC8EE") for x in (340, 447, 554) for y in (380, 490)) + box(400, 620, 160, 190, 6, BLUE[0]) + line("M480 624 V806", 8, PALE) + box(370, 596, 220, 30, 8, RED[0]) + box(154, 670, 60, 60, 6, "#8CC8EE") + box(750, 670, 60, 60, 6, "#8CC8EE")
    return on(AQUA, s, 0, 0)


def ambulance():
    s = box(80, 260, 520, 420, 40, PALE) + fill("M590 340 L740 340 C800 350 830 460 870 510 C900 530 900 600 900 680 L590 680 Z", PALE) + fill("M630 380 L730 380 C770 390 790 450 816 506 L630 506 Z", "#8CC8EE") + box(80, 540, 820, 50, 0, RED[0]) + cross(330, 410, 82) + box(420, 210, 110, 54, 20, RED[0]) + box(440, 222, 30, 24, 8, "#F9B8AE") + box(60, 660, 860, 40, 16, STEEL2) + oval(884, 620, 18, 26, YELLOW[0])
    s += "".join(oval(x, 710, 86, 86, INK) + oval(x, 710, 46, 46, STEEL) for x in (260, 710)) + "".join(line(f"M{475 + 90 * math.cos(a):.0f} {222 + 90 * math.sin(a):.0f} L{475 + 126 * math.cos(a):.0f} {222 + 126 * math.sin(a):.0f}", 13, YELLOW[0]) for a in (-2.6, -2.1, -1.57, -1.04, -.54))
    return on(CREAM, s, 800, 380)


def bed():
    s = line("M110 250 L110 800 M860 420 L860 800", 34, STEEL2) + line("M110 280 H200 M110 360 H170", 22, STEEL2) + box(110, 610, 750, 50, 14, STEEL2) + fill("M130 420 L250 330 L330 560 L860 560 L860 610 L140 610 Z", PALE) + turn(box(150, 350, 180, 100, 40, STEEL3), -52, 240, 400) + fill("M390 520 C520 490 760 500 870 520 L870 640 L390 640 Z", BLUE[0]) + fill("M390 520 C420 510 450 506 480 504 L480 640 L390 640 Z", "#8CC8EE") + "".join(oval(x, 810, 28, 28, DARK_) for x in (110, 860)) + box(860, 420, 24, 150, 10, STEEL2)
    return on(MINT, s, 836, 390)


def wheelchair():
    s = line("M260 200 L330 210 L370 540 L640 540 L700 760 L780 760", 34, DARK_) + fill("M330 250 L400 240 L440 500 L370 520 Z", BLUE[0]) + box(370, 490, 280, 60, 20, BLUE[0]) + line("M370 400 L600 400 L610 500", 26, DARK_) + ring(400, 630, 180, 26, INK) + ring(400, 630, 146, 9, STEEL2) + "".join(line(f"M400 630 L{400 + 160 * math.cos(a):.0f} {630 + 160 * math.sin(a):.0f}", 6, STEEL2) for a in (2 * math.pi * k / 10 for k in range(10))) + oval(400, 630, 26, 26, STEEL2) + oval(690, 790, 46, 46, INK) + oval(690, 790, 22, 22, STEEL)
    return on(PINK, s, 836, 340)


def stretcher():
    s = box(90, 400, 780, 40, 18, STEEL2) + box(170, 330, 620, 80, 30, PALE) + box(180, 290, 160, 70, 30, STEEL3) + fill("M380 340 L790 340 L790 410 L380 410 Z", ORANGE[0]) + "".join(box(x, 326, 36, 90, 4, DARK_) for x in (480, 660)) + line("M250 440 L650 740 M650 440 L250 740 M210 740 L750 740", 26, STEEL2) + "".join(oval(x, 780, 44, 44, INK) + oval(x, 780, 20, 20, STEEL) for x in (250, 700)) + line("M60 420 H110 M850 420 H910", 30, RED[0])
    return on(LILAC, s, 830, 330)


def crutches():
    c = box(-90, -380, 180, 56, 28, DARK_) + line("M-66 -330 L-20 60 M66 -330 L20 60", 26, STEEL2) + line("M0 40 L0 380", 34, STEEL2) + line("M-44 -130 L44 -130", 34, DARK_) + box(-26, 360, 52, 50, 14, DARK_) + "".join(oval(0, y, 7, 7, DARK_) for y in (140, 190, 240))
    return on(CREAM, at(c, 360, 480, .95, 8) + at(c, 610, 480, .95, -8), 0, 0)


def stethoscope():
    s = line("M250 150 C230 420 290 520 400 530 C510 520 570 420 550 150", 34, DARK_) + line("M250 150 L290 130 M550 150 L510 130", 26, STEEL2) + oval(300, 126, 24, 20, INK) + oval(500, 126, 24, 20, INK) + line("M400 530 L400 640 C400 820 700 840 700 640 L700 600", 34, DARK_) + oval(700, 520, 100, 100, STEEL2) + oval(700, 520, 76, 76, STEEL3) + oval(700, 520, 40, 40, STEEL)
    return on(AQUA, s, 0, 0)


def thermometer():
    s = box(-54, -370, 108, 600, 54, PALE) + oval(0, 280, 96, 96, PALE) + box(-18, -120, 36, 380, 14, RED[0]) + oval(0, 280, 66, 66, RED[0]) + oval(-22, 258, 16, 16, "#F2A298") + "".join(line(f"M54 {-310 + 44 * k} h{-40 if k % 2 == 0 else -26}", 9, DARK_) for k in range(11))
    return on(MINT, at(s, 480, 500, 1.0, 34), 0, 0)


def injection():
    s = box(-80, -160, 160, 340, 16, PALE) + box(-66, -10, 132, 180, 6, "#8CC8EE") + box(-66, -40, 132, 34, 6, DARK_) + box(-18, -300, 36, 270, 4, STEEL2) + box(-90, -330, 180, 40, 16, STEEL2) + box(-120, -176, 240, 34, 14, STEEL2) + "".join(line(f"M70 {20 + 40 * k} h-44", 8, DARK_) for k in range(4)) + fill("M-40 180 L40 180 L20 230 L-20 230 Z", STEEL2) + line("M0 230 L0 370", 12, STEEL2)
    return on(PINK, at(s, 500, 460, 1.02, 40) + at(fill("M0 -30 C22 0 22 26 0 26 C-22 26 -22 0 0 -30 Z", "#5FA9DC"), 226, 800, 1.1), 0, 0)


def drip():
    s = line("M620 120 L620 820 M500 850 H740", 26, STEEL2) + line("M400 140 H640 M400 140 L400 170", 22, STEEL2) + fill("M310 190 C310 170 490 170 490 190 L500 480 C500 510 470 530 400 530 C330 530 300 510 300 480 Z", PALE) + fill("M304 320 L496 320 L500 480 C500 510 470 530 400 530 C330 530 300 510 300 480 Z", "#8CC8EE") + cross(400, 410, 34) + box(380, 526, 40, 90, 14, STEEL) + line("M400 616 C400 760 250 720 200 800", 11, "#5FA9DC") + "".join(line(f"M476 {240 + 44 * k} h-34", 7, DARK_) for k in range(6))
    s += line("M20 880 L180 830", 80, WHEAT[0]) + oval(210, 818, 50, 40, WHEAT[0]) + box(160, 790, 60, 60, 8, PALE)
    return on(LILAC, s, 0, 0)


def tablets():
    s = turn(box(170, 260, 460, 300, 24, STEEL) + box(170, 260, 460, 300, 24, STEEL2, 'fill-opacity=".3"') + "".join(oval(250 + 100 * k, 346 + 130 * j, 40, 40, STEEL3) + oval(250 + 100 * k, 342 + 130 * j, 32, 32, RED[0] if (k, j) != (3, 1) else STEEL2) + oval(240 + 100 * k, 332 + 130 * j, 9, 7, "#F2A298" if (k, j) != (3, 1) else STEEL2) for k in range(4) for j in range(2)), -14, 400, 410)
    for x, y in ((500, 720), (640, 660), (770, 740)):
        s += oval(x, y + 14, 66, 50, STONE[1]) + oval(x, y, 66, 50, PALE) + line(f"M{x - 44} {y} H{x + 44}", 8, STONE[0])
    return on(CREAM, s, 0, 0)


def syrup():
    s = box(330, 130, 180, 100, 16, PALE) + "".join(line(f"M{350 + 28 * k} 140 V220", 6, STONE[0]) for k in range(6)) + fill("M350 230 L490 230 L490 280 C560 300 590 340 590 400 L590 780 C590 804 574 814 556 814 L284 814 C266 814 250 804 250 780 L250 400 C250 340 280 300 350 280 Z", "#8E4A24") + fill("M490 280 C560 300 590 340 590 400 L590 780 C590 804 574 814 556 814 L500 814 C540 700 540 420 490 280 Z", "#6E3819") + box(250, 450, 340, 250, 0, PALE) + cross(420, 540, 54) + line("M310 640 H530", 14, STEEL2)
    s += oval(740, 700, 90, 56, STEEL2) + oval(740, 696, 74, 42, "#C2334A") + line("M820 690 L930 640", 26, STEEL2)
    return on(AQUA, s, 822, 230)


def ointment():
    s = fill("M-320 -130 L150 -80 L150 80 L-320 130 Z", PALE) + fill("M-320 30 L150 20 L150 80 L-320 130 Z", GREEN[0]) + box(-360, -140, 50, 280, 10, STEEL) + fill("M150 -76 L210 -44 L210 44 L150 76 Z", STEEL) + box(206, -44, 40, 88, 8, STEEL2) + cross(-170, -34, 50)
    s += line("M250 0 C300 -10 330 40 300 70 C270 100 330 130 360 100", 40, "#F6E3A1")
    return on(PINK, at(s, 450, 440, 1.02, 22), 0, 0)


def bandage():
    s = fill("M430 640 L860 700 L880 800 L420 780 Z", PALE) + "".join(line(f"M{500 + 60 * k} {660 + 9 * k} L{496 + 62 * k} {774 + 3 * k}", 6, STONE[0]) for k in range(6)) + fill("M210 330 L210 640 C210 820 630 820 630 640 L630 330 Z", "#F3EDE1") + "".join(line(f"M212 {430 + 60 * k} C230 {540 + 60 * k} 610 {540 + 60 * k} 628 {430 + 60 * k}", 6, STONE[0]) for k in range(5)) + oval(420, 330, 210, 110, PALE) + "".join(f'<ellipse cx="420" cy="330" rx="{r}" ry="{r * .52:.0f}" fill="none" stroke="{STONE[0]}" stroke-width="9"/>' for r in (170, 130, 90)) + oval(420, 330, 52, 26, STEEL2)
    return on("#A9D3C2", s, 0, 0)


def plaster():
    s = turn(box(110, 370, 740, 230, 115, "#E9B489") + box(350, 370, 260, 230, 0, "#F6DCC0") + "".join(oval(400 + 54 * i, 424 + 60 * j, 11, 11, "#D9A070") for i in range(4) for j in range(3)) + "".join(oval(180 + 50 * i + d, 440 + 45 * j, 8, 8, "#D9A070") for d in (0, 490) for i in range(3) for j in range(3)), -32, 480, 484)
    return on(AQUA, s, 0, 0)


def cast():
    c, d = BROWN
    s = line("M60 330 L420 380", 160, c) + line("M10 322 L230 354", 210, YELLOW[0], 'style="stroke-linecap:butt"') + line("M250 250 L222 460", 24, YELLOW[1])
    s += line("M400 390 L640 640", 170, PALE) + line("M620 610 L640 760", 150, PALE) + oval(420, 390, 88, 88, PALE) + box(546, 760, 200, 56, 26, STEEL3) + "".join(line(f"M{x} 800 L{x + 8} 866", 40, c) + oval(x + 8, 868, 11, 13, "#D9A47C") for x in (580, 626, 672, 716)) + "".join(line(d_, 9, STONE[0]) for d_ in ("M380 320 L450 460", "M440 340 L380 440", "M470 400 L540 560 M540 440 L470 520", "M560 520 L620 660 M640 540 L560 640", "M560 690 L710 660 M560 650 L710 720"))
    return on(LILAC, s, 0, 0)


def mask():
    s = line("M250 390 C90 330 90 640 260 610 M710 390 C870 330 870 640 700 610", 15, PALE) + fill("M230 360 C340 310 620 310 730 360 L720 600 C640 700 560 730 480 730 C400 730 320 700 240 600 Z", "#7DC4E3") + fill("M230 360 C340 310 620 310 730 360 L728 400 C620 350 340 350 232 400 Z", "#5FA9CC") + "".join(line(f"M{242 + 6 * k} {460 + 70 * k} Q480 {500 + 80 * k} {718 - 6 * k} {460 + 70 * k}", 12, "#5FA9CC") for k in range(3)) + line("M400 360 Q480 346 560 360", 13, STEEL3)
    return on(PINK, s, 0, 0)


def xray():
    s = box(180, 96, 600, 770, 24, "#1F2F47") + box(204, 120, 552, 722, 10, "#2C4466")
    b = "#DCE9F2"
    s += line("M480 220 L480 780", 34, b) + "".join(line(f"M480 {290 + 74 * k} C{480 + j * 90} {250 + 74 * k} {480 + j * (190 - 6 * abs(k - 2))} {270 + 74 * k} {480 + j * (190 - 8 * abs(k - 2))} {370 + 70 * k}", 22, b) for k in range(5) for j in (-1, 1)) + line("M480 230 L300 200 M480 230 L660 200", 26, b) + fill("M370 760 C400 720 460 740 480 770 C500 740 560 720 590 760 C600 800 540 826 480 806 C420 826 360 800 370 760 Z", b) + "".join(box(462, 250 + 44 * k, 36, 10, 2, "#2C4466") for k in range(12))
    return on(MINT, s + box(330, 84, 90, 40, 8, STEEL2) + box(540, 84, 90, 40, 8, STEEL2), 0, 0)


def oxygen_cylinder():
    s = fill("M330 300 C330 200 570 200 570 300 L570 780 C570 806 556 816 540 816 L360 816 C344 816 330 806 330 780 Z", INK) + fill("M330 300 C330 200 570 200 570 300 L570 360 L330 360 Z", PALE) + fill("M520 236 C556 250 570 270 570 300 L570 780 C570 806 556 816 540 816 L510 816 C530 700 540 400 520 236 Z", DARK_, 'fill-opacity=".5"') + box(420, 160, 60, 70, 8, STEEL2) + box(380, 140, 140, 34, 14, STEEL2) + oval(570, 176, 50, 50, STEEL) + oval(570, 176, 34, 34, PALE) + line("M570 176 L590 156", 8, RED[0])
    s += line("M390 160 C180 140 180 460 250 560 C300 640 700 520 760 600", 15, "#8CC8EE") + fill("M700 580 C700 520 860 520 860 600 C860 700 820 760 780 760 C740 760 700 680 700 580 Z", "#8CC8EE") + oval(780, 620, 44, 52, "#DFF1F5")
    return on(CREAM, s, 826, 190)


def first_aid_box():
    s = f'<path d="M370 290 L370 220 Q370 190 400 190 L560 190 Q590 190 590 220 L590 290" fill="none" stroke="{STEEL2}" stroke-width="34"/>' + box(130, 280, 700, 500, 50, RED[0]) + box(130, 280, 700, 120, 50, "#E9796B") + box(130, 350, 700, 60, 0, "#E9796B") + box(130, 400, 700, 14, 0, RED[1]) + oval(480, 560, 150, 150, PALE) + cross(480, 560, 98) + box(250, 380, 70, 56, 10, STEEL) + box(640, 380, 70, 56, 10, STEEL)
    return on(AQUA, s, 800, 350)


TILES = things(
    ("hospital", hospital), ("ambulance", ambulance), ("bed", bed), ("wheelchair", wheelchair), ("stretcher", stretcher), ("crutches", crutches), ("stethoscope", stethoscope), ("thermometer", thermometer),
    ("injection", injection), ("drip", drip), ("tablets", tablets), ("syrup", syrup), ("ointment", ointment), ("bandage", bandage), ("plaster", plaster), ("cast", cast),
    ("mask", mask), ("X-ray", xray), ("oxygen cylinder", oxygen_cylinder), ("first aid box", first_aid_box))

if __name__ == "__main__":
    save("hospital", TILES)
