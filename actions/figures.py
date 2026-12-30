"""People for the grid sets: flat bodies built from joints, so a tile can move from one pose to another.

Angles are in degrees: 0 hangs straight down, 90 points forward (right), 180 points up, -90 points back.
In a side view the person faces right. In a front view the same angle opens both sides outward.
"""
import importlib.util
import math
import os

_spec = importlib.util.spec_from_file_location("draw_pictures", os.path.join(os.path.dirname(os.path.abspath(__file__)), "draw-pictures.py"))
art = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(art)
line, fill, oval, box, group = art.line, art.fill, art.oval, art.box, art.group

# ---------- colours, few and shared, so a grid stays small ----------
FAIR, WHEAT, BROWN, DARK = ("#E0AE80", "#BD8453"), ("#C98A5B", "#A6683C"), ("#A86A40", "#84502D"), ("#7A4A2E", "#5C3420")
BLACK, GREY, SILVER = ("#2B1B17", "#47322B"), ("#8D8783", "#A39D98"), ("#EFECE7", "#D5CFC6")
RED, YELLOW, GREEN, PURPLE = ("#D94F3D", "#B53A2B"), ("#F2B632", "#D9921E"), ("#3E9A66", "#2F7D4F"), ("#8E3B6D", "#7A2E5D")
WHITE, NAVY, ORANGE, STONE = ("#EDE6D8", "#D3C8B4"), ("#3C6E9F", "#33475B"), ("#EE8F5B", "#C8763A"), ("#C9D3D9", "#97A3AA")
WOOD = ("#D29A5B", "#A9692F")
INK = "#2B1B17"


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def mix(a, b, t):
    """Between two poses. A far limb ("ua2") that a pose leaves out does what the near one ("ua") does."""
    def get(q, other, k):
        return q[k] if k in q else q[k[:-1]] if k[-1] == "2" and k[:-1] in q else other.get(k, 0)
    return {k: get(a, b, k) + (get(b, a, k) - get(a, b, k)) * t for k in {**a, **b}}


def pose_at(p, *keys):
    """The pose at moment p, from (moment, pose) pairs that start at 0 and end at 1."""
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if p <= t1:
            return mix(a, b, ease((p - t0) / (t1 - t0)) if t1 > t0 else 1)
    return keys[-1][1]


def step(o, length, angle, side=1):
    return o[0] + side * length * math.sin(math.radians(angle)), o[1] + length * math.cos(math.radians(angle))


def path(*pts):
    return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)


# ---------- heads ----------
def head_side(skin, hair, style, extra="", asleep=False):
    """A head in profile, facing right, centred on 0 0, about 150 high."""
    c, d = skin
    h, h2 = hair
    s = ""
    if style == "bun":
        s += oval(-72, -20, 36, 34, h2)
    if style == "braid":
        s += line("M-50 10 C-84 60 -78 130 -66 190", 30, h) + oval(-65, 196, 13, 13, RED[0])
    if style == "long":
        s += fill("M-70 -30 C-92 50 -84 110 -70 140 L-6 120 L0 20 Z", h)
    if style == "baby":
        s += fill("M-60 -10 C-60 -80 62 -84 64 -12 C78 -2 76 14 66 16 C76 50 50 78 14 78 C-30 78 -60 46 -60 -10 Z", c)
    else:
        s += fill("M-56 -30 C-56 -84 58 -90 62 -24 L80 14 C82 22 74 24 66 24 C68 56 50 76 18 76 C-26 76 -56 40 -56 -30 Z", c)
    if "beard" in extra:
        s += fill("M-14 14 C10 40 34 36 68 34 C70 70 44 100 14 94 C-14 88 -22 50 -14 14 Z", BLACK[0] if "black beard" in extra else SILVER[0])
    s += line("M34 -4 Q42 4 50 -3", 7, INK) if asleep else oval(42, -8, 8, 10, INK) if style == "baby" else oval(42, -8, 6, 8, INK)
    if style != "baby":
        s += line("M28 -28 Q42 -36 54 -28", 7, h2 if hair != BLACK else h)
    s += line("M42 46 Q54 50 62 44", 6, "#A33A3A" if "beard" not in extra else "#A33A3A")
    if "moustache" in extra:
        s += line("M42 36 Q58 30 70 36", 11, h)
    if style == "turban":
        s += fill("M-66 0 C-86 -92 -10 -128 40 -110 C78 -96 80 -50 66 -26 C30 -44 -20 -40 -66 0 Z", hair[0])
        s += line("M-60 -30 C-40 -72 10 -92 66 -78", 6, hair[1]) + line("M-62 -8 C-40 -44 10 -66 70 -52", 6, hair[1])
    elif style == "baby":
        s += fill("M-59 2 C-70 -54 -36 -82 8 -76 C18 -98 40 -98 36 -78 C30 -66 6 -64 -14 -50 C-34 -38 -48 -20 -59 2 Z", h) + oval(38, 34, 13, 10, "#E9967A")
    elif style == "bald":
        s += fill("M-58 -34 C-64 0 -56 34 -36 44 C-26 24 -30 -14 -34 -34 Z", h)
    else:
        s += fill("M-60 34 C-84 -30 -60 -94 6 -94 C56 -94 76 -60 66 -26 C44 -34 24 -44 12 -58 C6 -34 -8 -16 -26 -8 C-28 12 -40 30 -60 34 Z", h)
    s += oval(-20, 8, 12, 17, c) + line("M-22 2 Q-14 8 -20 16", 4, d)
    if "earring" in extra:
        s += oval(-18, 30, 6, 7, YELLOW[0])
    if "glasses" in extra:
        s += f'<circle cx="44" cy="-8" r="19" fill="none" stroke="{INK}" stroke-width="5"/>' + line("M25 -10 L-14 -2", 5, INK)
    if "bindi" in extra:
        s += oval(58, -34, 5, 5, RED[0])
    return s


