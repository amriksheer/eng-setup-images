#!/usr/bin/env python3
"""Builds watch-and-say-kitchen.gif from the five 01-kitchen-* pictures: Punjabi first, English last.

Needs Python 3 and Pillow with Raqm (it joins the Gurmukhi letters).   Run: python3 build-gif.py
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont, features

SECONDS_PER_TILE = 3      # change only this (2, 3, 4 ...) and run again

ENGLISH_SHARE = 0.30      # the English word shows only for this last part of each tile
BAR_STEP = 5              # hundredths of a second between two moves of the bar

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "watch-and-say-kitchen.gif")
TILES = [
    ("01-kitchen-chop.webp", "ਕੱਟਣਾ", "chop"),
    ("01-kitchen-peel.webp", "ਛਿੱਲਣਾ", "peel"),
    ("01-kitchen-grate.webp", "ਕੱਦੂਕਸ ਕਰਨਾ", "grate"),
    ("01-kitchen-knead.webp", "ਗੁੰਨ੍ਹਣਾ", "knead"),
    ("01-kitchen-fry.webp", "ਤਲਣਾ", "fry"),
]

W, H = 360, 448
PAGE, CARD, EDGE = "#FFF4E3", "#FFFFFF", "#F0DDBF"
INK, SOFT, TRACK, BAR, ENGLISH = "#3A2418", "#8A6B52", "#F0DDBF", "#D9611A", "#B5400F"
CARD_BOX = (16, 12, 344, 340)
PICTURE = 308
BAR_BOX = (16, 430, 296, 436)

PUNJABI_FONTS = ["/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf", "C:/Windows/Fonts/NirmalaB.ttf", "C:/Windows/Fonts/raavib.ttf"]
ENGLISH_FONTS = ["/usr/share/fonts/truetype/freefont/FreeSansBold.ttf", "C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf"]


def font(paths, size):
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size, layout_engine=ImageFont.Layout.RAQM)
    sys.exit("No font found. Add one to the list: " + ", ".join(paths))


def rounded(size, radius):
    big = Image.new("L", (size[0] * 4, size[1] * 4), 0)
    ImageDraw.Draw(big).rounded_rectangle((0, 0, size[0] * 4 - 1, size[1] * 4 - 1), radius * 4, fill=255)
    return big.resize(size, Image.LANCZOS)


def paste_round(im, box, radius, what):
    size = (box[2] - box[0], box[3] - box[1])
    im.paste(what if isinstance(what, Image.Image) else Image.new("RGB", size, what), box[:2], rounded(size, radius))


def tile_frame(base, share, english, fonts):
    """One moment of a tile: the bar filled to `share`, and the English word or not."""
    im = base.copy()
    x0, y0, x1, y1 = BAR_BOX
    width = round((x1 - x0) * share)
    if width >= y1 - y0:
        paste_round(im, (x0, y0, x0 + width, y1), 3, BAR)
    if english:
        ImageDraw.Draw(im).text((W / 2, 411), english, font=fonts["english"], fill=ENGLISH, anchor="mm")
    return im


def tile_base(i, picture, punjabi, fonts):
    im = Image.new("RGB", (W, H), PAGE)
    x0, y0, x1, y1 = CARD_BOX
    paste_round(im, (x0, y0 + 3, x1, y1 + 3), 24, EDGE)
    paste_round(im, CARD_BOX, 24, CARD)
    pic = Image.open(os.path.join(HERE, picture)).convert("RGB").resize((PICTURE, PICTURE), Image.LANCZOS)
    x, y = x0 + (x1 - x0 - PICTURE) // 2, y0 + (y1 - y0 - PICTURE) // 2
    paste_round(im, (x, y, x + PICTURE, y + PICTURE), 16, pic)
    d = ImageDraw.Draw(im)
    d.text((W / 2, 386), punjabi, font=fonts["punjabi"], fill=INK, anchor="ms")
    d.text((344, 433), f"{i} / {len(TILES)}", font=fonts["counter"], fill=SOFT, anchor="rm")
    paste_round(im, BAR_BOX, 3, TRACK)
    return im


def main():
    if not features.check("raqm"):
        sys.exit("This Pillow has no Raqm, so Gurmukhi letters would not join. Use a Pillow build with Raqm.")
    fonts = {"punjabi": font(PUNJABI_FONTS, 44), "english": font(ENGLISH_FONTS, 25), "counter": font(ENGLISH_FONTS, 14)}

    tile_time = round(SECONDS_PER_TILE * 100)
    say_time = round(tile_time * (1 - ENGLISH_SHARE) / BAR_STEP) * BAR_STEP   # the bar runs here, no English yet
    frames, times = [], []
    for i, (picture, punjabi, english) in enumerate(TILES, 1):
        base = tile_base(i, picture, punjabi, fonts)
        steps = say_time // BAR_STEP
        for k in range(steps):
            frames.append(tile_frame(base, k / steps, None, fonts))
            times.append(BAR_STEP * 10)
        frames.append(tile_frame(base, 1, english, fonts))
        times.append((tile_time - say_time) * 10)

    # One palette for the whole loop, so no frame has to carry its own.
    per = len(frames) // len(TILES)
    sheet = Image.new("RGB", (W * len(TILES), H))
    for n in range(len(TILES)):
        sheet.paste(frames[(n + 1) * per - 1], (n * W, 0))
    palette = sheet.quantize(255, method=Image.Quantize.MEDIANCUT, kmeans=3, dither=Image.Dither.NONE)
    frames = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]

    # Pillow stores only the rectangle that changed since the frame before.
    frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=times, loop=0, disposal=1, optimize=False)
    print(f"{os.path.basename(OUT)}: {os.path.getsize(OUT) / 1024:.1f} KB, {W} x {H}, {len(frames)} frames, "
          f"{SECONDS_PER_TILE} s per tile, {sum(times) / 1000:g} s loop")


if __name__ == "__main__":
    main()
