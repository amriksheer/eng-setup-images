#!/usr/bin/env python3
"""Draws the twenty "Space" words, one still picture each, 960 x 960 WebP with no words.

Run: python3 draw-space.py        the grid: python3 ../build-grid-gif.py space
"""
import os
import random
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Space"
COLS = 4
STILL = True

NIGHT, DEEP_, VIOLET = "#22305A", "#1A2445", "#352C5E"
MOON, MOON2, STEEL, STEEL2 = "#E9E6D8", "#CFCAB6", "#C9D3D9", "#97A3AA"


def sky(c=NIGHT, seed=1, n=16):
    r = random.Random(seed)
    return box(0, 0, 960, 960, 0, c) + "".join(oval(round(r.uniform(20, 940)), round(r.uniform(96, 870)), q, q, "#AEBBE0") for q in (5, 4, 7, 4) for _ in range(n // 4))


def clip(name, shape, inner):
    """Keeps inner inside a shape."""
    return f'<defs><clipPath id="{name}">{shape}</clipPath></defs><g clip-path="url(#{name})">{inner}</g>'


def sparkle(x, y, q, c=PALE):
    return at(fill("M0 -100 C10 -20 20 -10 100 0 C20 10 10 20 0 100 C-10 20 -20 10 -100 0 C-20 -10 -10 -20 0 -100 Z", c), x, y, q)


def sun():
    s = "".join(turn(fill("M430 210 L480 104 L530 210 Z", ORANGE[0] if k % 2 else YELLOW[0]), 30 * k, 480, 484) for k in range(12))
    return sky(DEEP_, 2) + s + oval(480, 484, 260, 260, ORANGE[0]) + oval(480, 484, 232, 232, YELLOW[0]) + oval(420, 420, 130, 120, "#F9CF5C") + "".join(line(d, 16, YELLOW[1]) for d in ("M330 560 q40 -40 80 0", "M540 600 q40 40 90 0", "M560 380 q40 -30 70 10"))


def earth():
    lands = fill("M300 260 C380 200 470 210 480 260 C470 320 400 330 390 390 C360 440 300 420 260 440 C200 420 230 310 300 260 Z", GREEN[0]) + fill("M380 460 C440 450 480 500 470 560 C460 640 420 700 390 740 C350 690 330 560 380 460 Z", GREEN[0])
    lands += fill("M560 260 C640 230 760 280 780 380 C760 440 700 420 700 480 C690 540 650 560 640 500 C600 460 540 440 540 380 C520 330 520 280 560 260 Z", GREEN[0]) + fill("M560 500 C610 500 640 560 620 640 C600 700 570 700 560 640 C540 600 530 520 560 500 Z M680 640 C720 610 770 620 760 670 C730 710 680 700 680 640 Z", GREEN[1])
    clouds = "".join(line(f"M{x} {y} h{n}", 26, PALE, 'stroke-opacity=".85"') for x, y, n in ((250, 350, 130), (420, 420, 170), (600, 600, 180), (300, 650, 120), (560, 250, 110)))
    return sky(NIGHT, 3) + clip("e", '<circle cx="480" cy="484" r="300"/>', box(0, 0, 960, 960, 0, "#3E8EDB") + lands + clouds + fill("M600 160 C820 300 820 680 600 800 C900 800 900 160 600 160 Z", "#1A2445", 'fill-opacity=".28"'))


def craters(pts):
    return "".join(oval(x, y, q, q * .92, MOON2) + oval(x + q * .12, y + q * .14, q * .72, q * .66, "#DCD8C6") for x, y, q in pts)


CRATERS = ((380, 360, 70), (570, 320, 44), (620, 500, 80), (430, 580, 56), (330, 520, 34), (540, 690, 48), (500, 440, 28), (390, 710, 30))


def full_moon():
    return sky(NIGHT, 4) + oval(480, 484, 336, 336, "#33427A") + oval(480, 484, 290, 290, MOON) + craters(CRATERS)


def half_moon():
    return sky(NIGHT, 5) + oval(480, 484, 290, 290, "#2B3A6B") + clip("h", '<rect x="480" y="100" width="400" height="800"/>', oval(480, 484, 290, 290, MOON) + craters(CRATERS + ((560, 600, 40), (660, 390, 30))))


def crescent_moon():
    return sky(NIGHT, 6) + fill("M560 190 C400 190 270 320 270 484 C270 648 400 778 560 778 C620 778 676 760 720 730 C560 720 440 620 440 484 C440 348 560 248 720 238 C676 208 620 190 560 190 Z", "#F6E3A1") + oval(360, 440, 24, 30, "#E5CD7C") + oval(400, 600, 30, 26, "#E5CD7C") + oval(440, 300, 18, 18, "#E5CD7C") + sparkle(690, 480, .6)


def star():
    s = "".join(sparkle(x, y, z, "#C9D4F2") for x, y, z in ((170, 220, .3), (800, 260, .36), (780, 740, .28), (180, 720, .34)))
    return sky(DEEP_, 7) + s + sparkle(480, 484, 3.7, "#F6E3A1") + turn(sparkle(480, 484, 1.8, "#FBF3D0"), 45, 480, 484) + oval(480, 484, 74, 74, PALE)


def constellation():
    pts = [(170, 300), (330, 250), (450, 330), (580, 400), (620, 600), (820, 640), (800, 440)]
    s = line(path(*pts) + " L580 400", 8, "#8FA3DC", 'stroke-dasharray="26 18"')
    return sky(NIGHT, 8, 24) + s + "".join(sparkle(x, y, .62, "#FBF3D0") + oval(x, y, 18, 18, PALE) for x, y in pts)


def eclipse():
    s = "".join(turn(fill("M440 200 L480 100 L520 200 Z", "#F9CF5C", 'fill-opacity=".75"'), 22.5 * k, 480, 484) for k in range(16))
    return sky(DEEP_, 9) + s + oval(480, 484, 290, 290, "#F9CF5C") + oval(480, 484, 268, 268, "#FBE9B0") + oval(494, 484, 256, 256, "#0F1730") + sparkle(690, 300, .7)


def ball(cid, inner, r=290):
    return clip(cid, f'<circle cx="480" cy="484" r="{r}"/>', inner + fill("M620 160 C820 320 820 660 620 810 C900 810 900 160 620 160 Z", "#1A2445", 'fill-opacity=".25"'))


def mars():
    s = box(0, 0, 960, 960, 0, "#D2673C") + fill("M150 420 C300 360 420 460 560 420 C680 390 760 420 820 400 L820 480 C700 520 600 470 500 520 C380 560 260 500 150 520 Z", "#B24E29") + fill("M150 640 C280 600 360 680 520 650 C640 630 720 680 820 640 L820 700 C680 740 560 700 440 720 C300 740 240 690 150 700 Z", "#B24E29")
    return sky(NIGHT, 10) + ball("m", s + oval(480, 200, 130, 46, "#F4E3D6") + "".join(oval(x, y, q, q * .8, "#B24E29") + oval(x + 6, y + 6, q * .7, q * .55, "#E08A5E") for x, y, q in ((360, 330, 44), (600, 330, 30), (380, 600, 34), (640, 580, 44), (520, 580, 22))))


def jupiter():
    s = box(0, 0, 960, 960, 0, "#E9CDA4") + "".join(box(0, y, 960, h, 0, c) for y, h, c in ((230, 46, "#C98F5E"), (310, 30, "#F3E1C6"), (366, 70, "#B9744A"), (470, 40, "#F3E1C6"), (540, 80, "#C98F5E"), (650, 34, "#F3E1C6"), (706, 40, "#B9744A")))
    s += "".join(line(f"M{x} {y} q30 -20 60 0 t60 0", 10, c) for x, y, c in ((260, 400, "#D9A070"), (520, 410, "#D9A070"), (300, 580, "#E3B384"), (380, 250, "#D9A070")))
    return sky(VIOLET, 11) + ball("j", s + oval(600, 580, 86, 50, "#A9402A") + oval(600, 580, 60, 32, "#C95A3C"))


def saturn():
    ring_ = lambda front: clip("sf" if front else "sb", f'<rect x="0" y="{484 if front else 0}" width="960" height="{480 if front else 484}"/>', "".join(f'<ellipse cx="480" cy="484" rx="{r}" ry="{r * .27:.0f}" fill="none" stroke="{c}" stroke-width="{w}"/>' for r, w, c in ((400, 40, "#D9B98A"), (344, 26, "#A98A62"), (306, 24, "#E9D3AE"))))
    body = clip("sp", '<circle cx="480" cy="484" r="210"/>', box(0, 0, 960, 960, 0, "#E9C680") + "".join(box(0, y, 960, h, 0, c) for y, h, c in ((330, 34, "#D2A55C"), (400, 24, "#F6E0AE"), (470, 40, "#D2A55C"), (560, 30, "#F6E0AE"), (620, 40, "#C2924A"))) + fill("M580 260 C720 380 720 600 580 710 C780 710 780 260 580 260 Z", "#1A2445", 'fill-opacity=".22"'))
    return sky(NIGHT, 12) + turn(ring_(False) + body + ring_(True), -16, 480, 484)


def solar_system():
    s = sky(DEEP_, 13, 12) + "".join(f'<ellipse cx="60" cy="484" rx="{r}" ry="{r * .62:.0f}" fill="none" stroke="#4A5C94" stroke-width="5"/>' for r in (260, 370, 480, 600, 720, 830)) + oval(40, 484, 180, 180, ORANGE[0]) + oval(40, 484, 160, 160, YELLOW[0])
    for r, a, q, c in ((260, -20, 24, "#B9A48A"), (370, 26, 36, "#E9B56A"), (480, -34, 40, "#3E8EDB"), (600, 34, 32, "#D2673C"), (720, -26, 74, "#D9A070"), (830, 24, 50, "#E9C680")):
        x, y = 60 + r * math.cos(math.radians(a)), 484 + r * .62 * math.sin(math.radians(a))
        if r == 830:
            s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="86" ry="22" fill="none" stroke="#E9D3AE" stroke-width="12" transform="rotate(-16 {x:.0f} {y:.0f})"/>'
        s += oval(round(x), round(y), q, q, c)
        if r == 480:
            s += oval(round(x) - 8, round(y) - 6, 17, 13, GREEN[0])
        if r == 720:
            s += line(f"M{x - 66:.0f} {y - 14:.0f} h132 M{x - 62:.0f} {y + 24:.0f} h124", 13, "#B9744A")
    return s


def comet():
    s = fill("M650 620 C500 440 300 260 60 130 C240 360 420 560 580 700 Z", "#5B84C9") + fill("M660 640 C500 480 320 320 140 190 C300 380 460 560 610 700 Z", "#9CC4EC") + fill("M664 656 C540 540 420 420 270 300 C400 450 520 580 630 700 Z", PALE)
    return sky(NIGHT, 14) + s + oval(664, 700, 104, 104, "#9CC4EC") + oval(664, 700, 78, 78, PALE) + oval(690, 724, 40, 40, "#D6E6F6")


def meteor():
    s = "".join(line(f"M{x} {y} l-{n} -{n}", w, c) for x, y, n, w, c in ((560, 540, 400, 40, "#F08A2C"), (500, 600, 330, 30, "#D9402F"), (620, 480, 330, 30, "#D9402F"), (570, 550, 260, 24, YELLOW[0])))
    rock = fill("M560 480 C640 450 740 500 760 590 C780 680 720 760 630 760 C540 760 470 700 470 610 C470 550 500 500 560 480 Z", "#7D6A5E") + fill("M700 520 C760 590 760 700 680 750 C780 730 800 580 700 520 Z", "#5C4C43") + oval(570, 570, 34, 28, "#5C4C43") + oval(650, 640, 44, 38, "#5C4C43") + oval(560, 680, 24, 22, "#5C4C43")
    return sky(NIGHT, 15) + fill("M470 610 L230 260 L560 480 Z", "#F08A2C") + s + fill("M460 640 C430 540 500 450 600 460 L520 520 Z", YELLOW[0]) + rock + fill("M-10 880 Q480 780 970 880 L970 970 L-10 970 Z", "#3F6A4E")


def galaxy():
    s = ""
    r = random.Random(5)
    for arm in (0, math.pi):
        for k in range(46):
            a = arm + k * .105
            q = 40 + 8.2 * k
            x, y = q * math.cos(a), q * math.sin(a)
            s += oval(round(480 + x), round(484 + y), round(50 - k * .7), round(50 - k * .7), ("#7A5BB5", "#5B6CC9", "#9A6FC4")[k % 3], 'fill-opacity=".8"')
        for k in range(60):
            a = arm + r.uniform(0, 4.8)
            q = 40 + 78 * (a - arm) + r.uniform(-30, 30)
            s += oval(round(480 + q * math.cos(a)), round(484 + q * math.sin(a)), 6, 6, PALE)
    s += oval(480, 484, 96, 96, "#E9B7D9") + oval(480, 484, 66, 66, "#FBF3D0")
    return sky(DEEP_, 16, 24) + group(s, "translate(480 484) rotate(-18) scale(1 .72) translate(-480 -484)")


def rocket():
    s = fill("M-50 240 L0 400 L50 240 Z", "#F08A2C") + fill("M-28 240 L0 340 L28 240 Z", YELLOW[0]) + fill("M-90 80 L-170 220 L-80 210 Z M90 80 L170 220 L80 210 Z", RED[1])
    s += fill("M0 -330 C80 -250 110 -100 100 60 L80 240 L-80 240 L-100 60 C-110 -100 -80 -250 0 -330 Z", PALE) + fill("M0 -330 C80 -250 110 -100 100 60 L80 240 L30 240 C60 40 60 -180 0 -330 Z", STEEL) + fill("M0 -330 C40 -290 66 -236 82 -180 L-82 -180 C-66 -236 -40 -290 0 -330 Z", RED[0])
    s += oval(0, -60, 50, 50, NAVY[0]) + oval(0, -60, 36, 36, "#8CC8EE") + box(-86, 170, 172, 26, 0, RED[0]) + box(-12, 90, 24, 160, 10, RED[1])
    return sky(NIGHT, 17) + at(s, 500, 460, .98, 32)


def satellite():
    s = "".join(box(k * 250 - 130, -70, 260, 140, 6, "#3F6CC2") + "".join(line(f"M{k * 250 - 130 + 65 * i} -70 v140", 6, "#9CB6E8") for i in range(5)) + line(f"M{k * 250 - 130} 0 h260", 6, "#9CB6E8") + line(f"M{k * 60} 0 L{k * 124} 0", 16, STEEL2) for k in (-1, 1))
    s += box(-76, -110, 152, 220, 16, YELLOW[0]) + box(-76, -110, 152, 60, 16, YELLOW[1]) + line("M0 110 L0 160", 14, STEEL2) + fill("M-100 160 Q0 270 100 160 Z", STEEL) + line("M0 190 L0 250", 10, STEEL2) + oval(0, 256, 14, 14, RED[0])
    return sky(NIGHT, 18) + fill("M-10 900 Q480 720 970 900 L970 970 L-10 970 Z", "#3E8EDB") + at(s, 480, 420, .98, -20)


def astronaut():
    s = box(-150, -10, 300, 260, 50, STEEL2)
    for k in (-1, 1):
        s += line(f"M{k * 110} 60 L{k * 210} {-20 if k > 0 else 150} L{k * 250} {-130 if k > 0 else 230}", 84, STEEL) + oval(k * 252, -146 if k > 0 else 246, 46, 46, ORANGE[0]) + line(f"M{k * 60} 250 L{k * 80} 400", 100, STEEL) + box(k * 90 - 66, 390, 132, 56, 24, ORANGE[0])
    s += box(-120, -30, 240, 310, 70, PALE) + box(-60, 90, 120, 90, 12, STEEL) + oval(-28, 120, 12, 12, RED[0]) + oval(4, 120, 12, 12, GREEN[0]) + box(-40, 146, 80, 16, 6, NAVY[0]) + box(-120, 210, 240, 22, 0, ORANGE[0])
    s += oval(0, -150, 158, 150, PALE) + box(-116, -226, 232, 160, 74, "#2B3C70") + fill("M-90 -190 C-70 -216 -20 -220 0 -214 C-50 -190 -80 -150 -86 -120 C-104 -140 -104 -170 -90 -190 Z", "#8CA6E0") + oval(-160, -150, 24, 40, STEEL2) + oval(160, -150, 24, 40, STEEL2)
    return sky(VIOLET, 19) + at(s, 470, 500, .84, -8)


def telescope():
    s = line("M480 560 L330 860 M480 560 L630 860 M480 560 L480 880", 28, WOOD[1]) + oval(480, 560, 44, 44, STEEL2)
    t = box(-300, -60, 420, 120, 10, RED[0]) + box(110, -78, 190, 156, 14, RED[1]) + box(290, -90, 30, 180, 8, STEEL) + box(-360, -40, 80, 80, 8, STEEL2) + box(-410, -30, 60, 60, 10, INK) + box(-300, -60, 420, 34, 10, "#E9796B") + box(-60, -70, 30, 140, 4, YELLOW[0])
    return sky(NIGHT, 20) + box(0, 830, 960, 140, 0, "#3F6A4E") + s + at(t, 480, 480, .95, -30) + sparkle(810, 190, .7, "#FBF3D0")


def space_station():
    s = line("M-400 0 L400 0", 22, STEEL2)
    for k in (-1, 1):
        for x in (190, 330):
            s += "".join(box(k * x - 50, y, 100, 210, 4, "#C98A3B") + "".join(line(f"M{k * x - 50} {y + 42 * i} h100", 6, "#F0C27A") for i in range(1, 5)) + line(f"M{k * x} {y} v210", 6, "#F0C27A") for y in (-240, 30))
    s += box(-120, -46, 240, 92, 40, PALE) + box(-46, -200, 92, 400, 40, PALE) + box(-46, -90, 92, 24, 0, STEEL2) + box(-46, 66, 92, 24, 0, STEEL2) + box(-30, -250, 60, 60, 10, STEEL2) + "".join(oval(x, 0, 15, 15, "#3E8EDB") for x in (-76, 76)) + oval(0, -140, 16, 16, "#3E8EDB") + oval(0, 140, 16, 16, "#3E8EDB")
    return sky(NIGHT, 21) + fill("M-10 880 Q480 700 970 880 L970 970 L-10 970 Z", "#3E8EDB") + fill("M200 830 q90 -60 180 -30 q-20 60 -180 30 Z M600 820 q90 -40 160 20 q-90 30 -160 -20 Z", GREEN[0]) + at(s, 480, 440, .98, -12)


TILES = things(
    ("sun", sun), ("star", star), ("Earth", earth), ("Mars", mars), ("Jupiter", jupiter), ("Saturn", saturn), ("full moon", full_moon), ("half moon", half_moon),
    ("crescent moon", crescent_moon), ("eclipse", eclipse), ("solar system", solar_system), ("galaxy", galaxy), ("constellation", constellation), ("comet", comet), ("meteor", meteor), ("telescope", telescope),
    ("rocket", rocket), ("satellite", satellite), ("astronaut", astronaut), ("space station", space_station))

if __name__ == "__main__":
    save("space", TILES)
