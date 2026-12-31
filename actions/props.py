"""Shared by the sets of run 37: a person from the waist up who can move, hands, things of the older sets as props, and small signs.
Everything is drawn on a 960 x 960 square; the grid shows y 84 to 882."""
from scenes import *  # noqa: F401,F403
from scenes import (ALL, BLACK, BROWN, DARK, DEEP, FAIR, GREEN, GREY, INK, LIP, NAVY, ORANGE, PALE, PURPLE, RED, SILVER, STONE, TONGUE, WHEAT, WHITE,  # noqa: F401
                    WOOD, YELLOW, Person, at, big_front, big_side, box, bust, ease, eye, fill, grid, group, line, lips, load, math, oval, path, poly, ring,
                    shift, sin, stand, turn)

hands = load("draw_hand", "hand", "draw-hand.py")
more_hands = load("draw_hand_actions", "hand-actions", "draw-hand-actions.py")
NAIL, finger, forearm, palm, between = hands.NAIL, hands.finger, hands.forearm, hands.palm, hands.between
fist_right, pinch_hand = more_hands.fist_right, more_hands.pinch_hand

STEEL, STEEL2, STEEL3, SLATE = "#C9D3D9", "#97A3AA", "#EDF2F4", "#3A424C"
CREAM, SKY, MINT, PINK, LILAC, SAND, LEMON = "#FBEBC8", "#CFE4F0", "#D2EAD4", "#F9D9D0", "#E2D9F0", "#F3E1BF", "#FCEBB8"
WATER, WATER2, WATER3 = "#6DB6DA", "#4F9CC6", "#A8D7EC"
GRASS, GRASS2 = "#A9D08A", "#86B768"
BLUE = ("#5B8DBD", "#3C6E9F")
BUTT = 'style="stroke-linecap:butt"'
_sets = {}


def key(p, *keys):
    """A number, or a tuple of numbers, that moves between (moment, value) pairs."""
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if p <= t1:
            t = ease((p - t0) / (t1 - t0)) if t1 > t0 else 1
            return tuple(i + (j - i) * t for i, j in zip(a, b)) if isinstance(a, tuple) else a + (b - a) * t
    return keys[-1][1]


def prop(set_name, name, x=480, y=484, z=1.0, a=0, hole=None):
    """A thing from an older still set, without its background and its shadow; its middle goes to x y. hole = (old colour, new colour)."""
    if set_name not in _sets:
        _sets[set_name] = load("prop_" + set_name.replace("-", "_"), set_name, f"draw-{set_name}.py")
    s = getattr(_sets[set_name], name)().split("/>", 1)[1]
    if s.startswith("<ellipse") and 'fill-opacity=".10"' in s.split("/>", 1)[0]:
        s = s.split("/>", 1)[1]
    if hole:
        s = s.replace(*hole)
    return at(shift(s, -480, -484), x, y, z, a)


# ---------- signs ----------
def tick(x, y, z=1.0):
    return at(oval(0, 0, 70, 70, GREEN[0]) + line("M-32 2 L-8 28 L34 -24", 20, PALE), x, y, z)


def cross(x, y, z=1.0):
    return at(oval(0, 0, 70, 70, RED[0]) + line("M-26 -26 L26 26 M26 -26 L-26 26", 20, PALE), x, y, z)


def arrow(x, y, a, long=120, w=26, c=PALE):
    """An arrow from x y; a = 0 points right, 90 down."""
    return at(line(f"M0 0 L{long} 0 M{long - 1.7 * w} {-1.6 * w} L{long} 0 L{long - 1.7 * w} {1.6 * w}", w, c), x, y, 1, a)


def dots(pts, c=PALE, r=13):
    """The dotted trail behind a moving thing, smaller the older it is."""
    return "".join(oval(x, y, max(4, r * (1 - .6 * k / max(1, len(pts)))), max(4, r * (1 - .6 * k / max(1, len(pts)))), c) for k, (x, y) in enumerate(pts))


