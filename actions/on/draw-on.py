#!/usr/bin/env python3
"""Draws the nine "ON" phrases and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-on.py        the grid GIF: python3 ../build-grid-gif.py on

As in ../up and ../out, every phrase has a scene of its own, and only phrases whose meaning still is "on" are here: on the body or a place
(put, try, get, hang, hold), running and not off (turn, switch), or aimed at one person (call, pick). Nine pass, so the grid is 3 x 3.
Left out: "push on", "move on", "carry on", "go on" and "keep on" (on = forward, so only somebody who walks is to be seen), and "take on",
"work on" and "catch on" (the picture is only carry, repair and wear).
The room, the pointing hand, the clock of a tile and the small helpers come from ../up/draw-up.py.
"""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(HERE))
from figures import (BLACK, BROWN, DARK, FAIR, GREEN, GREY, INK, NAVY, ORANGE, PURPLE, RED, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: E402
                     Person, box, fill, group, line, oval, pose_at)

spec = importlib.util.spec_from_file_location("draw_up", os.path.join(os.path.dirname(HERE), "up", "draw-up.py"))
up = importlib.util.module_from_spec(spec)
spec.loader.exec_module(up)
part, go, pop, room, shade, stand, walk, waves, burst, sad, tiles = up.part, up.go, up.pop, up.room, up.shade, up.stand, up.walk, up.waves, up.burst, up.sad, up.tiles
FEET, PAPER, WATER = up.FEET, up.PAPER, up.WATER

TITLE = "ON"
COLOURS = 96

# one family of pinks and mauves: the wall and the floor
ROSE, MAUVE, SHELL, HEATHER = ("#F8D3DF", "#DE9DB4"), ("#EBD3EE", "#C49ACB"), ("#FAD5CB", "#E3A392"), ("#DCC8E6", "#AE8DC2")
DOWN = "#CC8AA2"                                                           # a shadow on the floor


def laugh(who, wide=1.0):
    """An open mouth on a side face."""
    x, y = who.at["head"]
    z = who.size * who.big_head
    return oval(x + 50 * z, y + 48 * z, 15 * z * wide, 17 * z * wide, "#8E2F2F")


# ---------- the twelve; q runs 0..1 once, and the end of the story is held until about .94 ----------
def cap(c=RED):
    """A cap seen from the front; the middle of its lower edge is at 0 0."""
    return fill("M-84 0 C-88 -96 -44 -122 0 -122 C44 -122 88 -96 84 0 Z", c[0]) + fill("M-20 0 C-30 -70 -14 -110 0 -122 C14 -110 30 -70 20 0 Z", "#E8705F") + oval(0, -122, 13, 9, c[1]) + fill("M-92 -6 C-60 -30 60 -30 92 -6 C110 26 60 34 0 34 C-60 34 -110 26 -92 -6 Z", c[1])


def put_on(q):
    """He lifts the cap from his side and puts it on his head."""
    boy = Person(WHEAT, BLACK, "short", GREEN, NAVY, view="front", size=1.42, big_head=1.12)
    low = dict(x=480, y=946, ua=44, la=70, ua2=10, la2=6)
    top = dict(x=480, y=946, ua=128, la=212, ua2=10, la2=6)
    done = dict(x=480, y=946, ua=14, la=8, ua2=10, la2=6)
    pose = pose_at(q, (0, low), (.1, low), (.48, top), (.62, top), (.8, done), (.95, done), (1, low))
    s = box(0, 0, 960, 960, 0, ROSE[0])
    body = boy.draw(pose, mouth="open" if .56 < q < .95 else "smile", arms=False)
    hx, hy = boy.at["hand"]
    x, y = boy.at["head"]
    z = boy.size * boy.big_head
    rest = (x, y - 38 * z)
    held = (hx - 40, hy + 10)
    t = 1 if .48 <= q < .95 else 0
    near = go(q, .3, .48) if q < .95 else 0
    cx, cy = (rest if t else (held[0] + (rest[0] - held[0]) * near, held[1] + (rest[1] - held[1]) * near))
    turn = 0 if t else 26 * (1 - near)
    return s + body + boy.arm("2") + group(cap(), f"translate({cx:.0f} {cy:.0f}) rotate({turn:.0f}) scale({z * .98:.2f})") + boy.arm("")


