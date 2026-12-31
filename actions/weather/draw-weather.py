#!/usr/bin/env python3
"""Draws the twenty "Weather" words and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-weather.py        the grid GIF: python3 ../build-grid-gif.py weather
"""
import os
import random
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Weather"
COLS = 4
COLOURS = 80

BLUE, PALEBLUE, GREYSKY, DARKSKY, NIGHT = "#8CCBEA", "#CDE9F1", "#B7C4CE", "#7C8B9B", "#4A5870"
GRASS, GRASS2, DROP, CLOUD, CLOUD2 = "#A9D08A", "#86B768", "#4F9FD8", "#EEF3F6", "#97A6B3"


def ground(sky, c=GRASS, y=760):
    return box(0, 0, 960, 960, 0, sky) + box(0, y, 960, 960 - y, 0, c)


def hut(x, y, z=1.0, wall="#F3C98B", roof=RED[1]):
    s = box(-120, -170, 240, 170, 0, wall) + fill("M-160 -160 L0 -290 L160 -160 Z", roof) + box(-34, -110, 68, 110, 4, WOOD[1]) + box(56, -120, 44, 44, 4, "#8CC8E4") + box(-100, -120, 44, 44, 4, "#8CC8E4")
    return at(s, x, y, z)


def drops(p, n, seed, x0, x1, y0, y1, long, w, c=DROP, slant=0, fall=1):
    """Falling drops: every drop falls `fall` whole heights in one movement, so the loop closes."""
    r = random.Random(seed)
    s = ""
    for _ in range(n):
        x, t = r.uniform(x0, x1), (r.random() + p * fall) % 1
        y = y0 + (y1 - y0) * t
        s += line(f"M{x + slant * t * (y1 - y0):.0f} {y:.0f} l{slant * long:.0f} {long}", w, c)
    return s


def big_sun(x, y, r, a=0, c=YELLOW[0], n=12):
    return "".join(turn(line(f"M{x} {y - r - 34} L{x} {y - r - (84 if k % 2 else 104)}", 24, c), 360 / n * k + a, x, y) for k in range(n)) + oval(x, y, r, r, c)


def tree(x, y, lean=0, z=1.0, c=GREEN):
    """A palm that bends; lean is in degrees."""
    k = lean / 40
    tip = (170 * k, -430 + 90 * abs(k))
    s = line(f"M0 0 Q{20 * k:.0f} -260 {tip[0]:.0f} {tip[1]:.0f}", 34, WOOD[1])
    for a in (-160, -120, -80, -40, -10):
        b = a * (1 - .75 * abs(k)) + (60 * k if k > 0 else 0) - (0 if k <= 0 else 10)
        ex, ey = step(tip, 190, 90 - b)
        mx, my = step(tip, 110, 90 - b)
        s += line(f"M{tip[0]:.0f} {tip[1]:.0f} Q{mx:.0f} {my - 40:.0f} {ex:.0f} {ey + 20:.0f}", 34, c[0] if a % 80 else c[1])
    return at(s, x, y, z)


def sunny(p, m):
    s = ground(BLUE) + big_sun(480, 420, 150, 30 * p)
    return s + fill("M-10 780 Q240 690 480 770 T970 750 L970 970 L-10 970 Z", GRASS2)


def cloudy(p, m):
    s = ground(PALEBLUE) + big_sun(330, 300, 90, 0)
    return s + cloud(620 + 26 * sin(p), 330, 1.35, CLOUD2) + cloud(380 - 30 * sin(p), 470, 1.9, CLOUD) + hut(730, 800, .6) + fill("M-10 800 Q240 740 480 790 T970 780 L970 970 L-10 970 Z", GRASS2)