def rays(x, y, r0, r1, angles, w=18, c=PALE):
    return "".join(line(f"M{x + r0 * math.cos(math.radians(a)):.0f} {y + r0 * math.sin(math.radians(a)):.0f} L{x + r1 * math.cos(math.radians(a)):.0f} {y + r1 * math.sin(math.radians(a)):.0f}", w, c) for a in angles)


def star(x, y, z, c=YELLOW[0]):
    return at(fill("M0 -34 L9 -9 L34 0 L9 9 L0 34 L-9 9 L-34 0 L-9 -9 Z", c), x, y, z)


def heart(x, y, z=1.0, c=RED[0]):
    return at(fill("M0 26 C-50 -10 -34 -44 -12 -40 C-4 -38 0 -30 0 -24 C0 -30 4 -38 12 -40 C34 -44 50 -10 0 26 Z", c), x, y, z)


def note(x, y, z=1.0, c=INK, a=0):
    return at(oval(-20, 40, 24, 18, c) + line("M0 38 L0 -50 Q30 -40 34 -8", 11, c), x, y, z, a)


def bubble(x, y, w, h, inner="", tail=(0, 1), c=PALE):
    """A speech bubble; tail says where its point goes, in half widths and half heights."""
    tx, ty = x + tail[0] * w / 2, y + tail[1] * (h / 2 + 50)
    return fill(f"M{x + tail[0] * w / 4 - 30:.0f} {y + tail[1] * h * .3:.0f} L{tx:.0f} {ty:.0f} L{x + tail[0] * w / 4 + 40:.0f} {y + tail[1] * h * .3:.0f} Z", c) + box(x - w / 2, y - h / 2, w, h, min(w, h) * .36, c) + inner


def thought(x, y, w, h, inner="", down=(-1, 1)):
    k = down[0]
    return oval(x + k * w * .46, y + h * .66, 22, 20, PALE) + oval(x + k * w * .56, y + h * .86, 13, 12, PALE) + oval(x, y, w / 2, h / 2, PALE) + inner


def drop(x, y, z=1.0, c=WATER2):
    return at(fill("M0 -34 C16 -8 22 4 22 14 C22 30 12 36 0 36 C-12 36 -22 30 -22 14 C-22 4 -16 -8 0 -34 Z", c), x, y, z)


def steam(xs, y, p, c=PALE, w=15, h=62):
    """Curls that rise and sway."""
    s = ""
    for i, x in enumerate(xs):
        k = 12 * sin(p + i * .35)
        s += line(f"M{x} {y} q{-26 + k:.0f} {-h / 2:.0f} 0 {-h} t0 {-h}", w, c)
    return s


def flame(x, y, z=1.0, p=0, c=(ORANGE[0], YELLOW[0])):
    k = 8 * sin(p, 2)
    return at(fill(f"M0 0 C-50 -4 -56 -54 -26 -84 C-20 -64 -10 -70 {k:.0f} -132 C30 -100 58 -50 0 0 Z", c[0]) + fill(f"M0 -4 C-26 -10 -26 -40 -6 -58 C{k / 2:.0f} -44 28 -34 0 -4 Z", c[1]), x, y, z)


def stove(x=480, y=760, w=420, p=0, n=5):
    """A gas ring with flames; the pan stands on y."""
    s = box(x - w / 2, y + 66, w, 200, 18, SLATE) + box(x - w * .4, y + 40, w * .8, 30, 10, "#55616D")
    s += "".join(at(fill(f"M0 0 C-22 -4 -20 -30 {4 * sin(p + k / n, 2):.0f} -52 C20 -30 22 -4 0 0 Z", "#5FA9DC") + oval(0, -8, 8, 9, YELLOW[0]), x - w * .32 + w * .64 * k / (n - 1), y + 46) for k in range(n))
    return s + line(f"M{x - w * .38:.0f} {y + 60} L{x - w * .38:.0f} {y + 4} L{x - w * .24:.0f} {y + 4} M{x + w * .38:.0f} {y + 60} L{x + w * .38:.0f} {y + 4} L{x + w * .24:.0f} {y + 4}", 14, "#55616D")


