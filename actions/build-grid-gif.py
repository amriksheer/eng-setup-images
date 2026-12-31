#!/usr/bin/env python3
"""Builds a grid: twelve to twenty tiles, each with its English word. Actions move (a GIF); things hold still (one WebP).

Run: python3 build-grid-gif.py            kitchen: watch-and-say-grid.gif
     python3 build-grid-gif.py body       one set in its own folder: body/watch-and-say-grid-body.gif (also hand, office, where, which-way, how-much, when, up, out, on)
     python3 build-grid-gif.py fruits-1   a set of things: fruits-1/watch-and-say-grid-fruits-1.webp

The kitchen set uses the five pictures of draw-pictures.py and seven more drawn here. Every other set is drawn by
<set>/draw-<set>.py, which gives TITLE, TILES and, if it needs them, COLOURS (another number of colours), COLS (4 for sixteen or
twenty tiles; the tile keeps its size and the picture grows), STILL = True (one WebP that does not move) and LINES = 2 (a label that
is a sentence: it may take two lines, so every tile is 24 pixels taller; the picture in it keeps its size).
Needs ffmpeg (librsvg) and Pillow.
"""
import importlib.util
import io
import math
import os
import random
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from PIL import Image, ImageDraw, ImageFont

SECONDS = 3               # length of the loop: 2, 3 or 4
FPS = 10
COLOURS = 72              # fewer colours make a smaller file; 72 keeps the 3-second loop under 400 KB

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path):
    """Loads a script whose name has a hyphen in it."""
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3].replace("-", "_"), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sys.dont_write_bytecode = True          # no __pycache__ folders in the repo
art = load(os.path.join(HERE, "draw-pictures.py"))
line, fill, oval, box, group, shift = art.line, art.fill, art.oval, art.box, art.group, art.shift

