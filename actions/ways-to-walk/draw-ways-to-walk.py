#!/usr/bin/env python3
"""Draws the sixteen "Ways to walk" and saves each as a 960 x 960 WebP with no words.

Run: python3 draw-ways-to-walk.py        the grid GIF: python3 ../build-grid-gif.py ways-to-walk
"""
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scenes import *  # noqa: E402,F403

TITLE = "Ways to walk"
COLS = 4
COLOURS = 72

# one family of sand and peach
SAND, PEACH, CREAM, ROSE = ("#FBE6BE", "#E9C586"), ("#FCD9C0", "#EDB08A"), ("#F6EBD2", "#DCC596"), ("#F8D3CC", "#E3A59B")
LIGHT = {SAND: "#F5D9A4", PEACH: "#F6C4A4", CREAM: "#EADAB4", ROSE: "#EFBCB3"}


def street(c, p, gap=370, way=-1, x=480, w=170):
    return room(c, 806) + marks(LIGHT[c], p, 860, gap, gap * .4, way) + shadow(x, 836, w, "#C99F63" if c in (SAND, CREAM) else "#CF8B72")


def walk(p, m):
    who = Person(WHEAT, BLACK, "braid", GREEN, WHITE, extra="earring", hem=.5, sleeve="long", scarf=YELLOW[0], shoe="#8A5636", size=1.02)
    return street(SAND, p, 430) + who.draw(stand(who, gait(p, 24)))


def stroll(p, m):
    old = Person(FAIR, SILVER, "bald", WHITE, STONE, extra="glasses moustache", hem=.55, sleeve="long", shoe="#8A5636", size=1.0)
    q = gait(p, 13, 24, 0, 0, -3)
    q.update(ua=-40, la=26, ua2=-36, la2=30)
    s = room(CREAM, 806)
    for k in range(-1, 5):
        x = 300 * k - 300 * p
        s += oval(x + 90, 760, 96, 80, "#8FB96A") + "".join(oval(x + 90 + a, 730 + b, 15, 15, c) for a, b, c in ((-46, 10, RED[0]), (4, -26, YELLOW[0]), (48, 16, RED[0])))
    return s + marks(LIGHT[CREAM], p, 860, 300, 120) + shadow(480, 836, 150, "#C9B27E") + old.draw(stand(old, q, 812))


def stride(p, m):
    man = Person(DARK, BLACK, "short", NAVY, BLACK, sleeve="long", shoe="#5C3420", size=1.02, extra="moustache")
    q = gait(p, 43, 30, 36, 14, 4)
    b = man.draw(stand(man, q, 812, 470))
    return street(PEACH, p * 2, 420, w=260) + b


def hurry(p, m):
    man = Person(WHEAT, BLACK, "short", WHITE, NAVY, sleeve="long", shoe=INK, size=1.0, extra="glasses")
    q = gait(p, 36, 74, 40, 70, 17, -6)
    body = man.draw(stand(man, q, 806 - 16 * abs(sin(p)), 500))
    hx, hy = man.at["hand2"]
    bag = box(hx - 62, hy + 10, 124, 88, 14, WOOD[1]) + line(f"M{hx - 24:.0f} {hy + 12:.0f} Q{hx:.0f} {hy - 22:.0f} {hx + 24:.0f} {hy + 12:.0f}", 10, WOOD[1])
    s = street(ROSE, p * 2, 330)
    for y, x, n in ((330, 60, 190), (440, 20, 210), (560, 90, 150), (680, 40, 170)):
        s += line(f"M{x + 40 * sin(p, 2):.0f} {y} l{n} 0", 18, PALE)
    hx, hy = man.at["head"]
    drops = "".join(fill(f"M{hx + a:.0f} {hy + b:.0f} q-34 -4 -30 16 q14 14 30 -16 Z", "#5FA9DC") for a, b in ((-86, -70), (-112, -10)))
    return s + bag + body + drops


def march(p, m):
    s = street(SAND, p, 400, w=330)
    for x in (260, 560):
        kid = Person(BROWN, BLACK, "short", GREEN, GREEN, sleeve="long", shoe=INK, size=.92, extra="", big_head=1.1)
        a = 2 * math.pi * p
        q = dict(lean=-3, ua=-52 * math.sin(a), la=-46 * math.sin(a), ua2=52 * math.sin(a), la2=58 * math.sin(a))
        for n, k in (("", 1), ("2", -1)):
            up = max(0, k * math.sin(a)) ** .8
            q["th" + n], q["sh" + n] = 74 * up - 10 * max(0, -k * math.sin(a)), -10 * up - 12 * max(0, -k * math.sin(a))
        s += kid.draw(stand(kid, q, 812, x))
        hx, hy = kid.at["head"]
        s += at(fill("M-68 -30 C-84 -104 44 -122 66 -44 L66 -26 Z", RED[1]) + box(-66, -44, 136, 22, 10, INK) + oval(34, -62, 10, 10, YELLOW[0]), hx, hy, .92 * 1.1)
    return s