def try_on(q):
    """In front of the mirror: a red jacket on, no; a yellow one on, yes. The price is still on it."""
    red, yellow = .06 < q < .4, .5 < q < .96
    c = RED if red else YELLOW
    s = room(SHELL, 790) + shade(290, 852, 170, "#CC8877") + shade(700, 856, 170, "#CC8877")
    s += line("M560 850 L596 780 M840 850 L804 780", 24, WOOD[1]) + box(520, 116, 360, 690, 60, WOOD[1]) + box(550, 146, 300, 630, 40, "#CFE6F2")

    def her(x, y, z):
        look = Person(BROWN, BLACK, "long", c if red or yellow else WHITE, NAVY, view="front", sleeve="long" if red or yellow else "short", size=z, big_head=1.12, shoe="#5C3420")
        no = 13 * math.sin(6 * math.pi * part(q, .14, .4)) if red else 0
        out = go(q, .54, .66) if yellow else go(q, .08, .16) if red else 0
        pose = dict(x=x, y=y, ua=14 + 22 * out, la=8 + 34 * out, th=5, head=no)
        body = look.draw(pose, arms=False, mouth="open" if yellow else "smile")
        if red or yellow:                                                   # the jacket is open: the shirt shows, and the price hangs down
            body += fill(f"M{x - 26 * z:.0f} {y - 204 * z:.0f} L{x + 26 * z:.0f} {y - 204 * z:.0f} L{x + 20 * z:.0f} {y + 30 * z:.0f} L{x - 20 * z:.0f} {y + 30 * z:.0f} Z", WHITE[0])
        body += look.arm("2") + look.arm("")
        if red:
            body += group(sad(look), f"rotate({no:.1f} {look.at['head'][0]:.0f} {look.at['head'][1]:.0f})")
        if red or yellow:
            hx, hy = look.at["hand2"]
            body += line(f"M{hx + 4 * z:.0f} {hy - 34 * z:.0f} l{-22 * z:.0f} {60 * z:.0f}", 5 * z, INK) + box(round(hx - 48 * z), round(hy + 22 * z), round(56 * z), round(80 * z), round(8 * z), PAPER) + line(f"M{hx - 34 * z:.0f} {hy + 62 * z:.0f} l{28 * z:.0f} 0", 8 * z, INK)
        return body
    s += '<clipPath id="glass"><rect x="550" y="146" width="300" height="630" rx="40"/></clipPath><g clip-path="url(#glass)">' + group(her(0, 552, .68), "translate(700 0) scale(-1 1)") + "</g>" + line("M590 260 L640 200 M590 320 L690 200", 11, "#FFFFFF")
    x, y = 280, FEET - 300 * .98
    s += her(x, y, .98)
    show = part(q, .4, .5) if .4 <= q <= .5 else 0
    if .4 <= q <= .5 or q <= .06 or q >= .96:                              # the next one, held up on its hanger
        k = YELLOW if show else RED
        coat = line("M0 0 L0 30 M-70 66 L0 30 L70 66", 12, WOOD[1]) + line("M-74 92 L-112 270", 58, k[1]) + line("M74 92 L112 270", 58, k[1])
        coat += fill("M-34 48 L34 48 C70 54 104 70 104 100 L108 320 L-108 320 L-104 100 C-104 70 -70 54 -34 48 Z", k[0]) + fill("M-24 48 L0 120 L24 48 Z", PAPER) + line("M0 120 L0 316", 7, k[1])
        s += group(coat, f"translate({x} {y - 230:.0f})") + "".join(oval(x + 116 * d, y - 20, 28, 28, BROWN[0]) for d in (-1, 1))
    return s


