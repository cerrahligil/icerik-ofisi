"""Buharlı tren düdüğü + buhar fısıltısı sentezi (telifsiz, numpy ile üretilir).
Kullanım: python3 tren_sfx.py <cikti_klasoru>  ->  tren_duduk.wav, buhar.wav"""
import sys, wave, numpy as np
SR = 48000
rng = np.random.default_rng(7)

def yaz(ad, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.89
    s = (np.column_stack([x, x]) * 32767).astype(np.int16)
    with wave.open(f'{sys.argv[1]}/{ad}', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes())

def bant_gurultu(n, f, q):
    # rezonans filtresi ile dar bantlı nefes sesi
    X = np.fft.rfft(rng.standard_normal(n)); fr = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / (1 + ((fr - f) / (f / q)) ** 2)
    return np.fft.irfft(X, n)

def toot(sure):
    n = int(SR * sure); t = np.arange(n) / SR
    env = np.minimum(1, t / 0.05) * np.minimum(1, (sure - t) / 0.25) ** 1.5
    out = np.zeros(n)
    for f0, a in [(370.0, 1.0), (466.2, 0.85), (554.4, 0.7)]:  # üç borulu düdük akoru
        glide = 1 - 0.07 * np.exp(-t / 0.09)                    # başta pes, hızla oturur
        vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t)
        ph = 2 * np.pi * np.cumsum(f0 * glide * vib) / SR
        ton = sum(np.sin(k * ph) / k ** 1.6 for k in range(1, 6))
        nefes = bant_gurultu(n, f0, 18); nefes /= np.abs(nefes).max()
        out += a * (ton * 0.8 + nefes * 0.35)
    hava = bant_gurultu(n, 2500, 1.2); hava /= np.abs(hava).max()
    return (out / 3 + hava * 0.08) * env

kisa, sessiz, uzun = toot(0.45), np.zeros(int(SR * 0.12)), toot(1.6)
x = np.concatenate([kisa, sessiz, uzun])
# hafif yankı (açık hava)
yank = np.zeros(len(x) + int(SR * 0.5)); yank[:len(x)] += x
for d, g in [(0.11, 0.25), (0.23, 0.12), (0.37, 0.06)]:
    i = int(SR * d); yank[i:i + len(x)] += x * g
yaz('tren_duduk.wav', yank)

# buhar fısıltısı (kulaktan duman çıkarken)
n = int(SR * 1.4); t = np.arange(n) / SR
b = bant_gurultu(n, 5000, 0.8) + 0.5 * bant_gurultu(n, 9000, 1.0)
b *= np.minimum(1, t / 0.04) * np.exp(-np.maximum(0, t - 0.5) / 0.35)
yaz('buhar.wav', b)
# boks zili (yarış başlangıcı): iki vuruş, uyumsuz kısmi sesler
def ding(sure):
    n = int(SR * sure); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * 1180 * r * t) * np.exp(-t / d)
               for r, a, d in [(1, 1, .9), (2.76, .5, .35), (5.4, .25, .15), (1.5, .3, .6)]) * np.minimum(1, t / .002)
z = np.zeros(int(SR * 1.6)); d = ding(1.3); z[:len(d)] += d; i = int(SR * .28); z[i:i + len(d)] += d[:len(z) - i] * .9
yaz('zil.wav', z)
print('tamam')
