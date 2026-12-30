#!/usr/bin/env python3
"""Draws the five "Kitchen actions" pictures as flat vector art and saves them as WebP.

Each picture is an SVG written below; ffmpeg (librsvg) turns it into pixels and Pillow saves the WebP.
No words are drawn in any picture.   Run: python3 draw-pictures.py

Each picture also takes a position from 0 to 1 for its moving part (0 = the still picture); build-grid-gif.py uses it.
"""
import io
import os
import subprocess
import tempfile

from PIL import Image

SIZE = 960
HERE = os.path.dirname(os.path.abspath(__file__))


# ---------- small drawing helpers ----------
def line(d, w, c, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def fill(d, c, extra=""):
    return f'<path d="{d}" fill="{c}" {extra}/>'


def oval(x, y, rx, ry, c, extra=""):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}" {extra}/>'


def box(x, y, w, h, r, c, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {extra}/>'


def group(inner, transform):
    return f'<g transform="{transform}">{inner}</g>'


def shift(inner, x, y):
    return group(inner, f"translate({x:.1f} {y:.1f})")


def open_hand(skin, shade, nail, sleeve="", arm=112):
    """Back of a hand, fingers pointing up and curled over something, forearm going down."""
    s = line("M0 60 C0 200 0 360 0 620", arm, skin)
    s += sleeve
    s += line("M44 40 C84 14 96 -22 88 -62", 40, skin)                         # thumb
    s += fill("M-66 -34 C-70 40 -58 92 -46 120 L46 120 C62 84 70 30 64 -34 Z", skin)
    for x0, x1, y1 in ((-47, -58, -112), (-16, -20, -138), (16, 18, -136), (46, 54, -108)):
        s += line(f"M{x0} -20 Q{(x0 + x1) / 2 - 2} -70 {x1} {y1}", 37, skin)
        s += oval(x1, y1 - 3, 10, 12, nail)
    for x0, x1, y1 in ((-32, -39, -96), (0, -1, -108), (31, 36, -94)):
        s += line(f"M{x0} -30 L{x1} {y1}", 4, shade)                           # soft creases, not outlines
    return s


def face(x, y, skin, shade, hair, lip, grey=False, brow=None):
    """Front face looking down at the work, smiling a little."""
    b = brow or hair
    s = oval(x - 88, y + 8, 15, 24, skin) + oval(x + 88, y + 8, 15, 24, skin)
    s += fill(f"M{x-86} {y-30} C{x-90} {y+50} {x-58} {y+108} {x} {y+110} C{x+58} {y+108} {x+90} {y+50} {x+86} {y-30} "
              f"C{x+80} {y-100} {x-80} {y-100} {x-86} {y-30} Z", skin)
    for k in (-1, 1):
        s += line(f"M{x+k*56} {y-22} Q{x+k*38} {y-34} {x+k*18} {y-24}", 8, b)
        s += line(f"M{x+k*52} {y+6} Q{x+k*37} {y+18} {x+k*22} {y+6}", 7, "#2B1B17")
    s += line(f"M{x} {y+10} Q{x+9} {y+34} {x-3} {y+38}", 6, shade)
    s += line(f"M{x-26} {y+64} Q{x} {y+84} {x+26} {y+64}", 8, lip)
    return s


# ---------- the five pictures ----------
def chop(m=0):
    skin, shade, nail = "#B9784A", "#96592F", "#E3AE88"
    s = box(0, 0, 960, 960, 0, "#F6C24F")
    s += box(120, 176, 720, 500, 44, "#A9692F") + box(120, 160, 720, 494, 44, "#D29A5B")
    for y in (240, 330, 560):
        s += line(f"M190 {y} C360 {y-14} 560 {y+14} 770 {y}", 5, "#C2884A")
    # carrot
    s += "".join(line(d, 20, c) for d, c in (("M226 384 C190 350 176 320 172 286", "#4E8F3A"),
                                             ("M222 392 C176 380 152 362 136 334", "#66A84A"),
                                             ("M226 402 C180 408 154 402 128 388", "#4E8F3A")))
    s += fill("M214 392 C214 336 262 322 320 326 L596 344 L596 448 L320 466 C262 468 214 448 214 392 Z", "#EE7623")
    s += fill("M214 392 C214 448 262 468 320 466 L596 448 L596 424 L320 440 C268 442 226 428 214 392 Z", "#D9611A")
    for x, a, b in ((300, 334, 366), (540, 344, 372)):
        s += line(f"M{x} {a} L{x-3} {b}", 6, "#D9611A")
    # slices
    for x, y, r in ((716, 356, 50), (770, 446, 46), (690, 484, 44), (752, 560, 42)):
        s += oval(x, y + 9, r, r * .86, "#D9611A") + oval(x, y, r, r * .86, "#F58B35") + oval(x, y, r * .45, r * .38, "#FBB160")
    bangles = "".join(line(f"M-58 {y} Q0 {y+20} 58 {y}", w, c) for y, w, c in
                      ((196, 13, "#C2213A"), (216, 9, "#F3D26B"), (234, 13, "#C2213A"), (254, 9, "#F3D26B"), (272, 13, "#C2213A")))
    sleeve = box(-82, 380, 164, 320, 20, "#1F7A74") + box(-82, 380, 164, 22, 10, "#F3D26B")
    s += group(open_hand(skin, shade, nail, bangles + sleeve), "translate(392 520) rotate(14)")
    # knife, and the right hand round its handle, seen from the back
    still, s = s, ""
    s += group(fill("M-34 -330 C-6 -300 34 -230 36 -140 L36 40 L-34 40 Z", "#E8EDF0")
               + fill("M-34 -330 L-34 40 L-14 40 L-14 -306 Z", "#C3CDD3")
               + box(-32, 34, 60, 230, 24, "#4A3230") + oval(-2, 84, 7, 7, "#C3CDD3") + oval(-2, 236, 7, 7, "#C3CDD3"),
               "translate(622 470) rotate(-8)")
    s += line("M770 700 C830 780 890 880 930 1000", 116, skin)
    s += group(bangles, "translate(706 610) rotate(-31)")
    s += line("M880 880 L960 1030", 168, "#1F7A74", 'style="stroke-linecap:butt"')
    s += line("M810 912 L952 834", 22, "#F3D26B")
    s += fill("M668 590 C720 560 800 610 822 690 C836 748 790 780 742 768 C690 752 660 700 668 590 Z", skin)
    for a, b, c, d in ((716, 588, 640, 574), (726, 628, 646, 618), (736, 668, 654, 662), (744, 706, 668, 704)):
        s += line(f"M{a} {b} L{c} {d}", 40, skin)
    for a, b, c, d in ((714, 610, 646, 596), (724, 650, 652, 640), (734, 688, 664, 683)):
        s += line(f"M{a} {b} L{c} {d}", 4, shade)
    return still + shift(s, -8 * m, -64 * m)


def peel(m=0):
    skin, shade, nail = "#D9A070", "#B97C4C", "#F0C8A4"
    s = box(0, 0, 960, 960, 0, "#F3A95C")
    # shirt
    s += box(430, 370, 100, 120, 30, shade)
    s += fill("M180 960 C176 700 200 540 330 486 L430 452 C450 500 510 500 530 452 L630 486 C760 540 784 700 780 960 Z", "#F4EFE4")
    s += fill("M430 452 C450 500 510 500 530 452 L556 464 C530 540 430 540 404 464 Z", "#DDD3C0")
    s += line("M480 522 L480 700", 6, "#DDD3C0") + oval(480, 566, 7, 7, "#B9A98D") + oval(480, 626, 7, 7, "#B9A98D")
    # head, beard, turban
    s += face(480, 290, skin, shade, "#E9E6E1", "#A8573F")
    s += fill("M394 306 C392 420 430 474 480 476 C530 474 568 420 566 306 C556 346 536 352 512 344 C492 336 468 336 448 344 C424 352 404 346 394 306 Z", "#EFECE7")
    s += line("M456 362 Q480 378 504 362", 8, "#A8573F")
    s += fill("M446 346 C458 330 474 332 480 340 C486 332 502 330 514 346 C500 352 488 350 480 346 C472 350 460 352 446 346 Z", "#DAD5CD")
    s += fill("M382 262 C360 150 420 84 486 82 C556 84 600 150 578 262 C548 214 520 196 480 190 C440 196 412 214 382 262 Z", "#1E5B8C")
    s += fill("M382 262 C400 180 470 130 566 122 C588 160 588 214 578 262 C548 214 520 196 480 190 C440 196 412 214 382 262 Z", "#2A72AB")
    s += line("M396 214 C430 164 500 140 572 146", 6, "#1E5B8C") + line("M388 240 C420 186 490 160 582 178", 6, "#1E5B8C")
    # glasses
    for x in (443, 517):
        s += f'<circle cx="{x}" cy="298" r="29" fill="#FFFFFF" fill-opacity=".28" stroke="#3B3B46" stroke-width="6"/>'
    s += line("M472 296 Q480 290 488 296", 6, "#3B3B46")
    # table, bowl of peelings
    s += box(0, 820, 960, 140, 0, "#C8763A") + box(0, 820, 960, 16, 0, "#DB8A4B")
    s += oval(480, 804, 176, 34, "#8E9AA2") + oval(480, 798, 158, 26, "#6F7B83")
    for d, c in (("M400 796 C420 770 450 812 474 784", "#B07A3E"), ("M470 800 C500 768 520 812 556 786", "#C48E4C"),
                 ("M432 804 C452 790 520 812 536 800", "#9A6630")):
        s += line(d, 16, c)
    s += fill("M304 804 C312 884 380 916 480 916 C580 916 648 884 656 804 C620 846 340 846 304 804 Z", "#B7C2C9")
    # sleeves
    s += line("M262 590 C214 700 226 760 318 742", 122, "#E6DECE") + line("M698 590 C746 700 734 740 660 716", 122, "#E6DECE")
    # left hand holds the potato
    s += line("M322 738 L390 694", 78, skin)
    s += oval(410, 678, 56, 52, skin)
    s += group(oval(0, 0, 104, 76, "#C79352") + fill("M-20 -75 C50 -84 104 -40 104 0 C104 44 60 72 0 76 C40 40 40 -30 -20 -75 Z", "#F6E3A8")
               + oval(-58, -14, 7, 5, "#A87639") + oval(-34, 30, 7, 5, "#A87639") + oval(-74, 18, 5, 4, "#A87639"),
               "translate(478 640) rotate(-14)")
    for a, b, c, d in ((392, 640, 428, 612), (386, 664, 436, 646), (392, 692, 446, 682)):
        s += line(f"M{a} {b} L{c} {d}", 30, skin) + oval(c + 2, d - 1, 9, 8, nail)
    # peel curling off
    s += line("M556 640 C566 690 520 704 534 744 C542 766 566 760 560 742", 17, "#C79352")
    # peeler and right hand
    still, s = s, ""
    s += group(box(-8, -34, 150, 26, 13, "#C2213A") + line("M-6 -22 C-40 -22 -40 -58 -70 -58 M-6 -22 C-40 -22 -40 14 -70 14", 9, "#AEB9C0")
               + line("M-70 -58 L-70 14", 13, "#E8EDF0"), "translate(596 640) rotate(14)")
    s += line("M660 720 L664 680", 78, skin)
    s += oval(676, 668, 52, 50, skin)
    for a, b, c, d in ((664, 634, 618, 634), (668, 658, 624, 662), (674, 684, 636, 690)):
        s += line(f"M{a} {b} L{c} {d}", 28, skin) + oval(c - 1, d, 8, 8, nail)
    return still + shift(s, -62 * m, -16 * m)


def grate(m=0):
    skin, shade, nail = "#7A4A2E", "#5C3420", "#B98663"
    s = box(0, 0, 960, 960, 0, "#F9D58B")
    # steel plate
    s += oval(480, 786, 366, 112, "#97A3AA") + oval(480, 772, 366, 108, "#D3DBE0") + oval(480, 772, 310, 84, "#B7C2C9")
    # heap of gratings
    s += fill("M250 780 C300 700 380 690 480 690 C590 690 660 704 712 780 C660 826 300 826 250 780 Z", "#E96F1F")
    import random
    r = random.Random(4)
    for _ in range(120):
        x = r.gauss(480, 105)
        x = min(690, max(272, x))
        top = 704 + abs(x - 480) * .3
        y = r.uniform(top, 806 - abs(x - 480) * .08)
        a, b = r.uniform(-24, 24), r.uniform(-12, 12)
        s += line(f"M{x-a:.0f} {y-b:.0f} q{a:.0f} {b-7:.0f} {2*a:.0f} {2*b:.0f}", 7, r.choice(("#F58B35", "#FBA551", "#D9611A")))
    # box grater
    s += fill("M356 250 L604 250 L656 744 L304 744 Z", "#C9D3D9")
    s += fill("M560 250 L604 250 L656 744 L596 744 Z", "#A5B1B9")
    s += box(346, 228, 268, 36, 14, "#33475B")
    s += line("M398 230 C398 160 562 160 562 230", 26, "#33475B")
    for row in range(11):
        y = 306 + row * 38
        w = 176 + (y - 306) * .13
        for k in range(5):
            x = 460 - w / 2 + w * (k + (.5 if row % 2 else 0)) / 4.6
            s += oval(round(x, 1), y, 11, 7, "#7D8B95") + line(f"M{x-10:.1f} {y+4} Q{x:.1f} {y+12} {x+10:.1f} {y+4}", 4, "#EFF4F6")
    # arm steadying the grater from the left, on the handle
    s += line("M-40 420 C80 350 200 270 330 206", 112, skin)
    s += line("M-60 432 L120 330", 168, "#D94F3D", 'style="stroke-linecap:butt"') + line("M84 254 L160 392", 20, "#B53A2B")
    s += fill("M296 178 C330 128 400 112 470 118 C520 120 548 134 552 160 L540 186 L452 214 C420 250 350 258 312 246 Z", skin)
    for x, y in ((406, 152), (446, 146), (486, 148), (524, 158)):
        s += line(f"M{x} {y} L{x+6} {y+62}", 38, skin)
    for x in (426, 467, 506):
        s += line(f"M{x} 146 L{x+4} 206", 4, shade)
    # carrot against the face
    still, s = s, ""
    s += group(fill("M-46 -128 C-20 -146 22 -146 46 -128 L30 92 C16 108 -16 108 -30 92 Z", "#EE7623")
               + fill("M18 -140 C30 -138 40 -134 46 -128 L30 92 C24 99 14 103 4 104 Z", "#D9611A")
               + line("M-34 -60 L-10 -58", 6, "#D9611A") + line("M-28 10 L-6 12", 6, "#D9611A"),
               "translate(520 470) rotate(38)")
    # right hand pushing the carrot
    s += line("M1000 640 C900 590 800 500 700 424", 112, skin)
    s += line("M1020 660 L850 544", 168, "#D94F3D", 'style="stroke-linecap:butt"') + line("M806 616 L896 482", 20, "#B53A2B")
    s += fill("M600 330 C650 306 740 360 760 430 C764 480 700 500 660 480 C610 456 576 400 600 330 Z", skin)
    for a, b, c, d in ((640, 344, 558, 352), (650, 384, 548, 396), (660, 424, 552, 438), (672, 460, 572, 476)):
        s += line(f"M{a} {b} L{c} {d}", 37, skin) + oval(c - 1, d, 11, 10, nail)
    for a, b, c, d in ((640, 366, 566, 374), (648, 406, 562, 417), (660, 444, 572, 457)):
        s += line(f"M{a} {b} L{c} {d}", 4, shade)
    return still + shift(s, 14 * m, 130 * m)


def knead(m=0):
    skin, shade, nail = "#C98A5B", "#A6683C", "#EDBE98"
    s = box(0, 0, 960, 960, 0, "#EE8F5B")
    hair = "#2B1B17"
    s += fill("M364 300 C350 150 420 92 480 92 C540 92 610 150 596 300 C614 380 616 470 600 540 L360 540 C344 470 346 380 364 300 Z", hair)
    s += line("M586 400 C626 470 620 560 604 640", 50, hair)
    s += box(432, 370, 96, 120, 30, shade) + oval(480, 486, 62, 44, skin)
    s += fill("M200 960 C190 720 220 560 340 500 L432 462 C450 520 510 520 528 462 L620 500 C740 560 770 720 760 960 Z", "#7A2E5D")
    s += fill("M432 462 C450 520 510 520 528 462 L552 472 C530 556 430 556 408 472 Z", "#F3D26B")
    h = face(480, 290, skin, shade, hair, "#A33A3A")
    h += fill("M394 270 C396 190 440 172 480 170 C520 172 564 190 566 270 C590 190 560 120 480 118 C400 120 370 190 394 270 Z", hair)
    h += line("M480 126 L480 172", 5, "#5A3A30")
    h += oval(480, 258, 8, 8, "#C2213A") + oval(391, 330, 9, 11, "#F3D26B") + oval(569, 330, 9, 11, "#F3D26B")
    s += group(h, "translate(0 26)")
    # dupatta across the shoulder
    s += fill("M336 502 C300 520 280 548 268 580 C420 640 600 760 690 940 L770 940 C740 740 560 560 392 478 Z", "#F2B632")
    s += line("M268 580 C420 640 600 760 690 940", 9, "#D9921E")
    # table and steel parat with dough
    s += box(0, 850, 960, 110, 0, "#B9562F") + box(0, 850, 960, 14, 0, "#CC6A3F")
    s += oval(480, 800, 344, 82, "#97A3AA") + oval(480, 786, 344, 80, "#DCE3E7") + oval(480, 790, 296, 60, "#B7C2C9")
    still, s = s, ""
    s += fill("M262 792 C236 752 268 712 318 716 C336 672 410 652 452 676 C488 648 566 654 594 690 C650 672 716 712 704 764 "
              "C724 806 670 842 600 838 C540 856 400 856 350 838 C296 844 254 824 262 792 Z", "#EBCB98")
    s += fill("M262 792 C300 822 380 812 430 822 C520 836 640 822 704 764 C724 806 670 842 600 838 C540 856 400 856 350 838 C296 844 254 824 262 792 Z", "#D6B07A")
    s += line("M452 676 C462 690 480 698 500 698", 9, "#D6B07A") + line("M594 690 C584 700 576 704 566 706", 8, "#D6B07A")
    s += line("M318 716 C330 722 338 730 342 740", 8, "#D6B07A") + line("M450 780 C470 792 500 792 520 780", 8, "#D6B07A")
    s = still + group(s, f"translate(480 838) scale({1 + .05 * m:.3f} {1 - .16 * m:.3f}) translate(-480 -838)")
    s += "".join(oval(x, y, q, q * .6, "#F7EAD2") for x, y, q in ((214, 800, 9), (232, 818, 6), (736, 814, 8), (752, 796, 6), (724, 832, 5)))
    # arms pressing down
    still, s = s, ""
    for k in (-1, 1):
        X = lambda v: 480 + k * v
        s += line(f"M{X(214)} 580 C{X(262)} 640 {X(250)} 680 {X(206)} 700", 104, "#8E3B6D")
        s += line(f"M{X(206)} 690 C{X(176)} 706 {X(140)} 716 {X(112)} 724", 70, skin)
        s += line(f"M{X(222)} 658 L{X(190)} 742", 14, "#F3D26B")
        s += oval(X(96), 726, 52, 42, skin)
        for a, b, c, d in ((108, 700, 44, 712), (100, 726, 34, 742), (104, 750, 50, 770)):
            s += line(f"M{X(a)} {b} L{X(c)} {d}", 30, skin)
        for a, b, c, d in ((92, 719, 44, 728), (92, 743, 50, 757)):
            s += line(f"M{X(a)} {b} L{X(c)} {d}", 4, shade)
    return still + shift(s, 0, 24 * m)


def fry(m=0):
    skin, shade, nail = "#8A5636", "#6B3F25", "#C39270"
    s = box(0, 0, 960, 960, 0, "#F5B98C")
    hair = "#8D8783"
    # grey hair in a bun, face, sari
    s += oval(300, 176, 58, 52, "#A39D98")
    s += box(320, 350, 92, 110, 30, shade) + oval(367, 448, 56, 36, skin)
    s += fill("M80 960 C70 700 96 530 226 462 L320 424 C336 476 398 476 414 424 L500 462 C610 520 640 640 630 960 Z", "#2F7D4F")
    h = face(366, 250, skin, shade, "#6F6A67", "#8E3B32")
    h += fill("M280 240 C284 196 330 180 366 178 C404 180 448 196 452 240 C478 150 440 84 366 82 C292 84 254 150 280 236 Z", hair)
    h += line("M366 88 L366 176", 5, "#C9C4BF") + oval(366, 222, 9, 9, "#C2213A")
    h += oval(277, 292, 9, 11, "#F3D26B") + oval(455, 292, 9, 11, "#F3D26B")
    s += group(h, "translate(0 34)")
    s += fill("M226 462 C180 486 146 520 124 570 C260 640 380 760 430 960 L560 960 C520 740 400 560 280 440 Z", "#3E9A66")
    s += line("M124 570 C260 640 380 760 430 960", 16, "#F3D26B")
    # stove
    s += box(0, 846, 960, 114, 0, "#B7683C")
    s += box(330, 806, 590, 74, 20, "#3C4650") + box(330, 806, 590, 16, 8, "#55616D") + oval(400, 850, 15, 15, "#C9D3D9") + oval(850, 850, 15, 15, "#C9D3D9")
    for x in range(520, 741, 44):
        s += fill(f"M{x-15} 808 C{x-20} 784 {x-4} 776 {x} 756 C{x+4} 776 {x+20} 784 {x+15} 808 Z", "#3E8EDB")
        s += fill(f"M{x-7} 808 C{x-9} 796 {x-2} 790 {x} 780 C{x+2} 790 {x+9} 796 {x+7} 808 Z", "#BFE3FF")
    # kadhai with oil and pooris
    s += line("M392 640 C350 620 350 580 398 590", 20, "#2A3038") + line("M868 640 C910 620 910 580 862 590", 20, "#2A3038")
    s += fill("M386 604 C396 716 500 776 630 776 C760 776 864 716 874 604 Z", "#3A424C")
    s += oval(630, 604, 244, 58, "#20262D") + oval(630, 608, 218, 46, "#E9A62B") + oval(630, 612, 204, 38, "#F6C24F")
    for x, y, q in ((540, 604, 62), (726, 612, 60)):
        s += oval(x, y + 5, q, q * .40, "#C77A22") + oval(x, y - 6, q, q * .42, "#E8A548") + oval(x - 14, y - 14, q * .42, q * .14, "#F7CB82")
    for x, y, q in ((466, 612, 7), (480, 626, 5), (612, 590, 6), (632, 634, 8), (654, 626, 5), (606, 628, 6), (796, 602, 7), (806, 618, 5), (650, 588, 5)):
        s += oval(x, y, q, q * .8, "#FFF1C4")
    still, s = s, ""
    # slotted spoon lifting a puffed poori
    s += line("M640 470 L812 520", 17, "#8E9AA2")
    s += oval(806, 516, 84, 25, "#C9D3D9", 'transform="rotate(8 806 516)"')
    for x in (760, 786, 812, 838):
        s += oval(x, 522 + (x - 806) * .14, 7, 4, "#7D8B95")
    s += oval(806, 482, 72, 38, "#E8A548", 'transform="rotate(8 806 482)"') + oval(790, 466, 34, 12, "#F7CB82", 'transform="rotate(8 790 466)"')
    for x, y in ((770, 556), (822, 560)):
        s += fill(f"M{x} {y-16} C{x+9} {y-4} {x+8} {y+8} {x} {y+8} C{x-8} {y+8} {x-9} {y-4} {x} {y-16} Z", "#F2B632")
    # steam
    for x in (690, 800):
        s += line(f"M{x} 420 C{x-30} 380 {x+30} 340 {x} 296 C{x-18} 268 {x-8} 244 {x+4} 228", 15, "#FFFFFF", 'stroke-opacity=".6"')
    # arm with the spoon
    s += line("M512 498 C550 488 584 476 612 464", 66, skin)
    s += line("M452 508 C462 516 476 514 492 504", 92, "#2F7D4F")
    s += line("M540 458 L558 522", 12, "#F3D26B") + line("M560 452 L578 516", 12, "#C2213A")
    s += oval(620, 462, 46, 42, skin)
    for a, b, c, d in ((622, 436, 664, 454), (628, 460, 668, 480), (624, 484, 652, 500)):
        s += line(f"M{a} {b} L{c} {d}", 28, skin)
    s += line("M640 459 L676 469", 4, shade) + line("M636 480 L664 491", 4, shade)
    return still + shift(s, 0, -44 * m)


PICTURES = [("chop", chop), ("peel", peel), ("grate", grate), ("knead", knead), ("fry", fry)]


def main():
    for name, draw in PICTURES:
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 960 960">{draw()}</svg>'
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "p.svg")
            with open(src, "w", encoding="utf-8") as f:
                f.write(svg)
            png = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"],
                                 check=True, capture_output=True).stdout
        out = os.path.join(HERE, f"01-kitchen-{name}.webp")
        Image.open(io.BytesIO(png)).convert("RGB").save(out, "WEBP", quality=90, method=6)
        print(os.path.basename(out), Image.open(out).size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