def table(y=760, c=WOOD, x0=0, x1=960):
    return box(x0, y, x1 - x0, 40, 0 if x0 <= 0 else 12, c[0]) + box(x0, y + 40, x1 - x0, 260, 0, c[1])


# ---------- food and dishes from the side ----------
def plate(x, y, w=200, inner="", c=PALE):
    """A plate seen a little from above; inner is drawn on it, around 0 0."""
    return oval(x, y + 10, w, w * .22, STONE[0]) + oval(x, y, w, w * .22, c) + oval(x, y, w * .72, w * .145, "#EDE6D8") + shift(inner, x, y)


def bowl(x, y, z=1.0, c=RED, soup=YELLOW[0], inner=""):
    s = oval(0, 0, 170, 40, c[1]) + inner + fill("M-170 0 C-168 110 -100 160 0 160 C100 160 168 110 170 0 A170 40 0 0 1 -170 0 Z", c[0]) + box(-60, 150, 120, 26, 10, c[1])
    return at((oval(0, 0, 170, 40, c[1]) + oval(0, 6, 150, 30, soup) if soup else "") + s.split("/>", 1)[1] if soup else s, x, y, z)


def glass(x, y, z=1.0, level=.7, c=WATER, top=84, foot=66, h=250, bubbles=""):
    """A glass that stands on y; level is how full it is."""
    s = fill(f"M{-top} {-h} L{top} {-h} L{foot} 0 L{-foot} 0 Z", PALE, 'fill-opacity=".62"')
    if level > .01:
        w = foot + (top - foot) * level
        s += fill(f"M{-w + 7:.0f} {-h * level:.0f} L{w - 7:.0f} {-h * level:.0f} L{foot - 7} -10 L{-foot + 7} -10 Z", c)
    s += bubbles + line(f"M{-top} {-h} L{-foot} -4 L{foot} -4 L{top} {-h}", 9, STEEL)
    return at(s, x, y, z)


def cup(x, y, z=1.0, c=RED, tea=True, a=0):
    """A tea cup whose foot stands on y."""
    s = line("M84 -120 C160 -130 160 -30 60 -34", 22, c[1]) + fill("M-100 -150 L100 -150 C100 -50 60 0 0 0 C-60 0 -100 -50 -100 -150 Z", c[0]) + oval(0, -150, 100, 22, c[1]) + (oval(0, -148, 84, 15, "#A8653A") if tea else "")
    return at(s, x, y, z, a)


def apple(x, y, z=1.0, c=RED, a=0):
    return at(fill("M0 -70 C60 -104 124 -70 114 0 C106 76 48 106 0 86 C-48 106 -106 76 -114 0 C-124 -70 -60 -104 0 -70 Z", c[0]) + oval(-60, -30, 16, 26, PALE, 'fill-opacity=".45"') + line("M0 -68 Q4 -100 22 -116", 12, WOOD[1]) + fill("M14 -96 C38 -128 74 -124 88 -106 C66 -84 38 -82 14 -96 Z", GREEN[0]), x, y, z, a)


def banana(x, y, z=1.0, a=0, c=YELLOW):
    return at(fill("M-150 -50 C-120 60 60 110 160 -10 L176 6 C120 150 -110 140 -170 -40 Z", c[0]) + line("M-140 -20 C-90 84 70 104 164 6", 8, c[1]) + oval(-160, -48, 15, 12, INK) + oval(170, -4, 14, 12, INK), x, y, z, a)


def laddoo(x, y, r=46):
    return oval(x, y, r, r, "#E59A2B") + oval(x - r * .3, y - r * .3, r * .22, r * .16, "#F8CF7A") + oval(x + r * .35, y + r * .1, r * .11, r * .11, "#B96F1C") + oval(x - r * .2, y + r * .4, r * .11, r * .11, "#B96F1C")