def head_front(skin, hair, style, extra="", mouth="smile"):
    c, d = skin
    h, h2 = hair
    s = ""
    if style == "plaits":
        for k in (-1, 1):
            s += line(f"M{k*52} 10 C{k*84} 40 {k*88} 90 {k*80} 128", 26, h) + oval(k * 80, 130, 14, 12, RED[0])
    if style == "long":
        s += fill("M-72 -20 C-84 60 -80 110 -70 132 L70 132 C80 110 84 60 72 -20 Z", h)
    if style == "bun":
        s += oval(0, -92, 38, 32, h2)
    s += oval(-66, 6, 11, 17, c) + oval(66, 6, 11, 17, c)
    s += fill("M-64 -20 C-66 40 -42 78 0 80 C42 78 66 40 64 -20 C58 -80 -58 -80 -64 -20 Z", c)
    for k in (-1, 1):
        s += oval(k * 27, 2, 6, 8, INK) + line(f"M{k*40} -20 Q{k*28} -28 {k*16} -22", 6, h2 if hair != BLACK else h)
    s += line("M0 8 Q6 24 -2 28", 5, d)
    if mouth == "open":
        s += fill("M-20 42 Q0 50 20 42 Q16 66 0 66 Q-16 66 -20 42 Z", "#A33A3A")
    else:
        s += line("M-19 46 Q0 60 19 46", 6, "#A33A3A")
    if "moustache" in extra:
        s += line("M-24 38 Q-10 28 0 34 Q10 28 24 38", 10, h)
    if style == "turban":
        s += fill("M-72 -8 C-92 -100 -40 -128 4 -128 C50 -128 92 -100 72 -8 C48 -44 24 -54 0 -56 C-24 -54 -48 -44 -72 -8 Z", hair[0])
        s += line("M-66 -40 C-40 -88 10 -104 66 -88", 6, hair[1]) + line("M-68 -20 C-40 -64 10 -84 74 -62", 6, hair[1])
    elif style == "bald":
        for k in (-1, 1):
            s += fill(f"M{k*64} 6 C{k*78} -24 {k*66} -52 {k*52} -54 C{k*58} -34 {k*56} -14 {k*64} 6 Z", h)
    else:
        s += fill("M-68 8 C-86 -60 -50 -96 0 -96 C50 -96 86 -60 68 8 C62 -20 52 -36 36 -46 C14 -34 -30 -34 -46 -42 C-58 -30 -64 -14 -68 8 Z", h)
    if "earring" in extra:
        s += oval(-67, 28, 6, 8, YELLOW[0]) + oval(67, 28, 6, 8, YELLOW[0])
    if "glasses" in extra:
        s += "".join(f'<circle cx="{k*27}" cy="2" r="20" fill="none" stroke="{INK}" stroke-width="5"/>' for k in (-1, 1)) + line("M-7 0 L7 0", 5, INK)
    if "bindi" in extra:
        s += oval(0, -28, 6, 6, RED[0])
    return s


