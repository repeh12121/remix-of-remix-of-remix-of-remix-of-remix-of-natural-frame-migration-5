"""Two GGS Beauty nail-art slides, 2160x2880, using the established Beauty frame without braids.
The header and scalloped footer are copied pixel for pixel from the finished Beauty poster.
Photos are the owner's uploads after beauty_light.py; colour and fine detail are kept clear.
Environment: BEAUTY_BASE (poster PNG), BEAUTY_PHOTOS (processed FSR1.png/FSR2.png),
BEAUTY_FONTS (DMSans and Playfair TTFs). Output directory is argv[1]."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, os, sys

BASE = os.environ.get('BEAUTY_BASE', '/tmp/nail-beauty/src/ggs-beauty-libur-footer-polos.png')
PHOTOS = os.environ.get('BEAUTY_PHOTOS', '/tmp/nail-beauty/bl/')
FONTS = os.environ.get('BEAUTY_FONTS', '/tmp/nail-beauty/fonts/')
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/nail-beauty/out/'
os.makedirs(OUT, exist_ok=True)
W, H, CX = 2160, 2880, 1080
K = W / 1050
WINE, ROSE, PAPER = (84, 16, 46), (194, 24, 91), (253, 240, 243)
FY0, FR = round(1253.5 * K) + 20, 54
PT, PB, HEAD = 460, FY0 + 30, 500
PAGES = [('FSR1', '01', .5, .38), ('FSR2', '02', .5, .35)]

def F(name, size, weight):
    font = ImageFont.truetype(FONTS + name + '.ttf', size)
    font.set_variation_by_axes([weight] if name.startswith('playfair') else [14, weight])
    return font

def cover(photo, width, height, fx, fy):
    scale = max(width / photo.width, height / photo.height)
    photo = photo.resize((round(photo.width * scale), round(photo.height * scale)), Image.LANCZOS)
    ox, oy = round((photo.width - width) * fx), round((photo.height - height) * fy)
    return photo.crop((ox, oy, ox + width, oy + height))

base = Image.open(BASE).convert('RGB')
ys = np.arange(H, dtype=np.float32)
mix = np.clip((ys - (HEAD - 40)) / 40, 0, 1)[:, None, None]
top = np.asarray(base, np.float32) * (1 - mix) + np.array(PAPER, np.float32) * mix
veil = np.interp(ys, [0, HEAD, 720, 930], [1, 1, .94, 0])[:, None, None]

# The same Beauty scallop mask as the finished poster; no braid or replacement footer.
S = 2
pm = Image.new('L', (W * S, H * S), 0)
pd = ImageDraw.Draw(pm)
pd.rectangle((0, FY0 * S, W * S, H * S), fill=255)
for x in range(-FR, W + 2 * FR, 2 * FR):
    pd.ellipse(((x - FR) * S, (FY0 - FR) * S, (x + FR) * S, (FY0 + FR) * S), fill=255)
pm = pm.resize((W, H), Image.LANCZOS)
shadow = Image.new('L', (W, H), 0)
shadow.paste(pm, (0, -10))
shadow = shadow.filter(ImageFilter.GaussianBlur(30)).point(lambda v: v * .28)

for stem, number, fx, fy in PAGES:
    photo = Image.open(PHOTOS + stem + '.png').convert('RGB')
    photo = ImageEnhance.Color(photo).enhance(1.04)
    photo = ImageEnhance.Contrast(photo).enhance(1.025)
    photo = cover(photo, W, PB - PT, fx, fy).filter(ImageFilter.UnsharpMask(1.5, 85, 2))
    img = Image.new('RGB', (W, H), PAPER)
    img.paste(photo, (0, PT))
    img = Image.fromarray((np.asarray(img, np.float32) * (1 - veil) + top * veil).astype(np.uint8))
    img.paste(Image.new('RGB', (W, H), (90, 20, 50)), (0, 0), shadow)
    img.paste(base, (0, 0), pm)
    d = ImageDraw.Draw(img)
    d.text((CX, 585), 'G G S   B E A U T Y', font=F('dmsans', 42, 700), fill=ROSE, anchor='mm')
    d.text((CX, 735), 'Nail Art', font=F('playfair', 190, 700), fill=WINE, anchor='mm')
    # Compact page marker, away from the hands and the contact pills.
    marker = f'{number}  /  02'
    mf = F('dmsans', 40, 700)
    mw = d.textlength(marker, font=mf)
    d.rounded_rectangle((W - 110 - mw - 56, 830, W - 110, 910), radius=40, fill=PAPER)
    d.text((W - 138 - mw / 2, 870), marker, font=mf, fill=ROSE, anchor='mm')
    out = f'{OUT}ggs-beauty-nail-art-{number}.png'
    img.save(out, optimize=True)
    img.resize((900, 1200), Image.LANCZOS).save(f'{OUT}preview-{number}.png')
    print(out)