def breeze(p, m):
    a = sin(p)
    s = ground(PALEBLUE) + line("M130 200 L130 800 M830 200 L830 800", 24, WOOD[1]) + line("M130 250 Q480 300 830 250", 8, INK)
    for i, (x, w, h, c) in enumerate(((220, 150, 230, RED[0]), (420, 170, 280, PALE), (640, 130, 210, YELLOW[0]))):
        b = 34 * math.sin(2 * math.pi * p - i * .7) + 30
        top = 262 + 12 * (1 - abs(x + w / 2 - 480) / 350)
        s += fill(f"M{x} {top:.0f} L{x + w} {top:.0f} Q{x + w + b * .2:.0f} {top + h * .5:.0f} {x + w + b:.0f} {top + h:.0f} Q{x + w / 2 + b:.0f} {top + h + 24:.0f} {x + b:.0f} {top + h:.0f} Q{x + b * .2:.0f} {top + h * .5:.0f} {x} {top:.0f} Z", c)
        s += box(x + 14, top - 22, 14, 40, 4, WOOD[0]) + box(x + w - 28, top - 22, 14, 40, 4, WOOD[0])
    return s


def windy(p, m):
    """A gale: the palm is bent over, and a hat has gone from its owner's head."""
    man = Person(WHEAT, BLACK, "short", YELLOW, NAVY, sleeve="long", size=.8, big_head=1.12)
    j = 3 * sin(p, 3)
    s = ground("#D9E6EC") + tree(70, 800, 38 + j, 1.02)
    for k, (y, n) in enumerate(((190, 200), (650, 240))):
        x = (k * 620 + 1300 * p) % 1300 - 300
        s += line(f"M{x:.0f} {y} h{n} q60 0 60 -44 q0 -36 -36 -36 q-28 0 -28 26", 20, PALE)
    for k in range(4):
        t = (2 * p + k / 4) % 1
        s += at(oval(0, 0, 26, 12, GREEN[0]), 300 + 760 * t, 250 + 150 * k + 40 * math.sin(9 * t), 1, 700 * t)
    t = min(1, max(0, (p - .1) / .8))                                        # the hat: on, then off and away
    up = ease(t * 4)
    q = dict(lean=9 + 7 * up, th=16, sh=2, th2=-14, sh2=-24, ua=12 + 118 * up, la=20 + 106 * up, ua2=-10 + 110 * up, la2=100 * up)
    body = man.draw(stand(man, q, 836, 540))
    hx, hy = man.at["head"]
    s += body
    hat = oval(0, 0, 118, 24, WOOD[0]) + fill("M-66 -4 C-66 -96 66 -96 66 -4 Z", WOOD[0]) + fill("M-67 -8 L-64 -36 L64 -36 L67 -8 Q0 10 -67 -8 Z", RED[0])
    fx, fy = hx + 4 + 460 * t ** 1.3, hy - 52 - 170 * math.sin(math.pi * min(1, t * 1.15) * .62) + 26 * math.sin(9 * t) * t
    return s + at(hat, fx, fy, .95, 12 * (1 - up) + 250 * t)


def drizzle(p, m):
    s = ground(PALEBLUE) + cloud(480, 240, 1.7, CLOUD) + drops(p, 13, 5, 300, 670, 330, 740, 16, 9)
    for x, c in ((330, RED[0]), (480, YELLOW[0]), (630, PURPLE[0])):
        s += line(f"M{x} 830 L{x} 690", 12, GREEN[1]) + "".join(turn(oval(x, 656, 17, 26, c), 60 * k, x, 684) for k in range(6)) + oval(x, 684, 17, 17, ORANGE[1])
    return s


def rain(p, m):
    girl = Person(WHEAT, BLACK, "braid", YELLOW, NAVY, sleeve="long", hem=.5, shoe=RED[0], size=.68, big_head=1.12)
    s = ground(GREYSKY, "#8FA3AE") + cloud(260, 170, 1.4, CLOUD2) + cloud(700, 160, 1.5, CLOUD2)
    back = drops(p, 24, 8, 40, 930, 200, 860, 40, 11, slant=-.12, fall=2)
    q = dict(ua=40, la=170, ua2=6, la2=16)
    body = girl.draw(stand(girl, q, 830, 470))
    hx, hy = girl.at["hand"]
    dome = fill(f"M{hx - 210:.0f} {hy - 130:.0f} C{hx - 200:.0f} {hy - 330:.0f} {hx + 200:.0f} {hy - 330:.0f} {hx + 210:.0f} {hy - 130:.0f} Q{hx + 175:.0f} {hy - 165:.0f} {hx + 140:.0f} {hy - 130:.0f} Q{hx + 105:.0f} {hy - 165:.0f} {hx + 70:.0f} {hy - 130:.0f} "
                f"Q{hx:.0f} {hy - 175:.0f} {hx - 70:.0f} {hy - 130:.0f} Q{hx - 105:.0f} {hy - 165:.0f} {hx - 140:.0f} {hy - 130:.0f} Q{hx - 175:.0f} {hy - 165:.0f} {hx - 210:.0f} {hy - 130:.0f} Z", RED[0])
    dry = box(hx - 190, hy - 150, 380, 830 - hy + 140, 0, GREYSKY)
    dry += box(hx - 190, 760, 380, 90, 0, "#8FA3AE")
    return s + back + dry + line(f"M{hx:.0f} {hy + 30:.0f} L{hx:.0f} {hy - 290:.0f}", 12, INK) + body + dome