TITLE = "Kitchen actions"
PAGE, CARD, EDGE, INK = "#FFF4E3", "#FFFFFF", "#EBD6B4", "#3A2418"
FONTS = ["/usr/share/fonts/truetype/freefont/FreeSansBold.ttf", "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]

COLS, GAP, SIDE, TOP = 3, 10, 12, 58
ART_W, ART_H, INSET, LABEL = 154, 128, 5, 33


# ---------- hands used by the new pictures ----------
def fist(skin, shade, nail, cloth, trim):
    """A fist round a bar that runs left to right; the forearm goes down."""
    s = line("M6 80 L10 420", 104, skin) + line("M10 330 L14 900", 150, cloth, 'style="stroke-linecap:butt"')
    s += line("M-62 330 L82 330", 20, trim)
    s += fill("M-88 -6 C-88 60 -60 112 -46 130 L62 130 C84 104 94 50 92 -6 Z", skin)
    for i, x in enumerate((-66, -22, 22, 66)):
        s += box(x - 21, -46 + (6 if i in (0, 3) else 0), 42, 92, 21, skin)
    for x in (-44, 0, 44):
        s += line(f"M{x} -26 L{x} 34", 4, shade)
    return s + line("M-62 74 C-96 62 -112 40 -118 14", 38, skin) + oval(-119, 10, 10, 12, nail)


def arm(d, skin, cloth_d, cloth, w=100):
    return line(d, w, skin) + line(cloth_d, w + 46, cloth, 'style="stroke-linecap:butt"')


# ---------- seven more pictures, drawn on 960 x 800; p runs 0..1 once per movement, m goes 0-1-0 ----------
def roll(p, m):
    s = box(0, 0, 960, 800, 0, "#F8DDAA")
    s += oval(480, 452, 372, 236, "#A9692F") + oval(480, 430, 372, 236, "#D29A5B") + oval(480, 430, 330, 204, "#DDA868")
    s += oval(480, 432, 262 + 14 * m, 160 + 12 * m, "#E2BE86") + oval(480, 424, 262 + 14 * m, 160 + 12 * m, "#F6E2BC")
    for x, y in ((380, 350), (560, 330), (610, 480), (420, 520), (330, 440)):
        s += oval(x, y, 15, 9, "#EACB98")
    pin = line("M110 400 L850 400", 34, "#7A4526") + box(232, 356, 496, 88, 40, "#B9713C") + box(250, 370, 460, 20, 10, "#D08B54")
    pin += group(fist("#A86A40", "#84502D", "#D9A47C", "#3C6E9F", "#F4EFE4"), "translate(160 404) rotate(12)")
    pin += group(fist("#A86A40", "#84502D", "#D9A47C", "#3C6E9F", "#F4EFE4"), "translate(800 404) scale(-1 1) rotate(12)")
    return s + shift(pin, 0, 80 - 150 * m)


def pour(p, m):
    s = box(0, 0, 960, 800, 0, "#A8D8D0") + box(0, 690, 960, 110, 0, "#7FBBB2")
    up = -56 * m
    x = 318
    s += line(f"M{x} {292 + up:.0f} L{x} 600", 26, "#B9743F") + line(f"M{x - 5} {300 + up:.0f} L{x - 5} 590", 7, "#D79A66")
    s += fill("M218 452 L418 452 L394 712 L242 712 Z", "#FFFFFF", 'fill-opacity=".45"')
    s += fill("M228 548 L408 548 L394 712 L242 712 Z", "#B9743F") + oval(x, 548, 90, 15, "#D79A66")
    for k in range(6):
        a = 2 * math.pi * (k / 6 + p / 6)
        s += oval(x + 58 * math.cos(a), 548 + 8 * math.sin(a), 9, 5, "#F0C9A0")
    s += line("M252 476 L268 690", 9, "#FFFFFF", 'stroke-opacity=".7"')
    k = fill("M-150 -96 C-176 40 -150 130 -96 150 L110 150 C164 130 184 40 156 -96 Z", "#C9D3D9")
    k += fill("M70 -96 L156 -96 C184 40 164 130 110 150 L56 150 C104 100 104 0 70 -96 Z", "#A5B1B9")
    k += fill("M-150 20 C-216 0 -226 -72 -270 -92 L-290 -70 C-262 -26 -250 70 -142 100 Z", "#B7C2C9")
    k += oval(3, -96, 153, 30, "#DCE3E7") + oval(3, -122, 20, 16, "#33475B")
    k += line("M150 -60 C260 -70 262 90 150 90", 26, "#33475B")
    k += group(fist("#8A5636", "#6B3F25", "#C39270", "#C2413A", "#F3D26B"), "translate(232 14) rotate(-72)")
    return s + shift(group(k, "translate(566 274) rotate(-28)"), 0, up)


def stir(p, m):
    a = 2 * math.pi * p
    s = box(0, 0, 960, 800, 0, "#D3E5C2") + box(0, 700, 960, 100, 0, "#A9C793")
    s += line("M150 470 L70 470", 34, "#7D8B95") + line("M810 470 L890 470", 34, "#7D8B95")
    s += fill("M150 400 L170 660 C176 712 216 738 270 738 L690 738 C744 738 784 712 790 660 L810 400 Z", "#C9D3D9")
    s += fill("M700 400 L810 400 L790 660 C784 712 744 738 690 738 L610 738 C670 700 700 560 700 400 Z", "#A5B1B9")
    s += oval(480, 400, 330, 104, "#97A3AA") + oval(480, 412, 304, 86, "#E3A21F") + oval(480, 418, 288, 74, "#F3BE3F")
    for k, (rx, ry) in enumerate(((210, 52), (120, 28))):
        q = [(480 + rx * math.cos(a - .5 - j * .32), 418 + ry * math.sin(a - .5 - j * .32)) for j in range(7)]
        s += line("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in q), 10, "#FBDC85")
    for x, y, c in ((300, 420, "#4E8F3A"), (640, 396, "#4E8F3A"), (560, 462, "#C2413A"), (420, 372, "#C2413A"), (690, 436, "#4E8F3A"), (380, 460, "#4E8F3A")):
        s += oval(x, y, 13, 6, c)
    bx, by = 480 + 160 * math.cos(a), 418 + 36 * math.sin(a)
    hx, hy = bx - 92, by - 262
    s += oval(bx, by + 6, 54, 17, "#E3A21F") + line(f"M{bx:.0f} {by:.0f} L{bx - 134:.0f} {by - 382:.0f}", 24, "#7A4526")
    return s + group(fist("#D9A070", "#B97C4C", "#F0C8A4", "#7A2E5D", "#F3D26B"), f"translate({hx:.0f} {hy:.0f}) rotate(-109) scale(.92)")


def sprinkle(p, m):
    s = box(0, 0, 960, 800, 0, "#F8CFCB") + box(0, 704, 960, 96, 0, "#E3A49E")
    r = random.Random(7)
    for k in range(26):
        x, y = 392 + r.uniform(-1, 1) * 40, (r.random() + p) % 1
        s += oval(x + (x - 392) * 2.6 * y, 344 + 200 * y, 7, 7, "#FFFFFF" if k % 3 else "#4E8F3A")
    s += fill("M160 540 C210 420 320 470 372 440 C440 400 520 420 560 452 C640 440 720 460 760 540 Z", "#7DB356")
    for x, y, q, c in ((260, 510, 40, "#D9402F"), (400, 480, 44, "#F2E3A6"), (520, 500, 42, "#D9402F"), (640, 506, 40, "#F2E3A6"), (330, 520, 32, "#F58B35"),
                       (464, 526, 30, "#4E8F3A"), (590, 528, 32, "#F58B35"), (706, 528, 28, "#4E8F3A"), (212, 530, 26, "#F2E3A6")):
        s += oval(x, y, q, q * .72, c)
    s += fill("M130 536 C140 660 260 740 460 740 C660 740 780 660 790 536 Z", "#3C6E9F") + box(116, 520, 688, 36, 18, "#5B8DBD")
    h = arm("M960 -60 L600 170", "#6F4329", "M1000 -86 L770 62", "#F2B632")
    h += line("M724 0 L812 134", 20, "#D9921E")
    h += fill("M640 88 C560 60 470 120 452 196 C446 250 520 286 580 268 C640 246 690 190 676 130 Z", "#6F4329")
    for a, b, c, d in ((610, 236, 470, 330), (560, 236, 432, 326), (520, 214, 404, 318), (486, 178, 380, 304)):
        h += line(f"M{a} {b} Q{a - 90} {b + 20} {c} {d}", 40, "#6F4329")
    for a, b, c, d in ((566, 262, 462, 304), (530, 238, 426, 296), (494, 208, 398, 284)):
        h += line(f"M{a} {b} Q{a - 66} {b + 12} {c} {d}", 4, "#4F2D19")
    h += line("M470 166 C400 170 352 220 362 312", 40, "#6F4329") + oval(363, 318, 10, 13, "#B98663")
    return s + shift(h, 26 * math.sin(2 * math.pi * p), 0)


def squeeze(p, m):
    s = box(0, 0, 960, 800, 0, "#DCEBB4") + box(0, 700, 960, 100, 0, "#B4CC80")
    s += oval(440, 728, 150, 22, "#9DB768")
    s += fill("M300 430 L580 430 L556 724 L324 724 Z", "#FFFFFF", 'fill-opacity=".5"')
    s += fill("M309 540 L571 540 L556 724 L324 724 Z", "#F4EE9C") + oval(440, 540, 131, 20, "#FBF8C8")
    s += box(360, 580, 70, 66, 14, "#FFFFFF", 'fill-opacity=".7" transform="rotate(12 395 613)"') + box(462, 600, 66, 62, 14, "#FFFFFF", 'fill-opacity=".7" transform="rotate(-14 495 631)"')
    s += line("M330 462 L350 700", 10, "#FFFFFF", 'stroke-opacity=".8"')
    for k in range(3):
        q = (p + k / 3) % 1
        y = 330 + 200 * q * q
        s += fill(f"M440 {y - 26:.0f} C454 {y - 6:.0f} 454 {y + 12:.0f} 440 {y + 12:.0f} C426 {y + 12:.0f} 426 {y - 6:.0f} 440 {y - 26:.0f} Z", "#E8D53A")
    skin, shade, nail = "#E0AE80", "#BD8453", "#F6D5B6"
    h = arm("M1000 40 L640 180", skin, "M1040 24 L800 118", "#2F7D4F")
    h += line("M770 44 L828 190", 20, "#F3D26B")
    h += fill("M680 96 C600 70 520 90 500 130 L520 280 C600 300 690 260 706 200 Z", skin)
    w = 1 - .16 * m
    h += group(fill("M-124 60 C-130 -70 -60 -124 0 -124 C60 -124 130 -70 124 60 Z", "#F2CE2B") + box(-18, -146, 36, 34, 14, "#D9B51C")
               + oval(0, 60, 124, 34, "#FBF3B0") + oval(0, 62, 104, 25, "#F2DC5A")
               + "".join(line(f"M0 62 L{x} {y}", 6, "#FBF3B0") for x, y in ((-96, 56), (-56, 80), (0, 86), (56, 80), (96, 56), (50, 42), (-50, 42))),
               f"translate(426 268) scale({w:.3f} {1 + .08 * m:.3f})")
    for a, b, c, d in ((600, 112, 412, 126), (616, 154, 392, 168), (620, 196, 396, 210), (616, 236, 420, 248)):
        c += 16 * m
        h += line(f"M{a} {b} L{c:.0f} {d}", 42, skin) + oval(c, d, 11, 12, nail)
    for a, b, c, d in ((610, 133, 436, 147), (618, 175, 428, 189), (618, 216, 434, 229)):
        h += line(f"M{a} {b} L{c} {d}", 4, shade)
    return s + h


def crush(p, m):
    s = box(0, 0, 960, 800, 0, "#E2D4EE") + box(0, 700, 960, 100, 0, "#BFA9D3")
    s += oval(440, 726, 210, 26, "#A78FBE")
    s += oval(440, 420, 214, 56, "#8A6420") + oval(440, 432, 180, 38, "#5E4214")
    r = random.Random(3)
    for k in range(18):
        x = 440 + r.uniform(-140, 140)
        s += oval(x, 432 + r.uniform(-14, 18), 13, 8, r.choice(("#4E8F3A", "#7A4526", "#C2413A", "#D9B56A")))
    hop = (1 - m) ** 3
    for x, y, c in ((330, 60, "#4E8F3A"), (380, 96, "#7A4526"), (520, 84, "#C2413A"), (570, 50, "#D9B56A")):
        s += oval(440 + (x - 440) * (1 + .3 * hop), 420 - y * hop, 11, 9, c)
    q = box(-34, -290, 68, 470, 30, "#C9982F") + box(-34, -290, 20, 470, 10, "#E3B957") + box(-52, 110, 104, 84, 34, "#C9982F") + oval(0, -290, 50, 26, "#E3B957")
    q += group(fist("#B9784A", "#96592F", "#E3AE88", "#D94F3D", "#F4EFE4"), "translate(0 -170) rotate(-90)")
    s += shift(q, 440, 274 - 120 * m)
    s += fill("M226 420 C232 520 280 600 330 640 L300 706 C300 728 580 728 580 706 L550 640 C600 600 648 520 654 420 C620 494 260 494 226 420 Z", "#D9A93A")
    s += fill("M654 420 C648 520 600 600 550 640 L580 706 C580 716 540 722 490 724 C500 640 560 580 590 466 C624 454 646 440 654 420 Z", "#B9862A")
    return s + line("M262 540 C330 566 540 566 612 540", 10, "#B9862A") + line("M250 512 C330 540 550 540 628 512", 6, "#F0CB72")


def wash(p, m):
    s = box(0, 0, 960, 800, 0, "#C2DFF2")
    s += oval(480, 640, 390, 116, "#97A3AA") + oval(480, 628, 390, 112, "#DCE3E7") + oval(480, 636, 346, 88, "#7DBCE3")
    for k in range(2):
        q = (p + k / 2) % 1
        s += f'<ellipse cx="480" cy="636" rx="{90 + 220 * q:.0f}" ry="{22 + 56 * q:.0f}" fill="none" stroke="#D6EEFB" stroke-width="8" stroke-opacity="{1 - q:.2f}"/>'
    for x, y, q in ((250, 610, 54), (690, 616, 56), (350, 664, 50), (600, 672, 50)):
        s += oval(x, y, q, q * .86, "#D9402F") + oval(x - 16, y - 18, 13, 8, "#F08A7C") + oval(x + 4, y - q * .7, 14, 6, "#4E8F3A")
    s += box(560, 40, 400, 56, 20, "#A5B1B9") + line("M600 70 C500 60 480 90 480 160", 62, "#C9D3D9") + box(440, 150, 80, 30, 10, "#97A3AA") + box(640, 0, 40, 60, 12, "#7D8B95") + box(600, -10, 120, 30, 15, "#C2413A")
    s += box(454, 180, 52, 440, 20, "#8FCBEE")
    for k in range(5):
        y = 180 + (k * 88 + 88 * p * 2) % 440
        s += line(f"M{470 + 20 * (k % 2)} {y:.0f} L{470 + 20 * (k % 2)} {min(612, y + 40):.0f}", 9, "#E8F6FD")
    skin, shade, nail = "#7F4E32", "#5C3420", "#BE8E6C"
    rub = 24 * math.sin(2 * math.pi * p)
    left = arm("M-60 760 L250 470", skin, "M-90 790 L96 614", "#F2B632", 96) + line("M54 556 L146 654", 20, "#D9921E")
    left += fill("M212 440 C270 376 380 380 408 430 L420 500 C380 550 280 560 236 524 Z", skin)
    right = arm("M1020 760 L710 470", skin, "M1050 790 L864 614", "#F2B632", 96) + line("M906 556 L814 654", 20, "#D9921E")
    right += fill("M748 440 C690 376 580 380 552 430 L540 500 C580 550 680 560 724 524 Z", skin)
    tomato = oval(480, 424, 104, 94, "#D9402F") + oval(446, 380, 26, 14, "#F08A7C") + fill("M480 336 L500 352 L528 346 L508 364 L480 360 L452 364 L432 346 L460 352 Z", "#4E8F3A")
    for a, b, c, d in ((372, 416, 440, 392), (376, 452, 452, 434), (380, 488, 452, 474)):
        left += line(f"M{a} {b} L{c} {d}", 38, skin) + oval(c + 4, d - 1, 10, 11, nail)
        right += line(f"M{960 - a} {b} L{960 - c} {d}", 38, skin) + oval(956 - c, d - 1, 10, 11, nail)
    for a, b, c, d in ((376, 434, 436, 414), (380, 470, 440, 455)):
        left += line(f"M{a} {b} L{c} {d}", 4, shade)
        right += line(f"M{960 - a} {b} L{960 - c} {d}", 4, shade)
    splash = "".join(oval(480 + x * (1 + .2 * m), 330 + y - 16 * m, 9, 9, "#E8F6FD") for x, y in ((-120, 0), (-84, -34), (92, -30), (126, 6)))
    return s + tomato + shift(left, 0, -rub) + shift(right, 0, rub) + splash


# word, picture, the part of the drawing to show (x, y, width; the height follows), movements per second
WHOLE = (0, 0, 960)
TILES = [
    ("wash", wash, WHOLE, 1), ("peel", lambda p, m: art.peel(m), (165, 440, 620), 1), ("chop", lambda p, m: art.chop(m), (90, 110, 800), 4 / 3),
    ("grate", lambda p, m: art.grate(m), (110, 250, 780), 1), ("crush", crush, WHOLE, 4 / 3), ("squeeze", squeeze, WHOLE, 2 / 3),
    ("knead", lambda p, m: art.knead(m), (158, 432, 632), 1), ("roll", roll, WHOLE, 2 / 3), ("fry", lambda p, m: art.fry(m), (328, 398, 602), 2 / 3),
    ("pour", pour, (70, 80, 850), 1 / 3), ("stir", stir, WHOLE, 2 / 3), ("sprinkle", sprinkle, WHOLE, 1),
]


def render(svg):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "f.svg")
        with open(src, "w", encoding="utf-8") as f:
            f.write(svg)
        png = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"],
                             check=True, capture_output=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGB")


def render_all(svgs):
    """Several pictures at once, in their order."""
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        return list(pool.map(render, svgs))


def save_stills(set_name, tiles, folder):
    """Writes each tile of a set as a 960 x 960 picture with no words. The last value of a tile says which moment to show."""
    pictures = render_all(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="960" viewBox="0 0 960 960">{draw(p, wave(p))}</svg>'
                          for _, draw, _, _, p in tiles)
    for (name, *_), picture in zip(tiles, pictures):
        out = os.path.join(folder, f"01-{set_name}-{name.lower().replace(' ', '-')}.webp")
        picture.save(out, "WEBP", quality=90, method=6)
        print(f"{os.path.basename(out)}: {os.path.getsize(out) / 1024:.1f} KB, {Image.open(out).size}")


def wave(p):
    return (1 - math.cos(2 * math.pi * p)) / 2


def main_colours(frames, colours):
    """The most used colours, skipping near copies: flat art keeps its exact colours (an orange carrot stays orange)."""
    seen = Counter()
    for f in frames:
        seen.update(dict((c, n) for n, c in f.getcolors(f.width * f.height)))
    chosen = []
    for near in (15, 8, 0):
        for c, n in seen.most_common(4000):
            if len(chosen) < colours and all(sum((a - b) ** 2 for a, b in zip(c, k)) > near ** 2 for k in chosen):
                chosen.append(c)
    chosen += chosen[-1:] * (256 - len(chosen))
    palette = Image.new("P", (1, 1))
    palette.putpalette([v for c in chosen for v in c])
    return palette


def main():
    set_name = sys.argv[1] if len(sys.argv) > 1 else "kitchen"
    if set_name == "kitchen":
        build(TITLE, TILES, COLOURS, os.path.join(HERE, "watch-and-say-grid.gif"))
    else:
        folder = os.path.join(HERE, set_name)
        one = load(os.path.join(folder, f"draw-{set_name}.py"))
        still = getattr(one, "STILL", False) is True
        build(one.TITLE, one.TILES, getattr(one, "COLOURS", COLOURS), os.path.join(folder, f"watch-and-say-grid-{set_name}.{'webp' if still else 'gif'}"),
              getattr(one, "COLS", COLS), still, getattr(one, "LINES", 1))


def two_lines(text, font, room):
    """The text on one line if it fits, else on two that are as even as they can be."""
    words = text.split()
    if font.getlength(text) <= room or len(words) == 1:
        return [text]
    cuts = [(" ".join(words[:k]), " ".join(words[k:])) for k in range(1, len(words))]
    return list(min(cuts, key=lambda c: max(font.getlength(t) for t in c)))


def build(heading, tiles, colours, out, cols=COLS, still=False, lines=1):
    tile_w, tile_h = ART_W + 2 * INSET, ART_H + INSET + LABEL + 24 * (lines - 1)
    rows = math.ceil(len(tiles) / cols)
    w, h = 2 * SIDE + cols * tile_w + (cols - 1) * GAP, TOP + rows * tile_h + (rows - 1) * GAP + SIDE + 4
    at = [(SIDE + (i % cols) * (tile_w + GAP), TOP + (i // cols) * (tile_h + GAP)) for i in range(len(tiles))]
    path = next(p for p in FONTS if os.path.exists(p))
    title, word = ImageFont.truetype(path, 28), ImageFont.truetype(path, 21)
    sizes = [word, ImageFont.truetype(path, 18), ImageFont.truetype(path, 16)]          # the smaller two are for a word too long for its tile
    sentence = sizes[1]
    room = tile_w - 6
    long = [name for name, *_ in tiles if word.getlength(name) > room]
    if len(long) > len(tiles) / 4:                                                      # many long words: one smaller size for the whole set
        sizes = [f for f in sizes if all(f.getlength(name) <= room for name in long)] or sizes[-1:]

    def fits(name):
        return next((f for f in sizes if f.getlength(name) <= room), sizes[-1])

    count = 1 if still else round(SECONDS * FPS)
    svgs = []
    for n in range(count):
        s = box(0, 0, w, h, 0, PAGE)
        for (x, y), (name, draw, (vx, vy, vw), rate, *_) in zip(at, tiles):
            p = _[0] if still else (n / count * max(1, round(rate * SECONDS))) % 1
            m = wave(p)
            s += box(x, y + 3, tile_w, tile_h, 18, EDGE) + box(x, y, tile_w, tile_h, 18, CARD)
            ax, ay = x + INSET, y + INSET
            s += f'<svg x="{ax}" y="{ay}" width="{ART_W}" height="{ART_H}" viewBox="{vx} {vy} {vw} {vw * ART_H / ART_W:.1f}" overflow="hidden">{draw(p, m)}</svg>'
            r, x1, y1 = 14, ax + ART_W, ay + ART_H                              # white corners, so the picture looks rounded
            s += fill(f"M{ax - 1} {ay - 1} H{x1 + 1} V{y1 + 1} H{ax - 1} Z M{ax + r} {ay} A{r} {r} 0 0 0 {ax} {ay + r} V{y1 - r} A{r} {r} 0 0 0 {ax + r} {y1} "
                      f"H{x1 - r} A{r} {r} 0 0 0 {x1} {y1 - r} V{ay + r} A{r} {r} 0 0 0 {x1 - r} {ay} Z", CARD, 'fill-rule="evenodd"')
        svgs.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * 2}" height="{h * 2}" viewBox="0 0 {w} {h}">{s}</svg>')
    frames = []
    for im in render_all(svgs):
        im = im.resize((w, h), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.text((w / 2, TOP / 2 + 1), heading, font=title, fill=INK, anchor="mm")
        for (x, y), (name, *_) in zip(at, tiles):
            if lines == 1:
                d.text((x + tile_w / 2, y + tile_h - 13), name, font=fits(name), fill=INK, anchor="ms")
                continue
            rows_ = two_lines(name, sentence, room)                                     # sentences: one size for the whole set
            for k, part in enumerate(rows_):
                d.text((x + tile_w / 2, y + tile_h - 13 - (22 * (1 - k) if len(rows_) == 2 else 11)), part, font=sentence, fill=INK, anchor="ms")
        frames.append(im)

    if still:
        frames[0].save(out, "WEBP", quality=82, method=6)
        print(f"{os.path.basename(out)}: {os.path.getsize(out) / 1024:.1f} KB, {w} x {h}, still")
        return

    # One palette for the loop. A pixel that did not change is stored as "transparent", which packs very small.
    palette = main_colours(frames[:: max(1, count // 6)], colours)
    flat = b"".join(f.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB").tobytes() for f in frames)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-filter_complex",
                    f"split[a][b];[a]palettegen=max_colors={colours + 1}:reserve_transparent=1[p];[b][p]paletteuse=dither=none", "-gifflags", "+transdiff+offsetting",
                    "-loop", "0", out], input=flat, check=True)
    print(f"{os.path.basename(out)}: {os.path.getsize(out) / 1024:.1f} KB, {w} x {h}, {count} frames, {SECONDS} s loop")


if __name__ == "__main__":
    main()