def get_on(q):
    """The bus waits with its door open; she walks up, steps in, and is on it."""
    girl = Person(BROWN, BLACK, "braid", YELLOW, NAVY, size=.74, big_head=1.2, shoe="#F4EFE4")
    s = room(SHELL, 800)
    s += box(290, 176, 760, 590, 46, RED[0]) + box(290, 640, 760, 40, 0, PAPER) + box(290, 740, 760, 40, 0, RED[1])
    for k, x in enumerate((640, 830)):
        s += box(x, 256, 160, 180, 16, "#CFE6F2")
        who = ((FAIR, GREY, "bun", GREEN), (DARK, BLACK, "short", ORANGE))[k]
        s += f'<clipPath id="win{k}"><rect x="{x}" y="256" width="160" height="180" rx="16"/></clipPath><g clip-path="url(#win{k})">' + Person(*who[:3], who[3], NAVY, view="front", size=.62, big_head=1.1).draw(dict(x=x + 80, y=530, ua=8, la=4)) + "</g>"
    s += oval(800, 786, 88, 88, INK) + oval(800, 786, 40, 40, STONE[0])
    s += box(370, 236, 218, 560, 12, "#5A2A2A") + box(370, 756, 218, 44, 0, STONE[1]) + box(340, 236, 34, 520, 8, STONE[0]) + box(586, 236, 34, 520, 8, STONE[0]) + line("M560 420 L560 700", 14, YELLOW[0])
    t = part(q, .04, .52)
    u = go(q, .52, .74)
    if q > .96:
        t = u = 0
    x = 70 + 270 * t + 146 * u
    y = FEET - 222 - 82 * u
    if u <= 0:
        pose = walk(2 * t, x, y)
    else:
        a = math.sin(math.pi * u)
        pose = dict(x=x, y=y, lean=8 * a + 1, ua=20 + 50 * a, la=30 + 60 * a, ua2=-10 * a, la2=10, th=6 + 58 * a, sh=2 - 14 * a, th2=-4 - 18 * a, sh2=-4 - 30 * a)
    return s + (shade(x, 852, 96, "#CC8877") if u < .5 else "") + girl.draw(pose)


def turn_on(q):
    """A finger presses the switch, and the lamp lights the room."""
    on = .42 < q < .95
    s = box(0, 0, 960, 960, 0, "#FBE6B8" if on else "#7E6A93")
    if on:
        s += oval(330, 420, 330, 330, "#FFF6D8")
    s += line("M330 0 L330 250", 13, INK) + box(286, 236, 88, 82, 14, STONE[1]) + line("M290 264 L370 264 M290 290 L370 290", 7, "#7D8B95")
    s += fill("M286 314 C286 350 214 380 214 462 A116 116 0 0 0 446 462 C446 380 374 350 374 314 Z", YELLOW[0] if on else "#C9BCD8")
    s += line("M296 462 L312 412 L330 452 L348 412 L364 462", 9, RED[0] if on else "#8D7CA3")
    if on:
        s += burst(330, 450, 158, 216, (-135, -105, -75, -45, 45, 75, 105, 135, 180), YELLOW[0], 22)
    press = go(q, .16, .4) - go(q, .56, .76)
    s += box(560, 540, 190, 260, 24, "#E6DCEF" if on else "#B7A8C9") + box(606, 590, 98, 160, 14, PAPER)
    s += box(606, 590 + (0 if on else 76), 98, 84, 14, "#D5C8E2")
    return s + group(up.pointer(BROWN, GREEN), f"translate({656 + 120 * (1 - press):.0f} {(716 if on else 636) + 90 * (1 - press) - (80 if on else 0):.0f}) scale(-.86 .86) rotate(-40)")


