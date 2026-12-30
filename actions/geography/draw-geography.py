#!/usr/bin/env python3
"""Draws the twenty "Geography" words, one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-geography.py        the grid: python3 ../build-grid-gif.py geography
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Geography"
COLS = 4
STILL = True

SKY, SEA, SEA2, LAND, LAND2, LAND3 = "#CDE9F1", "#5FB0D9", "#3F8FC0", "#A9D08A", "#86B768", "#6A9C50"
ROCK, ROCK2, ROCK3, SAND, SAND2, EARTH, EARTH2 = "#8E9AA8", "#6E7B8A", "#B4BEC8", "#F3D9A0", "#E0BD78", "#B9834C", "#96632F"


def sky(c=SKY):
    return box(0, 0, 960, 960, 0, c)


def land(y, c=LAND):
    return box(0, y, 960, 960 - y, 0, c)


def leafy(x, y, z=1.0):
    return at(box(-12, -60, 24, 70, 0, WOOD[1]) + oval(0, -110, 62, 70, GREEN[1]) + oval(-12, -124, 46, 50, GREEN[0]), x, y, z)


def pine(x, y, z=1.0):
    return at(box(-12, -30, 24, 40, 0, WOOD[1]) + "".join(fill(f"M{-90 + 18 * k} {-20 - 62 * k} L0 {-140 - 62 * k} L{90 - 18 * k} {-20 - 62 * k} Z", GREEN[k % 2]) for k in range(3)), x, y, z)


def palm(x, y, z=1.0, flip_=1):
    s = line("M0 0 Q30 -160 10 -300", 30, WOOD[1])
    s += "".join(line(f"M10 -300 Q{10 + 90 * math.cos(math.radians(a)):.0f} {-300 - 90 * math.sin(math.radians(a)) - 40:.0f} {10 + 170 * math.cos(math.radians(a)):.0f} {-300 - 110 * math.sin(math.radians(a)) + 40:.0f}", 32, GREEN[k % 2]) for k, a in enumerate((190, 150, 100, 55, 20, -12)))
    return group(s + oval(-4, -278, 16, 16, EARTH2) + oval(28, -276, 16, 16, EARTH2), f"translate({x} {y}) scale({z * flip_} {z})")


def small_house(x, y, z=1.0, wall="#F3C98B", roof=RED[1]):
    return at(box(-70, -90, 140, 90, 0, wall) + fill("M-92 -84 L0 -160 L92 -84 Z", roof) + box(-20, -58, 40, 58, 3, WOOD[1]), x, y, z)


def mountain():
    s = sky() + fill("M-40 800 L250 330 L420 600 L560 800 Z", ROCK3) + fill("M200 800 L560 170 L960 800 Z", ROCK) + fill("M560 170 L960 800 L640 800 L590 560 L640 420 Z", ROCK2)
    return s + fill("M560 170 L672 346 L622 330 L588 392 L548 338 L506 384 L462 342 Z", PALE) + land(780) + pine(150, 830, .9) + pine(840, 840, .8)


def hill():
    return sky() + land(760, LAND2) + fill("M60 780 C200 780 290 420 490 420 C690 420 770 780 910 780 Z", LAND) + fill("M490 420 C690 420 770 780 910 780 L640 780 C640 620 590 470 490 420 Z", LAND2) + leafy(490, 440, 1.0) + box(0, 776, 960, 190, 0, LAND2)


def valley():
    s = sky() + oval(480, 330, 80, 80, YELLOW[0]) + fill("M-20 300 C160 330 330 560 500 800 L-20 960 Z", LAND2) + fill("M980 260 C800 320 640 540 470 800 L980 960 Z", LAND3)
    s += fill("M480 560 C520 620 420 660 470 730 C520 800 420 860 440 970 L640 970 C640 860 560 800 560 730 C560 680 500 620 500 560 Z", SEA)
    return s + fill("M-20 780 C160 760 330 760 440 970 L-20 970 Z", LAND) + fill("M980 780 C800 760 700 800 620 970 L980 970 Z", LAND) + pine(150, 640, .55) + pine(250, 700, .5) + pine(800, 620, .55) + pine(710, 700, .5)


def volcano():
    s = sky("#F6DDC8") + "".join(oval(x, y, q, q * .85, "#8D8783") for x, y, q in ((480, 200, 90), (390, 160, 70), (570, 150, 80), (480, 120, 80)))
    s += "".join(line(f"M480 340 Q{480 + dx * .5:.0f} {y - 60} {480 + dx} {y}", 16, ORANGE[0]) for dx, y in ((-190, 330), (190, 320), (-110, 250), (110, 240)))
    s += fill("M60 820 C250 740 340 480 390 330 L570 330 C620 480 710 740 900 820 Z", EARTH2) + fill("M570 330 C620 480 710 740 900 820 L600 820 C600 640 560 460 500 330 Z", "#7A4F28")
    s += oval(480, 330, 90, 24, RED[1]) + fill("M400 336 C420 420 380 470 420 560 C440 600 470 560 460 500 C450 440 490 420 500 480 C510 560 520 700 560 700 C600 700 570 600 560 520 C550 440 560 380 562 336 Z", RED[0])
    return s + line("M440 350 C450 420 420 470 436 530 M530 350 C530 430 540 560 556 650", 16, YELLOW[0]) + land(800, "#9C8B6A")


def cliff():
    s = sky() + box(0, 640, 960, 320, 0, SEA) + line("M480 700 h120 M700 760 h150 M560 840 h130", 12, PALE)
    s += fill("M-10 330 L470 330 L500 380 L470 470 L500 560 L460 680 L490 780 L450 970 L-10 970 Z", EARTH) + fill("M330 330 L470 330 L500 380 L470 470 L500 560 L460 680 L490 780 L450 970 L360 970 L390 760 L350 600 L400 470 Z", EARTH2)
    s += line("M30 470 L310 470 M60 600 L300 600 M20 740 L320 740", 14, "#A8743F") + box(-10, 290, 494, 50, 18, LAND2)
    return s + line("M440 800 Q500 760 540 800 Q580 840 620 800", 16, PALE) + leafy(140, 300, .8)


def cave():
    s = sky() + fill("M40 820 C60 520 160 300 380 240 C600 190 820 330 920 820 Z", ROCK) + fill("M640 250 C800 330 880 540 920 820 L740 820 C760 560 720 360 640 250 Z", ROCK2)
    s += fill("M270 820 C260 600 340 470 480 470 C620 470 700 600 690 820 Z", "#2E3644") + fill("M330 820 C330 640 390 540 480 530 C570 540 630 640 630 820 Z", "#1D232E")
    s += fill("M350 548 L374 620 L396 520 Z M440 478 L464 580 L488 474 Z M560 500 L574 580 L604 530 Z", ROCK2) + land(806)
    return s + fill("M170 420 l60 -20 l20 40 l-60 24 Z M150 640 l56 -14 l14 44 l-60 14 Z", ROCK3) + oval(250, 826, 50, 26, ROCK2) + oval(740, 830, 60, 30, ROCK3)


def desert():
    s = sky("#FCE7C2") + oval(730, 240, 80, 80, ORANGE[0]) + fill("M-10 560 C200 430 380 440 560 560 C700 640 840 600 970 540 L970 970 L-10 970 Z", SAND2) + fill("M-10 760 C240 600 460 620 640 720 C780 790 880 760 970 730 L970 970 L-10 970 Z", SAND)
    s += line("M120 850 Q260 800 400 850 M480 880 Q600 840 720 880", 10, SAND2)
    return s + line("M330 700 L330 400 M330 600 L240 600 L240 500 M330 560 L420 560 L420 450", 62, GREEN[1]) + line("M318 690 L318 410 M228 590 L228 510 M410 550 L410 460", 10, GREEN[0])


def oasis():
    s = sky("#FCE7C2") + fill("M-10 520 C200 400 420 480 600 520 C760 560 860 500 970 470 L970 970 L-10 970 Z", SAND2) + fill("M-10 640 C240 560 700 560 970 640 L970 970 L-10 970 Z", SAND)
    s += oval(480, 740, 330, 100, LAND2) + oval(480, 750, 280, 74, SEA) + line("M330 740 h110 M520 776 h130", 11, PALE) + palm(230, 730, 1.15) + palm(730, 720, 1.3, -1) + palm(330, 690, .8, -1)
    return s


def forest():
    s = sky("#DDEFD8") + land(700, LAND2)
    s += "".join(pine(x, 690, 1.1) for x in (60, 200, 340, 480, 620, 760, 900)) + "".join(leafy(x, 780, 1.9) for x in (130, 330, 560, 790)) + "".join(pine(x, 860, 1.3) for x in (30, 240, 450, 680, 900))
    return s


def field():
    s = sky() + oval(200, 230, 70, 70, YELLOW[0]) + land(420, YELLOW[0])
    for k in range(-7, 8):
        s += fill(f"M{480 + 34 * k} 420 L{480 + 34 * k + 17} 420 L{480 + 190 * k + 95} 970 L{480 + 190 * k} 970 Z", GREEN[0])
    s += box(0, 400, 960, 30, 0, LAND3) + "".join(leafy(x, 420, .7) for x in (640, 730, 850))
    return s


def river():
    s = sky() + fill("M-10 420 L160 260 L330 420 Z M280 420 L500 210 L720 420 Z M640 420 L820 270 L980 420 Z", ROCK3) + land(410, LAND)
    s += fill("M470 412 C540 460 700 500 640 570 C560 640 220 620 180 740 C160 830 260 900 300 970 L760 970 C700 880 460 830 500 760 C560 680 860 660 850 560 C840 480 600 460 510 412 Z", SEA)
    s += line("M560 540 h90 M330 690 h120 M330 800 h110 M470 900 h130", 11, PALE)
    return s + pine(130, 620, .7) + pine(280, 540, .5) + pine(850, 830, .9) + pine(720, 850, .7)


def waterfall():
    s = sky() + fill("M-10 230 L340 230 L340 780 L-10 780 Z", ROCK2) + fill("M620 230 L970 230 L970 780 L620 780 Z", ROCK2) + box(-10, 190, 354, 60, 20, LAND2) + box(616, 190, 354, 60, 20, LAND2)
    s += fill("M60 300 h90 v70 h-90 Z M200 440 h110 v80 h-110 Z M30 560 h120 v70 h-120 Z M680 330 h110 v80 h-110 Z M820 500 h100 v80 h-100 Z M660 600 h120 v70 h-120 Z", ROCK)
    s += fill("M330 214 Q480 190 630 214 L630 800 L330 800 Z", SEA) + line("M390 240 L390 760 M450 230 L450 700 M510 230 L510 780 M570 240 L570 720", 16, "#BFE3F5")
    s += box(-10, 770, 980, 200, 0, SEA2) + "".join(oval(x, y, q, q * .7, PALE) for x, y, q in ((330, 790, 60), (420, 806, 70), (520, 800, 76), (620, 792, 60), (470, 770, 50)))
    return s + line("M120 850 h120 M720 850 h130", 12, "#BFE3F5")


def lake():
    s = sky() + fill("M-10 460 L180 250 L360 460 Z M300 460 L560 180 L800 460 Z M720 460 L880 300 L980 460 Z", ROCK) + fill("M560 180 L640 274 L590 262 L552 302 L520 262 L482 266 Z", PALE) + land(450, LAND)
    s += oval(480, 690, 420, 170, LAND3) + oval(480, 680, 400, 156, SEA) + line("M240 640 h130 M560 620 h150 M380 740 h170 M660 730 h90", 12, PALE)
    return s + pine(110, 560, .8) + pine(200, 520, .6) + pine(860, 540, .8)


def canal():
    s = sky() + land(430, LAND) + fill("M440 430 L520 430 L800 970 L160 970 Z", SEA) + fill("M400 430 L440 430 L160 970 L20 970 Z M520 430 L560 430 L940 970 L800 970 Z", ROCK3)
    s += line("M470 560 h60 M410 680 h110 M480 800 h150", 11, PALE) + "".join(leafy(480 + k * x, y, z) for k in (-1, 1) for x, y, z in ((150, 470, .6), (260, 580, .95)))
    return s + fill("M330 520 L630 520 L630 490 Q480 410 330 490 Z", EARTH) + fill("M400 522 Q480 452 560 522 Z", SEA2)


def dam():
    s = sky() + fill("M-10 560 L-10 240 L230 330 L300 560 Z M970 560 L970 220 L740 330 L670 560 Z", LAND3) + box(200, 330, 560, 110, 0, SEA)
    s += fill("M150 380 Q480 470 810 380 L760 800 Q480 850 200 800 Z", ROCK3) + fill("M140 356 Q480 446 820 356 L820 400 Q480 490 140 400 Z", ROCK)
    s += "".join(fill(f"M{x} 520 L{x + 70} 520 L{x + 90} 830 L{x - 20} 830 Z", "#D6EEF9") + box(x - 6, 488, 82, 44, 6, ROCK2) for x in (270, 445, 620))
    s += box(0, 800, 960, 170, 0, SEA2) + "".join(oval(x, 812, 80, 34, PALE) for x in (300, 480, 660)) + fill("M-10 560 L230 520 L200 820 L-10 860 Z M970 560 L730 520 L760 820 L970 860 Z", LAND2)
    return s


def sea():
    s = sky() + box(0, 380, 960, 590, 0, SEA) + waves(500, "#4F9FCF", .2, 22, 240) + waves(620, SEA2, .7, 26, 280) + waves(750, "#327CAB", .4, 28, 320)
    s += line("M120 460 h120 M560 440 h160 M300 580 h110 M680 700 h130 M150 840 h160 M560 850 h140", 12, "#BFE3F5")
    return s + "".join(line(f"M{x - 40} {y - 14} Q{x - 16} {y - 30} {x} {y} Q{x + 16} {y - 30} {x + 40} {y - 14}", 11, INK) for x, y in ((280, 250), (400, 200), (660, 260)))


def beach():
    s = sky() + box(0, 360, 960, 260, 0, SEA) + line("M160 440 h140 M560 420 h170", 12, PALE) + fill("M-10 620 Q200 540 440 590 T970 540 L970 970 L-10 970 Z", PALE) + fill("M-10 650 Q200 570 440 620 T970 574 L970 970 L-10 970 Z", SAND)
    s += line("M560 800 L500 360", 18, WOOD[1]) + fill("M290 420 C320 250 640 210 740 370 Q690 350 640 390 Q590 350 520 396 Q460 366 400 410 Q350 384 290 420 Z", RED[0]) + fill("M400 410 C410 310 450 270 494 264 C500 300 510 350 520 396 Q460 366 400 410 Z M640 390 C620 320 570 270 494 264 C560 250 640 260 740 370 Q690 350 640 390 Z", PALE)
    s += fill("M250 820 L330 700 L410 820 Z", SAND2) + oval(330, 822, 90, 14, SAND2) + fill("M700 800 l100 0 l-12 80 l-76 0 Z", YELLOW[0]) + line("M704 800 Q750 730 796 800", 9, YELLOW[1])
    return s


def island():
    s = sky() + box(0, 440, 960, 530, 0, SEA) + oval(480, 690, 340, 96, "#8FD0E8") + fill("M200 690 C260 600 380 570 490 570 C610 570 720 610 770 690 C700 740 280 740 200 690 Z", SAND) + fill("M290 640 C360 580 430 560 500 562 C580 566 650 590 690 640 C600 670 390 670 290 640 Z", LAND2)
    s += palm(430, 640, 1.2) + palm(560, 636, .95, -1)
    return s + line("M80 540 h120 M740 530 h130 M100 830 h150 M640 840 h160 M400 820 h90", 12, PALE)


def iceberg():
    s = sky("#DCEAF3") + box(0, 460, 960, 510, 0, SEA2) + fill("M260 480 L330 260 L430 310 L520 150 L640 300 L710 480 Z", PALE) + fill("M520 150 L640 300 L710 480 L560 480 L570 330 Z", "#C3DFEE")
    s += fill("M200 480 L770 480 L800 610 L700 760 L540 880 L400 820 L250 700 Z", "#8CC4E0") + fill("M560 480 L770 480 L800 610 L700 760 L540 880 L580 660 Z", "#74B2D4")
    return s + line("M-10 480 Q80 460 170 480 T350 480 T530 480 T710 480 T970 480", 16, "#D6EEF9")


def village():
    s = sky() + fill("M-10 540 Q240 420 500 520 T970 470 L970 970 L-10 970 Z", LAND) + fill("M430 520 C520 640 330 700 420 970 L620 970 C500 720 640 640 500 520 Z", SAND)
    for x, y, z, w, r in ((180, 560, 1.0, "#F3C98B", RED[1]), (690, 540, 1.0, PALE, EARTH2), (320, 680, 1.25, PALE, RED[1]), (790, 700, 1.35, "#F3C98B", EARTH2), (170, 840, 1.6, "#EFB98A", EARTH2), (690, 880, 1.6, PALE, RED[1])):
        s += small_house(x, y, z, w, r)
    return s + leafy(540, 560, .8) + leafy(60, 660, .9) + leafy(900, 860, 1.0) + leafy(440, 520, .5)


TILES = things(
    ("mountain", mountain), ("hill", hill), ("valley", valley), ("volcano", volcano), ("cliff", cliff), ("cave", cave), ("desert", desert), ("oasis", oasis),
    ("forest", forest), ("field", field), ("river", river), ("waterfall", waterfall), ("lake", lake), ("canal", canal), ("dam", dam), ("sea", sea),
    ("beach", beach), ("island", island), ("iceberg", iceberg), ("village", village))

if __name__ == "__main__":
    save("geography", TILES)
