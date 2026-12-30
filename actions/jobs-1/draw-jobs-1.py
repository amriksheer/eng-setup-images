#!/usr/bin/env python3
"""Draws the first twenty "Jobs", one still picture each, 960 x 960 WebP with no words.

One person from the waist up, in the clothes of the job, with the one thing that says which job it is.
Run: python3 draw-jobs-1.py        the grid: python3 ../build-grid-gif.py jobs-1
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

kit = load("tools_set", "tools", "draw-tools.py")

TITLE = "Jobs 1"
COLS = 4
STILL = True

CREAM, SKY, MINT, PINK, LILAC, SAND = "#FBEFD2", "#D3E7F2", "#D5EBD8", "#FBE0DA", "#E6DEF3", "#F3E1BF"
STEEL, STEEL2, STEEL3, DARK_ = kit.STEEL, kit.STEEL2, kit.STEEL3, kit.DARK_
KHAKI, COAT, BLUE = ("#C2A468", "#A58850"), ("#FFFFFF", "#D9E0E5"), ("#5B8DBD", "#3C6E9F")


def tool(name, x, y, z=.5, a=0, hole=None):
    """A thing from the tools set, without its background."""
    s = getattr(kit, name)().split("/>", 1)[1]
    return at(shift(s.replace(kit.CREAM, hole or "#FFFFFF"), -480, -484), x, y, z, a)


def hand_(x, y, skin, r=44):
    return oval(x, y, r, r, skin[0])


def worker(back, skin, hair, style, cloth, left=None, right=None, x=480, y=316, z=1.75, sleeve="long", hat="", chest="", behind="", item="", over="", extra="", mouth=None, look=(0, 0), wide=1.0):
    """left and right are the hands on the picture's left and right: (x, y), with an elbow (ex, ey) if the arm bends another way.
    behind is drawn first, chest over the clothes, item under the hands, over on top of everything."""
    c, d = cloth
    s = box(0, 0, 960, 960, 0, back) + behind
    if style == "long":                                                       # the hair hangs behind the neck
        s += at(fill("M-74 -20 C-88 60 -84 110 -74 132 L74 132 C84 110 88 60 74 -20 Z", hair[0]), x, y, z)
        style = "short"
    s += line(f"M{x} {y + 90} L{x} {y + 210}", 78, skin[1])
    w = 176 * wide
    s += fill(f"M{x - w} 980 L{x - w * 1.0:.0f} {y + 320} C{x - w * 1.02:.0f} {y + 226} {x - 110} {y + 206} {x - 46} {y + 180} Q{x} {y + 224} {x + 46} {y + 180} C{x + 110} {y + 206} {x + w * 1.02:.0f} {y + 226} {x + w * 1.0:.0f} {y + 320} L{x + w} 980 Z", c)
    s += chest + at(big_front(skin, hair, style, mouth=mouth or lips("smile", .9), extra=extra, look=look), x, y, z) + at(hat, x, y, z)
    arms, hands = "", ""
    for k, h in ((-1, left), (1, right)):
        if not h:
            arms += line(f"M{x + k * w * .86:.0f} {y + 290} L{x + k * w * 1.06:.0f} {y + 460} L{x + k * w * 1.06:.0f} 980", 84, d)
            continue
        sx, sy = x + k * w * .84, y + 282
        ex, ey = (h[2], h[3]) if len(h) > 2 else (sx + k * 56, max(sy + 150, (sy + h[1]) / 2 + 60))
        q = .72 if sleeve == "long" else 0
        arms += line(f"M{sx:.0f} {sy} L{ex:.0f} {ey:.0f} L{h[0]} {h[1]}", 62, skin[0])
        arms += line(f"M{sx:.0f} {sy} L{ex:.0f} {ey:.0f}" + (f" L{ex + (h[0] - ex) * q:.0f} {ey + (h[1] - ey) * q:.0f}" if q else ""), 84, d) if q else line(f"M{sx:.0f} {sy} L{sx + (ex - sx) * .62:.0f} {sy + (ey - sy) * .62:.0f}", 88, d)
        hands += hand_(h[0], h[1], skin)
    return s + arms + item + hands + over


def coat(x=480, y=316, inside=BLUE):
    """The open front of a white coat."""
    return fill(f"M{x - 50} {y + 178} L{x} {y + 420} L{x + 50} {y + 178} Q{x} {y + 224} {x - 50} {y + 178} Z", inside[0]) + line(f"M{x - 60} {y + 184} L{x} {y + 420} L{x} 980 M{x + 60} {y + 184} L{x} {y + 420}", 9, COAT[1])


def apron(c, x=480, y=316, w=118):
    return fill(f"M{x - w * .7:.0f} {y + 290} L{x + w * .7:.0f} {y + 290} L{x + w * 1.2:.0f} 980 L{x - w * 1.2:.0f} 980 Z", c) + line(f"M{x - w * .6:.0f} {y + 296} L{x - 52} {y + 186} M{x + w * .6:.0f} {y + 296} L{x + 52} {y + 186}", 16, c)


def shirt(c2, x=480, y=316, buttons=INK):
    """A collar and a row of buttons."""
    return fill(f"M{x - 60} {y + 172} L{x} {y + 230} L{x - 52} {y + 276} Z M{x + 60} {y + 172} L{x} {y + 230} L{x + 52} {y + 276} Z", c2) + line(f"M{x} {y + 232} L{x} 980", 6, c2) + "".join(oval(x, y + 290 + 70 * k, 7, 7, buttons) for k in range(5))


def cap(c, band, badge=True):
    """A cap with a peak, in the small units of the big head."""
    s = fill("M-78 -44 C-100 -112 -50 -124 0 -124 C50 -124 100 -112 78 -44 Z", c) + box(-74, -60, 148, 24, 6, band) + fill("M-64 -38 Q0 -56 64 -38 Q0 -10 -64 -38 Z", INK)
    return s + (oval(0, -82, 13, 13, YELLOW[0]) if badge else "")


def helmet(c):
    return fill("M-76 -36 C-80 -140 80 -140 76 -36 Z", c[0]) + box(-90, -46, 180, 20, 10, c[1]) + box(-12, -120, 24, 74, 10, c[1])


def doctor():
    steth = line("M424 500 C420 640 470 700 520 700 M536 500 C560 600 560 640 556 690", 14, DARK_) + oval(556, 706, 26, 26, STEEL2) + oval(556, 706, 15, 15, STEEL3)
    board = turn(box(200, 560, 220, 290, 14, WOOD[1]) + box(218, 590, 184, 244, 6, PALE) + box(270, 546, 80, 36, 10, STEEL2) + "".join(line(f"M240 {640 + 44 * k} L380 {640 + 44 * k}", 9, STEEL) for k in range(4)), -8, 310, 700)
    return worker(MINT, WHEAT, BLACK, "short", COAT, left=(400, 800, 250, 760), right=None, chest=coat() + steth, item=board, extra="glasses")


def nurse():
    cap_ = fill("M-56 -72 L-40 -118 L40 -118 L56 -72 Q0 -92 -56 -72 Z", PALE) + box(-5, -112, 10, 28, 2, RED[0]) + box(-14, -103, 28, 10, 2, RED[0])
    tray = box(250, 700, 330, 24, 10, STEEL2) + box(290, 610, 60, 92, 10, "#B9743F") + box(296, 590, 48, 30, 6, PALE) + box(300, 640, 40, 34, 2, PALE) + at(box(-90, -14, 130, 28, 6, "#DFF1F5") + box(-30, -14, 70, 28, 0, "#5FA9DC") + line("M40 0 L110 0", 7, STEEL2) + line("M-90 0 L-130 0 M-130 -18 L-130 18", 10, STEEL2), 460, 680, 1, -4)
    return worker(PINK, BROWN, BLACK, "bun", BLUE, left=(300, 740, 270, 760), right=(560, 740, 700, 780), hat=cap_, chest=fill("M420 496 L480 560 L540 496 L560 520 L480 620 L400 520 Z", PALE), item=tray, extra="earring")


def teacher():
    board = box(40, 110, 400, 330, 14, WOOD[1]) + box(62, 132, 356, 286, 4, "#2F6B4F") + line("M110 340 L170 210 L230 340 Z", 10, PALE) + ring(310, 250, 48, 10, PALE) + line("M260 350 L380 350", 10, PALE)
    sari = fill("M640 520 C560 560 480 700 440 980 L640 980 C650 860 700 700 716 560 Z", YELLOW[0]) + line("M640 520 C560 560 480 700 440 980", 14, YELLOW[1])
    return worker(CREAM, WHEAT, BLACK, "bun", PURPLE, x=600, left=(330, 470, 400, 660), right=(640, 780, 800, 760), sleeve="short", behind=board, chest=sari, item=line("M330 490 L250 330", 13, WOOD[0]) + turn(box(560, 660, 150, 190, 8, RED[0]) + box(572, 660, 12, 190, 0, PALE), 8, 640, 760), extra="earring bindi glasses")


def farmer():
    s = "".join(line(f"M{x} 980 L{x + 8} {640 + 30 * (x % 3)}", 10, YELLOW[1]) + oval(x + 8, 620 + 30 * (x % 3), 15, 42, YELLOW[0]) for x in range(20, 960, 46))
    sheaf = at("".join(line(f"M0 120 Q{a * .4:.0f} 0 {a} -130", 9, YELLOW[1]) + at(oval(0, 0, 13, 36, YELLOW[0]), a * 1.08, -160, 1, a * .3) for a in (-80, -50, -24, 0, 24, 50, 80)) + box(-34, 20, 68, 30, 10, RED[0]) + "".join(line(f"M0 40 L{a} 150", 9, YELLOW[1]) for a in (-40, -14, 14, 40)), 690, 640, 1.1, 10)
    return worker(SKY, BROWN, RED, "turban", WHITE, left=(270, 700, 250, 760), right=(690, 700, 740, 760), behind=s, extra="moustache", item=tool("sickle", 230, 560, .62, -10) + sheaf, chest=shirt(WHITE[1], buttons="#B9A98D"))


def driver():
    wheel_ = ring(480, 800, 190, 40, DARK_) + line("M300 790 L660 790 M480 800 L480 980", 34, DARK_) + oval(480, 800, 60, 52, "#4A6078")
    window = box(60, 110, 840, 420, 40, "#BFE0EE") + fill("M60 440 L900 440 L900 530 L60 530 Z", "#A9D08A") + line("M60 530 L900 530", 40, STEEL2)
    return worker("#8A96A3", DARK, BLACK, "short", KHAKI, left=(310, 740, 230, 860), right=(650, 740, 730, 860), sleeve="short", behind=window, item=wheel_, hat=cap(KHAKI[0], KHAKI[1], False), chest=shirt(KHAKI[1]), extra="moustache")


def cook():
    hat = box(-58, -96, 116, 52, 8, PALE) + oval(-40, -120, 38, 34, PALE) + oval(40, -120, 38, 34, PALE) + oval(0, -134, 44, 38, PALE) + line("M-30 -92 L-30 -64 M0 -92 L0 -64 M30 -92 L30 -64", 4, STONE[0])
    pan = fill("M120 660 L420 660 C410 760 360 790 270 790 C180 790 130 760 120 660 Z", DARK_) + oval(270, 660, 150, 34, "#4A6078") + oval(270, 660, 126, 24, YELLOW[0]) + "".join(oval(x, y, 14, 8, c) for x, y, c in ((220, 656, RED[0]), (290, 666, GREEN[0]), (330, 654, RED[0]), (250, 670, GREEN[0]))) + line("M418 690 L500 720", 26, WOOD[1])
    pan += "".join(line(f"M{x} 600 q-20 -30 0 -60 t0 -60", 11, STONE[0]) for x in (220, 300))
    return worker(CREAM, FAIR, BLACK, "short", COAT, y=340, left=(480, 720, 330, 840), right=(690, 600, 740, 740), hat=hat, item=pan + line("M690 640 L690 470", 18, STEEL2) + oval(690, 440, 44, 36, STEEL2), chest="".join(oval(x, y, 9, 9, DARK_) for x in (440, 520) for y in (580, 650)) + line("M420 500 Q480 560 540 500", 24, RED[0]), extra="moustache")


def tailor():
    tape = line("M400 500 C380 600 410 680 400 760 M560 500 C580 600 550 660 566 740", 26, YELLOW[0]) + "".join(line(f"M{390 + 2 * (k % 2)} {540 + 40 * k} l14 0 M{560} {540 + 36 * k} l14 0", 5, INK) for k in range(6))
    m = box(0, 860, 960, 120, 0, WOOD[1]) + box(220, 820, 520, 44, 10, DARK_) + fill("M640 820 L640 640 Q640 610 610 610 L380 610 Q340 610 320 640 L320 700 L380 700 L380 680 L560 680 L570 820 Z", INK) + line("M350 700 L350 790", 14, STEEL2) + oval(690, 690, 56, 56, STEEL2) + oval(690, 690, 38, 38, INK) + line("M420 640 L540 640", 10, YELLOW[0]) + box(450, 570, 26, 44, 4, RED[0])
    return worker(LILAC, WHEAT, GREY, "bald", BLUE, left=(290, 800, 200, 740), right=(720, 650, 780, 760), sleeve="short", chest=shirt(BLUE[1]) + tape, item=m + fill("M100 806 Q240 770 340 806 L340 850 Q200 900 60 870 Z", RED[0]), extra="glasses moustache")


def barber():
    man = at(big_front(FAIR, BLACK, "short", mouth=lips("smile", .6)), 330, 640, 1.5) + fill("M110 980 C120 830 220 770 280 760 Q330 800 380 760 C450 770 540 830 550 980 Z", "#8CC8EE") + line("M280 764 Q330 800 380 764", 12, PALE)
    return worker(SKY, BROWN, BLACK, "short", WHITE, x=620, y=300, left=(410, 470, 420, 640), right=(560, 640, 800, 720), sleeve="short", over=man + tool("scissors", 380, 420, .3, 150) + hand_(410, 466, BROWN, 38) + turn(box(450, 600, 130, 26, 4, INK) + "".join(line(f"M{460 + 13 * k} 624 L{460 + 13 * k} 650", 6, INK) for k in range(9)), 10, 510, 620) + hand_(580, 640, BROWN, 40), chest=shirt(WHITE[1]), extra="moustache")


def carpenter():
    plank = box(80, 760, 800, 70, 6, WOOD[0]) + line("M120 786 L420 790 M520 800 L840 796", 6, WOOD[1]) + box(180, 830, 60, 150, 0, WOOD[1]) + box(720, 830, 60, 150, 0, WOOD[1])
    return worker(MINT, DARK, BLACK, "short", ORANGE, left=(250, 740, 230, 700), right=(700, 640, 760, 720), sleeve="short", chest=apron(NAVY[0]), item=plank + tool("saw", 560, 700, .62, 14), extra="moustache", hat=line("M-64 -40 Q0 -64 64 -40", 14, RED[0]) + line("M50 -36 L72 -58", 9, YELLOW[0]))


def plumber():
    pipe = line("M700 200 L700 420 L860 420", 60, STEEL2, 'style="stroke-linecap:butt"') + box(660, 180, 80, 40, 6, "#7D8B95") + box(664, 400, 74, 60, 6, "#7D8B95") + line("M860 390 L860 540", 60, STEEL2, 'style="stroke-linecap:butt"') + box(816, 520, 88, 34, 6, "#7D8B95") + "".join(fill(f"M{860} {590 + 90 * k} q26 34 0 50 q-26 -16 0 -50 Z", "#5FA9DC") for k in range(3)) + fill("M700 200 L700 80", INK)
    return worker(SKY, WHEAT, BLACK, "short", RED, x=400, left=(230, 760, 180, 700), right=(660, 540, 640, 700), sleeve="short", behind=pipe, chest=apron(NAVY[0], 400), hat=cap(NAVY[0], NAVY[1], False), item=tool("spanner", 690, 470, .5, -38, SKY) + box(120, 780, 240, 150, 14, RED[1]) + line("M180 780 Q240 720 300 780", 20, DARK_))


def electrician():
    bulb = oval(720, 330, 92, 96, "#FBE58A") + fill("M680 400 L760 400 L750 460 L690 460 Z", "#FBE58A") + box(688, 452, 64, 50, 8, STEEL2) + line("M700 340 L712 390 L728 390 L740 340", 7, ORANGE[1]) + "".join(line(f"M{720 + 124 * math.cos(a):.0f} {330 + 124 * math.sin(a):.0f} L{720 + 164 * math.cos(a):.0f} {330 + 164 * math.sin(a):.0f}", 14, YELLOW[0]) for a in (math.pi * k / 4 for k in (-3, -2, -1, 0, 4)))
    wire = line("M180 980 C60 860 300 800 210 700", 16, INK) + line("M210 700 L196 640 M210 700 L236 646", 8, ORANGE[1])
    return worker(LILAC, BROWN, BLACK, "short", BLUE, x=420, left=(210, 720, 200, 800), right=(720, 520, 700, 700), hat=helmet(YELLOW), item=bulb + wire, chest=box(300, 760, 240, 40, 8, WOOD[1]) + box(330, 780, 60, 110, 8, WOOD[1]) + line("M350 790 L350 730 M374 790 L374 740", 14, RED[0]) + box(430, 780, 80, 90, 8, WOOD[1]))


def painter():
    wall = box(0, 0, 960, 960, 0, "#F3E7D2") + fill("M520 0 L960 0 L960 960 L700 960 L700 620 L520 620 Z", "#7DBCE3")
    return worker("#F3E7D2", FAIR, BLACK, "short", COAT, x=350, left=(200, 760, 160, 760), right=(650, 560, 610, 720), behind=wall, chest=apron("#5B8DBD", 350) + "".join(oval(x, y, 12, 10, c) for x, y, c in ((310, 700, YELLOW[0]), (400, 760, RED[0]), (330, 830, GREEN[0]))),
                  hat=fill("M-74 -30 C-80 -110 80 -110 74 -30 Q0 -60 -74 -30 Z", RED[0]) + box(-80, -46, 160, 18, 9, RED[1]), item=box(500, 400, 330, 110, 26, "#3E8EC4") + box(500, 400, 330, 32, 16, "#5FA9DC") + line("M830 452 L880 452 L880 560 L650 560 L650 640", 16, STEEL2) + box(630, 600, 40, 120, 14, RED[0]) + box(110, 770, 170, 150, 10, STEEL2) + box(110, 770, 170, 40, 6, "#3E8EC4") + line("M120 780 Q195 690 270 780", 9, DARK_))


def mechanic():
    tyre = oval(720, 760, 190, 190, INK) + ring(720, 760, 160, 10, "#55616D", 'stroke-dasharray="24 22"') + oval(720, 760, 112, 112, STEEL) + oval(720, 760, 40, 40, STEEL2) + "".join(oval(720 + 74 * math.cos(a), 760 + 74 * math.sin(a), 14, 14, DARK_) for a in (2 * math.pi * k / 5 for k in range(5)))
    return worker(CREAM, WHEAT, BLACK, "short", NAVY, x=400, left=(210, 560, 180, 720), right=(640, 600, 660, 660), sleeve="short", chest=line("M400 500 L400 980", 8, NAVY[1]) + box(300, 600, 70, 60, 6, NAVY[1]) + oval(470, 660, 28, 18, INK, 'fill-opacity=".5"'), item=tool("spanner", 200, 420, .62, -45, CREAM) + tyre, extra="moustache", over=at(oval(0, 0, 22, 12, INK, 'fill-opacity=".45"'), 460, 340, 1, 20))


def postman():
    bag = line("M360 500 L640 860", 28, WOOD[1]) + box(560, 720, 270, 210, 20, WOOD[1]) + fill("M560 740 L830 740 L830 800 Q695 870 560 800 Z", WOOD[0]) + box(680, 800, 30, 40, 6, YELLOW[0])
    letters = "".join(turn(box(170, 560, 220, 140, 6, PALE if k else CREAM) + line("M172 562 L280 640 L388 562", 8, RED[0] if k else STEEL2) + box(340, 660, 36, 28, 2, RED[0] if k else PALE), a, 280, 660) for k, a in ((0, -16), (1, 6)))
    return worker(SKY, DARK, GREY, "short", KHAKI, left=(300, 720, 260, 780), right=None, chest=shirt(KHAKI[1]) + bag, item=letters, hat=cap(KHAKI[0], RED[0]), extra="moustache")


def police_officer():
    stop = line("M770 640 L770 470", 62, WHEAT[0]) + at(hands_up(WHEAT), 770, 440, .62)
    return worker(LILAC, WHEAT, BLACK, "short", KHAKI, left=None, right=(770, 620, 740, 760), hat=cap(KHAKI[0], NAVY[1]), chest=shirt(KHAKI[1]) + "".join(line(f"M{480 + k * 150} 524 L{480 + k * 100} 510", 26, RED[1]) for k in (-1, 1)) + box(300, 860, 360, 60, 0, INK) + box(450, 856, 60, 68, 8, YELLOW[0]) + poly([(400 + (34 if k % 2 == 0 else 15) * math.sin(math.pi * k / 5), 640 - (34 if k % 2 == 0 else 15) * math.cos(math.pi * k / 5)) for k in range(10)], YELLOW[0]) + box(524, 620, 76, 30, 4, INK), over=stop, extra="moustache", mouth=lips("flat"))


def hands_up(skin):
    """An open hand, palm to us, about 300 high, with its wrist on 0 40."""
    c, d = skin
    s = line("M70 20 C120 -10 140 -50 150 -98", 46, c) + fill("M-86 -80 C-92 10 -74 70 -52 90 L56 90 C84 64 94 0 86 -80 Z", c)
    s += "".join(line(f"M{a} -70 L{b} {t}", 43, c) for a, b, t in ((-64, -84, -200), (-22, -28, -244), (22, 28, -240), (62, 80, -192)))
    return s + line("M-60 -22 Q0 -50 56 -30", 5, d) + line("M56 4 Q14 0 -8 60", 5, d)


def shopkeeper():
    shelf = "".join(box(40, y, 880, 20, 4, WOOD[1]) for y in (280, 480)) + "".join(box(x, y - 104, 74, 104, 14, c) + box(x + 8, y - 124, 58, 26, 6, WOOD[0]) for y in (280, 480) for x, c in ((60, RED[0]), (160, YELLOW[0]), (730, GREEN[0]), (830, ORANGE[0])))
    scale = box(0, 800, 960, 180, 0, WOOD[0]) + box(0, 800, 960, 26, 0, WOOD[1]) + box(130, 760, 200, 44, 10, RED[0]) + line("M230 760 L230 700", 18, STEEL2) + fill("M110 660 L350 660 Q330 710 230 710 Q130 710 110 660 Z", STEEL) + "".join(oval(x, y, 34, 32, RED[0]) for x, y in ((180, 640), (240, 636), (290, 644), (214, 600), (266, 600)))
    bag = fill("M610 640 L790 640 L810 800 L590 800 Z", "#C9A26B") + line("M650 640 Q700 570 750 640", 10, WOOD[1])
    return worker(SAND, FAIR, BLACK, "short", GREEN, left=(390, 780, 270, 760), right=(700, 610, 760, 700), sleeve="short", behind=shelf, chest=shirt(GREEN[1]), item=scale + bag, extra="moustache glasses")


def milkman():
    can = lambda x, y, z: at(fill("M-100 -60 Q-110 -130 -56 -160 L-56 -210 L56 -210 L56 -160 Q110 -130 100 -60 L100 180 L-100 180 Z", STEEL) + fill("M30 -160 Q110 -130 100 -60 L100 180 L50 180 L50 -60 Z", STEEL2) + box(-70, -244, 140, 44, 12, "#7D8B95") + line("M-100 -40 L100 -40 M-100 130 L100 130", 10, STEEL2), x, y, z)
    pour = can(700, 760, 1.05) + fill("M170 600 L330 600 L310 780 L190 780 Z", PALE) + fill("M170 600 L330 600 L326 640 L174 640 Z", "#DFF1F5")
    return worker(SKY, WHEAT, ORANGE, "turban", WHITE, x=440, left=(320, 700, 250, 800), right=(700, 500, 680, 640), item=pour, chest=shirt(WHITE[1], 440, buttons="#B9A98D"), extra="black beard")


def gardener():
    hat = oval(0, -56, 118, 26, YELLOW[1]) + fill("M-62 -60 C-60 -130 60 -130 62 -60 Z", YELLOW[0]) + box(-62, -76, 124, 18, 6, RED[0])
    can = fill("M130 600 L330 600 L340 800 L120 800 Z", GREEN[0]) + line("M330 720 L450 620", 34, GREEN[1]) + fill("M430 580 L490 640 L470 660 L410 604 Z", GREEN[1]) + line("M160 600 Q230 480 300 600", 22, GREEN[1]) + "".join(line(f"M{494 + 26 * k} {656 + 10 * k} l{16} {60}", 9, "#5FA9DC") for k in range(4))
    plant = fill("M520 850 L740 850 L710 980 L550 980 Z", ORANGE[1]) + box(504, 820, 252, 44, 10, ORANGE[0]) + line("M630 820 L630 720", 14, GREEN[1]) + "".join(turn(oval(630, 640, 30, 46, RED[0]), 60 * k, 630, 690) for k in range(6)) + oval(630, 690, 30, 30, YELLOW[0]) + fill("M630 800 q70 -60 110 -20 q-50 50 -110 20 Z", GREEN[0])
    return worker(MINT, BROWN, BLACK, "short", WHITE, x=560, left=(230, 540, 340, 700), right=None, hat=hat, item=can, chest=apron(GREEN[1], 560), over=plant, sleeve="short")


def cleaner():
    mop = line("M250 180 L250 760", 24, WOOD[0]) + box(170, 740, 160, 36, 10, STEEL2) + "".join(line(f"M{186 + 21 * k} 770 Q{170 + 24 * k} 850 {150 + 32 * k} 930", 22, PALE if k % 2 else STONE[0]) for k in range(7))
    bucket = fill("M620 720 L860 720 L830 950 L650 950 Z", RED[0]) + box(606, 700, 268, 36, 14, RED[1]) + "".join(oval(x, y, q, q, PALE) for x, y, q in ((660, 694, 34), (710, 680, 42), (770, 690, 36), (816, 700, 26))) + line("M620 730 Q740 620 860 730", 9, STEEL2)
    return worker(CREAM, DARK, BLACK, "bun", GREEN, left=(250, 640, 240, 740), right=None, item=mop + bucket, sleeve="short", chest=apron(YELLOW[0]), hat=fill("M-72 -20 C-84 -110 84 -110 72 -20 Q0 -58 -72 -20 Z", YELLOW[0]), extra="earring")


def soldier():
    camo = "".join(oval(x, y, a, b, c) for x, y, a, b, c in ((360, 620, 50, 28, "#4F6B35"), (450, 700, 60, 30, "#8A7A4A"), (570, 640, 56, 30, "#4F6B35"), (400, 800, 60, 34, "#4F6B35"), (560, 780, 54, 30, "#8A7A4A"), (480, 880, 70, 34, "#4F6B35"), (350, 720, 30, 20, "#8A7A4A"), (610, 880, 34, 26, "#4F6B35"), (520, 560, 40, 20, "#8A7A4A")))
    hat = fill("M-80 -30 C-90 -130 90 -130 80 -30 Q0 -58 -80 -30 Z", "#6E8B47") + oval(-30, -78, 24, 13, "#4F6B35") + oval(34, -84, 26, 13, "#8A7A4A") + oval(6, -56, 24, 9, "#4F6B35") + box(-88, -42, 176, 16, 8, "#4F6B35")
    return worker(SAND, FAIR, BLACK, "short", ("#6E8B47", "#5B7639"), left=None, right=(606, 268, 800, 480), chest=camo + shirt("#4F6B35"), hat=hat, over=line("M612 262 L560 232", 40, FAIR[0]) + line("M610 280 L566 256", 34, FAIR[0]), extra="moustache", mouth=lips("flat"))


TILES = things(
    ("doctor", doctor), ("nurse", nurse), ("teacher", teacher), ("farmer", farmer), ("driver", driver), ("cook", cook), ("tailor", tailor), ("barber", barber),
    ("carpenter", carpenter), ("plumber", plumber), ("electrician", electrician), ("painter", painter), ("mechanic", mechanic), ("postman", postman), ("police officer", police_officer), ("soldier", soldier),
    ("shopkeeper", shopkeeper), ("milkman", milkman), ("gardener", gardener), ("cleaner", cleaner))

if __name__ == "__main__":
    save("jobs-1", TILES)
