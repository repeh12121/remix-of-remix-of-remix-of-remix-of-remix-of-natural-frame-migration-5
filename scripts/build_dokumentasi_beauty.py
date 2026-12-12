"""GGS Beauty "Hari Ini di GGS Beauty" poster, 2160x2880, no frame: six real documentation photos
edge to edge (3 x 2), with the logo, title, date and contacts laid over soft wine fades.
Inputs live outside the repo: the owner's uploads, the previous Beauty poster (for the round logo) and Google Fonts TTFs."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import numpy as np, sys

UP = '/mnt/user-uploads/projects/4813461d-e5ba-4f37-921b-1516d8fb1755/'
BASE = '/tmp/assets/ggs-beauty-libur-footer-polos.png'   # round logo is lifted from here
FONTS, G = '/tmp/gen/fonts/', '/tmp/gen/'
W, H, CX = 2160, 2880, 1080
WINE, ROSE, PAPER, BLUSH = (84, 16, 46), (194, 24, 91), (253, 240, 243), (255, 214, 226)
TITLE = ('Hari Ini di', 'GGS Beauty')
DATE = 'S A B T U ,   1 2   D E S E M B E R   2 0 2 6'
# (file, label, horizontal focus 0..1), top row then bottom row
PHOTOS = [
    ('IMG_5084.jpeg', 'Nail', .45), ('IMG_5080.webp', 'Hair Treatment', .62), ('IMG_5081.webp', 'Hair Styling', .5),
    ('IMG_5089.webp', 'Pedicure', .38), ('IMG_5090.webp', 'Massage', .58), ('IMG_5091.webp', 'Ruang Tunggu', .62),
]
GAP = 8

def F(name, s, wght=None):
    f = ImageFont.truetype(FONTS + name + '.ttf', s)
    if wght:
        try: f.set_variation_by_axes([wght] if name.startswith('playfair') else [14, wght])
        except Exception: pass
    return f

def content(im):
    """Drop the black bars a phone screenshot of a video leaves above and below."""
    a = np.asarray(im.convert('L'), np.float32).mean(1)
    rows = np.where(a > 12)[0]
    return im.crop((0, int(rows[0]) + 2, im.width, int(rows[-1]) - 1))

img = Image.new('RGB', (W, H), PAPER)
cw, ch = (W - 2 * GAP) / 3, (H - GAP) / 2
cells = []
for i, (f, label, fx) in enumerate(PHOTOS):
    c, r = i % 3, i // 3
    x0, y0 = round(c * (cw + GAP)), round(r * (ch + GAP))
    x1, y1 = (W if c == 2 else round(c * (cw + GAP) + cw)), (H if r == 1 else round(ch))
    w, h = x1 - x0, y1 - y0
    ph = content(Image.open(UP + f).convert('RGB'))
    k = max(w / ph.width, h / ph.height)
    ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
    ox = round((ph.width - w) * fx); oy = (ph.height - h) // 2
    ph = ph.crop((ox, oy, ox + w, oy + h)).filter(ImageFilter.UnsharpMask(2, 60, 2))
    ph = ImageEnhance.Color(ImageEnhance.Brightness(ph).enhance(1.05)).enhance(1.06)
    img.paste(ph, (x0, y0)); cells.append((x0, y0, x1, y1, label))

# --- wine fades behind the text (top, seam, bottom) -------------------------------
ys = np.arange(H, dtype=np.float32)
a = np.maximum.reduce([
    np.interp(ys, [0, 330, 640], [.9, .72, 0]),
    np.interp(ys, [1300, 1440, 1580], [0, .45, 0]),
    np.interp(ys, [2330, 2620, H], [0, .78, .93]),
])
arr = np.asarray(img, np.float32)
img = Image.fromarray((arr * (1 - a)[:, None, None] + np.array(WINE, np.float32) * a[:, None, None]).astype(np.uint8))
d = ImageDraw.Draw(img)

# --- round logo, top-left ----------------------------------------------------------
base = Image.open(BASE).convert('RGB')
LC, LR = (311, 318), 152
logo = base.crop((LC[0] - LR, LC[1] - LR, LC[0] + LR, LC[1] + LR))
m = Image.new('L', (LR * 4, LR * 4), 0); ImageDraw.Draw(m).ellipse((6, 6, LR * 4 - 6, LR * 4 - 6), fill=255)
m = m.resize((LR * 2, LR * 2), Image.LANCZOS)
S = 300; lp = (110, 100)
sh = Image.new('L', (W, H), 0); sh.paste(m.resize((S, S), Image.LANCZOS), (lp[0], lp[1] + 10))
img.paste(Image.new('RGB', (W, H), (40, 6, 22)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)).point(lambda v: v * .6))
img.paste(logo.resize((S, S), Image.LANCZOS), lp, m.resize((S, S), Image.LANCZOS))
d = ImageDraw.Draw(img)

# --- title, right of the logo ------------------------------------------------------
tx = (lp[0] + S + W) // 2 - 10
d.text((tx, 168), TITLE[0], font=F('playfair-italic', 104, 500), fill=BLUSH, anchor='mm')
d.text((tx, 328), TITLE[1], font=F('playfair', 196, 700), fill=(255, 255, 255), anchor='mm')

# --- date pill on the seam ---------------------------------------------------------
df = F('dmsans', 44, 700); dw = d.textlength(DATE, font=df); py = round(ch) + GAP // 2
d.rounded_rectangle((CX - dw / 2 - 70, py - 58, CX + dw / 2 + 70, py + 58), radius=58, fill=WINE, outline=(243, 166, 196), width=4)
d.text((CX, py), DATE, font=df, fill=BLUSH, anchor='mm')

# --- one small label per photo -------------------------------------------------------
lf = F('dmsans', 40, 700)
for x0, y0, x1, y1, label in cells:
    t = '  '.join(label.upper()); tw = d.textlength(t, font=lf)
    cy = y1 - 190 if y0 == 0 else y1 - 420
    bx = (x0 + x1) / 2
    d.rounded_rectangle((bx - tw / 2 - 36, cy - 42, bx + tw / 2 + 36, cy + 42), radius=42, fill=PAPER)
    d.text((bx, cy), t, font=lf, fill=ROSE, anchor='mm')

# --- contacts ------------------------------------------------------------------------
rf = F('righteous', 62)
def pill(cx, text):
    tw = d.textlength(text, font=rf)
    d.rounded_rectangle((cx - tw / 2 - 64, 2660, cx + tw / 2 + 64, 2790), radius=65, fill=PAPER)
    d.text((cx, 2725), text, font=rf, fill=WINE, anchor='mm')
pill(520, '@ggsbeauty.hair.co'); pill(1650, '0823-4277-7723')
d.text((CX + 4, 2722), 'Book Now!', font=F('yellowtail', 108), fill=BLUSH, anchor='mm')

out = sys.argv[1] if len(sys.argv) > 1 else G + 'ggs-beauty-dokumentasi-hari-ini.png'
img.save(out, optimize=True); img.resize((900, 1200), Image.LANCZOS).save(G + 'dok-preview.png')
