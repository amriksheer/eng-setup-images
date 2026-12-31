#!/usr/bin/env python3
"""Draws the twenty "Science words", one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-science-words.py        the grid: python3 ../build-grid-gif.py science-words
"""
import os
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Science words"
COLS = 4
STILL = True

NIGHT, NIGHT2 = "#2F3E5C", "#40537A"
BONE, BONE2 = "#F4EFE4", "#D3C8B4"


def back(c):
    return box(0, 0, 960, 960, 0, c)


def ball3(x, y, r, c):
    return oval(x, y, r, r, c[1]) + oval(x - r * .07, y - r * .07, r * .9, r * .9, c[0]) + oval(x - r * .36, y - r * .38, r * .22, r * .16, PALE, 'fill-opacity=".7"')


def atom():
    s = back(SKY)
    for a in (0, 60, 120):
        s += f'<ellipse cx="480" cy="484" rx="350" ry="126" fill="none" stroke="{NAVY[0]}" stroke-width="14" transform="rotate({a} 480 484)"/>'
    for x, y, c in ((-40, -26, RED), (34, -34, NAVY), (-6, 8, NAVY), (-46, 36, NAVY), (44, 22, RED), (0, 52, RED)):
        s += ball3(480 + x, 484 + y, 46, c)
    for a, t in ((0, 200), (60, 330), (120, 80)):
        x, y = 350 * math.cos(math.radians(t)), 126 * math.sin(math.radians(t))
        b = math.radians(a)
        s += ball3(480 + x * math.cos(b) - y * math.sin(b), 484 + x * math.sin(b) + y * math.cos(b), 32, YELLOW)
    return s


def molecule():
    s = back(MINT)
    pts = [(480, 480, 120, SLATEB), (230, 330, 78, RED), (250, 680, 78, RED), (730, 360, 100, NAVY), (850, 600, 60, STONE), (640, 210, 60, STONE)]
    for i, j in ((0, 1), (0, 2), (0, 3), (3, 4), (3, 5)):
        s += line(f"M{pts[i][0]} {pts[i][1]} L{pts[j][0]} {pts[j][1]}", 36, STEEL2)
    return s + "".join(ball3(*q) for q in pts)


SLATEB = ("#55616D", "#3A424C")


def cell():
    s = back("#FBE0DA")
    s += fill("M480 150 C680 130 860 280 850 480 C846 700 660 830 470 820 C260 826 110 680 116 480 C120 280 290 150 480 150 Z", "#5DB37F") + fill("M480 186 C660 170 818 300 812 480 C808 670 640 790 470 784 C290 788 150 660 154 480 C158 306 310 186 480 186 Z", "#BFE6C8")
    s += oval(520, 460, 140, 130, PURPLE[1]) + oval(516, 454, 124, 114, "#B96F98") + oval(540, 440, 52, 48, PURPLE[1])
    for x, y, a in ((290, 380, -30), (320, 640, 30), (690, 660, -24), (700, 280, 30)):
        s += at(oval(0, 0, 74, 38, ORANGE[1]) + oval(0, 0, 60, 26, "#F6B088") + line("M-44 0 q11 -24 22 0 t22 0 t22 0 t22 0", 8, ORANGE[1]), x, y, 1, a)
    for x, y in ((400, 270), (240, 530), (560, 690), (740, 450), (450, 620), (380, 740), (620, 240)):
        s += oval(x, y, 16, 16, GREEN[1])
    return s