def downpour(p, m):
    s = box(0, 0, 960, 960, 0, DARKSKY) + box(0, 770, 960, 190, 0, "#5F7A8C") + hut(480, 800, 1.35, "#D9A765", "#8E3A2E")
    s += "".join(cloud(x, 110, 1.6, NIGHT) for x in (120, 420, 720, 960))
    s += drops(p, 26, 3, 60, 1060, 130, 860, 150, 13, "#BFDDF0", -.16, 3)
    for k in range(7):
        t = (p * 2 + k / 7) % 1
        x = 70 + 137 * k
        s += line(f"M{x - 20 - 20 * t:.0f} {850 - 30 * t:.0f} l-14 -16 M{x + 20 + 20 * t:.0f} {850 - 30 * t:.0f} l14 -16", 9, "#BFDDF0")
    return s


def bolt(x, y, z, c=YELLOW[0]):
    return at(fill("M40 -200 L-90 40 L-6 40 L-60 220 L110 -50 L20 -50 L90 -200 Z", c), x, y, z)


def lightning(p, m):
    on = .3 < p < .42 or .5 < p < .66
    s = ground("#6C7FA3" if on else NIGHT, "#5C7A5A" if on else "#3E5746") + cloud(480, 240, 2.2, "#C9D3DC" if on else "#7C8B9B")
    return s + (bolt(480, 520, 1.25, "#FFE88A" if on else YELLOW[0]) if on else "")


def storm(p, m):
    on = .62 < p < .74
    s = ground("#8794A8" if on else NIGHT, "#4F6B55") + tree(250, 810, -34 + 4 * sin(p, 3), 1.0) + "".join(cloud(x, 170, 1.7, "#2F3B50") for x in (200, 560, 880))
    if on:
        s += bolt(690, 430, 1.0)
    return s + drops(p, 18, 12, 200, 1300, 220, 880, 80, 11, "#BFDDF0", -.6, 2)


def hail(p, m):
    s = ground(GREYSKY) + cloud(300, 180, 1.5, CLOUD2) + cloud(680, 180, 1.6, CLOUD2)
    r = random.Random(4)
    for k in range(13):
        x, t = 60 + 70 * k, (r.random() + p) % 1
        q = 17 + 6 * (k % 3)
        if t < .7:
            y = 240 + 540 * (t / .7)
        else:
            h = (t - .7) / .3
            y, x = 780 - 300 * h * (1 - h), x + 46 * h * (1 if k % 2 else -1)
        s += oval(x, y, q, q, PALE) + oval(x + q * .2, y + q * .25, q * .6, q * .5, "#D3E4EE")
    return s + "".join(oval(40 + 62 * k, 830 + 16 * (k % 2), 20, 18, PALE) for k in range(16))


def pine(x, y, z):
    s = box(-16, -50, 32, 60, 0, WOOD[1])
    for k in range(3):
        w, t = 130 - 30 * k, -40 - 90 * k
        s += fill(f"M{-w} {t} L0 {t - 150} L{w} {t} Z", GREEN[1]) + fill(f"M{-w * .55:.0f} {t - 68} L0 {t - 150} L{w * .55:.0f} {t - 68} Q{w * .3:.0f} {t - 90} 0 {t - 66} Q{-w * .3:.0f} {t - 90} {-w * .55:.0f} {t - 68} Z", PALE)
    return at(s, x, y, z)


