"""Tek kişilik acı dürüm kapağı: videonun son karesi (başparmak) + alevli 'ACI DÜRÜM' (1080x1920).
Kullanım: python3 kapak_alev.py <kare.png> <cikti_klasoru>
Kare: ffmpeg -ss 151.3 -i ham.mp4 -frames:v 1 kare.png"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

FOTO, OUT = sys.argv[1], sys.argv[2].rstrip('/')
W, H = 1080, 1920
BLACK = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
rng = np.random.default_rng(11)

# ---- fotoğraf: temizle, büyüt, netleştir ----
im = cv2.imread(FOTO)
im = cv2.fastNlMeansDenoisingColored(im, None, 4, 4, 7, 21)
s = max(H / im.shape[0], W / im.shape[1])
im = cv2.resize(im, (round(im.shape[1] * s), round(im.shape[0] * s)), interpolation=cv2.INTER_LANCZOS4)
x0 = (im.shape[1] - W) // 2; y0 = (im.shape[0] - H) // 2
im = im[y0:y0 + H, x0:x0 + W]
bl = cv2.GaussianBlur(im, (0, 0), 2.2)
im = cv2.addWeighted(im, 1.7, bl, -0.7, 0)
hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] *= 1.12
im = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)
img = cv2.cvtColor(im, cv2.COLOR_BGR2RGB).astype(np.float32) / 255

# alt kısmı ve VS çevresini hafif karart (alev öne çıksın)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
kar = np.clip((yy - 1000) / 600, 0, 1) * 0.5
img *= (1 - np.clip(kar, 0, 0.7))[..., None]

# ---- yardımcılar ----
def yazi_maskesi(metin, boy, cy, kalin=0, egim=0):
    f = ImageFont.truetype(BLACK, boy)
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
    b = d.textbbox((0, 0), metin, font=f, stroke_width=kalin)
    x = (W - (b[2] - b[0])) // 2 - b[0]; y = cy - (b[3] - b[1]) // 2 - b[1]
    d.text((x, y), metin, font=f, fill=255, stroke_width=kalin, stroke_fill=255)
    a = np.asarray(m, np.float32) / 255
    if egim:
        M = np.float32([[1, -egim, egim * cy], [0, 1, 0]]); a = cv2.warpAffine(a, M, (W, H))
    return a

def gurultu(gx, gy, okt=3):
    n = np.zeros((H, W), np.float32); amp = 1
    for o in range(okt):
        g = rng.random((gy * 2 ** o + 2, gx * 2 ** o + 2)).astype(np.float32)
        n += amp * cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC); amp *= 0.5
    n -= n.min(); return n / n.max()

PALET = np.array([[0, 0, 0], [0.45, 0.02, 0], [0.85, 0.12, 0], [1, 0.45, 0.02], [1, 0.75, 0.15], [1, 0.95, 0.6], [1, 1, 0.92]], np.float32)
def renklendir(v):
    v = np.clip(v, 0, 1) * (len(PALET) - 1); i = np.floor(v).astype(int); i = np.minimum(i, len(PALET) - 2); t = (v - i)[..., None]
    return PALET[i] * (1 - t) + PALET[i + 1] * t

def alev(maske, yukseklik, siddet=1.0):
    """Harf maskesinin üstünden yükselen alev dilleri: ısı haritası (0-1)."""
    kaynak = cv2.dilate(maske, np.ones((5, 5), np.uint8))
    serit = gurultu(26, 3, 3)                           # dikey uzun alev dilleri
    oynak = (gurultu(10, 14, 2) - 0.5) * 34              # yatay kıvrılma
    T = kaynak.copy(); K = 48
    for k in range(1, K + 1):
        dy = int(k * yukseklik / K)
        kay = np.zeros_like(kaynak); kay[:H - dy] = kaynak[dy:]
        T = np.maximum(T, kay * (1 - k / K) ** 1.25)
    mx = (xx + oynak).astype(np.float32); my = yy.astype(np.float32)
    T = cv2.remap(T, mx, my, cv2.INTER_LINEAR)
    T = T * (0.25 + 1.1 * serit) * siddet
    T = cv2.GaussianBlur(T, (0, 0), 2.5)
    return np.clip(T, 0, 1.2)

def ekle_alev(img, T, isik=1.0):
    renk = renklendir(T ** 0.9)
    a = np.clip(T * 1.7, 0, 1)[..., None]
    img = img * (1 - a) + renk * a
    parilti = cv2.GaussianBlur(renk * a, (0, 0), 22) * 0.9 * isik       # turuncu hale
    return 1 - (1 - img) * (1 - np.clip(parilti, 0, 1))                  # screen karışım

def ekle_metin(img, maske, kontur):
    # kontur: koyu kırmızı-siyah kenar + gölge
    golge = cv2.GaussianBlur(np.roll(np.roll(kontur, 10, 0), 6, 1), (0, 0), 7)[..., None] * 0.8
    img = img * (1 - golge)
    img = img * (1 - kontur[..., None]) + np.array([0.22, 0.02, 0.0]) * kontur[..., None]
    # dolgu: üstte beyaz-sarı, ortada turuncu, altta kırmızı (yanan metal gibi)
    ys = np.where(maske.sum(1) > 0)[0]; y0, y1 = ys.min(), ys.max()
    t = np.clip((yy - y0) / max(1, y1 - y0), 0, 1)[..., None]
    grad = np.where(t < 0.5, np.array([1, 0.97, 0.7]) * (1 - t * 2) + np.array([1, 0.62, 0.05]) * t * 2,
                    np.array([1, 0.62, 0.05]) * (2 - t * 2) + np.array([0.86, 0.1, 0.0]) * (t * 2 - 1))
    # üst kenara parlak kabartma
    kabart = np.clip(maske - np.roll(maske, 6, 0), 0, 1)[..., None] * 0.5
    dolgu = np.clip(grad + kabart, 0, 1)
    m = maske[..., None]
    return img * (1 - m) + dolgu * m

def kivilcim(img, merkezler, n):
    k = np.zeros((H, W, 3), np.float32)
    for _ in range(n):
        cx, cy, gx, gy = merkezler[rng.integers(len(merkezler))]
        x = int(cx + rng.normal(0, gx)); y = int(cy - abs(rng.normal(0, gy)))
        r = rng.uniform(1.5, 4.5)
        cv2.circle(k, (x, y), int(r), (1, rng.uniform(.5, .9), .15), -1, cv2.LINE_AA)
    parla = cv2.GaussianBlur(k, (0, 0), 5) * 2.2 + k
    return 1 - (1 - img) * (1 - np.clip(parla, 0, 1))

# ---- ACI DÜRÜM (göğüs hizasında, yüz ve başparmak açıkta) ----
T_Y = 1230
t_m = yazi_maskesi('ACI DÜRÜM', 168, T_Y, egim=0.06)
t_k = yazi_maskesi('ACI DÜRÜM', 168, T_Y, kalin=14, egim=0.06)
img = ekle_alev(img, alev(t_k, 200, 1.0), 0.9)
img = ekle_metin(img, t_m, t_k)

# ---- alt satır: sade, okunaklı ----
k_m = yazi_maskesi('TEK BAŞINA!', 92, 1385)
k_k = yazi_maskesi('TEK BAŞINA!', 92, 1385, kalin=10)
img = img * (1 - k_k[..., None]) + np.array([0.12, 0.0, 0.0]) * k_k[..., None]
img = img * (1 - k_m[..., None]) + np.array([1, 0.86, 0.2]) * k_m[..., None]

img = kivilcim(img, [(540, T_Y - 110, 400, 130)], 120)

out = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
out.save(f'{OUT}/Aci_Durum_Tek_Kapak.jpg', quality=94)
for ad, h in [('4x5', 1350), ('3x4', 1440)]:
    y = (H - h) // 2; out.crop((0, y, W, y + h)).resize((W // 3, h // 3)).save(f'{OUT}/izgara_{ad}.jpg', quality=90)
print('tamam')