def switch_on(q):
    """A finger presses the button of the fan; it goes round and its ribbons fly."""
    on = .3 < q < .95
    x, y, r = 570, 340, 232
    s = room(HEATHER, 740) + shade(570, 836, 250, "#967AAA")
    s += box(x - 30, 520, 60, 180, 10, STONE[1]) + box(360, 664, 420, 164, 44, NAVY[0]) + oval(456, 746, 50, 50, NAVY[1]) + oval(456, 746, 38, 38, GREEN[0] if on else STONE[1]) + "".join(oval(v, 746, 20, 20, NAVY[1]) for v in (570, 640, 710))
    s += oval(x, y, r, r, NAVY[1]) + oval(x, y, r - 24, r - 24, "#F1E6F5")
    if on:
        s += oval(x, y, 184, 184, "#BFD3E8")
    blade = fill("M0 -20 C-80 -54 -98 -168 -27 -180 C44 -186 62 -98 0 -20 Z", NAVY[0])
    s += group("".join(group(blade, f"rotate({120 * k})") for k in range(3)), f"translate({x} {y}) rotate({40 + (360 * 7 * part(q, .3, .95) if on else 0):.0f})")
    s += "".join(line(f"M{x} {y} L{x + (r - 24) * math.sin(math.pi * k / 4):.0f} {y + (r - 24) * math.cos(math.pi * k / 4):.0f}", 5, STONE[1]) for k in range(8)) + oval(x, y, 42, 42, RED[0])
    for k, c in enumerate((RED[0], YELLOW[0], GREEN[0])):
        y0 = y - 66 + 66 * k
        f = 26 * math.sin(16 * math.pi * q + 2 * k)
        s += line(f"M{x + 40} {y0} C{x + 140} {y0 - 40 + f:.0f} {x + 220} {y0 + 40 - f:.0f} {x + 360} {y0 - 10 + f:.0f}" if on else f"M{x + 26 + 28 * k} {y0} L{x + 32 + 28 * k} {y0 + 190}", 22, c)
    press = go(q, .1, .28) - go(q, .4, .54)
    return s + group(up.pointer(FAIR, YELLOW), f"translate({450 - 90 * (1 - press):.0f} {750 + 20 * (1 - press):.0f}) scale(.84) rotate(-4)")


def hang_on(q):
    """He holds the branch tight with both hands; one hand slips, and takes hold again."""
    boy = Person(FAIR, BLACK, "short", RED, NAVY, view="front", legs="shorts", size=.9, big_head=1.14, shoe="#F4EFE4")
    a = 11 * math.sin(4 * math.pi * q)
    slip = go(q, .3, .42) - go(q, .52, .64)
    s = box(0, 0, 960, 960, 0, MAUVE[0]) + fill("M0 880 C260 820 700 820 960 880 L960 960 L0 960 Z", MAUVE[1])
    s += line("M-20 190 C260 230 640 170 1000 210", 54, WOOD[1]) + line("M640 190 C720 130 760 110 850 96", 30, WOOD[1])
    s += "".join(group(fill("M0 0 C30 -50 90 -50 120 0 C90 40 30 40 0 0 Z", GREEN[k % 2]), f"translate({x} {y}) rotate({r})") for k, (x, y, r) in enumerate(((60, 180, -60), (120, 215, 50), (850, 100, -20), (800, 130, 60), (880, 220, 70), (700, 150, -80))))
    pose = dict(x=0, y=0, ua=152, la=176, ua2=152 - 60 * slip, la2=176 - 60 * slip, th=8 + a * .8, sh=-4 + a, th2=8 - a * .8, sh2=-4 - a)
    boy.joints(pose)
    ax, ay = boy.at["hand"]
    pose.update(x=480 + 112 - ax, y=206 - ay)
    body = boy.draw(pose, mouth="open")
    hx, hy = boy.at["hand"]
    fingers = line(f"M{hx - 24:.0f} {hy - 14:.0f} L{hx - 24:.0f} {hy + 12:.0f} M{hx:.0f} {hy - 16:.0f} L{hx:.0f} {hy + 12:.0f} M{hx + 24:.0f} {hy - 14:.0f} L{hx + 24:.0f} {hy + 12:.0f}", 21, FAIR[0])
    kx, ky = boy.at["hand2"]
    if slip < .1:
        fingers += line(f"M{kx - 24:.0f} {ky - 14:.0f} L{kx - 24:.0f} {ky + 12:.0f} M{kx:.0f} {ky - 16:.0f} L{kx:.0f} {ky + 12:.0f} M{kx + 24:.0f} {ky - 14:.0f} L{kx + 24:.0f} {ky + 12:.0f}", 21, FAIR[0])
    x, y = boy.at["head"]
    drops = "".join(oval(x + d * 104, y - 20 + 20 * e, 10, 15, WATER) for d, e in ((-1, 0), (1, 1))) if slip > .5 else ""
    return s + group(body + fingers + drops, f"rotate({(5 + 5 * slip) * math.sin(4 * math.pi * q):.1f} {hx:.0f} {hy:.0f})")