def snow(p, m):
    s = ground("#A9C6DD", PALE, 740) + pine(210, 800, .95) + pine(800, 780, .8) + hut(500, 800, 1.0, WOOD[0], "#8E3A2E") + fill("M335 646 L500 510 L665 646 Q640 660 620 640 Q590 662 560 640 Q530 662 500 640 Q470 662 440 640 Q410 662 380 640 Q360 660 335 646 Z", PALE)
    r = random.Random(6)
    for k in range(26):
        x, t = r.uniform(20, 940), (r.random() + p) % 1
        s += oval(x + 26 * math.sin(2 * math.pi * (t + k / 5)), 60 + 780 * t, 11 + 4 * (k % 2), 11 + 4 * (k % 2), PALE)
    return s


def fog(p, m):
    s = ground("#C5CDD3", "#AAB4B8") + hut(300, 780, 1.1, "#B9B3A6", "#A58F8B") + tree(720, 800, 6, .95, ("#94A79B", "#8A9D91"))
    for k, (y, h) in enumerate(((330, 90), (480, 110), (640, 120), (790, 130))):
        x = (60 if k % 2 else -60) * sin(p, 1) + 40 * k - 100
        s += box(x - 200, y, 760 + 60 * k, h, h / 2, "#EEF1F3", 'fill-opacity=".82"') + box(x + 660, y + 44, 700, h * .8, h * .4, "#EEF1F3", 'fill-opacity=".82"')
    return s


def rainbow(p, m):
    t = ease(min(1, max(0, (p - .08) / .5))) if p < .9 else 1 - (p - .9) / .1
    s = ground(PALEBLUE, GRASS, 740)
    for k, c in enumerate(("#D94F3D", "#EE8F5B", "#F2B632", "#3E9A66", "#4F9FD8", "#8E3B6D")):
        q = 380 - 40 * k
        n = math.pi * q
        s += f'<path d="M{480 - q} 740 A{q} {q} 0 0 1 {480 + q} 740" fill="none" stroke="{c}" stroke-width="41" stroke-dasharray="{n * t:.0f} {2 * n:.0f}"/>'
    return s + box(0, 740, 960, 220, 0, GRASS) + cloud(110, 720, 1.1) + cloud(850, 720, 1.1)


def dust_storm(p, m):
    s = ground("#EBD3A0", "#CFAE72") + hut(730, 800, 1.0, "#E6C48C", "#A5583C")
    x = -60 + 200 * p
    for k, (dx, y, q, c) in enumerate(((0, 300, 190, "#B98B4E"), (110, 480, 200, "#C79B5D"), (-10, 640, 230, "#B98B4E"), (170, 700, 170, "#D3AC70"), (-120, 420, 260, "#B98B4E"), (60, 800, 220, "#C79B5D"))):
        a = 2 * math.pi * (p + k / 6)
        s += oval(x + dx + 24 * math.cos(a), y + 20 * math.sin(a), q, q * .8, c)
    for k in range(6):
        t = (p * 2 + k / 6) % 1
        s += line(f"M{250 + 760 * t:.0f} {280 + 92 * k} l{-90} 0", 14, "#B98B4E")
    return s


def tornado(p, m):
    s = ground("#A9B6C0", "#8FAE7C") + "".join(cloud(x, 130, 1.6, "#6E7B8A") for x in (150, 480, 820)) + hut(800, 800, .75)
    cx = 400 + 40 * sin(p)
    for k in range(10):
        y = 200 + 62 * k
        w = 270 * (1 - k / 11) ** 1.25 + 26
        x = cx + 60 * math.sin(k * .55 + 2 * math.pi * p) * (k / 10)
        s += oval(x, y, w, 40 - 2 * k, "#6E7B8A" if k % 2 else "#8A96A3")
        q = 2 * math.pi * (p * 2 + k * .17)
        s += line(f"M{x + w * .8 * math.cos(q) - 40:.0f} {y + 6} q40 14 80 0", 9, "#D5DCE2") if math.sin(q) > 0 else ""
    for k in range(7):
        a = 2 * math.pi * (p + k / 7)
        s += at(box(-16, -8, 32, 16, 4, WOOD[1]), cx + 170 * math.cos(a), 740 + 50 * math.sin(a), 1, 360 * p + 50 * k)
    return s