def head_back(hair, style="short", skin=WHEAT):
    s = oval(-64, 6, 11, 17, skin[0]) + oval(64, 6, 11, 17, skin[0]) + oval(0, 34, 44, 44, skin[0])
    return s + fill("M-68 20 C-84 -60 -50 -96 0 -96 C50 -96 84 -60 68 20 C50 60 -50 60 -68 20 Z", hair[0])


class Person:
    """Clothes and build of one person. draw(pose) gives the picture; the joints of the last pose stay in .at"""

    def __init__(self, skin, hair, style, top, bottom, view="side", extra="", sleeve="short", legs="trousers", hem=0, shoe=INK, size=1.0, big_head=1.0,
                 width=1.0, scarf=None, arms=1.0):
        self.__dict__.update({k: v for k, v in locals().items() if k != "self"})
        self.at = {}

    def joints(self, q):
        z = self.size
        j = {"hip": (0, 0)}
        front = self.view != "side"
        lean = q.get("lean", 0)
        j["neck"] = (190 * z * math.sin(math.radians(lean)), -190 * z * math.cos(math.radians(lean)))
        up = lean * .6 + q.get("head", 0)
        reach = (48 + 48 * self.big_head) * z
        j["head"] = (j["neck"][0] + reach * math.sin(math.radians(up)), j["neck"][1] - reach * math.cos(math.radians(up)))
        cos, sin = math.cos(math.radians(lean)), math.sin(math.radians(lean))
        for n, k in (("", 1), ("2", -1)):
            wide = (58 if front else 0) * k * z * self.width
            sh = (j["neck"][0] + wide * cos - 24 * z * sin, j["neck"][1] + wide * sin + 24 * z * cos)
            hp = ((28 if front else 0) * k * z, 0)
            side = k if front else 1
            get = lambda name: q.get(name + n, q.get(name, 0))
            j["shoulder" + n] = sh
            j["elbow" + n] = step(sh, 112 * z * self.arms, get("ua"), side)
            j["hand" + n] = step(j["elbow" + n], 112 * z * self.arms, get("la"), side)
            j["thigh" + n] = hp
            j["knee" + n] = step(hp, 150 * z, get("th"), side)
            j["foot" + n] = step(j["knee" + n], 150 * z, get("sh"), side)
        pin = "foot" if "footx" in q else "hip"
        px, py = (q["footx"], q["footy"]) if pin == "foot" else (q["x"], q["y"])
        dx, dy = px - j[pin][0], py - j[pin][1]
        self.at = {k: (x + dx, y + dy) for k, (x, y) in j.items()}
        return self.at

    def leg(self, n, q, cloth):
        j, z = self.at, self.size
        hip, knee, foot = j["thigh" + n], j["knee" + n], j["foot" + n]
        s = ""
        a = q.get("ft" + n, q.get("ft", 0))
        sole = self.shoe or self.skin[0]
        if self.view == "side":
            s += group(fill("M-24 -22 L22 -22 C30 0 66 0 72 22 L-26 22 C-32 8 -30 -8 -24 -22 Z", sole), f"translate({foot[0]:.0f} {foot[1]:.0f}) rotate({a:.0f}) scale({z * (.62 if self.style == "baby" else 1)})")
        else:
            k = 1 if n == "" else -1
            s += oval(foot[0] + k * 8 * z, foot[1] + 8 * z, 32 * z, 20 * z, sole)
        if self.legs == "trousers":
            s += line(path(hip, knee, foot), 62 * z, cloth)
        elif self.legs == "shorts":
            s += line(path(knee, foot), 42 * z, self.skin[0] if n == "" else self.skin[1])
            mid = (hip[0] + (knee[0] - hip[0]) * .8, hip[1] + (knee[1] - hip[1]) * .8)
            s += line(path(hip, knee), 46 * z, self.skin[0] if n == "" else self.skin[1]) + line(path(hip, mid), 70 * z, cloth)
        elif self.legs == "saree":
            s += line(path(hip, knee, foot), 72 * z, cloth)
        return s

    def arm(self, n, near=True):
        j, z = self.at, self.size
        sh, el, ha = j["shoulder" + n], j["elbow" + n], j["hand" + n]
        c = self.skin[0] if near else self.skin[1]
        cloth = self.top[0] if near and self.view != "side" else self.top[1]
        s = line(path(sh, el, ha), 40 * z, c) + oval(ha[0], ha[1], 27 * z, 27 * z, c)
        if self.sleeve == "long":
            wr = (el[0] + (ha[0] - el[0]) * .78, el[1] + (ha[1] - el[1]) * .78)
            s += line(path(sh, el, wr), 54 * z, cloth)
        else:
            mid = (sh[0] + (el[0] - sh[0]) * .62, sh[1] + (el[1] - sh[1]) * .62)
            s += line(path(sh, mid), 56 * z, cloth)
        return s

    def draw(self, q, behind="", between="", asleep=False, mouth="smile", face="front", arms=True):
        """`arms=False` leaves the arms for the tile to draw. `behind` is drawn first, `between` after the body and before the near arm."""
        j, z = self.joints(q), self.size
        hip, neck, head = j["hip"], j["neck"], j["head"]
        top, top2 = self.top
        bot, bot2 = self.bottom
        side = self.view == "side"
        s = behind
        lean = q.get("lean", 0)
        if side:
            s += self.arm("2", near=False)
        s += self.leg("2", q, bot2 if side else bot)
        if self.legs == "saree":
            s += fill(path(hip, j["knee"], j["foot"], j["foot2"], j["knee2"]) + " Z", bot2 if side else bot)
        s += self.leg("", q, bot)
        if self.hem:                                                          # a kurta or frock below the waist
            for n in ("2", ""):
                h, k = j["thigh" + n], j["knee" + n]
                e = (h[0] + (k[0] - h[0]) * self.hem, h[1] + (k[1] - h[1]) * self.hem)
                s += line(path(h, e), (88 if side else 80) * z, top)
            if not side:
                a, b = ((j["thigh" + n][0] + (j["knee" + n][0] - j["thigh" + n][0]) * self.hem, j["thigh" + n][1] + (j["knee" + n][1] - j["thigh" + n][1]) * self.hem) for n in ("", "2"))
                s += line(path(a, b), 80 * z, top)
        s += line(path(neck, head), 46 * z, self.skin[1])
        w = self.width
        if side:
            up = (neck[0] + (hip[0] - neck[0]) * .22, neck[1] + (hip[1] - neck[1]) * .22)
            s += line(path(up, hip), 108 * z * w, top)
        else:
            body = fill(f"M{-26*z} {-206*z} L{26*z} {-206*z} C{70*z*w} {-200*z} {90*z*w} {-186*z} {84*z*w} {-150*z} L{62*z*w} {6*z} C{50*z*w} {36*z} {-50*z*w} {36*z} {-62*z*w} {6*z} L{-84*z*w} {-150*z} C{-90*z*w} {-186*z} {-70*z*w} {-200*z} {-26*z} {-206*z} Z", top)
            s += group(body, f"translate({hip[0]:.0f} {hip[1]:.0f}) rotate({lean:.1f})")
        if self.scarf:
            if side:
                s += line(path((neck[0], neck[1] + 34 * z), (hip[0] + 20 * z, hip[1])), 40 * z, self.scarf)
            else:
                s += group(line(f"M{52*z*w} {-176*z} L{-46*z*w} {4*z}", 44 * z, self.scarf), f"translate({hip[0]:.0f} {hip[1]:.0f}) rotate({lean:.1f})")
        s += between
        tilt = lean * .6 + q.get("head", 0)
        if side:
            hd = head_side(self.skin, self.hair, self.style, self.extra, asleep)
        elif face == "back":
            hd = head_back(self.hair, self.style, self.skin)
        else:
            hd = head_front(self.skin, self.hair, self.style, self.extra, mouth)
        hd = group(hd, f"translate({head[0]:.0f} {head[1]:.0f}) rotate({tilt:.1f}) scale({z * self.big_head:.3f})")
        if side:
            s += hd + self.arm("")
        elif q.get("ua", 0) > 120 and face != "back":
            s += self.arm("2") + self.arm("") + hd
        elif arms:
            s += hd + self.arm("2") + self.arm("")
        else:
            s += hd
        return s


def flip(inner):
    """Turns a tile round, so the person faces left."""
    return group(inner, "translate(960 0) scale(-1 1)")
