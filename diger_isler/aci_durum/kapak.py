"""Acı Dürüm VS kapak fotoğrafı (1080x1920) + ızgara önizlemeleri.
Kullanım: python3 kapak.py <klasor>
Kareler: ffmpeg -ss 75.2 (ve 78.5) -i Aci_Durum_VS.mp4 -frames:v 1 c_75.2.png"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
K = sys.argv[1].rstrip('/') + '/'   # c_75.2.png ve c_78.5.png burada
W, H = 1080, 1920
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'

def yarim(dosya, olcek, merkez, hedef_y):
    im = Image.open(K + dosya).convert('RGB')
    im = im.resize((int(im.width * olcek), int(im.height * olcek)), Image.LANCZOS)
    cx, cy = int(merkez[0] * olcek), int(merkez[1] * olcek)
    x0 = min(max(0, cx - W // 2), im.width - W); y0 = min(max(0, cy - hedef_y), im.height - H // 2)
    return im.crop((x0, y0, x0 + W, y0 + H // 2))

ust = yarim('c_75.2.png', 1.0, (486, 593), 430)
alt = yarim('c_78.5.png', 1.0, (594, 809), 450)
ust = ImageEnhance.Color(ust).enhance(1.05).filter(ImageFilter.UnsharpMask(3, 90, 2)); alt = ImageEnhance.Color(alt).enhance(1.08).filter(ImageFilter.UnsharpMask(3, 70, 2))
c = Image.new('RGB', (W, H)); c.paste(ust, (0, 0)); c.paste(alt, (0, H // 2))
d = ImageDraw.Draw(c)

# orta şerit
d.rectangle((0, H // 2 - 12, W, H // 2 + 12), fill='white')

def yazi(metin, boy, y, dolgu, cizgi, kutu=None, kalinlik=10):
    f = ImageFont.truetype(BLACK, boy)
    b = d.textbbox((0, 0), metin, font=f, stroke_width=kalinlik)
    w, h = b[2] - b[0], b[3] - b[1]; x = (W - w) // 2
    if kutu:
        pad = 26
        d.rounded_rectangle((x - pad, y - pad // 2, x + w + pad, y + h + pad // 2 + 6), radius=18, fill=kutu)
    # gölge
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.text((x + 8 - b[0], y + 10 - b[1]), metin, font=f, fill=(0, 0, 0, 160), stroke_width=kalinlik, stroke_fill=(0, 0, 0, 160))
    c.paste(Image.alpha_composite(c.convert('RGBA'), g.filter(ImageFilter.GaussianBlur(6))).convert('RGB'))
    d2 = ImageDraw.Draw(c)
    d2.text((x - b[0], y - b[1]), metin, font=f, fill=dolgu, stroke_width=kalinlik, stroke_fill=cizgi)
    return y + h

yazi('ACI DÜRÜM', 128, 655, 'white', (200, 20, 20), kalinlik=12)
yazi('VS', 260, H // 2 - 150, 'white', (212, 30, 30), kalinlik=18)
yazi('KİM DAYANACAK?', 70, 1060, (255, 214, 0), 'black', kalinlik=10)
c.save(K + 'Aci_Durum_VS_Kapak.jpg', quality=93)
# ızgara önizlemeleri: 4:5 ve 3:4 orta kesit
for ad, h in [('4x5', 1350), ('3x4', 1440)]:
    y = (H - h) // 2; c.crop((0, y, W, y + h)).resize((W // 3, h // 3)).save(K + f'izgara_{ad}.jpg', quality=90)
print('tamam')