def stomp(p, m):
    girl = Person(FAIR, BLACK, "bun", RED, NAVY, sleeve="long", shoe=INK, size=.94, big_head=1.16)
    a = 2 * math.pi * p
    q = dict(lean=6, head=8, ua=16, la=22, ua2=-14, la2=-8)
    for n, k in (("", 1), ("2", -1)):
        up = max(0, k * math.sin(a)) ** .7
        q["th" + n], q["sh" + n] = 78 * up + 4 * (1 - up), -14 * up
    s = street(ROSE, p, 260)
    hit = p % .5
    low = 14 if hit < .08 else 0
    body = girl.draw(stand(girl, q, 812 + low, 480))
    if hit < .2:
        for x, y, d, e in ((330, 800, -60, -40), (300, 846, -76, 0), (650, 800, 60, -40), (680, 846, 76, 0)):
            s += line(f"M{x} {y} l{d} {e}", 20, PALE)
    hx, hy = girl.at["head"]
    puff = "".join(oval(hx + x + k * (20 + 60 * (p * 2 % 1)), hy - 100 - 26 * (p * 2 % 1), 24, 18, PALE) for x, k in ((-44, -1), (52, 1)))
    brow = line(f"M{hx + 28:.0f} {hy - 40:.0f} L{hx + 66:.0f} {hy - 22:.0f}", 10, INK)
    return s + body + brow + puff


def tiptoe(p, m):
    boy = Person(WHEAT, BLACK, "short", YELLOW, WHITE, sleeve="long", shoe=None, size=.94, big_head=1.14)
    q = gait(p, 15, 60, 0, 0, 10)
    q.update(ua=54, la=196, ua2=30, la2=80, ft=46, ft2=46)
    q["th"] += 6; q["th2"] += 6
    s = room(CREAM, 806) + marks(LIGHT[CREAM], p, 860, 200, 90) + shadow(340, 836, 130, "#C9B27E")
    s += boy.draw(stand(boy, q, 794, 340))
    # the baby asleep in a cradle
    s += line("M620 520 L620 820 M900 520 L900 820", 22, WOOD[1]) + box(604, 640, 312, 120, 40, WOOD[0]) + box(634, 606, 252, 70, 32, "#7DBCE3")
    s += at(big_front(FAIR, BLACK, "baby", eyes=(0, 0), mouth=lips("smile", .5)), 690, 588, .9, -8)
    for k in range(3):
        t = (p / 3 + k / 3) % 1
        z = .5 + .5 * k
        s += at(line("M-20 -20 L20 -20 L-20 20 L20 20", 13, NAVY[0]), 780 + 40 * k, 470 - 74 * k, .6 + .3 * k)
    return s


def sneak(p, m):
    boy = Person(DARK, BLACK, "short", RED, NAVY, sleeve="short", shoe=None, size=.98, big_head=1.12)
    t = min(1, p / .78)
    q = gait(p * 3 / .78 if p < .78 else 0, 25, 40, 12, 0, 46, -44, 32)
    q["sh"] -= 34; q["sh2"] -= 34
    q["ua"] = 40 + 8 * sin(p, 4); q["la"] = 108; q["ua2"] = 58; q["la2"] = 118
    if p > .78:
        z = ease((p - .78) / .14)
        q["ua"], q["la"] = 40 + 40 * z, 108 - 14 * z
    s = box(0, 0, 960, 960, 0, "#4C5C86") + box(0, 806, 960, 160, 0, "#38466C")
    s += box(90, 130, 200, 230, 10, "#7F92C2") + oval(210, 220, 44, 44, "#FBF3B0") + oval(192, 210, 38, 40, "#7F92C2") + line("M190 130 L190 360 M90 245 L290 245", 12, "#38466C")
    s += line("M730 620 L710 826 M910 620 L924 826", 24, WOOD[1]) + box(690, 596, 250, 34, 12, WOOD[0]) + oval(816, 590, 96, 18, STONE[0])
    s += "".join(oval(x, y, 33, 32, YELLOW[k % 2]) for k, (x, y) in enumerate(((762, 562), (816, 562), (870, 562), (790, 516), (844, 516), (818, 472))))
    return s + shadow(210 + 250 * t, 836, 200, "#2B3757") + boy.draw(stand(boy, q, 812, 170 + 250 * t))


