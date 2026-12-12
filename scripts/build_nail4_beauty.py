"""GGS Beauty Nail Art 4, 2160x2880: clean white layout, a real beach-sand
photo behind the nail portrait, and the requested opening hours.

Inputs come from environment variables:
  BEAUTY_BASE    finished Beauty poster (original wordmark and scalloped footer)
  BEAUTY_LOGO    owner's HD circular logo
  BEAUTY_PHOTO   FullSizeRender-5 after scripts/beauty_light.py
  BEACH_PHOTO    real beach photograph used only as background decoration
  FONT_DIR       PlayfairDisplay-Italic.ttf and Nunito.ttf
Output directory is argv[1].
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps
from scipy.ndimage import gaussian_filter
import math
import numpy as np
import os
import sys

BASE = os.environ.get("BEAUTY_BASE", "/tmp/nail4/src/base.png")
LOGO_HD = os.environ.get("BEAUTY_LOGO", "/tmp/nail4/src/logo-hd.png")
PHOTO = os.environ.get("BEAUTY_PHOTO", "/tmp/nail4/bl/FullSizeRender-5.png")
BEACH = os.environ.get("BEACH_PHOTO", "/tmp/nail4/src/beach.jpg")
FONT_DIR = Path(os.environ.get("FONT_DIR", "/tmp/nail4/fonts"))
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/nail4/out")
OUT.mkdir(parents=True, exist_ok=True)

W, H = 2160, 2880
WHITE = (255, 254, 252)
PAPER = (253, 240, 243)
INK = (91, 55, 52)
GOLD = (177, 137, 91)
FY0, FR = round(1253.5 * (W / 1050)) + 20, 54


def clean_hands(photo):
    """Restrained skin-only chroma smoothing; preserve nail colour and glitter."""
    x = np.asarray(photo.convert("RGB"), np.float32) / 255
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    lum = x @ np.array([.299, .587, .114], np.float32)
    saturation = (x.max(2) - x.min(2)) / np.maximum(x.max(2), .001)
    skin = ((r > g * 1.015) & (g > b * 1.01) & (r - b > .035) &
            (lum > .38) & (saturation < .5)).astype(np.float32)
    mask = gaussian_filter(skin, 3)[..., None]
    smooth = np.asarray(photo.filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    cleaned = x * (1 - .12 * mask) + smooth * (.12 * mask)
    tint = np.array([1.015, .995, 1.005], np.float32)
    cleaned = cleaned * (1 - .45 * mask) + np.clip(cleaned * tint, 0, 1) * (.45 * mask)
    return Image.fromarray((np.clip(cleaned, 0, 1) * 255).astype(np.uint8))


def font(path, size, weight=None):
    f = ImageFont.truetype(str(FONT_DIR / path), size)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except (AttributeError, ValueError, OSError):
            pass
    return f


def centered_text(draw, xy, text, f, fill):
    draw.text(xy, text, font=f, fill=fill, anchor="mm")


def rounded_mask(size, radius, scale=2):
    mask = Image.new("L", (size[0] * scale, size[1] * scale), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, size[0] * scale - 1, size[1] * scale - 1),
        radius=radius * scale, fill=255,
    )
    return mask.resize(size, Image.LANCZOS)


base = Image.open(BASE).convert("RGB")
canvas = Image.new("RGB", (W, H), WHITE)

# A pale, real beach photograph forms an organic backdrop. White still dominates
# the page, while the sand and shoreline remain visible around the portrait.
band_y, band_h = 760, 1800
beach = Image.open(BEACH).convert("RGB")
beach = ImageOps.fit(beach, (W, band_h), Image.LANCZOS, centering=(.48, .62))
beach = ImageEnhance.Color(beach).enhance(.72)
beach = ImageEnhance.Brightness(beach).enhance(1.09)
beach = Image.blend(beach, Image.new("RGB", beach.size, WHITE), .22)
S = 2
sand_mask = Image.new("L", (W * S, band_h * S), 0)
sd = ImageDraw.Draw(sand_mask)
top = []
bottom = []
for x in range(0, W + 20, 20):
    top.append((x * S, round((70 + 45 * math.sin(x / 260) + 22 * math.sin(x / 105)) * S)))
    bottom.append((x * S, round((band_h - 55 + 32 * math.sin(x / 300 + 1.2)) * S)))
sd.polygon(top + list(reversed(bottom)), fill=255)
sand_mask = sand_mask.resize((W, band_h), Image.LANCZOS)
canvas.paste(beach, (0, band_y), sand_mask)

# Original owner's HD logo, cut to its outer ring without adding a border.
hd = Image.open(LOGO_HD).convert("RGBA")
S = 4
logo_mask = Image.new("L", (hd.width * S, hd.height * S), 0)
ImageDraw.Draw(logo_mask).ellipse((3 * S, 3 * S, 1239 * S, 1225 * S), fill=255)
hd.putalpha(logo_mask.resize(hd.size, Image.LANCZOS))
hd = hd.crop((0, 0, 1242, 1228))
logo = hd.resize((300, round(300 * 1228 / 1242)), Image.LANCZOS)
canvas.paste(logo, (140, 105), logo)

# Lift the original Beauty / Salon & Spa ink from the finished poster.
wordmark = base.crop((1670, 215, 2045, 405)).convert("RGBA")
word_pixels = np.asarray(wordmark.convert("RGB"), dtype=np.int16)
difference = np.max(np.abs(word_pixels - np.array(PAPER, dtype=np.int16)), axis=2)
word_alpha = np.clip((difference - 18) / 28 * 255, 0, 255).astype(np.uint8)
wordmark.putalpha(Image.fromarray(word_alpha))
canvas.paste(wordmark, (2045 - wordmark.width, 215), wordmark)

# Requested opening hours, kept above the hands and nails.
draw = ImageDraw.Draw(canvas)
centered_text(draw, (W // 2, 525), "We are open", font("PlayfairDisplay-Italic.ttf", 150, 600), INK)
centered_text(draw, (W // 2, 682), "09.00-21.00", font("Nunito.ttf", 82, 750), GOLD)
draw.rounded_rectangle((W // 2 - 45, 753, W // 2 + 45, 759), radius=3, fill=GOLD)

# Tight portrait crop: removes the phone and most of the salon tray while keeping
# every visible nail. Resize once, then sharpen luminance only for crisp glitter.
photo = clean_hands(Image.open(PHOTO).convert("RGB"))
photo = photo.crop((0, 390, 1080, 1575))
frame_size = (1540, 1680)
photo = ImageOps.fit(photo, frame_size, Image.LANCZOS, centering=(.5, .5))
photo = ImageEnhance.Color(photo).enhance(1.025)
ycbcr = photo.convert("YCbCr")
luminance, cb, cr = ycbcr.split()
luminance = luminance.filter(ImageFilter.UnsharpMask(radius=.85, percent=105, threshold=2))
photo = Image.merge("YCbCr", (luminance, cb, cr)).convert("RGB")

px, py = 310, 820
# A clean white keyline separates the portrait from the sand without a shadow.
outer = rounded_mask((frame_size[0] + 36, frame_size[1] + 36), 86)
white_border = Image.new("RGB", outer.size, WHITE)
canvas.paste(white_border, (px - 18, py - 18), outer)
canvas.paste(photo, (px, py), rounded_mask(frame_size, 70))

# The original scalloped Beauty footer, copied pixel for pixel from the poster.
S = 2
footer_mask = Image.new("L", (W * S, H * S), 0)
fd = ImageDraw.Draw(footer_mask)
fd.rectangle((0, FY0 * S, W * S, H * S), fill=255)
for x in range(-FR, W + 2 * FR, 2 * FR):
    fd.ellipse(((x - FR) * S, (FY0 - FR) * S, (x + FR) * S, (FY0 + FR) * S), fill=255)
footer_mask = footer_mask.resize((W, H), Image.LANCZOS)
canvas.paste(base, (0, 0), footer_mask)

out = OUT / "ggs-beauty-nail-art-04-white-beach.png"
canvas.save(out, optimize=True)
canvas.resize((900, 1200), Image.LANCZOS).save(OUT / "preview-nail-art-04.png")
print(out, canvas.size)
