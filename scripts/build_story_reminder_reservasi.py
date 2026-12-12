"""Build a 2160x3840 photo-led reservation story, lifting the shared brand identity unchanged.
COLLAB_DIR supplies collab.png and fonts; NAIL_PHOTO supplies the nail session image."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
from PIL import ImageOps
frame, H0, H = img, H, 3840
photo = Image.open(os.environ['NAIL_PHOTO']).convert('RGB')
img = ImageOps.fit(photo, (W, H), method=Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(65))
# Full-width session dissolves into the background instead of sitting in a framed card.
main = ImageOps.fit(photo, (W, 1600), method=Image.Resampling.LANCZOS, centering=(.5, .5))
rows = np.arange(1600)
alpha = np.minimum(np.clip(rows / 220, 0, 1), np.clip((1600 - rows) / 280, 0, 1))
mask = Image.fromarray(np.broadcast_to((alpha * 255).astype('uint8')[:, None], (1600, W)).copy())
img.paste(main, (0, 1060), mask)
ys = np.arange(H)
a = np.clip((1500 - ys) / 500, 0, 1)
img.paste(Image.new('RGB', (W,H), PAPER), (0,0), Image.fromarray(np.broadcast_to((a*255).astype('uint8')[:,None],(H,W)).copy()))
a = np.clip((ys - 2220) / 480, 0, 1)
img.paste(Image.new('RGB',(W,H),WINE),(0,0),Image.fromarray(np.broadcast_to((a*255).astype('uint8')[:,None],(H,W)).copy()))
# Header lifted at the top; footer moved closer to the message. No redrawing of logos or ribbons.
img.paste(frame.crop((0,0,W,540)),(0,0))
DY = 590
footer = frame.crop((0,2380,W,H0))
fm = Image.new('L',footer.size,255)
fa = np.clip(np.arange(footer.height)/110,0,1)
fm = Image.fromarray(np.broadcast_to((fa*255).astype('uint8')[:,None],(footer.height,W)).copy())
img.paste(footer,(0,2380+DY),fm)
last = np.asarray(frame)[H0-1]
ext = np.empty((H-H0-DY,W,3),np.uint8)
for k in range(ext.shape[0]):
    s=round(k*200/750);ext[k]=last;ext[k,CX+s:]=last[CX:W-s];ext[k,CX:CX+s]=last[CX]
img.paste(Image.fromarray(ext),(0,H0+DY))
d=ImageDraw.Draw(img)
d.text((CX,650),'REMINDER PROMO WEEKEND',font=F('dmsans',48,700),fill=ROSE,anchor='mm')
d.text((CX,805),'Jangan Lupa',font=F('playfair-italic',130,500),fill=WINE,anchor='mm')
d.text((CX,1000),'Reservasi',font=F('playfair',250,700),fill=WINE,anchor='mm')
d.text((CX,1180),'buat besok ya!',font=F('playfair-italic',104,500),fill=WINE,anchor='mm')
d.text((CX,1280),'MINGGU, 13 DESEMBER 2026',font=F('dmsans',54,700),fill=WINE,anchor='mm')
d.text((CX,2470),'Untuk dapatkan promo',font=F('dmsans',60,500),fill=BLUSH,anchor='mm')
d.text((CX,2610),'Harus Reservasi',font=F('playfair',145,700),fill=CARD,anchor='mm')
d.line((180,2730,1980,2730),fill=GL,width=4)
d.text((CX,2820),'Sudah reservasi: promo berlaku',font=F('dmsans',64,700),fill=CARD,anchor='mm')
# Keep the walk-in condition readable above the lifted ribbon.
d.text((CX,2910),'Tanpa reservasi hanya diskon 15%',font=F('dmsans',66,700),fill=GL,anchor='mm')
d.text((CX,2990),'dengan ketentuan dari admin',font=F('dmsans',44,500),fill=CARD,anchor='mm')
img.save(sys.argv[1] if len(sys.argv)>1 else DIR+'story.png',optimize=True)