def shuffle(p, m):
    old = Person(BROWN, GREY, "bun", PURPLE, PURPLE, extra="glasses", legs="saree", sleeve="short", scarf=YELLOW[0], shoe=RED[0], size=1.0)
    q = gait(p, 9, 0, 5, 40, 24, -8)
    q.update(ft=0, ft2=0, ua=30, la=66)
    b = stand(old, q, 814, 440)
    body = old.draw(b)
    hx, hy = old.at["hand"]
    s = street(PEACH, p, 120, x=460, w=190)
    s += line(f"M{hx:.0f} {hy - 26:.0f} L{hx + 26:.0f} 826", 18, WOOD[1]) + line(f"M{hx - 34:.0f} {hy - 14:.0f} Q{hx - 16:.0f} {hy - 44:.0f} {hx + 2:.0f} {hy - 24:.0f}", 18, WOOD[1])
    for k in (0, 1):
        x = (290 if k else 330) - 30 * p
        s += line(f"M{x:.0f} {810 + 26 * k} l-70 0", 14, PALE)
    return s + body


def limp(p, m):
    man = Person(FAIR, BLACK, "short", ORANGE, NAVY, sleeve="short", legs="shorts", shoe=INK, size=1.0, extra="moustache")
    a = 2 * math.pi * p
    q = dict(lean=8 + 13 * max(0, -math.sin(a)), head=6, ua=10 - 26 * math.sin(a), la=26 - 20 * math.sin(a), ua2=20 * math.sin(a), la2=20 + 20 * math.sin(a))
    q["th"] = 16 * math.sin(a); q["sh"] = q["th"] - 2                             # the bad leg stays stiff
    q["th2"] = -30 * math.sin(a); q["sh2"] = q["th2"] - 6 - 54 * max(0, -math.cos(a))
    q["ft"] = 0
    b = stand(man, q, 812, 470)
    b["y"] += 26 * max(0, -math.sin(a - .5)) ** 2
    body = man.draw(b)
    kx, ky = man.at["knee"]; fx, fy = man.at["foot"]
    cx, cy = kx + (fx - kx) * .55, ky + (fy - ky) * .55
    band = line(f"M{cx:.0f} {cy:.0f} L{fx:.0f} {fy:.0f}", 60, PALE) + at(oval(24, 4, 50, 28, PALE), fx, fy) + line(f"M{cx - 26:.0f} {cy + 24:.0f} l54 14 M{cx - 26:.0f} {cy + 60:.0f} l56 14", 7, STONE[0])
    band += oval(fx + 40, fy - 4, 12, 9, RED[0])
    s = street(SAND, p, 280)
    if .5 < p < .95:
        band += "".join(line(f"M{fx + x:.0f} {fy + y:.0f} l{d} {e}", 14, RED[0]) for x, y, d, e in ((100, -30, 40, -20), (104, 10, 46, 4), (80, -62, 26, -38)))
    return s + body + band


def stagger(p, m):
    man = Person(WHEAT, GREY, "short", STONE, BLACK, sleeve="short", shoe="#8A5636", size=.92, extra="beard")
    a = 2 * math.pi * p
    sway = math.sin(a)
    q = dict(lean=22 * sway, head=16 * math.sin(a - .8), ua=60 * math.sin(a + 1), la=70 * math.sin(a + .6) + 20, ua2=-54 * math.sin(a) + 10, la2=-40 * math.sin(a) + 34,
             th=22 * math.sin(a) + 8, sh=22 * math.sin(a) - 20 * max(0, math.cos(a)), th2=-24 * math.sin(a) + 4, sh2=-26 * math.sin(a) - 26 * max(0, -math.cos(a)))
    s = room(CREAM, 806) + marks(LIGHT[CREAM], p, 860, 160, 70) + shadow(480, 836, 170, "#C9B27E")
    path_ = "M40 866 Q160 836 260 866 T480 866"
    s += line(path_, 14, PALE, 'stroke-dasharray="2 34"')
    body = man.draw(stand(man, q, 812, 480 - 70 * sway))
    hx, hy = man.at["head"]
    stars = ""
    for k in range(3):
        b = 2 * math.pi * (k / 3 + p)
        x, y = hx + 112 * math.cos(b), hy - 96 + 24 * math.sin(b)
        stars += at(fill("M0 -28 L8 -9 L28 -8 L12 5 L18 26 L0 14 L-18 26 L-12 5 L-28 -8 L-8 -9 Z", YELLOW[1]), x, y)
    return s + body + stars