def flood(p, m):
    s = box(0, 0, 960, 960, 0, GREYSKY) + cloud(230, 180, 1.2, CLOUD2) + cloud(740, 200, 1.3, CLOUD2)
    s += hut(430, 800, 1.75, "#F3C98B") + tree(850, 900, 4, .95)
    s += waves(600, "#A98B5C", p, 14, 240) + waves(690, "#97794C", p + .5, 14, 240)
    pot = at(fill("M-70 -20 L70 -20 L50 60 L-50 60 Z", RED[0]) + oval(0, -20, 70, 16, RED[1]), 190 + 16 * sin(p), 640 + 12 * cos(p), 1, 12 * sin(p))
    chair = at(line("M-60 40 L-60 -100 M-60 -20 L60 -20 L60 40", 22, WOOD[1]), 690, 650 + 12 * sin(p), 1, 30 + 8 * cos(p))
    return s + chair + pot + waves(730, "#97794C", p + .2, 12, 240) + marks("#B99C6C", p, 830, 320, 130)


def hot(p, m):
    s = box(0, 0, 960, 960, 0, "#F9C66B") + big_sun(790, 220, 96, 30 * p, RED[0], 12)
    s += at(bust(BROWN, WHITE) + big_front(BROWN, BLACK, "short", eyes=(.5, .5), brow=2, angry=-1, cheeks="#D9634A", mouth=lips("open", .75) + oval(0, 66, 10, 12, TONGUE), extra="moustache"), 390, 520, 2.7)
    for k, (x, y) in enumerate(((250, 380), (520, 400), (228, 560), (560, 560), (300, 340))):
        t = (p + k / 5) % 1
        s += fill(f"M{x} {y + 110 * t - 26:.0f} C{x + 16} {y + 110 * t:.0f} {x + 14} {y + 110 * t + 18:.0f} {x} {y + 110 * t + 18:.0f} C{x - 14} {y + 110 * t + 18:.0f} {x - 16} {y + 110 * t:.0f} {x} {y + 110 * t - 26:.0f} Z", "#7CC4EE")
    a = 22 * sin(p, 2)
    fan = fill("M0 0 L-120 -170 C-60 -230 60 -230 120 -170 Z", GREEN[0]) + "".join(line(f"M0 0 L{x} {y}", 6, GREEN[1]) for x, y in ((-70, -196), (0, -210), (70, -196))) + line("M0 0 L0 90", 22, WOOD[1])
    return s + line("M900 1040 L800 860", 104, BROWN[0]) + at(fan, 770, 800, 1.1, -30 + a) + oval(770, 850, 56, 50, BROWN[0])


def cold(p, m):
    j = 5 * (1 if (p * 10) % 2 < 1 else -1)
    face = bust(FAIR, NAVY) + shift(big_front(FAIR, BLACK, "short", eyes=(.9, .9), brow=3, angry=-1.2, cheeks="#7FA9D6", mouth=box(-24, 40, 48, 20, 8, PALE) + line("M-24 50 L24 50 M-12 41 L-12 59 M0 41 L0 59 M12 41 L12 59", 3, DEEP)), j / 2.7, 0)
    cap = fill("M-74 -22 C-86 -120 86 -120 74 -22 Z", RED[0]) + box(-84, -38, 168, 30, 14, PALE) + oval(0, -104, 22, 22, PALE)
    face += shift(cap, j / 2.7, 0) + line("M-56 96 Q0 134 56 96", 38, YELLOW[0]) + line("M40 106 L52 190", 36, YELLOW[1])
    s = box(0, 0, 960, 960, 0, "#BBD8EA") + at(face, 480, 510, 2.7)
    for k, (x, y) in enumerate(((120, 220), (830, 200), (860, 520), (110, 560))):
        s += at("".join(turn(line("M0 0 L0 -50 M0 -34 L-14 -48 M0 -34 L14 -48", 8, PALE), 60 * i, 0, 0) for i in range(6)), x, y, 1, 0)
    t = p * 2 % 1
    for k in (-1, 1):
        s += line(f"M{480 + k * 220} {620} q{k * 18} 24 0 48 t0 48", 12, PALE)
    return s + oval(640 + 70 * t, 690 - 20 * t, 26 + 26 * t, 18 + 18 * t, PALE, f'fill-opacity="{.9 - .8 * t:.2f}"')


