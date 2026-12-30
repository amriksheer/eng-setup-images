#!/usr/bin/env python3
"""Draws the twenty "Winter" words, one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-winter.py        the grid: python3 ../build-grid-gif.py winter
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Winter"
COLS = 4
STILL = True

ICE, FROST, LILAC, CREAM, PINK = "#CFE3F1", "#DDEBF4", "#E1DDF1", "#F9EBD0", "#F8DDD8"
STEEL, STEEL2 = "#C9D3D9", "#97A3AA"


def on(c, inner, y=800, w=230):
    return box(0, 0, 960, 960, 0, c) + (oval(480, y, w, 26, "#000000", 'fill-opacity=".10"') if w else "") + inner


def ribs(x0, x1, y0, y1, c, gap=26, w=8):
    return "".join(line(f"M{x} {y0} L{x} {y1}", w, c) for x in range(x0, x1 + 1, gap))


def sweater():
    s = fill("M330 200 L400 170 Q480 230 560 170 L630 200 C760 240 830 420 870 640 L760 690 L690 480 L690 790 L270 790 L270 480 L200 690 L90 640 C130 420 200 240 330 200 Z", RED[0])
    s += box(262, 750, 436, 60, 14, RED[1]) + ribs(290, 680, 756, 804, "#C8452F") + line("M400 170 Q480 250 560 170", 34, RED[1]) + turn(box(90, 620, 120, 50, 14, RED[1]), 22, 150, 645) + turn(box(750, 620, 120, 50, 14, RED[1]), -22, 810, 645)
    for k in range(6):
        x = 306 + 70 * k
        s += fill(f"M{x - 28} 470 L{x} 430 L{x + 28} 470 L{x} 510 Z", PALE) + fill(f"M{x - 12} 470 L{x} 452 L{x + 12} 470 L{x} 488 Z", NAVY[0])
    return on(ICE, s + line("M274 400 L686 400 M274 540 L686 540", 14, PALE), 822, 220)


def coat():
    s = fill("M340 180 L620 180 C740 210 800 340 830 640 L730 670 L690 440 L720 850 L240 850 L270 440 L230 670 L130 640 C160 340 220 210 340 180 Z", NAVY[0]) + line("M480 300 L480 850", 10, NAVY[1]) + fill("M340 180 L480 300 L420 400 L310 240 Z M620 180 L480 300 L540 400 L650 240 Z", NAVY[1]) + "".join(oval(x, y, 17, 17, YELLOW[0]) for x in (430, 530) for y in (480, 590, 700)) + box(300, 640, 90, 20, 8, NAVY[1]) + box(570, 640, 90, 20, 8, NAVY[1])
    return on(CREAM, s + fill("M400 180 Q480 130 560 180 L480 300 Z", "#2B3C52"), 0, 0)


def shawl():
    s = fill("M480 170 L890 330 C880 560 700 760 480 850 C260 760 80 560 70 330 Z", PURPLE[0]) + fill("M480 250 L800 372 C780 540 640 690 480 760 C320 690 180 540 160 372 Z", "none", f'stroke="{YELLOW[0]}" stroke-width="16"')
    s += "".join(at(fill("M0 -50 C40 -20 40 20 0 50 C-60 40 -60 -30 0 -50 C-30 -60 -10 -80 10 -70 Z", YELLOW[0]), x, y, .9, 0) for x, y in ((480, 420), (330, 450), (630, 450), (400, 580), (560, 580))) + "".join(line(f"M{x:.0f} {y:.0f} l{(x - 480) * .05:.0f} 44", 9, YELLOW[0]) for x, y in ((90 + 39 * k, 440 + 370 * math.sin(math.pi * k / 20) ** .8) for k in range(1, 20)))
    return on(LILAC, s + fill("M480 170 L600 217 L480 250 L360 217 Z", PURPLE[1]), 0, 0)


def scarf():
    s = fill("M250 330 C250 200 710 200 710 330 C710 470 250 470 250 330 Z", GREEN[1]) + fill("M320 320 C330 260 630 260 640 320 C630 380 330 380 320 320 Z", ICE) + fill("M240 330 C260 440 420 480 560 450 C660 430 720 390 720 330 C730 470 640 550 480 550 C320 550 230 460 240 330 Z", GREEN[0])
    s += fill("M520 480 L660 440 L720 780 L570 800 Z", GREEN[0]) + "".join(fill(f"M{534 + 14 * k} {560 + 80 * k} L{672 + 14 * k} {534 + 80 * k} L{679 + 14 * k} {574 + 80 * k} L{541 + 14 * k} {600 + 80 * k} Z", YELLOW[0]) for k in range(3)) + "".join(line(f"M{582 + 28 * k} {796 - 4 * k} l6 56", 13, GREEN[1]) for k in range(6)) + "".join(line(f"M{270 + 54 * k} {392 + (26 if 1 < k < 6 else 0)} l-14 90", 13, YELLOW[0]) for k in range(1, 5))
    return on(ICE, s, 0, 0)


def gloves():
    g = fill("M-90 280 L-90 60 L-110 -160 C-112 -210 -60 -214 -56 -166 L-40 -40 L-40 -240 C-40 -290 14 -290 16 -240 L20 -40 L38 -220 C44 -266 94 -258 90 -212 L80 -30 L110 -140 C124 -184 168 -168 158 -124 L120 80 L110 280 Z", NAVY[0]) + line("M-84 90 C-140 60 -150 0 -190 -50", 66, NAVY[0]) + box(-108, 250, 236, 90, 22, RED[0]) + "".join(line(f"M{x} 262 V328", 8, RED[1]) for x in range(-84, 120, 28)) + line("M-30 20 L-26 150 M20 20 L20 150 M70 20 L66 150", 9, "#5B8DBD")
    return on(CREAM, at(g, 300, 470, .95, -12) + group(at(g, 0, 0, .95, -12), "translate(680 520) scale(-1 1)"), 0, 0)


def woolly_hat():
    s = fill("M210 640 C200 330 340 230 480 230 C620 230 760 330 750 640 Z", RED[0]) + "".join(line(f"M{480 + 56 * k} {238 + 8 * k * k} Q{480 + 100 * k} 400 {480 + 104 * k} 620", 10, RED[1]) for k in (-2, -1, 0, 1, 2)) + box(170, 600, 620, 150, 50, PALE) + ribs(210, 760, 620, 730, STONE[0], 38, 12) + oval(480, 200, 90, 84, PALE) + "".join(oval(480 + 70 * math.cos(a), 200 + 66 * math.sin(a), 30, 28, STONE[0] if k % 2 else PALE) for k, a in enumerate(2 * math.pi * j / 9 for j in range(9)))
    return on(ICE, s, 780, 250)


def earmuffs():
    s = f'<path d="M230 560 C190 140 770 140 730 560" fill="none" stroke="{NAVY[1]}" stroke-width="40"/>'
    for x in (230, 730):
        s += "".join(oval(x + 96 * math.cos(a), 580 + 120 * math.sin(a), 50, 50, "#F4A9B8" if j % 2 else "#F7C1CC") for j, a in enumerate(2 * math.pi * k / 12 for k in range(12))) + oval(x, 580, 100, 124, "#F4A9B8") + oval(x, 580, 60, 80, "#F7C1CC")
    return on(LILAC, s, 0, 0)


def socks():
    k = fill("M-90 -300 L80 -300 L90 60 C100 130 230 130 280 180 C330 240 290 310 200 310 L-20 310 C-90 300 -110 240 -100 160 Z", GREEN[0]) + box(-104, -330, 200, 90, 20, RED[0]) + "".join(line(f"M{x} -318 V-252", 8, RED[1]) for x in range(-80, 90, 27)) + fill("M230 150 C330 190 320 310 200 310 L150 310 C230 280 250 210 230 150 Z", RED[0]) + fill("M-100 130 C-20 150 0 250 -50 306 C-100 290 -110 230 -100 130 Z", RED[0]) + line("M-92 -150 L82 -150 M-94 -90 L84 -90 M-96 -30 L86 -30", 22, PALE)
    return on(PINK, at(k, 290, 470, .92) + at(k, 580, 510, .92), 0, 0)


def boots():
    b = fill("M-100 -300 L90 -300 L96 60 C120 120 240 130 270 200 L270 270 L-110 270 Z", WOOD[1]) + box(-124, -340, 240, 90, 40, PALE) + box(-124, 256, 410, 54, 18, INK) + "".join(line(f"M10 {-200 + 62 * k} L90 {-200 + 62 * k}", 14, YELLOW[0]) for k in range(5)) + fill("M-100 -300 L-40 -300 L-50 270 L-110 270 Z", "#7E4A20")
    return on(ICE, at(b, 280, 490, .92) + at(b, 580, 530, .92), 0, 0)


def blanket():
    s = "".join(box(160, 640 - 130 * k, 640, 124, 54, c) + box(160, 690 - 130 * k, 640, 26, 0, c2) + line(f"M750 {670 - 130 * k} q30 36 0 70", 12, c2) for k, (c, c2) in enumerate(((NAVY[0], "#5B8DBD"), (RED[0], YELLOW[0]), (ORANGE[0], PALE))))
    return on(CREAM, s + "".join(line(f"M160 {664 - 130 * k + 22 * j} l-34 0", 9, c) for k, c in enumerate((NAVY[0], RED[0], ORANGE[0])) for j in range(4)), 780, 330)


def heater():
    s = box(170, 220, 620, 500, 40, STEEL2) + box(196, 246, 568, 448, 26, "#3A424C") + "".join(line(f"M230 {330 + 90 * k} L730 {330 + 90 * k}", 34, "#F0662B") + line(f"M240 {326 + 90 * k} L720 {326 + 90 * k}", 12, YELLOW[0]) for k in range(4)) + "".join(line(f"M{250 + 58 * k} 262 V680", 7, STEEL) for k in range(9)) + box(210, 716, 90, 70, 10, "#7D8B95") + box(660, 716, 90, 70, 10, "#7D8B95") + line("M790 660 C880 660 850 800 960 790", 14, INK)
    return on(PINK, s, 796, 320)


def bonfire():
    s = "".join(turn(box(260, 720, 440, 60, 28, c) + oval(690, 750, 20, 28, "#E2B27C"), a, 480, 750) for a, c in ((16, WOOD[1]), (-16, "#8E5A2A"), (0, WOOD[1])))
    f = fill("M480 130 C560 260 720 360 700 540 C690 680 590 730 480 730 C370 730 270 680 260 540 C250 440 330 420 350 330 C400 370 400 420 420 430 C440 340 400 220 480 130 Z", "#F0662B") + fill("M490 300 C540 400 630 450 610 570 C600 680 540 720 480 720 C410 720 350 680 350 580 C350 500 410 480 420 420 C450 450 450 480 460 490 C480 440 460 360 490 300 Z", YELLOW[0]) + fill("M480 480 C520 540 550 580 540 640 C530 700 500 716 480 716 C450 716 420 690 420 640 C420 590 460 560 480 480 Z", "#FBF0B4")
    return on("#4A5880", oval(480, 480, 360, 340, "#5C6A94") + f + s + "".join(oval(x, y, 8, 8, YELLOW[0]) for x, y in ((280, 250), (680, 230), (740, 380), (220, 400))), 0, 0)


def hot_water_bottle():
    s = box(420, 120, 120, 70, 16, INK) + box(400, 180, 160, 80, 20, RED[1]) + fill("M330 250 L630 250 C740 270 750 340 740 420 L740 700 C740 800 690 830 600 830 L360 830 C270 830 220 800 220 700 L220 420 C210 340 220 270 330 250 Z", RED[0]) + "".join(line(f"M{300 + 45 * k} 360 V740", 13, RED[1]) for k in range(9)) + fill("M610 250 L630 250 C740 270 750 340 740 420 L740 700 C740 800 690 830 600 830 C700 760 720 400 610 250 Z", RED[1], 'fill-opacity=".5"')
    return on(ICE, s, 0, 0)


def tea():
    s = fill("M330 330 L630 330 L590 780 L370 780 Z", PALE, 'fill-opacity=".75"') + fill("M338 410 L622 410 L590 770 L370 770 Z", "#C27A3E") + oval(480, 410, 142, 26, "#D9985C") + f'<ellipse cx="480" cy="330" rx="150" ry="28" fill="none" stroke="#FFFFFF" stroke-width="13"/>' + line("M372 440 L400 740", 15, PALE, 'stroke-opacity=".7"') + "".join(line(f"M{370 + 42 * k} {440 + 10 * (k % 2)} L{380 + 38 * k} 760", 5, "#A8632C") for k in range(1, 6))
    return on(CREAM, s + "".join(line(f"M{x} 280 q-34 -40 0 -80 t0 -80", 17, PALE) for x in (420, 540)), 800, 170)


def soup():
    s = oval(480, 740, 380, 60, STONE[1]) + oval(480, 726, 380, 58, PALE) + fill("M190 430 L770 430 C770 620 640 720 480 720 C320 720 190 620 190 430 Z", GREEN[0]) + fill("M630 430 L770 430 C770 620 640 720 480 720 C600 660 640 560 630 430 Z", GREEN[1]) + oval(480, 430, 290, 76, "#7DBB88") + oval(480, 434, 258, 60, "#E8632F") + line("M380 430 q50 -26 100 0 t90 0", 14, "#F9DDB4") + "".join(oval(x, y, 15, 9, GREEN[1]) for x, y in ((350, 420), (560, 452), (620, 420)))
    return on(LILAC, s + "".join(line(f"M{x} 330 q-32 -38 0 -76 t0 -76", 17, PALE) for x in (380, 480, 580)), 790, 300)


def peanuts():
    n = lambda c="#D9A562": fill("M-170 0 C-180 -90 -60 -110 -10 -60 C50 -110 180 -90 170 10 C160 100 40 110 0 60 C-60 110 -170 90 -170 0 Z", c) + "".join(line(d, 7, "#B97F3C") for d in ("M-140 -30 Q-90 -50 -40 -34", "M-150 10 Q-90 0 -30 14", "M-130 50 Q-80 40 -40 50", "M40 -40 Q90 -50 140 -26", "M30 6 Q90 -4 150 14", "M50 50 Q90 40 130 46"))
    s = at(n(), 320, 360, 1.15, -20) + at(n("#CF9850"), 660, 400, 1.1, 30) + at(n(), 420, 690, 1.05, 12)
    s += at(fill("M-170 0 C-180 -90 -60 -110 -10 -60 C50 -110 180 -90 170 10 C160 100 40 110 0 60 C-60 110 -170 90 -170 0 Z", "#D9A562") + fill("M-146 0 C-150 -70 -60 -84 -10 -36 C50 -84 150 -66 146 10 C138 76 46 84 0 38 C-60 84 -146 70 -146 0 Z", "#F4DDB0") + oval(-82, 0, 56, 50, "#A94F2E") + oval(82, 4, 56, 50, "#A94F2E") + oval(-98, -16, 14, 10, "#CF7A58") + oval(66, -12, 14, 10, "#CF7A58"), 720, 700, 1.0, -12)
    return on(ICE, s, 0, 0)


def snowflake():
    arm = line("M0 0 L0 -300 M0 -110 L-64 -168 M0 -110 L64 -168 M0 -200 L-70 -262 M0 -200 L70 -262", 28, PALE)
    return on("#6E9FCB", at("".join(turn(arm, 60 * k, 0, 0) for k in range(6)) + poly([(66 * math.cos(math.radians(60 * k + 30)), 66 * math.sin(math.radians(60 * k + 30))) for k in range(6)], PALE) + poly([(34 * math.cos(math.radians(60 * k + 30)), 34 * math.sin(math.radians(60 * k + 30))) for k in range(6)], "#6E9FCB"), 480, 484, 1.12), 0, 0)


def snowman():
    s = box(0, 780, 960, 180, 0, PALE) + oval(480, 700, 200, 170, PALE) + oval(520, 720, 150, 140, "#E3EDF4") + oval(480, 690, 180, 150, PALE) + oval(480, 460, 140, 130, PALE) + oval(480, 300, 106, 100, PALE)
    s += line("M350 450 L200 350 M230 370 L190 400 M226 366 L230 310 M610 450 L760 350 M730 370 L770 400 M734 366 L730 310", 16, WOOD[1]) + oval(440, 280, 12, 14, INK) + oval(520, 280, 12, 14, INK) + fill("M480 304 L590 326 L480 340 Z", ORANGE[0]) + line("M430 350 Q480 384 530 350", 9, INK) + "".join(oval(480, y, 14, 14, INK) for y in (460, 520, 640))
    s += line("M390 390 Q480 430 570 390", 44, RED[0]) + line("M540 400 L580 520", 40, RED[1]) + box(360, 196, 240, 26, 10, INK) + box(400, 80, 160, 130, 10, INK) + box(400, 160, 160, 30, 0, RED[0])
    return on("#8FB9DB", s + "".join(oval(x, y, 11, 11, PALE) for x, y in ((120, 200), (240, 130), (760, 180), (860, 300), (100, 460), (880, 520), (700, 110), (300, 260))), 0, 0)


def icicles():
    s = box(0, 0, 960, 230, 0, WOOD[1]) + "".join(line(f"M0 {110 + 50 * k} H960", 8, "#8E5A2A") for k in range(3)) + "".join(fill(f"M{x - w} 250 L{x + w} 250 L{x + 6} {250 + h} Q{x} {262 + h} {x - 6} {250 + h} Z", c) + fill(f"M{x - w * .5:.0f} 260 L{x - w * .1:.0f} 260 L{x - 3} {250 + h * .7:.0f} Z", PALE) for x, w, h, c in ((90, 44, 260, "#A9D3EC"), (200, 54, 440, "#BFE0F3"), (320, 46, 300, "#A9D3EC"), (430, 60, 540, "#BFE0F3"), (560, 48, 340, "#A9D3EC"), (670, 56, 470, "#BFE0F3"), (790, 46, 280, "#A9D3EC"), (890, 46, 380, "#BFE0F3")))
    return on("#6E8FB5", s + fill("M-10 200 H970 V262 Q900 290 840 262 T700 264 T560 262 T420 264 T280 262 T140 264 T-10 262 Z", PALE), 0, 0)


def sledge():
    s = box(0, 740, 960, 220, 0, PALE) + line("M140 700 L760 700 C860 700 880 600 830 520", 34, RED[0]) + "".join(line(f"M{x} 700 L{x} 560", 28, WOOD[1]) for x in (260, 480, 680)) + "".join(box(170, 500 + 26 * k, 640 - 10 * k, 22, 8, c) for k, c in enumerate((WOOD[0], "#E2B27C", WOOD[0]))) + line("M826 520 Q900 560 930 660 T960 760", 11, INK)
    return on("#A9CBE4", s + line("M60 780 H420 M520 800 H900", 12, "#D3E4EF"), 0, 0)


TILES = things(
    ("sweater", sweater), ("coat", coat), ("shawl", shawl), ("scarf", scarf), ("gloves", gloves), ("woolly hat", woolly_hat), ("earmuffs", earmuffs), ("socks", socks),
    ("boots", boots), ("blanket", blanket), ("heater", heater), ("bonfire", bonfire), ("hot water bottle", hot_water_bottle), ("tea", tea), ("soup", soup), ("peanuts", peanuts),
    ("snowflake", snowflake), ("snowman", snowman), ("icicles", icicles), ("sledge", sledge))

if __name__ == "__main__":
    save("winter", TILES)
