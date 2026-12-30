#!/usr/bin/env python3
"""Draws the twenty "Tools", one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-tools.py        the grid: python3 ../build-grid-gif.py tools
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Tools"
COLS = 4
STILL = True

STEEL, STEEL2, STEEL3, DARK_ = "#C9D3D9", "#97A3AA", "#E8EDF0", "#33475B"
CREAM, SKY, MINT, PINK = "#F8EBCF", "#D3E7F2", "#D5EBD8", "#F8DDD6"


def on(c, inner, y=770, w=0):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 24, "#000000", 'fill-opacity=".10"') if w else "") + inner


def hammer():
    s = box(-34, -150, 68, 560, 26, WOOD[0]) + box(-34, -150, 24, 560, 12, "#E2B27C") + box(-40, 210, 80, 200, 30, RED[0]) + box(-40, 210, 26, 200, 12, "#E9796B")
    s += fill("M-60 -300 L110 -300 L110 -170 L-60 -170 C-130 -170 -170 -200 -230 -160 C-210 -260 -140 -300 -60 -300 Z", STEEL2) + fill("M-60 -300 L110 -300 L110 -258 L-90 -258 C-140 -250 -190 -220 -230 -160 C-210 -260 -140 -300 -60 -300 Z", STEEL) + box(110, -316, 60, 162, 14, "#7D8B95") + box(-52, -180, 104, 36, 10, STEEL2)
    return on(CREAM, at(s, 470, 440, .98, 35))


def nail():
    s = box(-22, -240, 44, 470, 0, STEEL2) + box(-22, -240, 16, 470, 0, STEEL3) + fill("M-22 230 L22 230 L0 330 Z", "#7D8B95") + oval(0, -250, 96, 26, "#7D8B95") + oval(0, -262, 96, 26, STEEL)
    return on(SKY, at(s, 480, 450, 1.05, 28))


def screwdriver():
    s = box(-60, 60, 120, 320, 46, RED[0]) + "".join(box(x, 90, 14, 250, 7, RED[1]) for x in (-34, -7, 20)) + box(-44, 20, 88, 60, 14, YELLOW[0])
    s += box(-20, -320, 40, 350, 6, STEEL2) + box(-20, -320, 14, 350, 6, STEEL3) + fill("M-20 -316 L20 -316 L34 -380 L-34 -380 Z", STEEL2)
    return on(MINT, at(s, 480, 484, 1.0, 45))


def screw():
    s = fill("M-24 -200 L24 -200 L18 220 L0 330 L-18 220 Z", STEEL2) + fill("M-110 -290 Q0 -340 110 -290 L104 -270 L30 -190 L-30 -190 L-104 -270 Z", STEEL) + line("M-50 -304 L50 -304", 20, DARK_)
    for k in range(9):
        w = 54 - 3.6 * k
        s += line(f"M{-w:.0f} {-120 + 46 * k} L{w:.0f} {-146 + 46 * k}", 18, "#7D8B95") + line(f"M{-w:.0f} {-126 + 46 * k} L{w:.0f} {-152 + 46 * k}", 8, STEEL3)
    return on(PINK, at(s, 480, 470, 1.05, 28))


def spanner():
    s = box(-44, -220, 88, 440, 0, STEEL2) + box(-16, -200, 32, 400, 16, STEEL)
    s += fill("M-120 -290 C-130 -350 -90 -390 -60 -400 L-60 -300 L0 -266 L60 -300 L60 -400 C90 -390 130 -350 120 -290 C110 -230 60 -200 0 -200 C-60 -200 -110 -230 -120 -290 Z", STEEL2)
    s += oval(0, 270, 100, 100, STEEL2) + poly([(56 * math.cos(math.radians(60 * k)), 270 + 56 * math.sin(math.radians(60 * k))) for k in range(6)], CREAM)
    return on(CREAM, at(s, 480, 510, .98, 45))


def pliers():
    s = ""
    for k in (-1, 1):
        s += line(f"M{k * 26} 40 C{k * 120} 120 {k * 130} 240 {k * 90} 390", 62, NAVY[0] if k < 0 else "#5B8DBD")
    for k in (-1, 1):
        s += fill(f"M{k * 6} -330 L{k * 50} -310 C{k * 90} -200 {k * 100} -100 {k * 70} -20 L{-k * 50} 80 L{-k * 80} 20 C{-k * 30} -30 {k * 8} -80 {k * 6} -160 Z", STEEL2 if k < 0 else STEEL)
    s += "".join(line(f"M{-14} {y} L14 {y}", 6, DARK_) for y in range(-310, -170, 24)) + oval(0, -10, 44, 44, "#7D8B95") + oval(0, -10, 18, 18, DARK_)
    return on(SKY, at(s, 480, 460, .95, 35))


def saw():
    s = fill("M-400 -40 L130 -110 L150 90 L-400 30 Z", STEEL) + fill("M-400 30 " + " ".join(f"L{-400 + 25 * k + 12:.0f} {30 + 2.7 * k + 34:.0f} L{-400 + 25 * k + 25:.0f} {30 + 2.7 * (k + 1):.0f}" for k in range(22)) + " L150 60 L-400 0 Z", STEEL2)
    s += fill("M120 -130 C200 -170 330 -160 370 -110 C400 -40 400 60 360 130 C320 160 220 140 180 110 L120 100 Z", WOOD[1]) + fill("M210 -80 C260 -100 310 -90 320 -60 C336 0 330 40 310 80 C280 90 230 70 214 50 Z", MINT) + oval(160, -80, 12, 12, YELLOW[0]) + oval(166, 60, 12, 12, YELLOW[0])
    return on(MINT, at(s, 480, 470, 1.0, -18))


def drill():
    s = box(-210, -150, 380, 170, 40, YELLOW[0]) + box(-210, -150, 380, 50, 25, "#F8CE6A") + fill("M-190 0 L-40 0 L-70 300 L-210 300 Z", YELLOW[1]) + box(-250, 280, 230, 90, 18, DARK_) + line("M-30 20 L-10 80", 30, RED[0])
    s += fill("M170 -140 L250 -110 L250 -20 L170 10 Z", DARK_) + box(250, -92, 60, 56, 8, STEEL2) + box(300, -76, 170, 24, 4, STEEL2) + "".join(line(f"M{316 + 30 * k} -54 l20 -20", 9, DARK_) for k in range(5)) + fill("M470 -76 L496 -64 L470 -52 Z", STEEL2)
    s += "".join(line(f"M{-180 + 30 * k} -80 v60", 12, YELLOW[1]) for k in range(4))
    return on(PINK, at(s, 390, 420, .96))


def axe():
    s = fill("M-30 -330 L30 -330 L40 400 Q0 420 -30 400 Z", WOOD[0]) + fill("M-30 -330 L-8 -330 L0 408 L-30 400 Z", "#E2B27C")
    s += fill("M-50 -290 L70 -290 C130 -300 180 -350 220 -370 C270 -260 270 -140 220 -40 C180 -70 130 -110 70 -130 L-50 -130 Z", RED[0]) + fill("M220 -370 C270 -260 270 -140 220 -40 L176 -72 C210 -150 210 -260 176 -336 Z", STEEL3)
    return on(CREAM, at(s, 400, 480, .95, 18))


def chisel():
    s = box(-52, 60, 104, 300, 40, WOOD[0]) + box(-52, 60, 34, 300, 17, "#E2B27C") + box(-60, 330, 120, 40, 14, STEEL2) + box(-40, 10, 80, 60, 10, YELLOW[1]) + fill("M-34 20 L34 20 L52 -80 L52 -340 L-52 -340 L-52 -80 Z", STEEL) + fill("M-52 -300 L52 -300 L52 -380 L-52 -340 Z", STEEL2) + box(-52, -300, 24, 220, 0, STEEL3)
    return on(SKY, at(s, 480, 484, 1.0, 45))


def tape_measure():
    s = line("M560 690 L910 690", 62, YELLOW[0], 'style="stroke-linecap:butt"') + "".join(line(f"M{590 + 34 * k} 660 v{40 if k % 3 == 0 else 24}", 8, INK) for k in range(10)) + box(896, 648, 24, 100, 6, STEEL2)
    s += box(120, 210, 480, 512, 90, RED[0]) + oval(350, 460, 170, 170, DARK_) + oval(350, 460, 130, 130, YELLOW[0]) + ring(350, 460, 88, 10, YELLOW[1]) + oval(350, 460, 36, 36, DARK_) + box(400, 180, 110, 50, 16, DARK_)
    return on(MINT, s)


def scissors():
    s = ""
    for k in (-1, 1):
        s += fill(f"M{k * -10} 40 L{k * 60} -10 L{k * 130} -380 C{k * 60} -340 {k * 10} -200 {k * -40} 0 Z", STEEL if k > 0 else STEEL2)
        s += line(f"M{k * -20} 20 L{k * -90} 150", 46, ORANGE[0] if k > 0 else ORANGE[1]) + f'<ellipse cx="{k * -130}" cy="250" rx="86" ry="116" fill="none" stroke="{ORANGE[0] if k > 0 else ORANGE[1]}" stroke-width="46" transform="rotate({k * 18} {k * -130} 250)"/>'
    return on(PINK, at(s + oval(0, 0, 22, 22, DARK_), 480, 500, .92))


def ladder():
    s = "".join(line(f"M330 {190 + 100 * k} L630 {190 + 100 * k}", 34, WOOD[0]) for k in range(7)) + line("M330 110 L330 860 M630 110 L630 860", 44, WOOD[1])
    return on(SKY, turn(s, 10, 480, 484))


def torch():
    s = fill("M200 -130 L420 -260 L420 260 L200 130 Z", "#FBF0B4") + box(-330, -70, 360, 140, 40, DARK_) + "".join(box(-300 + 40 * k, -70, 14, 140, 0, "#4A6078") for k in range(6)) + fill("M20 -70 L110 -130 L190 -130 L190 130 L110 130 L20 70 Z", RED[0]) + box(180, -140, 40, 280, 14, STEEL) + box(-90, -96, 80, 34, 14, YELLOW[0])
    return on(CREAM, at(s, 440, 500, .95, -24))


def paintbrush():
    s = fill("M-40 60 C-60 160 -30 260 -26 380 Q0 420 26 380 C30 260 60 160 40 60 Z", RED[0]) + oval(0, 350, 12, 14, CREAM) + box(-110, -60, 220, 130, 12, STEEL2) + box(-110, -30, 220, 14, 0, STEEL3) + box(-110, 20, 220, 14, 0, STEEL3)
    s += fill("M-108 -60 L108 -60 L120 -230 L-120 -230 Z", WOOD[0]) + fill("M-120 -190 L120 -190 C130 -280 100 -340 60 -350 C20 -390 -40 -350 -80 -360 C-110 -330 -130 -260 -120 -190 Z", NAVY[0]) + line("M-60 -330 L-66 -200 M0 -350 L0 -200 M60 -330 L66 -200", 8, "#5B8DBD")
    return on(MINT, at(s, 480, 484, .98, 35))


def paint_roller():
    s = box(170, 160, 520, 180, 40, GREEN[0]) + box(170, 160, 520, 50, 25, "#7DBB88") + box(150, 180, 30, 140, 10, DARK_) + box(680, 180, 30, 140, 10, DARK_)
    s += line("M700 250 L790 250 L790 440 L480 440 L480 560", 24, STEEL2) + box(436, 550, 88, 290, 34, RED[0]) + box(436, 550, 28, 290, 14, "#E9796B")
    return on(PINK, s)


def spade():
    s = line("M0 -330 L0 60", 40, WOOD[0]) + line("M-90 -350 L90 -350", 46, WOOD[1]) + line("M-86 -350 L-20 -270 M86 -350 L20 -270", 26, WOOD[1])
    s += fill("M-120 40 L120 40 L120 220 C120 310 50 380 0 400 C-50 380 -120 310 -120 220 Z", STEEL2) + fill("M-120 40 L-40 40 L-20 390 C-70 370 -120 300 -120 220 Z", STEEL) + box(-34, 0, 68, 120, 14, "#7D8B95")
    return on(CREAM, at(s, 480, 470, .98, 20))


def rake():
    s = line("M0 -380 L0 200", 34, WOOD[0]) + box(-24, 150, 48, 90, 10, STEEL2) + box(-210, 220, 420, 46, 16, GREEN[1]) + "".join(line(f"M{-190 + 63.3 * k:.0f} 250 L{-190 + 63.3 * k:.0f} 360", 24, GREEN[1]) for k in range(7))
    return on(SKY, at(s, 480, 484, 1.0, 18))


def sickle():
    s = fill("M40 60 C190 40 270 -80 230 -200 C190 -320 30 -380 -150 -320 C0 -330 120 -270 140 -170 C156 -70 90 0 -10 20 Z", STEEL2) + fill("M140 -170 C156 -70 90 0 -10 20 L-6 2 C70 -20 116 -80 104 -166 C84 -260 -30 -320 -150 -320 C0 -330 120 -270 140 -170 Z", STEEL3)
    s += turn(box(-38, 0, 76, 330, 34, WOOD[1]) + box(-38, 0, 26, 330, 13, WOOD[0]) + box(-42, -10, 84, 44, 10, YELLOW[1]), 14, 0, 40)
    return on(MINT, at(s, 440, 510, 1.05))


def wheelbarrow():
    s = line("M760 470 L880 440 M330 690 L760 470", 30, WOOD[1]) + line("M600 600 L680 770", 28, DARK_) + fill("M190 330 L760 330 L640 600 L330 600 Z", GREEN[0]) + fill("M640 330 L760 330 L640 600 L560 600 Z", GREEN[1]) + box(170, 306, 610, 44, 20, GREEN[1]) + fill("M250 310 Q360 190 470 230 Q600 200 700 310 Z", "#96632F")
    s += oval(290, 700, 96, 96, INK) + oval(290, 700, 60, 60, STEEL) + oval(290, 700, 18, 18, DARK_) + line("M290 700 L420 600", 24, DARK_) + line("M850 448 L900 436", 40, RED[0])
    return on(PINK, s, 800, 340)


TILES = things(
    ("hammer", hammer), ("nail", nail), ("screwdriver", screwdriver), ("screw", screw), ("spanner", spanner), ("pliers", pliers), ("saw", saw), ("drill", drill),
    ("axe", axe), ("chisel", chisel), ("tape measure", tape_measure), ("scissors", scissors), ("ladder", ladder), ("torch", torch), ("paintbrush", paintbrush), ("paint roller", paint_roller),
    ("spade", spade), ("rake", rake), ("sickle", sickle), ("wheelbarrow", wheelbarrow))

if __name__ == "__main__":
    save("tools", TILES)
