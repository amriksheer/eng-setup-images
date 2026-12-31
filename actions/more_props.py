"""Shared by the sets of run 38: the small-word tiles (a story that plays once and holds, a dotted way in one strong colour), a dog, a car, a house.
Everything is drawn on a 960 x 960 square; the grid shows y 84 to 882. The rest comes from props.py."""
from props import *  # noqa: F401,F403
from props import (BLACK, BROWN, DARK, FAIR, GREEN, INK, NAVY, ORANGE, PALE, PURPLE, RED, SLATE, STEEL, STEEL2, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: F401
                   Person, arrow, at, box, ease, fill, flip, gait, group, key, line, math, oval, ring, shadow, shift, sin, stand)

FEET = 822


def part(q, a, b):
    return min(1, max(0, (q - a) / (b - a)))


def go(q, a, b):
    return ease(part(q, a, b))


def way(d, c, w=17, gap=36, extra=""):
    """A dotted way along the path d."""
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="1 {gap}" stroke-linecap="round" {extra}/>'


def tip(x, y, a, c, z=1.0):
    """The head of an arrow whose point is at x y; a = 0 points right, 90 down."""
    return at(fill("M0 0 L-46 -32 Q-34 0 -46 32 Z", c) + line("M0 0 L-46 -32 Q-34 0 -46 32 Z", 10, c), x, y, z, a)


def there_and_back(x0, x1, y0, y1, c):
    """Out along y0 from x0 to x1, round, and back along y1 with its arrow head: the sign of BACK."""
    r, k = abs(y1 - y0) / 2, 1 if x1 > x0 else -1
    sweep = 1 if (y1 > y0) == (k > 0) else 0
    return way(f"M{x0} {y0} L{x1} {y0} A{r} {r} 0 0 {sweep} {x1} {y1} L{x0 + 40 * k} {y1}", c) + tip(x0, y1, 180 if k > 0 else 0, c)


def two_walk(who, p, x, ground=FEET, stride=20, left=False, **more):
    """A walking pose at x (in picture places, also when the walker faces left)."""
    return stand(who, {**gait(p % 1, stride, 34, 16, 14), **more}, ground, 960 - x if left else x)


def still(who, x, ground=FEET, left=False, **more):
    return stand(who, {**dict(th=5, sh=-2, th2=-7, sh2=-10), **more}, ground, 960 - x if left else x)


FUR = ("#C98A4B", "#A5692F")


def dog(x, y, z=1.0, p=0.0, run=0.0, c=FUR, left=False, a=0, item="", tail=0.0, head=0, sit=False):
    """A dog from the side that stands on y; run is how far its legs swing, item is in its mouth, around 0 0."""
    s = line(f"M-128 -170 Q-190 {-200 - 40 * tail:.0f} -204 {-250 - 30 * tail:.0f}", 26, c[1])
    for k, (lx, near) in enumerate(((-100, 0), (84, 0), (-76, 1), (108, 1))):
        w = 46 * run * sin(p + (.5 if k in (1, 2) else 0) + .08 * near)
        s += line(f"M{lx} -120 L{lx + w * .5:.0f} -60 L{lx + w:.0f} -14", 36, c[1 - near])
    s += fill("M-140 -170 C-140 -214 -90 -214 0 -204 L110 -220 C150 -200 150 -110 110 -98 C40 -84 -40 -110 -96 -92 C-136 -92 -140 -130 -140 -170 Z", c[0]) + oval(116, -150, 34, 48, PALE)
    h = line("M96 -170 L150 -236", 66, c[0]) + line("M104 -196 L146 -166", 18, RED[0]) + oval(158, -250, 62, 54, c[0]) + box(160, -258, 100, 54, 26, c[0]) + box(176, -232, 82, 30, 15, PALE) + oval(256, -248, 15, 13, INK) + oval(184, -266, 8, 10, INK)
    h += shift(item, 246, -204) + fill("M124 -292 C84 -290 74 -230 92 -194 C124 -190 144 -230 146 -270 Z", c[1])
    s += at(shift(h, -100, 180), 100, -180, 1, head)
    return at(group(s, "scale(-1 1)") if left else s, x, y, z, a)


def house(x, y, w=300, h=330, wall=PALE, roof=RED, door_=NAVY):
    """A small house whose floor is y and whose left side is x; its door stands open."""
    s = box(x, y - h, w, h, 0, wall) + fill(f"M{x - 40} {y - h + 6} L{x + w / 2} {y - h - 150} L{x + w + 40} {y - h + 6} Z", roof[0])
    return s + box(x + w * .32, y - h * .72, w * .36, h * .72, 6, door_[1]) + box(x + w * .32, y - h * .72, w * .1, h * .72, 4, door_[0])


def car(x, y, z=1.0, c=RED, left=False, glass_="#D7EEF6", seats=""):
    """A car from the side that stands on y, 440 long, with its nose to the right."""
    s = fill("M-150 -130 C-120 -220 -80 -240 -20 -240 L40 -240 C100 -240 130 -200 160 -130 Z", c[1]) + fill("M-122 -134 C-104 -196 -70 -214 -14 -214 L-6 -214 L-6 -134 Z M14 -134 L14 -214 L40 -214 C84 -214 104 -186 126 -134 Z", glass_) + seats
    s += fill("M-216 -60 C-222 -120 -190 -138 -150 -138 L150 -138 C196 -132 222 -110 220 -50 L214 -30 L-210 -30 Z", c[0]) + box(-216, -58, 436, 14, 0, c[1]) + oval(206, -92, 14, 16, YELLOW[0]) + box(-219, -110, 16, 30, 6, "#8E2A20") + box(-60, -118, 40, 10, 5, c[1])
    s += "".join(oval(k, -34, 50, 50, INK) + oval(k, -34, 24, 24, STEEL) for k in (-128, 128))
    return at(group(s, "scale(-1 1)") if left else s, x, y, z)


def rain(p, c="#5A93B8", n=16, x0=0, x1=960, y0=80, y1=800, w=9):
    s = ""
    for k in range(n):
        x = x0 + (x1 - x0) * ((k * .618) % 1)
        y = y0 + (y1 - y0) * ((k * .37 + p) % 1)
        s += line(f"M{x:.0f} {y:.0f} l-10 44", w, c)
    return s


def laugh(who, wide=1.0):
    """An open mouth on the side face last drawn by who."""
    x, y = who.at["head"]
    z = who.size * who.big_head
    return oval(x + 50 * z, y + 48 * z, 15 * z * wide, 17 * z * wide, "#8E2F2F")


def story(rows):
    """(word, drawing, still moment): each story plays once in the three seconds, the first frame shows its still moment."""
    from props import ALL
    return [(w, (lambda p, m, d=d, k=k: d((p + k) % 1)), ALL, 1 / 3, 0) for w, d, k in rows]