def samosa(x, y, z=1.0, a=0):
    return at(fill("M0 -110 Q16 -110 24 -96 L118 64 Q126 90 98 92 L-98 92 Q-126 90 -118 64 L-24 -96 Q-16 -110 0 -110 Z", "#D9963F") + line("M-96 66 Q0 92 96 66", 9, "#B9762A") + oval(-26, -10, 9, 14, "#EDB565") + oval(30, 20, 9, 12, "#EDB565"), x, y, z, a)


def roti(x, y, r=150, k=.26):
    return oval(x, y + 8, r, r * k, "#C08A4A") + oval(x, y, r, r * k, "#E9C48C") + "".join(oval(x + r * a, y + r * k * b, r * .11, r * k * .16, "#B97B3C") for a, b in ((-.5, -.2), (.1, .45), (.45, -.3), (-.1, -.45), (.62, .2), (-.35, .4)))


def cake(x, y, z=1.0, c=PINK, top=PALE):
    return at(box(-150, -130, 300, 130, 20, "#D9A05B") + box(-150, -84, 300, 22, 0, RED[0]) + box(-154, -150, 308, 50, 24, top) + "".join(oval(-110 + 74 * k, -104, 30, 24, top) for k in range(4)) + "".join(oval(-100 + 66 * k, -160, 18, 18, RED[0]) for k in range(4)), x, y, z)


# ---------- everyday things ----------
def ball(x, y, r=60, a=0, c=RED):
    return at(oval(0, 0, r, r, c[0]) + line(f"M{-r * .2:.0f} {-r * .95:.0f} Q{r * .3:.0f} 0 {-r * .2:.0f} {r * .95:.0f}", max(5, r * .13), PALE), x, y, 1, a)


def suitcase(x, y, z=1.0, c=RED, tag=True):
    """Stands on y, 260 wide and 330 high with its wheels."""
    s = line("M-50 -300 L-50 -390 L50 -390 L50 -300", 16, STEEL2) + oval(-90, -10, 18, 18, INK) + oval(90, -10, 18, 18, INK) + box(-130, -310, 260, 296, 34, c[0]) + "".join(box(-86 + 62 * k, -286, 16, 248, 8, c[1]) for k in range(3)) + box(96, -310, 34, 296, 17, c[1])
    return at(s, x, y, z)


def bag(x, y, z=1.0, c=NAVY, inner=""):
    """A shopping bag that stands on y."""
    return at('<path d="M-60 -230 C-60 -330 60 -330 60 -230" fill="none" stroke="%s" stroke-width="16"/>' % c[1] + inner + fill("M-130 -230 L130 -230 L146 0 L-146 0 Z", c[0]) + fill("M96 -230 L130 -230 L146 0 L100 0 Z", c[1]), x, y, z)


def parcel(x, y, z=1.0, a=0):
    return at(box(-130, -100, 260, 200, 10, "#D29A5B") + box(-22, -100, 44, 200, 0, "#F0D9B0") + box(-130, -100, 260, 34, 10, "#B97F43") + box(-22, -100, 44, 34, 0, "#D9BC86"), x, y, z, a)


def phone(x, y, z=1.0, a=0, screen="", c=PALE, back=INK):
    """A phone 300 x 560 around its middle; screen is drawn inside 264 x 490."""
    return at(box(-150, -280, 300, 560, 44, back) + box(-132, -245, 264, 490, 18, c) + screen + box(-34, -268, 68, 12, 6, "#55616D"), x, y, z, a)


def laptop(x, y, z=1.0, screen="", c=PALE):
    """An open laptop whose foot is on y; screen is drawn inside 420 x 260 around 0 -190."""
    return at(box(-240, -350, 480, 320, 22, SLATE) + box(-214, -326, 428, 270, 8, c) + screen + fill("M-240 -32 L240 -32 L320 14 Q320 30 300 30 L-300 30 Q-320 30 -320 14 Z", STEEL2) + fill("M-222 -26 L222 -26 L262 -2 L-262 -2 Z", STEEL) + box(-60, 4, 120, 12, 6, "#7D8B95"), x, y, z)