def toddle(p, m):
    baby = Person(FAIR, BLACK, "baby", YELLOW, WHITE, sleeve="short", shoe=None, legs="shorts", size=.72, big_head=1.95, width=1.4, arms=.86)
    q = gait(p, 24, 44, 0, 0, 9 * sin(p, 1), 6)
    q.update(ua=104 + 8 * sin(p), la=122 + 8 * sin(p), ua2=88 - 8 * sin(p), la2=104 - 8 * sin(p))
    s = room(ROSE, 806) + marks(LIGHT[ROSE], p, 860, 190, 80) + shadow(350, 836, 140, "#CF8B72")
    s += turn(baby.draw(stand(baby, q, 812, 340)), 5 * sin(p), 340, 812)
    for y, k in ((470, 0), (580, 1)):                                          # somebody's arms, waiting
        s += line(f"M1000 {y - 90} L{750 - 12 * m:.0f} {y}", 74, WHEAT[k]) + oval(740 - 12 * m, y + 2, 44, 36, WHEAT[k]) + line(f"M1010 {y - 94} L884 {y - 47}", 116, GREEN[k], 'style="stroke-linecap:butt"')
        s += line(f"M{738 - 12 * m:.0f} {y - 20} L{690 - 12 * m:.0f} {y - 34} M{738 - 12 * m:.0f} {y + 6} L{684 - 12 * m:.0f} {y + 4}", 26, WHEAT[k])
    return s


def pace(p, m):
    man = Person(BROWN, BLACK, "short", WHITE, WOOD, sleeve="long", shoe=INK, size=.98, extra="glasses")
    q = gait(p * 4, 24, 46, 0, 0, 10, 14)
    q.update(ua=-40, la=26, ua2=-36, la2=30)
    there = p < .5
    t = p * 2 if there else 2 - p * 2
    x = 230 + 500 * (t if t < 1 else 1)
    s = room(PEACH, 806) + box(350, 150, 260, 656, 8, PALE) + box(376, 178, 208, 628, 4, "#DCE3E7") + oval(556, 510, 14, 14, STONE[1])
    s += box(430, 250, 100, 100, 50, PALE) + line("M480 272 L480 328 M452 300 L508 300", 20, RED[0])
    s += line("M150 858 L800 858", 14, PALE, 'stroke-dasharray="2 34"') + line("M190 834 L150 858 L190 882 M770 834 L810 858 L770 882", 16, PALE)
    body = man.draw(stand(man, q, 812, 0))
    return s + shadow(x, 836, 150, "#CF8B72") + group(body, f"translate({x:.0f} 0) scale({1 if there else -1} 1)")


def hike(p, m):
    who = Person(DARK, BLACK, "short", RED, WOOD, sleeve="long", shoe="#5C3420", size=.86, big_head=1.08)
    q = gait(p, 30, 60, 0, 0, 20, -8, 8)
    q.update(ua=50 + 12 * sin(p), la=92 + 6 * sin(p), ua2=-10, la2=30)
    s = box(0, 0, 960, 960, 0, "#CFE4F2")
    s += fill("M-40 640 L220 210 L400 470 L620 130 L1000 640 L1000 960 L-40 960 Z", "#A9BFD6") + fill("M620 130 L700 240 L650 226 L616 262 L584 218 L548 240 Z M220 210 L276 290 L236 276 L204 300 L172 288 Z", PALE)
    hill = fill("M-100 744 L1060 484 L1060 1100 L-100 1100 Z", "#9CC27A")
    for k in range(-1, 6):
        x = 240 * k - 240 * p
        hill += at(line("M0 0 l-10 -34 M12 0 l4 -40 M24 0 l18 -28", 9, "#6FA050"), x + 60, 768 - .224 * (x + 60))
    body = who.draw(stand(who, q, 0, 0))
    bx, by = who.at["neck"]; hx2, hy2 = who.at["hip"]; hx, hy = who.at["hand"]
    pack = at(box(-150, -12, 120, 178, 34, ORANGE[0]) + box(-156, 70, 60, 76, 18, ORANGE[1]) + box(-146, -46, 118, 44, 22, NAVY[0]), bx, by, .86, 18)
    pole = line(f"M{hx:.0f} {hy - 40:.0f} L{hx + 46 - 60 * p:.0f} 20", 13, WOOD[1])
    man = group(pack + body + pole, "translate(440 676)")
    return s + hill + man