def hold_on(q):
    """The bus sways. She has both hands on the pole and stays; he holds nothing and is thrown about."""
    her = Person(DARK, BLACK, "bun", ORANGE, NAVY, size=.92, big_head=1.12, shoe="#5C3420", extra="earring")
    him = Person(WHEAT, BLACK, "short", GREEN, WHITE, size=.92, big_head=1.12, shoe="#5C3420")
    a = math.sin(4 * math.pi * q)
    s = box(0, 0, 960, 960, 0, ROSE[0]) + box(0, 780, 960, 180, 0, "#957479") + box(0, 596, 960, 26, 0, ROSE[1])
    s += box(40, 170, 880, 340, 40, "#CFE6F2")
    trees = "".join(oval((960 * (k / 3 - q)) % 960 - 0, 440, 70, 84, GREEN[0]) for k in range(3))
    s += '<clipPath id="pane"><rect x="40" y="170" width="880" height="340" rx="40"/></clipPath><g clip-path="url(#pane)">' + trees + box(0, 460, 960, 60, 0, "#A9C793") + "</g>"
    s += box(462, 150, 34, 380, 0, ROSE[0])
    s += shade(230, 852, 110, "#7B5D62") + shade(694 + 26 * a, 852, 130, "#7B5D62")
    body = her.draw(dict(x=214, y=FEET - 274, lean=9 * a, head=-4 * a, ua=96 - 4 * a, la=124, ua2=78 - 4 * a, la2=100, th=14, sh=6, th2=-12, sh2=-10), arms=True)
    (hx, hy), (kx, ky) = her.at["hand"], her.at["hand2"]
    pole = 408
    s += line(f"M{pole} 60 L{pole} 846", 28, YELLOW[0])
    s += body + "".join(line(f"M{pole - 14} {y:.0f} L{pole + 14} {y:.0f}", 44, c) for y, c in ((ky, DARK[1]), (hy, DARK[0])))
    b = abs(a)
    s += him.draw(dict(x=694 + 26 * a, y=FEET - 270 + 10 * b, lean=28 * a, head=-8 * a, ua=102 - 28 * a, la=112 - 42 * a, ua2=-64 + 14 * a, la2=-104 + 20 * a, th=16 + 34 * a, sh=4 + 6 * a, th2=-16 + 30 * a, sh2=-22 + 8 * a))
    x, y = him.at["head"]
    return s + oval(x + 48, y + 50, 14, 17, "#8E2F2F")


