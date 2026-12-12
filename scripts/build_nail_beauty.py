"""Two full-bleed GGS Beauty nail-art slides, 2160x2880, without braids or overlays.
The Beauty header artwork and scalloped footer are lifted from the finished poster.
Each photo fills the whole canvas from top to bottom with a proportional cover crop;
the pink paper backdrop is removed, while the original logo, wordmark and ribbon remain.
No shadow, veil, title or page number covers the photo.
A gentle deterministic skin cleanup evens the hands while preserving the nails and fine detail.
Environment: BEAUTY_BASE (poster PNG), BEAUTY_PHOTOS (beauty_light.py FSR1.png/FSR2.png).
Output directory is argv[1]."""
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from scipy.ndimage import gaussian_filter, binary_propagation
import numpy as np, os, sys

BASE = os.environ.get('BEAUTY_BASE', '/tmp/nail-beauty/src/ggs-beauty-libur-footer-polos.png')
PHOTOS = os.environ.get('BEAUTY_PHOTOS', '/tmp/nail-beauty/bl/')
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/nail-beauty/out/'
os.makedirs(OUT, exist_ok=True)
W, H = 2160, 2880
K = W / 1050
PAPER = (253, 240, 243)
FY0, FR = round(1253.5 * K) + 20, 54
HEAD = 500
PAGES = [('FSR1', '01'), ('FSR2', '02')]

def clean_hands(photo):
    """Subtle skin-only chroma smoothing and cast correction; dark/metallic nails stay untouched."""
    x = np.asarray(photo.convert('RGB'), np.float32) / 255
    r, g, b = x[..., 0], x[..., 1], x[..., 2]
    lum = x @ np.array([.299, .587, .114], np.float32)
    saturation = (x.max(2) - x.min(2)) / np.maximum(x.max(2), .001)
    skin = ((r > g * 1.015) & (g > b * 1.01) & (r - b > .035) &
            (lum > .38) & (saturation < .5)).astype(np.float32)
    mask = gaussian_filter(skin, 3)[..., None]
    smooth = np.asarray(photo.filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
    cleaned = x * (1 - .20 * mask) + smooth * (.20 * mask)
    tint = np.array([1.015, .995, 1.005], np.float32)
    cleaned = cleaned * (1 - .45 * mask) + np.clip(cleaned * tint, 0, 1) * (.45 * mask)
    return Image.fromarray((np.clip(cleaned, 0, 1) * 255).astype(np.uint8))

base = Image.open(BASE).convert('RGB')
# Lift the header artwork without its paper backdrop. Enclosed logo paper stays intact.
header = base.crop((0, 0, W, HEAD)).convert('RGBA')
pixels = np.asarray(header.convert('RGB'), dtype=np.int16)
difference = np.max(np.abs(pixels - np.array(PAPER, dtype=np.int16)), axis=2)
candidate = difference < 55
seeds = np.zeros(candidate.shape, dtype=bool)
seeds[0, :] = candidate[0, :]
seeds[-1, :] = candidate[-1, :]
seeds[:, 0] = candidate[:, 0]
seeds[:, -1] = candidate[:, -1]
outer_paper = binary_propagation(seeds, mask=candidate)
alpha = np.full(difference.shape, 255, dtype=np.uint8)
alpha[outer_paper] = np.clip((difference[outer_paper] - 10) / 35 * 255, 0, 255).astype(np.uint8)
header.putalpha(Image.fromarray(alpha))

# The original Beauty scallop, with no braid and no additional shadow above it.
S = 2
pm = Image.new('L', (W * S, H * S), 0)
pd = ImageDraw.Draw(pm)
pd.rectangle((0, FY0 * S, W * S, H * S), fill=255)
for x in range(-FR, W + 2 * FR, 2 * FR):
    pd.ellipse(((x - FR) * S, (FY0 - FR) * S, (x + FR) * S, (FY0 + FR) * S), fill=255)
pm = pm.resize((W, H), Image.LANCZOS)

for stem, number in PAGES:
    photo = clean_hands(Image.open(PHOTOS + stem + '.png'))
    photo = ImageEnhance.Color(photo).enhance(1.035)
    photo = ImageEnhance.Contrast(photo).enhance(1.02)
    # Cover the entire canvas proportionally: no backdrop and no stretching.
    scale = max(W / photo.width, H / photo.height)
    size = (round(photo.width * scale), round(photo.height * scale))
    photo = photo.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 70, 2))
    left = (photo.width - W) // 2
    top = (photo.height - H) // 2
    img = photo.crop((left, top, left + W, top + H))
    img.paste(header, (0, 0), header)
    img.paste(base, (0, 0), pm)
    out = f'{OUT}ggs-beauty-nail-art-full-bleed-{number}.png'
    img.save(out, optimize=True)
    img.resize((900, 1200), Image.LANCZOS).save(f'{OUT}preview-full-bleed-{number}.png')
    print(out, 'photo fills the entire canvas', (W, H))
