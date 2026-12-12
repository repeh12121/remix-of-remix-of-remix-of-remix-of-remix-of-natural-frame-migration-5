"""GGS Beauty x GGS Barber story (9:16, 2160x3840): don't forget to reserve for tomorrow, the promo needs a reservation.
Same lifted collab header and two-brand footer (build_contact_center_collab.py above its "# --- content" marker, built at
2160x2880), re-laid on a taller canvas: header pushed down and footer lifted so Instagram's story bars don't cover them,
the footer's last row repeated to the bottom edge. Run with COLLAB_DIR pointing at a folder holding collab.png and fonts/."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
TGL = 'M I N G G U ,   1 3   D E S E M B E R   2 0 2 6'
frame, H0, H = img, H, 3840
TOP, DY = 230, 710                                   # header moved down by TOP; footer rows moved down by DY
img = Image.new('RGB', (W, H), PAPER)
img.paste(frame.crop((0, 0, W, 560)), (0, TOP)); img.paste(frame.crop((0, 2380, W, H0)), (0, 2380 + DY))
last = np.asarray(frame)[H0 - 1]; ext = np.empty((H - H0 - DY, W, 3), np.uint8)
for k in range(ext.shape[0]):                        # the gold ribbon's right edge keeps its slant
    s = round(k * 200 / 750); ext[k] = last; ext[k, CX + s:] = last[CX:W - s]; ext[k, CX:CX + s] = last[CX]
img.paste(Image.fromarray(ext), (0, H0 + DY))
X0, Y0C, X1, Y1C = 90, 830, 2070, 3060
cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).rounded_rectangle((X0, Y0C, X1, Y1C), radius=90, fill=255)
shadow(img, cm, (0, 26), 44, .5)
t = np.clip((np.arange(H, dtype=np.float32) - Y0C) / (Y1C - Y0C), 0, 1)[:, None, None]
dark = Image.fromarray(np.broadcast_to(np.array(WINE, np.float32) * (1 - t) + np.array(INK, np.float32) * t, (H, W, 3)).astype(np.uint8))
img.paste(dark, (0, 0), cm)
ring = Image.new('L', (W, H), 0); ImageDraw.Draw(ring).rounded_rectangle((X0 + 26, Y0C + 26, X1 - 26, Y1C - 26), radius=68, outline=255, width=5)
img.paste(hgrad([(226, 110, 160), GL], [0, 1], X0, X1), (0, 0), ring)
d = ImageDraw.Draw(img)
kf = F('dmsans', 46, 700); kt = 'R E M I N D E R   P R O M O   W E E K E N D'; kw = d.textlength(kt, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 902, CX + kw / 2 + 62, 998), radius=48, fill=GL); d.text((CX, 950), kt, font=kf, fill=INK, anchor='mm')
d.text((CX, 1100), 'Jangan Lupa', font=F('playfair-italic', 130, 500), fill=BLUSH, anchor='mm')
lf = F('playfair', 260, 700); lw = d.textlength('Reservasi', font=lf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 1300), 'Reservasi', font=lf, fill=255, anchor='mm')
img.paste(hgrad([(255, 224, 150), GL, GOLD], [0, .5, 1], CX - lw / 2, CX + lw / 2), (0, 0), tl); d = ImageDraw.Draw(img)
d.text((CX, 1490), 'buat besok ya!', font=F('playfair-italic', 110, 500), fill=(255, 255, 255), anchor='mm')
bf = F('dmsans', 54, 700); bw = d.textlength(TGL, font=bf); d.text((CX, 1600), TGL, font=bf, fill=(255, 255, 255), anchor='mm')
d.line((X0 + 110, 1600, CX - bw / 2 - 50, 1600), fill=(226, 110, 160), width=6); d.line((CX + bw / 2 + 50, 1600, X1 - 110, 1600), fill=GL, width=6)
# Realistic generated nail session; keep all lifted identity pixels outside the card untouched.
photo_path = os.environ.get('NAIL_PHOTO')
if photo_path:
    from PIL import ImageOps
    photo = ImageOps.fit(Image.open(photo_path).convert('RGB'), (1740, 760), method=Image.Resampling.LANCZOS, centering=(.5, .56))
    photo_mask = Image.new('L', photo.size, 0)
    ImageDraw.Draw(photo_mask).rounded_rectangle((0, 0, 1739, 759), radius=44, fill=255)
    img.paste(photo, (210, 1680), photo_mask)
    d = ImageDraw.Draw(img)
d.text((CX, 2470), 'Karena untuk dapatkan promo', font=F('dmsans', 58, 500), fill=BLUSH, anchor='mm')
d.text((CX, 2590), 'Harus Reservasi', font=F('playfair', 130, 700), fill=(255, 255, 255), anchor='mm')
# the two cases: reserved (promo counts) vs. walk-in (15% only)
for x0, x1, badge, top, bottom, note, fill, acc, fg, big in (
        (200, 1050, None, 'Sudah reservasi', 'Promo berlaku', None, CARD, ROSE, INK, ROSE),
        (1110, 1960, '15%', 'Tanpa reservasi', 'Hanya diskon 15%', 'dengan ketentuan dari admin', INK, GL, (236, 226, 220), GL)):
    y0, y1 = 2730, 2980; cx = (x0 + x1) // 2
    d.rounded_rectangle((x0, y0, x1, y1), radius=56, fill=fill, outline=acc, width=6)
    r = 58; d.ellipse((cx - r, y0 - r + 6, cx + r, y0 + r + 6), fill=acc if badge is None else GOLD, outline=CARD, width=8); yc = y0 + 6
    if badge: d.text((cx, yc), badge, font=F('dmsans', 44, 700), fill=(255, 255, 255), anchor='mm')
    else: d.line([(cx - 26, yc + 2), (cx - 8, yc + 22), (cx + 28, yc - 20)], fill=(255, 255, 255), width=13, joint='curve')
    d.text((cx, y0 + (78 if note else 88)), top, font=F('dmsans', 52, 600), fill=fg, anchor='mm')
    d.text((cx, y0 + (150 if note else 173)), bottom, font=F('playfair', 68, 700), fill=big, anchor='mm')
    if note: d.text((cx, y0 + 214), note, font=F('dmsans', 36, 500), fill=fg, anchor='mm')
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'story.png', optimize=True)