def money(x, y, z=1.0, a=0):
    return at(box(-110, -56, 220, 112, 10, "#7DB383") + box(-96, -42, 192, 84, 6, "#A9D3AC") + oval(0, 0, 28, 28, "#5C9465") + oval(-74, 0, 8, 8, "#5C9465") + oval(74, 0, 8, 8, "#5C9465"), x, y, z, a)


def coin(x, y, r=40):
    return oval(x, y, r, r, YELLOW[1]) + oval(x, y, r * .76, r * .76, YELLOW[0]) + oval(x - r * .25, y - r * .25, r * .16, r * .16, PALE)


def card(x, y, z=1.0, a=0, c=NAVY):
    return at(box(-110, -70, 220, 140, 16, c[0]) + box(-110, -42, 220, 30, 0, INK) + box(-88, 16, 50, 34, 6, YELLOW[0]), x, y, z, a)


def clock(x, y, r=120, h=0, m=0, rim=RED[0], face=PALE, swing=0):
    """h and m are the hands' angles from the top."""
    s = oval(0, 0, r, r, rim) + oval(0, 0, r * .84, r * .84, face) + "".join(oval(r * .7 * math.sin(math.radians(30 * k)), -r * .7 * math.cos(math.radians(30 * k)), r * .045, r * .045, INK) for k in range(12))
    for ang, lng, w in ((h, .42, .1), (m, .62, .07)):
        s += line(f"M0 0 L{r * lng * math.sin(math.radians(ang)):.1f} {-r * lng * math.cos(math.radians(ang)):.1f}", r * w, INK)
    return at(s + oval(0, 0, r * .07, r * .07, INK), x, y, 1, swing)


def window(x, y, w, h, sky=SKY, frame=PALE, inner=""):
    return box(x - 16, y - 16, w + 32, h + 32, 10, frame) + box(x, y, w, h, 0, sky) + inner + line(f"M{x + w / 2} {y} L{x + w / 2} {y + h} M{x} {y + h / 2} L{x + w} {y + h / 2}", 12, frame)


def door(x, y, w, h, open_=0.0, c=RED, inside="#5B4636", frame=PALE):
    """A door in its frame, hinged on the right; open_ goes from 0 to 1."""
    s = box(x - 22, y - 22, w + 44, h + 22, 6, frame) + box(x, y, w, h, 0, inside)
    q = w * (1 - .78 * open_)
    k = 46 * open_
    leaf = f"M{x + w - q:.0f} {y - k:.0f} L{x + w} {y} L{x + w} {y + h} L{x + w - q:.0f} {y + h + k:.0f} Z"
    s += fill(leaf, c[0])
    for a, b in ((.1, .45), (.55, .92)):
        s += fill(f"M{x + w - q * .82:.0f} {y + h * a - k * .7:.0f} L{x + w - q * .2:.0f} {y + h * a - k * .1:.0f} L{x + w - q * .2:.0f} {y + h * b + k * .1:.0f} L{x + w - q * .82:.0f} {y + h * b + k * .7:.0f} Z", c[1])
    return s + oval(x + w - q * .92, y + h * .5, 12, 14, YELLOW[0])


def bed(x, y, w=720, c=NAVY, cover=True):
    """A bed from the side with its pillow on the left; the mattress top is y."""
    s = box(x, y - 150, 34, 330, 10, WOOD[1]) + box(x + w - 30, y - 40, 30, 220, 10, WOOD[1]) + box(x + 10, y + 60, w - 20, 46, 8, WOOD[0]) + box(x + 26, y, w - 50, 66, 20, PALE)
    return s + (box(x + 230, y - 10, w - 256, 84, 26, c[0]) if cover else "")


def sofa(x, y, w=520, c=PURPLE):
    return box(x + 20, y - 250, w - 40, 240, 50, c[0]) + box(x + 40, y - 120, w - 80, 90, 24, c[1]) + box(x, y - 170, 80, 160, 36, c[0]) + box(x + w - 80, y - 170, 80, 160, 36, c[0]) + box(x + 30, y - 14, 30, 30, 4, WOOD[1]) + box(x + w - 60, y - 14, 30, 30, 4, WOOD[1])


