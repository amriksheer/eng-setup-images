#!/usr/bin/env python3
"""Draws the twenty "Road and traffic" words, one still picture each, 960 x 960 WebP with no words.

Traffic keeps to the left. Where the word is a part of the road (pavement, kerb, lane, junction), only that part has a strong colour, and a red
ring or arrow points at it when the colour is not enough.
Run: python3 draw-road-and-traffic.py        the grid: python3 ../build-grid-gif.py road-and-traffic
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from more_props import *  # noqa: E402,F403

TITLE = "Road and traffic"
COLS = 4
STILL = True

ROAD, ROAD2, EDGE = "#7E8790", "#656E78", "#D8D2C6"
AIR = "#CFE4F0"


def on(c, inner):
    return box(0, 0, 960, 960, 0, c) + inner


def top_car(x, y, a=0, c=RED, z=1.0):
    """A car from above, its nose up."""
    s = box(-72, -140, 144, 280, 46, c[0]) + box(-56, -70, 112, 54, 16, "#D7EEF6") + box(-54, 70, 108, 36, 14, "#D7EEF6") + box(-56, -14, 112, 80, 10, c[1]) + oval(-46, -130, 14, 10, YELLOW[0]) + oval(46, -130, 14, 10, YELLOW[0])
    return at(s, x, y, z, a)


def dashes(x0, y0, x1, y1, w=14, c=PALE):
    return line(f"M{x0} {y0} L{x1} {y1}", w, c, 'style="stroke-linecap:butt" stroke-dasharray="70 56"')


def city(y=560, c="#B7CBD8"):
    return "".join(box(x, y - h, w, h, 0, c) for x, w, h in ((0, 130, 220), (150, 110, 320), (290, 150, 250), (470, 100, 360), (600, 160, 240), (790, 120, 330)))


def traffic_light():
    s = line("M480 960 L480 700", 44, SLATE) + box(330, 110, 300, 640, 60, INK) + box(350, 130, 260, 600, 46, SLATE)
    s += oval(480, 240, 82, 82, RED[0]) + oval(480, 430, 82, 82, YELLOW[0]) + oval(480, 620, 82, 82, GREEN[0]) + "".join(oval(452, y - 28, 20, 14, PALE, 'fill-opacity=".6"') + f'<path d="M388 {y} A92 92 0 0 1 572 {y}" fill="none" stroke="{INK}" stroke-width="16"/>' for y in (240, 430, 620))
    return on(AIR, s)


def zebra():
    s = box(0, 0, 960, 960, 0, ROAD) + box(0, 0, 960, 180, 0, EDGE) + box(0, 170, 960, 22, 0, "#B9B2A4") + box(0, 820, 960, 140, 0, EDGE) + box(0, 806, 960, 22, 0, "#B9B2A4")
    s += "".join(box(90 + 140 * k, 214, 80, 570, 4, PALE) for k in range(6))
    g = girl(.92)
    q = stand(g, gait(.12, 24, 34, 18, 14), 740, 470)
    return on(ROAD, s + oval(470, 752, 100, 18, "#000000", 'fill-opacity=".15"') + g.draw(q))


def pavement():
    s = box(0, 0, 960, 470, 0, "#F0D9C0") + "".join(box(60 + 310 * k, 130, 220, 200, 8, "#D7EEF6") + box(40 + 310 * k, 90, 260, 50, 0, (RED, GREEN, NAVY)[k][0]) for k in range(3)) + box(0, 440, 960, 30, 0, "#D9B996")
    s += box(0, 470, 960, 270, 0, "#F0A64B") + "".join(line(f"M{-200 + 120 * k} 740 L{-60 + 120 * k} 470", 6, "#D98A2C") for k in range(11)) + line("M0 560 L960 560 M0 650 L960 650", 6, "#D98A2C") + box(0, 730, 960, 34, 0, STONE[0]) + box(0, 764, 960, 200, 0, ROAD) + dashes(0, 866, 960, 866)
    a, b = he_(.7), woman(.7)
    s += a.draw(stand(a, gait(.12, 22, 34, 16, 14), 690, 300)) + b.draw(stand(b, gait(.6, 20, 34, 16, 14), 700, 620))
    return on(ROAD, s)


def he_(size):
    return boy(size, top=NAVY, bottom=STONE)


def kerb():
    s = box(0, 0, 960, 960, 0, "#D8D2C6") + fill("M0 520 L960 380 L960 960 L0 960 Z", ROAD)
    s += "".join(line(f"M{x} 0 L{x + 150} {520 - .146 * x - 20:.0f}", 5, "#BDB6A8") for x in range(-100, 960, 150)) + line("M0 250 L960 110", 5, "#BDB6A8")
    n = 6
    for k in range(n):
        x0, x1 = 960 * k / n, 960 * (k + 1) / n
        y = lambda x: 520 - .146 * x                                          # noqa: E731
        c = YELLOW if k % 2 else (INK, "#1A100D")
        s += fill(f"M{x0:.0f} {y(x0) - 54:.0f} L{x1:.0f} {y(x1) - 54:.0f} L{x1:.0f} {y(x1):.0f} L{x0:.0f} {y(x0):.0f} Z", c[0]) + fill(f"M{x0:.0f} {y(x0):.0f} L{x1:.0f} {y(x1):.0f} L{x1:.0f} {y(x1) + 90:.0f} L{x0:.0f} {y(x0) + 90:.0f} Z", c[1])
    s += arrow(560, 850, -112, 230, 40, RED[0])
    leg = line("M250 -40 L290 250", 130, NAVY[0]) + fill("M226 250 L352 236 C370 300 450 316 470 372 L474 400 L240 400 C226 350 220 300 226 250 Z", RED[0]) + fill("M238 384 L476 384 L476 416 L240 416 Z", PALE)
    return on(ROAD, s + shift(leg, -110, 30))


def lane():
    s = box(0, 0, 960, 960, 0, GRASS) + box(100, 0, 760, 960, 0, "#A9B0B7") + box(353, 0, 254, 960, 0, "#F2B632") + box(100, 0, 14, 960, 0, PALE) + box(846, 0, 14, 960, 0, PALE) + dashes(353, 0, 353, 960) + dashes(607, 0, 607, 960)
    s += arrow(480, 330, -90, 180, 34, PALE)
    return on(GRASS, s + top_car(480, 620, 0, RED, 1.15) + top_car(228, 300, 0, (STONE[0], STONE[1]), 1.0) + top_car(732, 700, 0, (STONE[0], STONE[1]), 1.0))


def junction():
    s = box(330, 0, 300, 960, 0, ROAD) + box(0, 330, 960, 300, 0, ROAD) + dashes(480, 0, 480, 320) + dashes(480, 650, 480, 960) + dashes(0, 480, 320, 480) + dashes(650, 480, 960, 480) + "".join(oval(x, y, 74, 74, GREEN[k % 2]) for k, (x, y) in enumerate(((150, 170), (820, 160), (160, 800), (800, 810)))) + box(344, 640, 122, 14, 0, PALE) + box(494, 306, 122, 14, 0, PALE) + box(306, 344, 14, 122, 0, PALE) + box(640, 494, 14, 122, 0, PALE)
    return on(GRASS, s + top_car(405, 800, 0, RED, .78) + top_car(555, 170, 180, NAVY, .78) + top_car(160, 405, 90, YELLOW, .78) + top_car(810, 555, -90, PURPLE, .78) + ring(480, 480, 176, 18, RED[0], 'stroke-dasharray="34 26"'))


def roundabout():
    s = box(400, 0, 160, 960, 0, ROAD) + box(0, 400, 960, 160, 0, ROAD) + oval(480, 480, 320, 320, ROAD) + oval(480, 480, 136, 136, PALE) + oval(480, 480, 122, 122, GREEN[0]) + oval(480, 480, 60, 60, YELLOW[0]) + "".join(oval(480 + 88 * math.cos(a), 480 + 88 * math.sin(a), 17, 17, PALE if k % 2 else RED[0]) for k, a in enumerate(2 * math.pi * j / 10 for j in range(10)))
    for a in (20, 140, 260):
        s += turn(f'<path d="M300 480 A180 180 0 0 1 390 324" fill="none" stroke="{PALE}" stroke-width="20" stroke-linecap="round"/>' + tip(404, 318, -26, PALE), a, 480, 480)
    return on(GRASS, s + top_car(700, 560, 170, RED, .6) + top_car(250, 400, -4, YELLOW, .6) + top_car(440, 860, 0, NAVY, .6))


def flyover():
    s = city(620) + box(0, 620, 960, 340, 0, GRASS) + box(0, 700, 960, 170, 0, ROAD) + dashes(0, 786, 960, 786, 10)
    s += car(250, 850, .62, YELLOW) + car(690, 850, .62, GREEN, True)
    s += "".join(box(x - 34, 430, 68, 330, 0, "#B9BEC3") + box(x - 74, 420, 148, 40, 6, "#A3AAB1") for x in (150, 480, 810))
    s += fill("M0 380 L960 380 L960 440 L0 440 Z", "#C9CED2") + box(0, 336, 960, 50, 0, "#A3AAB1") + "".join(box(20 + 80 * k, 300, 10, 44, 0, "#A3AAB1") for k in range(12)) + line("M0 300 L960 300", 12, "#A3AAB1")
    return on(AIR, s + car(300, 336, .62, RED) + bus(690, 340, .5, NAVY) + box(0, 326, 960, 26, 0, "#D9DDE0"))


def speed_bump():
    s = box(0, 0, 960, 500, 0, AIR) + city(500) + box(0, 500, 960, 60, 0, GRASS) + box(0, 560, 960, 400, 0, ROAD)
    s += car(250, 640, .98, RED)
    hump = "M330 780 C420 640 760 640 850 780 Z"
    s += f'<clipPath id="sb"><path d="{hump}"/></clipPath><g clip-path="url(#sb)">' + box(300, 600, 600, 200, 0, YELLOW[0]) + "".join(fill(f"M{330 + 130 * k} 790 L{395 + 130 * k} 790 L{435 + 130 * k} 620 L{370 + 130 * k} 620 Z", INK) for k in range(5)) + "</g>"
    return on(ROAD, s + box(310, 776, 560, 14, 7, ROAD2) + arrow(600, 330, 90, 210, 36, RED[0]))


def pothole():
    s = dashes(0, 300, 960, 300, 24)
    s += fill("M190 600 C170 500 290 450 420 470 C500 430 680 450 750 520 C840 580 800 700 690 730 C600 800 420 800 330 750 C240 730 190 690 190 600 Z", "#5A636C") + fill("M240 610 C240 540 330 500 430 516 C520 480 660 500 712 556 C770 610 730 680 650 700 C560 750 430 750 350 710 C280 690 240 660 240 610 Z", "#4A3A30") + fill("M290 640 C360 600 600 590 700 630 C680 680 640 690 600 706 C520 740 430 736 360 706 C320 690 300 670 290 640 Z", WATER2) + line("M400 650 Q460 636 520 650 M560 676 Q600 666 640 676", 10, WATER3)
    s += line("M210 560 L120 500 L60 520 M770 540 L850 470 L920 480 M740 720 L820 790 L810 850 M300 740 L240 830 M500 460 L480 400 L520 360", 12, "#4F5861") + "".join(oval(x, y, r, r * .7, "#5A636C") for x, y, r in ((160, 700, 24), (860, 640, 20), (560, 800, 22), (330, 440, 18), (700, 440, 16)))
    return on(ROAD, s)


def signboard():
    s = box(0, 700, 960, 260, 0, GRASS) + fill("M330 960 L440 700 L520 700 L630 960 Z", ROAD) + box(180, 140, 30, 640, 6, STEEL2) + box(750, 140, 30, 640, 6, STEEL2) + box(110, 170, 740, 400, 30, PALE) + box(126, 186, 708, 368, 22, GREEN[1])
    s += line("M300 480 L300 280 M300 280 L236 344 M300 280 L364 344", 40, PALE) + line("M560 480 L560 370 Q560 320 610 320 L720 320 M720 320 L660 262 M720 320 L660 378", 40, PALE)
    return on(AIR, s)


def petrol_pump():
    s = box(0, 780, 960, 180, 0, STONE[0]) + box(230, 150, 390, 650, 36, RED[0]) + box(210, 780, 430, 50, 10, SLATE) + box(280, 210, 290, 190, 16, SLATE) + box(304, 232, 242, 66, 6, "#D7EEF6") + box(304, 316, 242, 60, 6, "#D7EEF6") + "".join(box(318 + 56 * k, 244, 40, 42, 4, "#5B8DBD") for k in range(4)) + "".join(box(318 + 56 * k, 326, 40, 40, 4, "#5B8DBD") for k in range(3)) + drop(425, 560, 2.6, PALE) + box(230, 690, 390, 44, 0, YELLOW[0])
    s += f'<path d="M620 300 C760 280 780 420 770 560 C760 720 860 740 850 560 L840 420" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>' + at(box(-34, -90, 68, 150, 16, GREEN[0]) + line("M0 -80 L-10 -150 L-70 -190", 30, STEEL2) + line("M-34 0 L-66 0 L-66 -60 L-34 -60", 12, INK), 836, 400, 1.0)
    return on(CREAM, s)


def bus_stop():
    s = box(0, 700, 960, 60, 0, EDGE) + box(0, 760, 960, 200, 0, ROAD) + box(80, 260, 480, 40, 10, NAVY[0]) + line("M120 300 L120 710 M520 300 L520 710", 18, SLATE) + box(130, 320, 380, 250, 0, "#E8F4FA") + box(170, 590, 310, 24, 6, WOOD[0]) + line("M200 612 L200 700 M450 612 L450 700", 16, WOOD[1])
    a, b = woman(.62), he_(.6)
    s += a.draw(dict(x=280, y=584, lean=-2, ua=30, la=70, ua2=26, la2=66, th=84, sh=4)) + b.draw(stand(b, dict(th=4, sh=0, th2=-6, sh2=-8), 716, 610))
    s += line("M790 740 L790 260", 26, SLATE) + box(670, 110, 240, 210, 30, NAVY[0]) + at(bus(0, 0, .31, (PALE, STONE[0])).replace("#D7EEF6", NAVY[0]), 792, 262)
    return on(AIR, s)


def traffic_jam():
    s = "".join(box(x, 0, 14, 960, 0, PALE) for x in (0, 946)) + dashes(320, 0, 320, 960) + dashes(640, 0, 640, 960)
    cs = (RED, YELLOW, NAVY, GREEN, PURPLE, ORANGE, (PALE, STONE[0]), RED, NAVY, YELLOW)
    for k in range(3):
        for j in range(4):
            s += top_car(162 + 318 * k, 110 + 268 * j + (0, -60, 40)[k], (0, 3, -3)[(k + j) % 3], cs[(k * 4 + j * 3) % 10], .9)
    return on(ROAD, s)


def level_crossing():
    s = box(0, 560, 960, 400, 0, GRASS) + fill("M330 960 L440 560 L560 560 L690 960 Z", ROAD) + box(0, 640, 960, 70, 0, "#A98F70") + "".join(box(20 + 70 * k, 634, 30, 84, 4, WOOD[1]) for k in range(14)) + box(0, 650, 960, 12, 0, STEEL2) + box(0, 690, 960, 12, 0, STEEL2)
    s += box(-60, 330, 760, 300, 40, NAVY[0]) + "".join(box(0 + 160 * k, 390, 110, 100, 12, "#D7EEF6") for k in range(4)) + fill("M640 330 L700 330 C790 340 830 460 830 560 L830 630 L640 630 Z", RED[0]) + fill("M690 380 L724 386 C756 410 770 450 776 490 L690 490 Z", "#D7EEF6") + box(-60, 570, 890, 26, 0, YELLOW[0]) + "".join(oval(80 + 130 * k, 640, 34, 34, INK) for k in range(6))
    s += box(170, 740, 40, 170, 6, SLATE) + turn(box(170, 740, 620, 40, 8, PALE) + "".join(fill(f"M{230 + 130 * k} 740 l60 0 l-26 40 l-60 0 Z", RED[0]) for k in range(5)), 0, 190, 760) + oval(190, 720, 34, 34, RED[0])
    return on(AIR, s)


def footbridge():
    s = city(600) + box(0, 640, 960, 320, 0, ROAD) + dashes(0, 800, 960, 800) + car(300, 780, .7, YELLOW) + car(700, 920, .8, GREEN, True)
    s += box(150, 330, 660, 54, 0, RED[1]) + box(120, 360, 40, 420, 0, SLATE) + box(800, 360, 40, 420, 0, SLATE) + line("M150 230 L810 230", 16, RED[0]) + "".join(line(f"M{160 + 59 * k} 230 L{160 + 59 * k} 336", 9, RED[0]) for k in range(12))
    s += fill("M140 330 L140 384 L-60 600 L-60 520 Z", RED[1]) + fill("M820 330 L820 384 L1020 600 L1020 520 Z", RED[1])
    a, b = girl(.31), he_(.32)
    return on(AIR, s + a.draw(stand(a, gait(.12, 22, 34, 16, 14), 330, 400)) + b.draw(stand(b, gait(.6, 22, 34, 16, 14), 330, 590)) + line("M150 262 L810 262", 9, RED[0]))


def streetlight():
    s = oval(330, 960, 330, 90, "#5B6A92") + fill("M250 250 L450 250 L680 960 L40 960 Z", "#A79F7E") + oval(360, 960, 330, 60, "#E9D89E") + line("M730 960 L730 210 Q730 130 650 130 L450 160", 30, STEEL2) + box(660, 860, 140, 100, 12, "#7D8B95") + fill("M250 220 C260 160 440 130 480 160 L470 220 Z", SLATE) + oval(360, 226, 104, 28, YELLOW[0]) + "".join(star(x, y, .6, "#FCEBB8") for x, y in ((120, 180), (860, 260), (570, 330), (880, 520), (90, 420)))
    return on("#33456B", s)


def tunnel():
    s = box(0, 600, 960, 360, 0, GRASS) + fill("M-40 700 C60 300 240 130 480 130 C720 130 900 300 1000 700 Z", GREEN[0]) + fill("M600 146 C800 190 920 360 1000 700 L820 700 C800 460 740 260 600 146 Z", GREEN[1])
    s += fill("M220 720 L220 520 C220 260 740 260 740 520 L740 720 Z", STONE[1]) + fill("M270 720 L270 530 C270 320 690 320 690 530 L690 720 Z", "#22282F") + fill("M270 720 L690 720 L880 960 L80 960 Z", ROAD) + fill("M430 600 L530 600 L690 720 L270 720 Z", "#3A424C") + "".join(oval(480 + g * (150 - 34 * k), 470 + 34 * k, 13 - 3 * k, 9 - 2 * k, YELLOW[0]) for g in (-1, 1) for k in range(3)) + line("M480 730 L480 790 M480 830 L480 920", 18, PALE)
    s += at(box(-90, -90, 180, 110, 30, RED[0]) + fill("M-66 -84 L-46 -140 L46 -140 L66 -84 Z", "#D7EEF6") + oval(-62, -40, 20, 16, "#FFD0C8") + oval(62, -40, 20, 16, "#FFD0C8") + box(-84, 10, 34, 34, 6, INK) + box(50, 10, 34, 34, 6, INK), 370, 800, .9)
    return on(AIR, s)


def toll_booth():
    s = city(560) + box(0, 560, 960, 400, 0, ROAD) + box(80, 170, 800, 80, 10, YELLOW[0]) + "".join(oval(x, 210, 24, 24, c) for x, c in ((230, GREEN[0]), (730, RED[0]))) + box(560, 250, 230, 540, 10, NAVY[0]) + box(590, 330, 170, 180, 8, "#D7EEF6") + box(560, 520, 230, 30, 0, PALE) + line("M130 250 L130 800", 24, SLATE)
    m_ = Person(WHEAT, BLACK, "short", GREEN, NAVY, view="front", size=.6, big_head=1.2)
    s += '<clipPath id="tb"><rect x="590" y="330" width="170" height="180"/></clipPath><g clip-path="url(#tb)">' + m_.draw(dict(x=676, y=610, ua=10, la=5)) + "</g>"
    s += car(300, 830, 1.0, RED) + line("M560 560 L500 566", 40, WHEAT[0]) + money(470, 566, .6, -8) + box(520, 690, 40, 110, 6, SLATE)
    bar_ = box(0, -16, 420, 32, 8, PALE) + "".join(fill(f"M{50 + 100 * k} -16 l44 0 l-20 32 l-44 0 Z", RED[0]) for k in range(4))
    return on(AIR, s + at(bar_, 540, 716, 1.0, -4))


def cone():
    c = lambda x, y, z: at(fill("M-46 -330 Q0 -350 46 -330 L130 0 L-130 0 Z", ORANGE[0]) + fill("M-76 -214 L76 -214 L98 -128 L-98 -128 Z", PALE) + fill("M10 -342 L46 -330 L130 0 L60 0 Z", ORANGE[1], 'fill-opacity=".6"') + box(-180, -10, 360, 46, 12, ORANGE[1]), x, y, z)     # noqa: E731
    return on(AIR, box(0, 560, 960, 400, 0, ROAD) + dashes(0, 640, 960, 640) + c(790, 640, .6) + c(620, 710, .8) + c(340, 820, 1.55))


TILES = things(("traffic light", traffic_light), ("zebra crossing", zebra), ("pavement", pavement), ("kerb", kerb), ("lane", lane), ("junction", junction), ("roundabout", roundabout), ("flyover", flyover),
               ("speed bump", speed_bump), ("pothole", pothole), ("signboard", signboard), ("petrol pump", petrol_pump), ("bus stop", bus_stop), ("traffic jam", traffic_jam),
               ("level crossing", level_crossing), ("footbridge", footbridge), ("streetlight", streetlight), ("tunnel", tunnel), ("toll booth", toll_booth), ("traffic cone", cone))

if __name__ == "__main__":
    save("road-and-traffic", TILES)