def sunrise(p, m):
    t = ease(min(1, p / .7))
    y = 720 - 330 * t
    s = box(0, 0, 960, 960, 0, "#FBD9B0") + box(0, 84, 960, 200, 0, "#BFE0EE") + box(0, 284, 960, 150, 0, "#F6E3C4")
    s += big_sun(560, y, 110, 0, YELLOW[0], 12) + fill("M-10 700 Q240 600 480 690 T970 660 L970 970 L-10 970 Z", GRASS) + box(0, 850, 960, 120, 0, GRASS2)
    crow = .55 < p < .92
    r = line("M200 690 L200 830", 26, WOOD[1]) + line("M60 730 L340 730 M60 790 L340 790", 22, WOOD[1])
    b = fill("M-90 20 C-150 -20 -150 -100 -120 -130 C-100 -80 -80 -70 -50 -60 C0 -60 10 -90 14 -130 C20 -170 70 -170 76 -130 C80 -40 60 50 0 60 C-40 66 -70 50 -90 20 Z", PALE) + fill("M20 -160 q10 -40 24 -12 q14 -34 24 0 q24 -14 14 24 Z", RED[0]) + oval(54, -132, 7, 8, INK)
    b += fill("M74 -140 L112 -150 L78 -122 Z M76 -126 L106 -106 L74 -112 Z" if crow else "M76 -138 L112 -124 L76 -114 Z", ORANGE[0]) + oval(72, -96, 12, 18, RED[0]) + line("M-10 60 L-10 90 M16 58 L16 90", 9, ORANGE[1])
    s += r + at(b, 200, 632, 1.05, -8 if crow else 0)
    if crow:
        s += "".join(line(f"M{334 + x} {470 + y} l{d} {e}", 14, PALE) for x, y, d, e in ((0, 0, 40, -26), (12, 36, 52, 0), (-20, -30, 24, -44)))
    return s


def sunset(p, m):
    t = ease(min(1, p / .75))
    y = 430 + 270 * t
    s = box(0, 0, 960, 960, 0, "#F08A5B") + box(0, 84, 960, 160, 0, "#7A4A7E") + box(0, 244, 960, 140, 0, "#C25A6B") + oval(480, y, 150, 150, YELLOW[0])
    s += box(0, 640, 960, 320, 0, "#5B4A80")
    for k in range(5):
        w = (170 - 26 * k) * (1 - .3 * t)
        s += line(f"M{480 - w:.0f} {676 + 40 * k} L{480 + w:.0f} {676 + 40 * k}", 14, YELLOW[0])
    for k, (x, yy) in enumerate(((180, 330), (290, 270), (390, 340))):
        f = 18 * math.sin(2 * math.pi * (p * 3 + k / 3))
        x += 380 * p
        s += line(f"M{x - 44:.0f} {yy - f:.0f} Q{x - 18:.0f} {yy - 26:.0f} {x:.0f} {yy} Q{x + 18:.0f} {yy - 26:.0f} {x + 44:.0f} {yy - f:.0f}", 11, INK)
    return s


TILES = [
    ("sunny", sunny, ALL, 1 / 3, .1), ("cloudy", cloudy, ALL, 1 / 3, .1), ("breeze", breeze, ALL, 2 / 3, .2), ("windy", windy, ALL, 1 / 3, .42),
    ("drizzle", drizzle, ALL, 2 / 3, .1), ("rain", rain, ALL, 2 / 3, .1), ("downpour", downpour, ALL, 1, .1), ("hail", hail, ALL, 1, .1),
    ("lightning", lightning, ALL, 2 / 3, .58), ("storm", storm, ALL, 2 / 3, .68), ("snow", snow, ALL, 1 / 3, .1), ("fog", fog, ALL, 1 / 3, .1),
    ("hot", hot, ALL, 2 / 3, .3), ("cold", cold, ALL, 1, .1), ("sunrise", sunrise, ALL, 1 / 3, .6), ("sunset", sunset, ALL, 1 / 3, .45),
    ("rainbow", rainbow, ALL, 1 / 3, .7), ("flood", flood, ALL, 2 / 3, .1), ("dust storm", dust_storm, ALL, 2 / 3, .6), ("tornado", tornado, ALL, 2 / 3, .2),
]

if __name__ == "__main__":
    save("weather", TILES)