def plant(x, y, z=1.0, c=ORANGE):
    s = "".join(at(fill("M0 0 C-34 -60 -30 -130 0 -170 C30 -130 34 -60 0 0 Z", GREEN[k % 2]), 0, -90, 1, a) for k, a in enumerate((-54, 54, -26, 26, 0)))
    return at(s + fill("M-70 -100 L70 -100 L52 0 L-52 0 Z", c[0]) + box(-80, -116, 160, 34, 8, c[1]), x, y, z)


def tree(x, y, z=1.0):
    return at(box(-18, -160, 36, 160, 6, WOOD[1]) + oval(0, -230, 110, 110, GREEN[0]) + oval(-60, -190, 70, 64, GREEN[1]) + oval(50, -260, 60, 54, "#5DB37F"), x, y, z)


def bus(x, y, z=1.0, c=RED, a=0, door_=False):
    s = box(-330, -270, 660, 240, 40, c[0]) + box(-330, -110, 660, 24, 0, PALE) + "".join(box(-300 + 122 * k, -236, 100, 96, 14, "#D7EEF6") for k in range(4)) + box(200, -236, 110, 196, 14, "#D7EEF6" if not door_ else "#5B4636")
    s += "".join(oval(k, -26, 54, 54, INK) + oval(k, -26, 24, 24, STEEL) for k in (-190, 130)) + oval(318, -70, 14, 20, YELLOW[0])
    return at(s, x, y, z, a)


def plane(x, y, z=1.0, a=0, wheels=False):
    s = (line("M-60 60 L-60 116 M190 60 L190 112", 14, STEEL2) + oval(-60, 122, 24, 24, INK) + oval(190, 118, 22, 22, INK) if wheels else "")
    s += fill("M-300 -30 L-370 -180 L-310 -180 L-210 -50 Z", RED[0]) + fill("M-330 -10 C-300 -60 -200 -64 -100 -66 L200 -66 C290 -60 340 -20 350 14 C330 50 260 66 180 66 L-140 66 C-240 60 -320 30 -330 -10 Z", PALE)
    s += "".join(oval(-150 + 56 * k, -14, 15, 18, WATER) for k in range(7)) + fill("M268 -44 C300 -36 322 -16 332 0 L262 0 Z", SLATE) + fill("M-40 20 L90 20 L-60 170 L-130 170 Z", STEEL2) + fill("M-320 -6 L-250 -6 L-330 60 L-370 60 Z", STEEL2)
    return at(s, x, y, z, a)


# ---------- people from the waist up ----------
def lids(k=.5, skin=WHEAT):
    """Heavy eyelids over open eyes, in the small units of the big head."""
    return "".join(fill(f"M{s * 28 - 16} 0 C{s * 28 - 16} -20 {s * 28 + 16} -20 {s * 28 + 16} 0 L{s * 28 + 16} {-13 + 26 * k:.0f} L{s * 28 - 16} {-13 + 26 * k:.0f} Z", skin[0]) + line(f"M{s * 28 - 15} {-13 + 26 * k:.0f} L{s * 28 + 15} {-13 + 26 * k:.0f}", 5, INK) for s in (-1, 1))


