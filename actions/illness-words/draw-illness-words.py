#!/usr/bin/env python3
"""Draws the twenty "Illness words", one still picture each, 960 x 960 WebP with no words: what the ill person feels or shows, not the medicine.

Red glow and red sparks say where it hurts. Run: python3 draw-illness-words.py        the grid: python3 ../build-grid-gif.py illness-words
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from props import *  # noqa: E402,F403

TITLE = "Illness words"
COLS = 4
STILL = True

AQUA, ROSE, LEAF, STRAW, MAUVE = "#CFE6EC", "#F8DAD4", "#D6EAD2", "#F8E8BF", "#E0D8EE"
SPOT = "#D94F3D"


def back(c):
    return box(0, 0, 960, 960, 0, c)


def pain(x, y, r=90, angles=(-60, -20, 20), z=1.0, far=1.25):
    """Where it hurts: a red glow with sparks beside it."""
    b = "M0 -46 L20 -8 L3 -8 L17 38 L-19 -2 L0 -2 L-13 -46 Z"
    s = "".join(oval(x, y, r * k, r * k, SPOT, f'fill-opacity="{o}"') for k, o in ((1, .25), (.68, .35), (.36, .6)))
    return s + "".join(at(fill(b, SPOT), x + r * far * math.cos(math.radians(a)), y + r * far * math.sin(math.radians(a)), z, a + 90) for a in angles)


def tears(x, y):
    return drop(x, y, .8, "#4F9FD8")


SORE = dict(brow=1, angry=-1.6, mouth=lips("frown", 1.2))


def fever():
    hot = ("#E08A5E", "#B96238")
    s = back(STRAW) + big(hot, STONE, 480, 540, 2.8, 5, style="short", eyes=(1, 1), over=lids(.45, hot), brow=2, angry=-1.6, mouth=lips("frown", .9), cheeks=SPOT)
    s += "".join(line(f"M{x} {y} q-26 -36 0 -72 t0 -72", 18, ORANGE[0]) for x, y in ((190, 420), (110, 560), (770, 420), (850, 560)))
    s += "".join(drop(x, y, z, "#4F9FD8") for x, y, z in ((350, 440, 1.1), (610, 450, 1.1), (660, 610, .9), (310, 620, .9)))
    t = turn(box(-24, -150, 48, 260, 24, PALE) + box(-8, -120, 16, 220, 8, STONE[0]) + box(-8, -90, 16, 190, 8, SPOT) + oval(0, 116, 38, 38, SPOT), 0, 0, 0)
    return s + at(t, 800, 300, 1.0) + arrow(880, 400, -90, 200, 22, SPOT)


def cough():
    s = back(MAUVE) + aside(BROWN, RED, 360, 520, 2.8, 12, hair=GREY, style="short", eyes=0, shut="tight", mouth="open", extra="moustache")
    c = BROWN
    s += line("M640 1060 L640 780", 104, c[0]) + line("M646 1100 L640 880", 150, RED[1], BUTT) + fill("M572 690 C586 640 690 640 714 690 C730 750 710 820 660 826 C596 826 566 766 572 690 Z", c[0]) + "".join(line(f"M632 {704 + 36 * k} L{584 + 3 * k} {706 + 36 * k}", 34, c[0]) for k in range(4)) + "".join(line(f"M586 {724 + 36 * k} L634 {722 + 36 * k}", 4, c[1]) for k in range(3))
    s += "".join(line(f"M{x} {y} l{d} {e}", 20, PALE) for x, y, d, e in ((730, 600, 90, -60), (770, 680, 110, -10), (760, 760, 100, 40)))
    return s + "".join(oval(x, y, r, r, PALE) for x, y, r in ((860, 610, 13), (820, 560, 10), (900, 700, 10)))


def sneeze():
    s = back(AQUA) + aside(FAIR, GREEN, 290, 500, 2.8, 16, style="braid", eyes=0, shut="tight", mouth="wide", extra="earring")
    r = ((430, 0, 24), (520, -40, 18), (560, 30, 22), (640, -80, 16), (660, 0, 24), (690, 80, 18), (760, -110, 14), (790, -30, 20), (800, 50, 16), (770, 130, 14), (850, 0, 12), (860, 100, 12), (600, 90, 14))
    s += "".join(oval(x, 640 + y, q, q * .9, WATER if k % 2 else PALE) for k, (x, y, q) in enumerate(r))
    return s + line("M560 520 L700 440 M610 740 L740 810", 20, PALE)


def runny_nose():
    red = oval(0, 24, 17, 13, "#E2604E")
    s = back(LEAF) + big(WHEAT, NAVY, 480, 500, 3.2, -4, style="short", eyes=(.8, .8), brow=2, angry=-1.3, mouth=lips("frown", .8), cheeks="#E2907A", over=red)
    return s + line("M462 606 C456 640 470 660 460 690", 20, WATER) + drop(458, 726, 1.1, WATER) + line("M502 606 C508 630 498 640 502 656", 18, WATER) + oval(462, 604, 9, 6, WHEAT[1]) + oval(500, 603, 9, 6, WHEAT[1])


def headache():
    s = back(ROSE) + who(DARK, BLACK, "short", PURPLE, (300, 360, 120, 540), (660, 360, 840, 540), y=430, z=2.2, eyes=(0, 0), shut="tight", palms=52, brow=-3, angry=.8, mouth=mouth("teeth"), extra="earring")
    return s + pain(480, 262, 110, (-150, -115, -65, -30), 1.4, 1.5)


def earache():
    s = back(STRAW) + big(FAIR, GREEN, 440, 510, 2.8, 14, style="plaits", eyes=(0, .8), shut="tight", **SORE)
    s += line("M860 1040 L760 640", 100, FAIR[0]) + line("M890 1100 L820 850", 146, GREEN[1], BUTT) + fill("M640 520 C640 440 720 420 770 480 C810 540 800 640 750 660 C690 670 640 610 640 520 Z", FAIR[0]) + "".join(line(f"M{690 + 26 * k} 520 L{640 + 24 * k} {430 + 6 * abs(k - 1)}", 32, FAIR[0]) for k in range(3))
    return s + pain(640, 500, 100, (-80, -45, -10), 1.4, 1.75) + tears(310, 560)


def toothache():
    s = back(AQUA) + big(WHEAT, RED, 460, 500, 2.8, 8, style="short", eyes=(0, 0), shut="tight", brow=1, angry=-1.4, mouth=line("M-22 54 Q0 36 20 50", 7, LIP), over=oval(48, 42, 30, 28, WHEAT[0]) + oval(50, 42, 20, 18, SPOT, 'fill-opacity=".5"'))
    s += line("M840 1040 L720 760", 100, WHEAT[0]) + line("M860 1090 L790 900", 146, RED[1], BUTT) + fill("M590 690 C600 620 690 620 730 690 C760 760 720 820 670 810 C620 800 584 760 590 690 Z", WHEAT[0])
    tooth = fill("M-60 -60 C-50 -90 -20 -70 0 -70 C20 -70 50 -90 60 -60 C70 -20 50 0 40 60 C34 86 16 80 12 40 C8 16 -8 16 -12 40 C-16 80 -34 86 -40 60 C-50 0 -70 -20 -60 -60 Z", PALE) + oval(20, -36, 18, 16, SLATE)
    return s + at(tooth, 800, 280, 1.3, 10) + "".join(at(fill("M0 -46 L20 -8 L3 -8 L17 38 L-19 -2 L0 -2 L-13 -46 Z", SPOT), x, y, 1.2, a) for x, y, a in ((690, 210, -50), (900, 200, 50), (910, 350, 110)))


def sore_throat():
    s = back(MAUVE) + big(BROWN, ORANGE, 480, 420, 2.8, 0, style="short", eyes=(.8, .8), **SORE)
    s += pain(480, 700, 84, (), 1)
    c = BROWN
    s += line("M800 1060 L650 830", 96, c[0]) + line("M840 1110 L740 960", 142, ORANGE[1], BUTT) + fill("M560 790 C570 730 650 720 690 780 C710 840 680 880 640 880 C590 876 556 840 560 790 Z", c[0]) + line("M610 780 L540 730 M600 820 L520 780", 34, c[0])
    return s + "".join(at(fill("M0 -46 L20 -8 L3 -8 L17 38 L-19 -2 L0 -2 L-13 -46 Z", SPOT), x, y, 1.4, a) for x, y, a in ((330, 700, -80), (350, 790, -120), (650, 660, 60)))


def stomach_ache():
    s = back(LEAF) + who(FAIR, BLACK, "plaits", YELLOW, (430, 750, 250, 760), (530, 780, 720, 780), y=330, z=1.75, drop_=20, tilt=-6, eyes=(0, 0), shut="tight", brow=1, angry=-1.4, mouth=lips("wail"))
    return s + pain(480, 740, 130, (), 1) + oval(430, 750, 44, 44, FAIR[0]) + oval(530, 780, 44, 44, FAIR[0]) + "".join(at(fill("M0 -46 L20 -8 L3 -8 L17 38 L-19 -2 L0 -2 L-13 -46 Z", SPOT), x, y, 1.3, a) for x, y, a in ((370, 640, -40), (590, 650, 40), (480, 620, 0)))


def backache():
    s = room((STRAW, "#E0C684"), 800)
    w = Person(BROWN, GREY, "bald", BLUE, STONE, view="side", sleeve="short", extra="glasses moustache", shoe=INK, size=1.05)
    q = stand(w, dict(lean=38, head=4, th=16, sh=-6, th2=-6, sh2=-18, ua2=30, la2=20), 822, 420)
    arm_to(w, q, (400, 460), "", False)
    s += shadow(430, 838, 130, "#C9AD66") + w.draw(q)
    s += line("M700 540 L700 830", 18, WOOD[1]) + line("M660 540 Q660 510 700 510 Q720 510 720 530", 18, WOOD[1]) + pain(400, 440, 100, (170, 215, 260), 1.4, 1.5)
    return s


def vomiting():
    g = ("#B9A25E", "#8F7A3E")
    s = back(AQUA) + aside(g, RED, 330, 430, 2.5, 40, style="short", eyes=0, shut="tight", mouth="wide", wide=.8)
    s += fill("M500 640 C560 640 610 700 620 780 L700 780 C700 690 640 590 530 580 Z", "#A9B84A") + oval(660, 700, 14, 12, "#C9D36A") + oval(590, 640, 12, 10, "#C9D36A") + oval(710, 730, 10, 10, "#A9B84A")
    return s + fill("M500 770 L820 770 L790 980 L530 980 Z", NAVY[0]) + oval(660, 770, 160, 30, "#2F5A85") + oval(660, 776, 130, 18, "#A9B84A") + "".join(line(f"M{x} {y} l{d} {e}", 16, PALE) for x, y, d, e in ((720, 560, 50, -40), (780, 640, 60, -16)))


def nausea():
    g = ("#B7B05E", "#8F863E")
    s = back(LEAF) + big(g, PURPLE, 480, 480, 2.9, -7, style="long", eyes=(.7, .7), over=lids(.4, g), brow=2, angry=-1.5, mouth=mouth("wavy"))
    s += line("M740 1050 L590 800", 100, FAIR[0]) + line("M770 1100 L680 930", 146, PURPLE[1], BUTT) + fill("M470 700 C470 640 570 620 620 700 C650 770 620 830 580 830 C510 830 470 770 470 700 Z", FAIR[0]) + "".join(line(f"M560 {690 + 30 * k} L{452 + 8 * k} {664 + 32 * k}", 34, FAIR[0]) for k in range(4))
    c = "M-40 40 C-90 -20 -40 -70 10 -50 C60 -30 50 30 6 26 C-30 20 -20 -20 10 -16"
    return s + at(line(c, 14, "#7D8A3A"), 190, 330, 1.0) + at(line(c, 14, "#7D8A3A"), 790, 300, 1.2, 60) + drop(300, 440, .9, WATER)


def dizziness():
    s = back(MAUVE)
    s += "".join(f'<ellipse cx="480" cy="250" rx="{r}" ry="{r * .26:.0f}" fill="none" stroke="{PALE}" stroke-width="13" stroke-dasharray="60 36"/>' for r in (330,))
    s += big(WHEAT, GREEN, 480, 560, 2.7, -12, style="short", eyes=(1, 1), brow=6, angry=-1, mouth=mouth("wavy"), over="".join(oval(k * 28, 0, 15, 14, PALE) + line(f"M{k * 28 + 1} 1 q6 -6 -1 -8 q-11 0 -9 10 q4 12 17 7 q9 -8 4 -17", 3.4, INK) for k in (-1, 1)))
    s += "".join(star(480 + 330 * math.cos(a), 250 + 86 * math.sin(a), 1.7 + .4 * math.sin(a), YELLOW[0]) for a in (.3, 1.4, 2.6, 3.9, 5.2))
    return s


def fainting():
    s = room((ROSE, "#DFAFA6"), 790) + shadow(560, 826, 250, "#C98F86")
    w = Person(FAIR, BLACK, "braid", GREEN, WHITE, sleeve="short", hem=.5, extra="earring", shoe=INK, size=1.0, big_head=1.1)
    q = dict(x=500, y=600, lean=-58, head=-22, ua=-100, la=-84, ua2=40, la2=20, th=30, sh=4, th2=44, sh2=-6)
    s += w.draw(q, asleep=True)
    s += f'<path d="M250 170 A420 420 0 0 0 130 470" fill="none" stroke="{PALE}" stroke-width="18" stroke-dasharray="2 38" stroke-linecap="round"/>' + arrow(136, 440, 100, 80, 20, PALE)
    return s + "".join(star(x, y, z, YELLOW[0]) for x, y, z in ((200, 290, 1.3), (330, 230, 1.6), (110, 360, 1.0)))


def rash():
    s = back(AQUA) + line("M-60 760 L560 460", 230, FAIR[0]) + line("M-100 800 L160 660", 290, NAVY[0], BUTT) + line("M100 540 L200 800", 26, NAVY[1])
    s += at(fill("M-90 -100 C-20 -130 120 -110 170 -60 C190 0 180 90 130 116 C40 130 -60 120 -90 90 Z", FAIR[0]) + "".join(line(f"M130 {y} L{320 - 16 * abs(k - 1)} {y - 8 + 6 * k}", 48, FAIR[0]) + oval(330 - 16 * abs(k - 1), y - 8 + 6 * k, 13, 12, NAIL[FAIR]) for k, y in enumerate((-72, -20, 32, 82))) + line("M-20 -90 Q60 -170 150 -170", 50, FAIR[0]), 580, 450, 1.0, -26)
    s += "".join(oval(x, y, r, r * .8, SPOT, f'fill-opacity="{o}"') for x, y, r, o in ((400, 550, 130, .22), (400, 550, 90, .25)))
    pts = ((300, 580), (340, 540), (350, 610), (390, 510), (400, 570), (440, 540), (430, 600), (470, 490), (480, 560), (370, 650), (310, 640), (510, 510), (250, 620), (450, 640), (360, 480), (530, 450))
    return s + "".join(oval(x, y, 13 + 3 * (k % 3), 12 + 3 * (k % 3), SPOT) for k, (x, y) in enumerate(pts))


def itching():
    c = BROWN
    s = back(STRAW) + who(c, BLACK, "short", GREEN, None, None, x=250, y=330, z=1.7, sleeve="short", look=(8, 7), brow=-2, angry=.8, mouth=mouth("teeth"))
    s += line("M380 990 L560 700 L900 560", 150, c[0]) + line("M340 1040 L500 800", 200, GREEN[1], BUTT) + fill("M860 500 C930 470 980 480 990 540 L990 640 L900 640 Z", c[0])
    s += oval(700, 640, 120, 60, SPOT, 'fill-opacity=".3"') + "".join(oval(x, y, 14, 12, SPOT) for x, y in ((610, 690), (640, 730), (800, 640), (830, 600), (760, 680), (590, 740)))
    s += "".join(line(f"M{620 + 44 * k} {620 - 18 * k} l-34 84", 13, SPOT) for k in range(4))
    s += line("M470 560 L420 300", 0, c[0]) + line("M430 520 L600 400 L700 440", 92, c[0]) + line("M424 520 L520 452", 120, GREEN[1]) + oval(700, 450, 74, 62, c[0]) + "".join(line(f"M{660 + 34 * k} {460 - 6 * k} Q{640 + 40 * k} {540 - 12 * k} {622 + 44 * k} {612 - 18 * k}", 32, c[0]) + oval(622 + 44 * k, 612 - 18 * k, 9, 11, NAIL[c]) for k in range(4))
    return s + "".join(line(f"M{x} {y} q{d} 26 0 52", 15, PALE) for x, y, d in ((560, 520, -26), (850, 420, 26), (890, 400, 26)))


def chickenpox():
    s = back(ROSE) + who(FAIR, BLACK, "plaits", BLUE, None, None, y=400, z=2.5, eyes=(.9, .9), look=(0, 4), brow=2, angry=-1.5, mouth=lips("frown", 1))
    pts = ((370, 420), (400, 480), (350, 480), (560, 430), (590, 490), (540, 520), (450, 320), (520, 320), (480, 360), (420, 550), (520, 580), (380, 350), (580, 360), (470, 450), (440, 660), (530, 680), (570, 560), (390, 610))
    return s + "".join(oval(x, y, 15, 14, SPOT) + oval(x - 3, y - 4, 5, 4, "#F6A08F") for x, y in pts)


def pink_eye():
    s = back(LEAF) + big(WHEAT, YELLOW, 480, 500, 3.3, 0, style="short", eyes=(1, 1), brow=1, angry=-1.2, mouth=lips("frown", .8))
    x, y = 480 + 28 * 3.3, 500
    s += oval(x, y, 74, 64, SPOT, 'fill-opacity=".45"') + oval(x, y, 48, 38, "#F29C90") + line(f"M{x - 44} {y - 6} q14 10 26 0 M{x + 44} {y - 10} q-12 12 -24 4 M{x + 38} {y + 18} q-12 -6 -20 4 M{x - 38} {y + 18} q10 -8 18 2", 5, SPOT) + oval(x, y, 22, 24, INK) + line(f"M{x - 50} {y + 26} Q{x} {y + 56} {x + 50} {y + 26}", 13, "#B53A2B")
    return s + drop(x + 40, y + 100, 1.0, "#4F9FD8") + drop(x + 24, y + 180, .8, "#4F9FD8") + arrow(900, 330, 145, 110, 20, SPOT)


def shivering():
    cold = ("#A9B7C9", "#7F8FA6")
    s = back("#C6D9EA")
    s += who(cold, BLACK, "short", ORANGE, (610, 740, 300, 790), (350, 740, 660, 790), y=360, z=1.9, eyes=(1.1, 1.1), brow=4, angry=-1.5, mouth=mouth("teeth"))
    s += "".join(line(f"M{480 + k * d} {y} q{k * 22} 24 0 48 t0 48 t0 48", 16, PALE) for k in (-1, 1) for d, y in ((230, 280), (300, 320), (330, 640)))
    flake = "".join(line(f"M0 0 L{60 * math.cos(math.radians(a)):.0f} {60 * math.sin(math.radians(a)):.0f}", 10, PALE) for a in range(0, 360, 60))
    return s + at(flake, 130, 200, 1.0) + at(flake, 840, 190, .9, 20) + at(flake, 90, 560, .7) + at(flake, 880, 560, .7)


def breathlessness():
    s = back(AQUA) + who(DARK, BLACK, "short", RED, (560, 640, 420, 800), (720, 900, 760, 760), x=560, y=350, z=1.9, sleeve="short", eyes=(1, 1), brow=6, angry=-1.6, mouth=lips("open", .9))
    s += pain(560, 640, 110, (), 1) + oval(560, 640, 50, 48, DARK[0])
    for x, y, r in ((390, 520, 40), (330, 540, 48), (264, 516, 34), (300, 480, 36)):
        s += oval(x, y, r, r * .8, PALE)
    s += "".join(line(f"M{x} {y} q-40 {d} -90 0", 15, PALE) for x, y, d in ((230, 440, -20), (210, 580, 20), (260, 640, 24)))
    return s + "".join(drop(x, y, .9, "#4F9FD8") for x, y in ((420, 280), (700, 270), (720, 380)))


TILES = things(
    ("fever", fever), ("cough", cough), ("sneeze", sneeze), ("runny nose", runny_nose), ("headache", headache), ("earache", earache), ("toothache", toothache), ("sore throat", sore_throat),
    ("stomach ache", stomach_ache), ("backache", backache), ("nausea", nausea), ("vomiting", vomiting), ("dizziness", dizziness), ("fainting", fainting), ("shivering", shivering), ("breathlessness", breathlessness),
    ("rash", rash), ("itching", itching), ("chickenpox", chickenpox), ("pink eye", pink_eye),
)

if __name__ == "__main__":
    save("illness-words", TILES)