def call_on(q):
    """Three hands are up; the teacher points at one, and that one stands and speaks."""
    teacher = Person(FAIR, BLACK, "bun", PURPLE, PURPLE, extra="earring bindi glasses", legs="saree", scarf=YELLOW[0], size=.92, shoe="#5C3420")
    s = room(SHELL, 780) + box(-20, 112, 372, 330, 10, WOOD[1]) + box(-20, 132, 352, 290, 4, GREEN[1]) + line("M226 200 L300 200 M226 250 L286 250 M226 300 L300 300", 11, "#BFD9C6")
    pick = go(q, .3, .5) - go(q, .96, 1)
    aim = go(q, .14, .32) - go(q, .96, 1)
    chosen = 1
    if pick > .3:
        s += fill("M560 84 L760 84 L800 800 L520 800 Z", "#FFF3DC") + oval(660, 800, 140, 26, "#FFF3DC")
    for k, (x, skin, style, top) in enumerate(((452, DARK, "plaits", GREEN), (664, WHEAT, "short", RED), (866, BROWN, "short", NAVY))):
        kid = Person(skin, BLACK, style, top, NAVY, view="front", size=.6, big_head=1.3, arms=1.3)
        mine = k == chosen
        rise = 124 * pick if mine else 0
        down = go(q, .46, .6) - go(q, .96, 1) if not mine else pick
        body = kid.draw(dict(x=x, y=742 - rise, ua=12 + 134 * (1 - down), la=6 + 172 * (1 - down), ua2=10, la2=4), mouth="open" if mine and q > .5 and (q * 9) % 1 < .55 else "smile")
        s += body
        if mine and .52 < q < .95:
            hx, hy = kid.at["head"]
            s += waves(hx + 20, hy + 20, 2, 1, 96, 44, NAVY[0], 15, -20, 30)
        s += box(x - 92, 690, 184, 34, 8, WOOD[0]) + box(x - 80, 724, 160, 120, 4, WOOD[1])
    body = teacher.draw(dict(x=150, y=FEET - 276, lean=4 * aim, ua=20 + 72 * aim, la=40 + 54 * aim, ua2=6, la2=14, th=3, sh=0))
    hx, hy = teacher.at["hand"]
    s += shade(160, 852, 120, "#CC8877") + body
    return s + (line(f"M{hx + 6:.0f} {hy:.0f} L{hx + 62:.0f} {hy + 2:.0f}", 21, FAIR[0]) if aim > .6 else "")


def pick_on(q):
    """Two big boys and one small one: they poke him, again and again. He looks down."""
    big = Person(BROWN, BLACK, "short", RED, NAVY, size=1.0, big_head=1.06, shoe=INK, width=1.2)
    pal = Person(FAIR, BLACK, "short", ORANGE, ("#6E5A7E", "#5B496A"), size=.96, big_head=1.06, shoe=INK, width=1.1)
    small = Person(WHEAT, BLACK, "short", ("#9CC3E6", "#7FA9CF"), NAVY, view="front", legs="shorts", size=.62, big_head=1.36, shoe="#F4EFE4")
    m = (1 - math.cos(4 * math.pi * q)) / 2
    hit = max(0, m - .6) / .4
    s = room(HEATHER, 790) + shade(150, 852, 120, "#967AAA") + shade(390, 852, 140, "#967AAA") + shade(720, 852, 100, "#967AAA")
    s += pal.draw(dict(x=140, y=FEET - 288, lean=6 + 5 * m, head=-6, ua=62, la=98, ua2=8, la2=16, th=4, sh=0, th2=-6, sh2=-4)) + laugh(pal, .9 + .3 * m)
    pose = dict(x=360, y=FEET - 300, lean=12 + 8 * m, head=2, ua=58 + 26 * m, la=112 - 22 * m, ua2=-16, la2=24, th=14, sh=6, th2=-12, sh2=-12)
    boy = big.draw(pose)
    hx, hy = big.at["hand"]
    boy += line(f"M{hx + 8:.0f} {hy:.0f} L{hx + 56:.0f} {hy + 6:.0f}", 24, BROWN[0]) + laugh(big, .8)
    kid = small.draw(dict(x=716 + 34 * hit, y=FEET - 186, lean=7 + 9 * hit, head=9, ua=10, la=-10, ua2=16, la2=-34, th=5, sh=1))
    x, y = small.at["head"]
    z = small.size * small.big_head
    tilt = (7 + 9 * hit) * .6 + 9
    tear = (2 * q) % 1
    face = group(sad(small), f"rotate({tilt:.0f} {x:.0f} {y:.0f})") + oval(x - 30, y + 26 + 66 * tear, 9, 13, WATER)
    return s + kid + face + boy + (burst(hx + 78, hy + 6, 26, 62, (-20, 20, 160), PAPER, 14) if hit > .5 else "")


TILES = tiles((
    ("put on", put_on, .60), ("try on", try_on, .78), ("get on", get_on, .66),
    ("turn on", turn_on, .50), ("switch on", switch_on, .74), ("hang on", hang_on, .08),
    ("hold on", hold_on, .125), ("call on", call_on, .64), ("pick on", pick_on, .25)))

if __name__ == "__main__":
    up.grid.save_stills("on", TILES, HERE)
