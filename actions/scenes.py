"""Shared by the four-column sets: rooms, walking people, big faces and close-up hands. Everything is drawn on a 960 x 960 square."""
import importlib.util
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from figures import *  # noqa: E402,F401,F403
from figures import (BLACK, BROWN, DARK, FAIR, GREEN, GREY, INK, NAVY, ORANGE, PURPLE, RED, SILVER, STONE, WHEAT, WHITE, WOOD, YELLOW,  # noqa: E402,F401
                     Person, art, box, ease, fill, flip, group, line, mix, oval, path, pose_at, step)


def load(name, *where):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, *where))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


grid = load("grid", "build-grid-gif.py")
shift = art.shift
ALL = (0, 84, 960)                              # what the grid shows of a tile: x, y and width; the height follows
PALE = "#FFFFFF"


def save(set_name, tiles):
    grid.save_stills(set_name, tiles, os.path.join(HERE, set_name))


def things(*rows, view=ALL):
    """Tiles that hold still: (word, picture) or (word, picture, view)."""
    return [(r[0], (lambda p, m, r=r: r[1]()), r[2] if len(r) > 2 else view, 0, 0) for r in rows]


# ---------- rooms ----------
def room(c, floor=800):
    return box(0, 0, 960, 960, 0, c[0]) + (box(0, floor, 960, 960 - floor, 0, c[1]) if floor < 960 else "")


def shadow(x, y, w, c, h=20):
    return oval(x, y, w, h, c)


def marks(c, p, y=858, gap=240, length=110, way=-1, w=14):
    """Marks on the floor that slide past, one gap a movement."""
    return "".join(line(f"M{k * gap + way * gap * (p % 1):.0f} {y} l{length} 0", w, c) for k in range(-1, int(960 / gap) + 3))


def turn(inner, a, x, y):
    return group(inner, f"rotate({a:.1f} {x:.0f} {y:.0f})")


def at(inner, x, y, z=1.0, a=0.0, zy=None):
    return group(inner, f"translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({z:.3f} {z if zy is None else zy:.3f})")


def ring(x, y, r, w, c, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}" {extra}/>'