def mouth(kind, t=1.0, y=46):
    """More mouths than lips() has."""
    if kind == "wavy":
        return line(f"M-26 {y + 4} q7 -11 13 0 t13 0 t13 0 t13 0", 7, LIP)
    if kind == "teeth":
        return box(-28, y - 8, 56, 24, 10, PALE, f'stroke="{DEEP}" stroke-width="5"') + line(f"M-14 {y - 8} L-14 {y + 16} M0 {y - 8} L0 {y + 16} M14 {y - 8} L14 {y + 16} M-26 {y + 4} L26 {y + 4}", 3, DEEP)
    if kind == "smirk":
        return line(f"M-20 {y + 5} Q4 {y + 9} 25 {y - 7}", 7, LIP)
    if kind == "tongue":
        return fill(f"M-24 {y - 4} Q0 {y + 2} 24 {y - 4} Q20 {y + 18} 0 {y + 18} Q-20 {y + 18} -24 {y - 4} Z", DEEP) + fill(f"M-13 {y + 6} L13 {y + 6} L13 {y + 24 * t:.0f} Q0 {y + 38 * t:.0f} -13 {y + 24 * t:.0f} Z", TONGUE)
    if kind == "o":
        return oval(0, y + 4, 9 * t, 11 * t, DEEP)
    return lips(kind, t, y)


def who(skin, hair, style, cloth, left=None, right=None, x=480, y=316, z=1.75, sleeve="long", behind="", chest="", item="", over="", hat="", wide=1.0, tilt=0,
        drop_=0, palms=44, **face):
    """left and right are the hands on the picture's left and right: (x, y) or (x, y, elbow x, elbow y); without them the arm hangs down.
    behind comes first, chest lies on the clothes, item under the hands, over on top. tilt turns the head, drop_ lowers it. The rest goes to big_front."""
    c, d = cloth
    s = behind
    if style == "long":
        s += at(fill("M-74 -20 C-88 60 -84 110 -74 132 L74 132 C84 110 88 60 74 -20 Z", hair[0]), x, y, z)
        style = "short"
    k = z / 1.75
    w = 176 * wide * k
    Y = lambda v: y + v * k                                                   # noqa: E731
    s += line(f"M{x} {Y(90):.0f} L{x} {Y(210):.0f}", 78 * k, skin[1])
    s += fill(f"M{x - w:.0f} 980 L{x - w:.0f} {Y(320):.0f} C{x - w * 1.02:.0f} {Y(226):.0f} {x - 110 * k:.0f} {Y(206):.0f} {x - 46 * k:.0f} {Y(180):.0f} Q{x} {Y(224):.0f} {x + 46 * k:.0f} {Y(180):.0f} "
              f"C{x + 110 * k:.0f} {Y(206):.0f} {x + w * 1.02:.0f} {Y(226):.0f} {x + w:.0f} {Y(320):.0f} L{x + w:.0f} 980 Z", c)
    face.setdefault("mouth", lips("smile", .9))
    s += chest + at(turn(big_front(skin, hair, style, **face) + hat, tilt, 0, 80), x, y + drop_, z)
    arms, palms_ = "", ""
    for g, h in ((-1, left), (1, right)):
        if not h:
            arms += line(f"M{x + g * w * .86:.0f} {Y(290):.0f} L{x + g * w * 1.06:.0f} {Y(460):.0f} L{x + g * w * 1.06:.0f} 990", 84 * k, d)
            continue
        sx, sy = x + g * w * .84, Y(282)
        ex, ey = (h[2], h[3]) if len(h) > 2 else (sx + g * 56 * k, max(sy + 150 * k, (sy + h[1]) / 2 + 60 * k))
        arms += line(f"M{sx:.0f} {sy:.0f} L{ex:.0f} {ey:.0f} L{h[0]:.0f} {h[1]:.0f}", 62 * k, skin[0])
        if sleeve == "long":
            arms += line(f"M{sx:.0f} {sy:.0f} L{ex:.0f} {ey:.0f} L{ex + (h[0] - ex) * .72:.0f} {ey + (h[1] - ey) * .72:.0f}", 84 * k, d)
        else:
            arms += line(f"M{sx:.0f} {sy:.0f} L{sx + (ex - sx) * .62:.0f} {sy + (ey - sy) * .62:.0f}", 88 * k, d)
        palms_ += oval(h[0], h[1], palms * k, palms * k, skin[0])
    return s + arms + item + palms_ + over