def wade(p, m):
    man = Person(BROWN, BLACK, "turban", GREEN, WHITE, sleeve="short", legs="shorts", shoe=None, size=1.02, extra="black beard")
    man.hair = YELLOW
    q = gait(p, 24, 40, 12, 90, 8)
    q.update(ua=60 + 6 * sin(p), la=134, ua2=50, la2=130)
    body = man.draw(stand(man, q, 880, 470))
    hx, hy = man.at["hand"]
    shoes = "".join(at(fill("M-24 -14 L30 -14 C44 0 76 0 80 14 L-26 14 Z", WOOD[1]), hx - 6, hy - 30 - 26 * k) for k in (0, 1))
    s = box(0, 0, 960, 960, 0, "#F6EBD2") + box(0, 520, 960, 440, 0, "#8CC3DE") + body + shoes
    s += fill("M0 716 " + " ".join(f"Q{120 * k + 30 - 0} {702 if k % 2 else 730} {120 * k + 120} 716" for k in range(0, 9)) + " L960 960 L0 960 Z", "#5FA9DC", 'fill-opacity=".92"')
    for k in range(3):
        t = (p + k / 3) % 1
        s += f'<ellipse cx="{470 - 40 * t:.0f}" cy="722" rx="{90 + 200 * t:.0f}" ry="{12 + 26 * t:.0f}" fill="none" stroke="#FFFFFF" stroke-width="10" stroke-opacity="{1 - t:.2f}"/>'
    s += marks("#8CC3DE", p, 800, 320, 120, w=12) + marks("#8CC3DE", p + .5, 856, 320, 90, w=12)
    return s


def stumble(p, m):
    boy = Person(WHEAT, BLACK, "short", PURPLE, STONE, sleeve="short", shoe=INK, size=.98, big_head=1.1)
    a = dict(lean=2, ua=16, la=30, ua2=-16, la2=0, th=20, sh=14, th2=-16, sh2=-30)
    b = dict(lean=2, ua=-16, la=0, ua2=16, la2=30, th=-14, sh=-40, th2=14, sh2=6)
    hit = dict(lean=26, head=-10, ua=70, la=60, ua2=-60, la2=-40, th=8, sh=-16, th2=-6, sh2=-10)
    over = dict(lean=52, head=-26, ua=104, la=110, ua2=130, la2=140, th=62, sh=6, th2=-44, sh2=-70, ft2=40)
    hold = dict(lean=30, head=-10, ua=70, la=80, ua2=40, la2=60, th=58, sh=-6, th2=-24, sh2=-60, ft2=30)
    q = pose_at(p, (0, a), (.16, b), (.3, hit), (.46, over), (.62, hold), (.72, hold), (.9, a), (1, a))
    x = 230 + 90 * ease(p / .3) + 190 * ease((p - .3) / .3)
    if p > .8:
        x += 520 * ease((p - .8) / .2)
    s = room(SAND, 806) + fill("M420 820 C410 760 450 734 500 736 C560 738 580 780 572 820 Z", STONE[1]) + fill("M440 800 C440 766 470 750 502 752 C480 766 470 782 466 806 Z", STONE[0])
    s += shadow(x, 836, 170, "#C99F63")
    if .28 < p < .5:
        s += "".join(line(f"M{x0} {y0} l{d} {e}", 18, RED[0]) for x0, y0, d, e in ((420, 720, -36, -44), (476, 704, 0, -56), (540, 716, 36, -46)))
    return s + boy.draw(stand(boy, q, 812, x))


TILES = [
    ("walk", walk, ALL, 1, .2), ("stroll", stroll, ALL, 2 / 3, .2), ("stride", stride, ALL, 2 / 3, .25), ("hurry", hurry, ALL, 5 / 3, .2),
    ("march", march, ALL, 1, .2), ("stomp", stomp, ALL, 1, .02), ("tiptoe", tiptoe, ALL, 1, .2), ("sneak", sneak, ALL, 1 / 3, .55),
    ("shuffle", shuffle, ALL, 1, .2), ("limp", limp, ALL, 1, .75), ("stagger", stagger, ALL, 2 / 3, .25), ("toddle", toddle, ALL, 1, .2),
    ("pace", pace, ALL, 1 / 3, .32), ("hike", hike, ALL, 1, .2), ("wade", wade, ALL, 2 / 3, .3), ("stumble", stumble, ALL, 1 / 3, .46),
]

if __name__ == "__main__":
    save("ways-to-walk", TILES)