def poly(pts, c, extra=""):
    return fill("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts) + " Z", c, extra)


def sin(p, k=1.0):
    return math.sin(2 * math.pi * p * k)


def cos(p, k=1.0):
    return math.cos(2 * math.pi * p * k)


# ---------- walking ----------
def stand(person, q, ground=812, x=480):
    """Puts the pose on the floor: the hips stay level if the pose says how high they are, else the lower foot touches the floor."""
    j = person.joints({**q, "x": x, "y": 0})
    return {**q, "x": x, "y": ground - (q["high"] * person.size if "high" in q else max(j["foot"][1], j["foot2"][1]))}


def gait(p, stride=25, knee=46, arms=24, elbow=18, lean=3, head=0, low=0, level=.6, bob=0):
    """A side view of walking at moment p of one full pair of steps. The hips stay level, so only arms and legs move and the GIF stays small.
    knee is how high the foot is carried; low makes the walker crouch, bob lets the hips rise and fall."""
    a = 2 * math.pi * p
    wide = 298 * math.cos(math.radians(stride))
    high = wide + (298 - wide) * (bob * math.cos(a) ** 2 if bob else level) - low
    q = dict(lean=lean, head=head, high=high)
    for n, k in (("", 1), ("2", -1)):
        fx, fy = 298 * math.sin(math.radians(stride)) * k * math.sin(a), high - 1.3 * knee * max(0, k * math.cos(a)) ** 1.2
        far = min(299, math.hypot(fx, fy))
        way, bend = math.degrees(math.atan2(fx, fy)), math.degrees(math.acos(far / 300))
        q["th" + n], q["sh" + n] = way + bend, way - bend
        q["ft" + n] = max(0, -k * math.sin(a)) * stride * .7 if k * math.cos(a) > -.5 else 0
        q["ua" + n] = -k * arms * math.sin(a)
        q["la" + n] = q["ua" + n] + elbow
    return q


# ---------- big faces, about 440 wide; every number is for a head 128 wide that is drawn 3.3 times larger ----------
BIG = 3.3
LIP, DEEP, TONGUE = "#A33A3A", "#6E1F27", "#E27D7D"


def eye(x, y, wide=1.0, look=(0, 0), shut="down", w=6, size=1.0):
    if wide < .2:
        if shut == "tight":
            k = 1 if x < 0 else -1
            return line(f"M{x - 12 * k} {y - 9} L{x + 10 * k} {y} L{x - 12 * k} {y + 9}", w, INK)
        d = -10 if shut == "up" else 9
        return line(f"M{x - 13} {y} Q{x} {y + d} {x + 13} {y}", w, INK)
    ry = 13 * wide * size
    return oval(x, y, 14 * size, ry, PALE) + oval(x + look[0], y + look[1], 7.5 * size, min(8.5 * size, ry), INK)


def lips(kind, t=1.0, y=46):
    """The mouth of a front face."""
    if kind == "smile":
        return line(f"M{-24 * t:.1f} {y - 3} Q0 {y + 18 * t:.1f} {24 * t:.1f} {y - 3}", 7, LIP)
    if kind == "grin":
        d = 32 * t
        return (fill(f"M-28 {y - 6} Q0 {y + 2} 28 {y - 6} Q24 {y - 6 + d:.1f} 0 {y - 6 + d:.1f} Q-24 {y - 6 + d:.1f} -28 {y - 6} Z", DEEP)
                + fill(f"M-25 {y - 5} Q0 {y + 3} 25 {y - 5} L22 {y + 3} Q0 {y + 9} -22 {y + 3} Z", PALE) + (oval(0, y - 12 + d, 12, 5, TONGUE) if t > .7 else ""))
    if kind == "frown":
        return line(f"M-23 {y + 11} Q0 {y - 11 * t:.1f} 23 {y + 11}", 7, LIP)
    if kind == "open":
        return oval(0, y + 6, 10 + 8 * t, 3 + 21 * t, DEEP) + (oval(0, y + 6 + 13 * t, 10 * t, 7 * t, TONGUE) if t > .4 else "")
    if kind == "wail":
        return fill(f"M-26 {y + 18} Q-20 {y - 8} 0 {y - 8} Q20 {y - 8} 26 {y + 18} Q0 {y + 6} -26 {y + 18} Z", DEEP) + oval(0, y + 9, 9, 4, TONGUE)
    if kind == "kiss":
        return oval(0, y + 2, 10, 10, LIP) + oval(0, y + 2, 4, 4, DEEP)
    return line(f"M-18 {y + 2} L18 {y + 2}", 7, LIP)


def big_front(skin, hair, style="short", eyes=(1, 1), look=(0, 0), shut="down", brow=0, angry=0, mouth="", cheeks="", extra="", nose=True, turn=0):
    """A front face centred on 0 0. brow lifts the eyebrows; angry above 0 pulls their inner ends down, below 0 lifts them.
    turn slides the features sideways, as when the head turns."""
    c, d = skin
    h, h2 = hair
    s = ""
    if style == "long":
        s += fill("M-74 -20 C-88 60 -84 110 -74 132 L74 132 C84 110 88 60 74 -20 Z", h)
    if style == "plaits":
        for k in (-1, 1):
            s += line(f"M{k * 56} 14 C{k * 88} 40 {k * 92} 84 {k * 84} 116", 26, h) + oval(k * 84, 118, 14, 12, RED[0])
    if style == "bun":
        s += oval(0, -92, 34, 26, h2)
    s += oval(-66, 6, 11, 17, c) + oval(66, 6, 11, 17, c)
    s += fill("M-64 -20 C-66 40 -42 80 0 82 C42 80 66 40 64 -20 C58 -80 -58 -80 -64 -20 Z", c)
    if "beard" in extra:
        b = BLACK[0] if "black" in extra else SILVER[0]
        s += fill("M-65 -8 C-64 60 -46 100 0 104 C46 100 64 60 65 -8 C58 20 46 30 26 28 C10 22 -10 22 -26 28 C-46 30 -58 20 -65 -8 Z", b)
    whole, s = s, ""
    beard = INK if style == "turban" else h                                   # under a turban, h is the cloth
    if cheeks:
        s += oval(-42, 28, 12, 8, cheeks) + oval(42, 28, 12, 8, cheeks)
    for i, k in enumerate((-1, 1)):
        s += eye(k * 28, 0, eyes[i], look, shut)
        s += line(f"M{k * 43} {-24 - brow - angry * 3:.1f} Q{k * 29} {-31 - brow:.1f} {k * 15} {-24 - brow + angry * 9:.1f}", 7, beard if hair == BLACK or style == "turban" else h2)
    if nose:
        s += line("M0 8 Q7 24 -2 28", 5, d)
    if "moustache" in extra:
        s += line("M-26 38 Q-10 28 0 34 Q10 28 26 38", 10, beard)
    if "glasses" in extra:
        s += ring(-28, 0, 21, 4, INK) + ring(28, 0, 21, 4, INK) + line("M-7 -2 L7 -2", 4, INK)
    if "bindi" in extra:
        s += oval(0, -28, 6, 6, RED[0])
    s = whole + (shift(s + mouth, turn, 0) if turn else s + mouth)
    if style == "turban":
        s += fill("M-72 -8 C-92 -100 -40 -128 4 -128 C50 -128 92 -100 72 -8 C48 -44 24 -54 0 -56 C-24 -54 -48 -44 -72 -8 Z", h)
        s += line("M-66 -40 C-40 -88 10 -104 66 -88", 6, h2) + line("M-68 -20 C-40 -64 10 -84 74 -62", 6, h2)
    elif style == "bald":
        s += "".join(fill(f"M{k * 64} 6 C{k * 78} -24 {k * 66} -52 {k * 52} -54 C{k * 58} -34 {k * 56} -14 {k * 64} 6 Z", h) for k in (-1, 1))
    elif style == "baby":
        s += fill("M-30 -58 C-20 -84 8 -92 14 -78 C26 -90 40 -72 26 -62 C10 -50 -16 -52 -30 -58 Z", h)
    else:
        s += fill("M-68 8 C-86 -60 -50 -96 0 -96 C50 -96 86 -60 68 8 C62 -20 52 -36 36 -46 C14 -34 -30 -34 -46 -42 C-58 -30 -64 -14 -68 8 Z", h)
    if "earring" in extra:
        s += oval(-67, 28, 6, 8, YELLOW[0]) + oval(67, 28, 6, 8, YELLOW[0])
    return s


def big_side(skin, hair, style="short", eyes=1, shut="down", brow=0, mouth="shut", puff=0, extra=""):
    """A head in profile, facing right, centred on 0 0. mouth: shut, smile, small, open or wide. puff fills the cheek."""
    c, d = skin
    h, h2 = hair
    s = ""
    if style == "bun":
        s += oval(-72, -20, 36, 34, h2)
    if style == "braid":
        s += line("M-50 10 C-84 60 -78 110 -70 150", 30, h)
    if style == "long":
        s += fill("M-70 -30 C-92 50 -84 110 -70 140 L-6 120 L0 20 Z", h)
    s += fill("M-56 -30 C-56 -84 58 -90 62 -24 L82 14 C84 22 74 25 66 25 C68 56 50 78 18 78 C-26 78 -56 40 -56 -30 Z", c)
    if "beard" in extra:
        s += fill("M-14 14 C10 40 34 36 68 34 C70 70 44 100 14 94 C-14 88 -22 50 -14 14 Z", BLACK[0] if "black" in extra else SILVER[0])
    s += eye(42, -7, eyes, (3, 0), shut, 6, .85)
    s += line(f"M28 {-29 - brow} Q42 {-37 - brow} 55 {-29 - brow}", 7, h2 if hair != BLACK else h)
    if puff:
        s += oval(46, 38, 20 + 8 * puff, 16 + 7 * puff, c) + line(f"M{24 - 6 * puff:.0f} 34 Q{20 - 6 * puff:.0f} 46 {30 - 5 * puff:.0f} 54", 4, d)
    if mouth == "shut":
        s += line("M44 47 L63 45", 6, LIP)
    elif mouth == "smile":
        s += line("M40 42 Q50 54 64 45", 6, LIP)
    elif mouth == "small":
        s += oval(68, 43, 9, 9, LIP) + oval(72, 43, 4, 5, DEEP)
    elif mouth == "open":
        s += fill("M70 33 L38 44 Q44 60 62 60 Z", DEEP) + line("M44 50 Q52 56 61 55", 6, TONGUE)
    elif mouth == "wide":
        s += fill("M72 27 L28 42 Q34 74 57 70 Z", DEEP) + line("M38 56 Q46 64 57 63", 8, TONGUE)
    if "moustache" in extra:
        s += line("M42 36 Q58 28 72 35", 11, h)
    if style == "turban":
        s += fill("M-66 0 C-86 -92 -10 -128 40 -110 C78 -96 80 -50 66 -26 C30 -44 -20 -40 -66 0 Z", h)
        s += line("M-60 -30 C-40 -72 10 -92 66 -78", 6, h2) + line("M-62 -8 C-40 -44 10 -66 70 -52", 6, h2)
    elif style == "bald":
        s += fill("M-58 -34 C-64 0 -56 34 -36 44 C-26 24 -30 -14 -34 -34 Z", h)
    elif style == "baby":
        s += fill("M8 -72 C18 -98 40 -92 34 -74 C26 -64 14 -64 8 -72 Z", h)
    else:
        s += fill("M-60 34 C-84 -30 -60 -94 6 -94 C56 -94 76 -60 66 -26 C44 -34 24 -44 12 -58 C6 -34 -8 -16 -26 -8 C-28 12 -40 30 -60 34 Z", h)
    s += oval(-20, 8, 12, 17, c) + line("M-22 2 Q-14 8 -20 16", 4, d)
    if "earring" in extra:
        s += oval(-18, 30, 6, 7, YELLOW[0])
    if "glasses" in extra:
        s += ring(45, -7, 19, 4, INK) + line("M26 -9 L-14 -2", 4, INK)
    return s


def bust(skin, cloth, collar=None, wide=1.0):
    """Neck and shoulders under a big front or side face whose middle is on 0 0 (same small units)."""
    s = line("M0 60 L0 118", 44, skin[1])
    s += fill(f"M{-128 * wide:.0f} 230 C{-128 * wide:.0f} 140 {-84 * wide:.0f} 112 -26 104 Q0 128 26 104 C{84 * wide:.0f} 112 {128 * wide:.0f} 140 {128 * wide:.0f} 230 Z", cloth[0])
    return s + line("M-28 105 Q0 130 28 105", 8, collar or cloth[1])


def limb(a, b, one, two, forward=True):
    """The two angles of a bent limb that reaches from a to b; forward bends the middle joint to the right."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    far = min(one + two - 1, max(abs(one - two) + 1, math.hypot(dx, dy)))
    way = math.degrees(math.atan2(dx, dy))
    k = 1 if forward else -1
    first = math.degrees(math.acos((one * one + far * far - two * two) / (2 * one * far)))
    second = math.degrees(math.acos((two * two + far * far - one * one) / (2 * two * far)))
    return way + k * first, way - k * second


def leg_to(person, q, foot, n="", forward=True):
    """Bends one leg of the pose so that its foot stands on a point."""
    j = person.joints(q)
    q["th" + n], q["sh" + n] = limb(j["thigh" + n], foot, 150 * person.size, 150 * person.size, forward)
    return q


def arm_to(person, q, hand, n="", forward=False):
    j = person.joints(q)
    long = 112 * person.size * person.arms
    q["ua" + n], q["la" + n] = limb(j["shoulder" + n], hand, long, long, forward)
    return q


def cloud(x, y, z=1.0, c=PALE):
    return at(oval(-60, 10, 60, 40, c) + oval(0, -14, 66, 56, c) + oval(64, 10, 56, 40, c) + box(-110, 10, 224, 40, 20, c), x, y, z)


def waves(y, c, p=0, size=14, long=160, bottom=960):
    """Water from y down, with a wavy top that slides one wave to the left in a movement."""
    x0 = -long * (1 + p % 1)
    d = f"M{x0:.0f} {y} " + " ".join(f"q{long / 4:.0f} {-size} {long / 2:.0f} 0 t{long / 2:.0f} 0" for _ in range(int(960 / long) + 4))
    return fill(d + f" V{bottom} H{x0:.0f} Z", c)