def dna():
    s = back(LILAC)
    g = ""
    n = 60
    for k in range(-12, 13):
        a = k * .42
        x1, x2 = 130 * math.sin(a), -130 * math.sin(a)
        y = k * 36
        c = ((RED[0], YELLOW[0]), (GREEN[0], NAVY[0]))[k % 2]
        g += line(f"M{x1:.0f} {y} L0 {y}", 17, c[0], BUTT) + line(f"M0 {y} L{x2:.0f} {y}", 17, c[1], BUTT)
    for sgn, c in ((1, PURPLE[0]), (-1, "#5B8DBD")):
        g += line(path(*[(sgn * 130 * math.sin(k * .42 * 12 / n * 2), k * 36 * 24 / n) for k in range(-n // 2 - 2, n // 2 + 3)]), 30, c)
    return s + at(g, 480, 484, 1.05, 32)


def germ(x, y, z, c, arms=10, face=True):
    s = "".join(line(f"M{70 * math.cos(6.283 * k / arms):.0f} {70 * math.sin(6.283 * k / arms):.0f} L{112 * math.cos(6.283 * k / arms):.0f} {112 * math.sin(6.283 * k / arms):.0f}", 14, c[1]) + oval(118 * math.cos(6.283 * k / arms), 118 * math.sin(6.283 * k / arms), 17, 17, c[1]) for k in range(arms))
    s += oval(0, 0, 88, 88, c[0]) + oval(-34, 34, 15, 13, c[1]) + oval(40, 30, 12, 11, c[1])
    if face:
        s += oval(-26, -16, 17, 19, PALE) + oval(26, -16, 17, 19, PALE) + oval(-22, -14, 8, 10, INK) + oval(22, -14, 8, 10, INK) + line("M-46 -48 L-14 -36 M46 -48 L14 -36", 9, INK) + line("M-18 22 Q0 10 18 22", 8, INK)
    return at(s, x, y, z)


def germs():
    s = back("#FBE0DA")
    s += at(palm(WHEAT, NAVY, spread=1.1), 500, 560, 1.7)
    for x, y, z, c in ((470, 560, .95, GREEN), (640, 400, .55, PURPLE), (330, 380, .5, RED), (560, 740, .55, ORANGE), (460, 330, .42, GREEN), (180, 700, .5, PURPLE), (820, 700, .6, GREEN), (830, 250, .5, RED), (150, 230, .45, ORANGE)):
        s += germ(x, y, z, c)
    return s


def skeleton():
    s = back(NIGHT)
    def bone(x0, y0, x1, y1, w=24):
        return line(f"M{x0} {y0} L{x1} {y1}", w, BONE) + "".join(oval(x, y, w * .85, w * .75, BONE) for x, y in ((x0, y0), (x1, y1)))
    s += fill("M400 200 C396 110 564 110 560 200 C562 240 540 252 536 268 L530 306 L430 306 L424 268 C420 252 398 240 400 200 Z", BONE) + oval(448, 214, 24, 26, NIGHT) + oval(512, 214, 24, 26, NIGHT) + fill("M480 238 L492 258 L468 258 Z", NIGHT) + line("M446 286 L514 286 M462 276 L462 298 M480 276 L480 298 M498 276 L498 298", 6, NIGHT)
    s += line("M480 320 L480 640", 26, BONE) + "".join(line(f"M466 {330 + 34 * k} L494 {330 + 34 * k}", 7, NIGHT) for k in range(10)) + bone(360, 356, 600, 356, 18)
    for k in range(5):
        w = 100 - abs(k - 2) * 8
        s += f'<path d="M480 {384 + 36 * k} C{480 - w} {376 + 36 * k} {480 - w - 10} {420 + 36 * k} {480 - w * .5:.0f} {424 + 36 * k} M480 {384 + 36 * k} C{480 + w} {376 + 36 * k} {480 + w + 10} {420 + 36 * k} {480 + w * .5:.0f} {424 + 36 * k}" fill="none" stroke="{BONE}" stroke-width="15" stroke-linecap="round"/>'
    s += fill("M390 620 C420 600 460 640 480 640 C500 640 540 600 570 620 C580 680 540 710 510 700 L480 680 L450 700 C420 710 380 680 390 620 Z", BONE) + oval(446, 656, 16, 18, NIGHT) + oval(514, 656, 16, 18, NIGHT)
    s += bone(352, 366, 280, 500) + bone(276, 516, 330, 640, 20) + bone(608, 366, 700, 470) + bone(706, 474, 760, 340, 20) + "".join(line(f"M760 330 L{736 + 24 * k} {264 + 10 * abs(k - 1)}", 11, BONE) for k in range(4)) + "".join(line(f"M334 650 L{316 + 18 * k} 706", 11, BONE) for k in range(4))
    return s + bone(424, 712, 410, 880) + bone(536, 712, 550, 880)


def fossil():
    s = back("#CFE4F0") + fill("M80 700 C60 420 180 200 420 180 C700 150 900 320 890 560 C888 760 760 840 500 836 C260 840 100 820 80 700 Z", "#A98C66") + fill("M130 690 C120 440 220 250 430 230 C680 200 850 350 840 560 C838 720 720 790 500 786 C280 790 140 780 130 690 Z", "#C9AC82")
    pts = []
    for k in range(0, 130):
        a = k * .13
        r = 14 + 13.4 * a
        pts.append((480 + r * math.cos(a), 510 + r * .95 * math.sin(a)))
    s += line(path(*pts), 62, "#8A6B45") + line(path(*pts), 40, "#EAD9B8")
    for k in range(30, 130, 5):
        x, y = pts[k]
        d = math.hypot(x - 480, y - 510)
        s += line(f"M{x - 20 * (x - 480) / d:.0f} {y - 20 * (y - 510) / d:.0f} L{x + 20 * (x - 480) / d:.0f} {y + 20 * (y - 510) / d:.0f}", 7, "#8A6B45")
    return s + line("M160 420 L210 460 L200 520 M800 640 L760 690 L780 740 M560 200 L590 240", 9, "#8A6B45")


def magnet():
    s = back(CREAM)
    m = '<path d="M-150 210 L-150 -30 A150 150 0 0 1 150 -30 L150 210" fill="none" stroke="%s" stroke-width="116"/>' % RED[0] + box(-208, 140, 116, 90, 0, STEEL) + box(92, 140, 116, 90, 0, STEEL) + '<path d="M-190 100 L-190 -30 A190 190 0 0 1 -60 -210" fill="none" stroke="#E9796B" stroke-width="18" stroke-linecap="round"/>'
    s += at(m, 480, 340, .95)
    for x, y, a in ((330, 590, 20), (370, 620, -30), (290, 610, 70), (600, 590, -20), (650, 612, 40), (610, 640, 80)):
        s += at(line("M-34 0 L30 0", 15, SLATE) + line("M-36 -18 L-36 18", 13, SLATE), x, y, 1, a)
    for x, y, a in ((400, 760, 10), (520, 800, -20), (600, 740, 30), (330, 800, -10)):
        s += at(line("M-34 0 L30 0", 15, SLATE) + line("M-36 -18 L-36 18", 13, SLATE), x, y, 1, a) + dots([(x, y - 36), (x, y - 66)], SLATE, 8)
    return s


def gravity():
    s = back(SKY) + fill("M-40 960 C160 720 800 720 1000 960 Z", GRASS) + fill("M-40 960 C160 740 800 740 1000 960 Z", GRASS2)
    s += box(150, 330, 70, 480, 10, WOOD[1]) + oval(190, 230, 250, 170, GREEN[0]) + oval(60, 300, 150, 110, GREEN[1]) + oval(340, 280, 130, 100, GREEN[1])
    s += apple(90, 260, .5) + apple(280, 190, .5) + dots([(560, 440), (560, 390), (560, 340), (560, 290)], PALE, 17) + apple(560, 540, .85)
    return s + arrow(740, 330, 90, 330, 34, RED[0])


def circuit():
    s = ""
    s += line("M250 640 L250 260 L370 260 M590 260 L710 260 L710 640 L610 640 M350 640 L250 640", 18, RED[0])
    s += box(350, 570, 230, 140, 18, SLATE) + box(350, 570, 90, 140, 18, ORANGE[0]) + box(580, 606, 34, 68, 8, STEEL2) + line("M394 616 L394 664 M370 640 L418 640", 13, PALE) + line("M506 640 L552 640", 13, PALE)
    s += rays(480, 200, 130, 180, (200, 235, 270, 305, 340), 18, YELLOW[1]) + oval(480, 200, 106, 106, YELLOW[0]) + box(436, 280, 88, 60, 12, STEEL2) + line("M450 280 L450 214 q-2 -40 15 -40 q15 0 15 30 q0 -30 15 -30 q17 0 15 40 L510 280", 10, ORANGE[1]) + line("M370 260 L436 310 M590 260 L524 310", 18, RED[0])
    s += poly([(250, 416), (274, 460), (226, 460)], NAVY[0]) + poly([(710, 470), (734, 426), (686, 426)], NAVY[0])
    return back(MINT) + shift(s, 0, 60)


def shadow_():
    s = room((SKY, "#E9D9A8"), 560) + oval(140, 210, 80, 80, YELLOW[0]) + rays(140, 210, 104, 150, range(0, 360, 45), 18, YELLOW[0])
    b = boy(.72, view="front", top=RED, legs="shorts", big_head=1.25)
    q = stand(b, dict(ua=20, la=150, ua2=24, la2=20, th=6, sh=4), 660, 400)
    sil = b.draw(q)
    dark = re.sub(r'(fill|stroke)="#[0-9A-Fa-f]{6}"', r'\1="#8F7C4C"', sil)
    s += group(dark, "translate(400 662) matrix(1.1 0 -0.6 -0.38 0 0) translate(-400 -662)")
    return s + sil


def reflection():
    s = back(SKY) + box(0, 84, 960, 400, 0, "#CDE9F1") + fill("M0 480 L0 400 C200 360 300 400 480 390 C700 380 800 350 960 400 L960 480 Z", GRASS)

    def swan():
        return fill("M-170 0 C-200 -70 -130 -110 -60 -100 C20 -96 60 -80 96 -110 C130 -140 100 -210 110 -250 C124 -300 190 -300 200 -250 C190 -240 170 -236 160 -216 C180 -130 170 -40 100 0 Z", PALE) + fill("M196 -262 L246 -238 L192 -232 Z", ORANGE[0]) + oval(164, -258, 8, 9, INK) + line("M-120 -40 C-60 -80 0 -60 40 -30", 12, STEEL)
    s += box(0, 480, 960, 480, 0, WATER) + shift(swan(), 440, 482)
    s += group(swan().replace(PALE, "#C9E6F3").replace(STEEL, "#A3CFE3").replace(ORANGE[0], "#C9A58E").replace(INK, "#4A6078"), "translate(440 486) scale(1 -1)")
    return s + "".join(line(f"M{x} {y} l{w} 0", 10, "#A8D7EC") for x, y, w in ((120, 560, 120), (700, 600, 150), (200, 720, 160), (640, 780, 140), (380, 840, 180)))


def lens():
    s = back(SAND)
    leaf = lambda z, x, y: at(fill("M-190 120 C-200 -60 -40 -170 190 -150 C200 60 60 180 -190 120 Z", GREEN[0]) + line("M-230 160 L150 -120", 12, GREEN[1]) + line("M-90 56 L-110 -40 M-20 0 L-30 -100 M50 -46 L60 -130 M-60 34 L40 90 M10 -20 L120 20", 7, GREEN[1]), x, y, z)   # noqa: E731
    ant = lambda z, x, y: at(oval(-52, 0, 34, 26, INK) + oval(0, -4, 22, 18, INK) + oval(42, -8, 26, 24, INK) + line("M-14 8 L-34 52 M0 8 L2 54 M14 6 L38 48 M52 -26 L84 -58 M44 -30 L58 -70", 9, INK), x, y, z)   # noqa: E731
    s += leaf(1.0, 330, 560) + ant(.42, 250, 560)
    s += line("M700 640 L860 830", 60, WOOD[1]) + oval(560, 440, 250, 250, SLATE) + f'<clipPath id="lensc"><circle cx="560" cy="440" r="214"/></clipPath>' + f'<g clip-path="url(#lensc)">' + oval(560, 440, 216, 216, "#DDF0D8") + leaf(2.3, 640, 480) + ant(1.7, 540, 450) + "</g>"
    return s + line("M430 330 Q480 260 560 250", 18, PALE)


def _dots(x, y, pts, c):
    s = oval(x, y, 186, 186, SLATE) + oval(x, y, 166, 166, PALE)
    return s + "".join(ball3(x + a, y + b, 31, c) for a, b in pts)


def solid():
    s = room((SKY, "#A3C6DC"), 760) + oval(300, 780, 210, 30, "#8AB2CB")
    s += fill("M150 520 L300 450 L450 520 L450 700 L300 780 L150 700 Z", "#A8D7EC") + fill("M150 520 L300 450 L450 520 L300 596 Z", "#E3F3FA") + fill("M300 596 L450 520 L450 700 L300 780 Z", "#7CC0E2") + line("M190 560 L190 660", 14, PALE)
    return s + _dots(700, 380, [(-68 + 68 * i, -68 + 68 * j) for i in range(3) for j in range(3)] + [(136, 0), (-136, 0), (0, 136), (0, -136)], NAVY) + line("M460 540 L540 480", 12, SLATE)


def liquid():
    s = room((SKY, "#A3C6DC"), 760) + oval(280, 780, 170, 26, "#8AB2CB") + glass(280, 780, 1.4, .72, WATER) + line("M190 546 q22 -16 45 0 t45 0 t45 0 t45 0", 12, WATER3)
    pts = [(-120, 70), (-62, 54), (0, 72), (60, 50), (120, 74), (-90, 118), (-28, 128), (34, 124), (90, 112), (-96, 6), (-34, -4), (34, -10), (98, 8)]
    return s + _dots(700, 380, pts, NAVY) + line("M400 520 L532 460", 12, SLATE)


def gas():
    s = room((SKY, "#A3C6DC"), 760) + prop("kitchen-utensils", "kettle", 300, 640, .66)
    s += "".join(oval(x, y, r, r * .9, PALE, 'fill-opacity=".85"') for x, y, r in ((60, 500, 30), (84, 420, 44), (130, 330, 60), (220, 270, 64), (110, 240, 50), (200, 180, 56), (300, 210, 40)))
    pts = [(-104, -60), (20, -124), (96, -40), (-30, -10), (-90, 80), (40, 60), (110, 80), (-10, 130)]
    return s + _dots(700, 380, pts, NAVY) + line("M340 270 L518 330", 12, SLATE)


def experiment():
    s = back(LILAC)
    s += who(FAIR, BLACK, "plaits", ("#FFFFFF", "#D9E0E5"), (300, 620, 240, 760), (760, 540, 830, 760), x=480, y=320, z=1.75, extra="glasses", mouth=lips("grin", .8), brow=5)
    tube = box(-30, -110, 60, 230, 30, "#DFF1F5") + fill("M-30 10 L30 10 L30 90 Q30 120 0 120 Q-30 120 -30 90 Z", RED[0]) + box(-40, -120, 80, 22, 8, STEEL)
    flask = fill("M-34 -150 L34 -150 L34 -40 L120 110 Q130 150 90 150 L-90 150 Q-130 150 -120 110 L-34 -40 Z", "#DFF1F5") + fill("M-66 20 L66 20 L120 110 Q130 150 90 150 L-90 150 Q-130 150 -120 110 Z", GREEN[0]) + box(-46, -164, 92, 24, 8, STEEL) + oval(-30, 70, 16, 16, "#A9DDB9") + oval(30, 100, 12, 12, "#A9DDB9") + oval(10, 50, 10, 10, "#A9DDB9")
    s += at(flask, 300, 700, 1.25) + oval(300, 560, 46, 46, FAIR[0]) + at(tube, 740, 470, 1.2, -50) + oval(770, 510, 46, 46, FAIR[0])
    return s + "".join(oval(x, y, r, r, "#8FD0A6") for x, y, r in ((280, 440, 26), (330, 370, 34), (250, 330, 22), (310, 270, 40))) + drop(630, 480, 1, RED[0]) + star(200, 260, .8) + star(400, 240, .9)


def microscope():
    s = back(SKY) + oval(480, 830, 280, 26, "#A3C6DC")
    s += box(270, 780, 400, 50, 20, SLATE) + f'<path d="M600 790 C760 700 760 430 590 330" fill="none" stroke="{SLATE}" stroke-width="64"/>' + box(300, 640, 330, 34, 10, STEEL2) + box(360, 626, 150, 16, 4, "#A8D7EC") + oval(430, 730, 60, 26, YELLOW[0])
    tube = box(-52, -230, 104, 320, 18, PALE) + box(-52, -230, 34, 320, 14, STEEL3) + box(-40, -300, 80, 80, 14, INK) + box(-62, 70, 124, 40, 12, SLATE) + box(-30, 100, 60, 90, 8, STEEL2) + box(-66, -60, 132, 30, 8, NAVY[0])
    return s + at(tube, 480, 420, 1.0, 14) + oval(690, 600, 44, 44, STEEL2) + oval(690, 600, 26, 26, SLATE)


def telescope():
    s = back(NIGHT) + "".join(star(x, y, z, LEMON) for x, y, z in ((140, 180, .5), (300, 130, .4), (500, 170, .55), (660, 130, .35), (230, 330, .35), (900, 420, .45), (480, 300, .3)))
    s += oval(800, 210, 80, 80, LEMON) + oval(830, 190, 70, 70, NIGHT) + box(0, 820, 960, 140, 0, "#24314A")
    s += line("M440 560 L330 830 M440 560 L440 830 M440 560 L560 830", 22, WOOD[1])
    tube = box(-260, -56, 200, 112, 14, NAVY[0]) + box(-70, -70, 240, 140, 14, "#5B8DBD") + box(150, -88, 170, 176, 18, NAVY[0]) + box(-300, -34, 50, 68, 8, YELLOW[1]) + box(-90, -78, 34, 156, 8, YELLOW[0]) + box(300, -94, 34, 188, 8, YELLOW[0])
    return s + at(tube, 460, 500, 1.05, -28) + oval(440, 560, 36, 36, YELLOW[1])


def orbit():
    s = back(NIGHT) + "".join(oval(x, y, 5, 5, LEMON) for x, y in ((120, 160), (860, 180), (200, 780), (800, 800), (500, 130), (90, 480), (900, 560), (640, 850)))
    s += f'<ellipse cx="480" cy="484" rx="380" ry="230" fill="none" stroke="{PALE}" stroke-width="10" stroke-dasharray="4 30" stroke-linecap="round"/>'
    s += rays(480, 484, 130, 170, range(0, 360, 30), 18, ORANGE[0]) + oval(480, 484, 110, 110, YELLOW[0])
    x, y = 480 + 380 * math.cos(-.75), 484 + 230 * math.sin(-.75)
    s += oval(x, y, 74, 74, "#5FA9DC") + fill(f"M{x - 50:.0f} {y - 40:.0f} q50 -30 70 6 q-10 40 -40 36 q-40 0 -30 -42 Z", GREEN[0]) + fill(f"M{x + 10:.0f} {y + 20:.0f} q40 -10 40 20 q-20 26 -40 10 Z", GREEN[0])
    return s + arrow(596, 254, 190, 100, 20, PALE)


TILES = things(
    ("atom", atom), ("molecule", molecule), ("cell", cell), ("DNA", dna),
    ("solid", solid), ("liquid", liquid), ("gas", gas), ("experiment", experiment),
    ("magnet", magnet), ("gravity", gravity), ("circuit", circuit), ("lens", lens),
    ("shadow", shadow_), ("reflection", reflection), ("orbit", orbit), ("telescope", telescope),
    ("microscope", microscope), ("germs", germs), ("skeleton", skeleton), ("fossil", fossil),
)

if __name__ == "__main__":
    save("science-words", TILES)