def aside(skin, cloth, x=400, y=490, z=3.0, a=0, wide=.86, hair=BLACK, **face):
    """A big face in profile, facing right, with its shoulders."""
    return at(bust(skin, cloth, wide=wide), x - 10 * z, y, z) + at(turn(big_side(skin, hair, **face), a, -10, 80), x, y, z)


def big(skin, cloth, x=480, y=490, z=3.0, a=0, wide=1.0, hair=BLACK, over="", **face):
    """A big face from the front with its shoulders; over is drawn on the face and turns with it."""
    return at(bust(skin, cloth, wide=wide), x, y, z) + at(turn(big_front(skin, hair, **face) + over, a, 0, 80), x, y, z)


def arm(skin, cloth, pts, w=62, sleeve=.62, hand=44):
    """An arm through shoulder, elbow and hand with its sleeve; sleeve is how much of the way the cloth goes."""
    (a, b), (c, d), (e, f) = pts
    s = line(f"M{a:.0f} {b:.0f} L{c:.0f} {d:.0f} L{e:.0f} {f:.0f}", w, skin[0])
    if sleeve > .5:
        t = (sleeve - .5) * 2
        s += line(f"M{a:.0f} {b:.0f} L{c:.0f} {d:.0f} L{c + (e - c) * t:.0f} {d + (f - d) * t:.0f}", w * 1.34, cloth[1])
    elif sleeve:
        s += line(f"M{a:.0f} {b:.0f} L{a + (c - a) * sleeve * 2:.0f} {b + (d - b) * sleeve * 2:.0f}", w * 1.38, cloth[1])
    return s + (oval(e, f, hand, hand, skin[0]) if hand else "")


def fist(skin, cloth, x, y, z=1.0, a=0, flip=False):
    """A fist round a bar that runs left to right; the forearm goes down, turned by a."""
    s = grid.fist(*skin, NAIL[skin], *cloth)
    return at(group(s, "scale(-1 1)") if flip else s, x, y, z, a)


def pointing(skin, cloth, x, y, z=1.0, a=0, flip=False, index=150):
    """A hand that points right with its first finger; the finger tip is at x y."""
    s = shift(fist_right(skin, cloth, index), -index - 145, 58)
    return at(group(s, "scale(-1 1)") if flip else s, x, y, z, a)


def grip(skin, cloth, x, y, z=1.0, a=0, flip=False):
    """Fingers that hold the edge of a thing at 0 0, coming from the lower left: (behind the thing, before it)."""
    b, f = pinch_hand(skin, cloth)
    g = lambda s: at(group(s, "scale(-1 1)") if flip else s, x, y, z, a)      # noqa: E731
    return g(b), g(f)


# ---------- whole people; the side view faces right ----------
def boy(size=.9, view="side", top=YELLOW, bottom=NAVY, **k):
    return Person(WHEAT, BLACK, "short", top, bottom, view=view, **{**dict(sleeve="short", shoe=INK, size=size, big_head=1.12), **k})


def girl(size=.9, view="side", top=PURPLE, bottom=WHITE, **k):
    return Person(FAIR, BLACK, "braid" if view == "side" else "plaits", top, bottom, view=view, **{**dict(sleeve="short", hem=.5, extra="earring", shoe=INK, size=size, big_head=1.1), **k})


def man(size=.95, view="side", top=GREEN, bottom=STONE, turban=ORANGE, **k):
    return Person(FAIR, turban, "turban", top, bottom, view=view, **{**dict(sleeve="long", extra="black beard moustache" if view == "side" else "", shoe=INK, size=size), **k})


def woman(size=.92, view="side", top=RED, bottom=YELLOW, **k):
    return Person(BROWN, BLACK, "bun", top, bottom, view=view, **{**dict(sleeve="short", hem=.6, extra="earring bindi", shoe=INK, size=size), **k})


def uncle(size=.95, view="side", top=BLUE, bottom=SLATE, **k):
    return Person(DARK, BLACK, "short", top, (SLATE, INK) if bottom == SLATE else bottom, view=view, **{**dict(sleeve="long", extra="moustache", shoe=INK, size=size), **k})
