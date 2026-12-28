"""Kendi ürettiğimiz ek efektler (telifsiz: hiçbir kayıt kullanılmaz, hepsi hesapla üretilir).
Kullanım: from sfx_paket import PAKET; ses = PAKET['onay']()   (48 kHz mono, tepe 1.0)
Tek başına: python3 araclar/sfx_paket.py <klasor>  -> her efekt ayrı wav
"""
import sys, os, wave
import numpy as np
SR = 48000
def _r(s): return np.random.default_rng(s)
def _t(L): return np.arange(int(L*SR))/SR
def _bant(x, a, b):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)
    m = 1/(1+(a/np.maximum(f, 1))**6)/(1+(f/b)**6)
    return np.fft.irfft(X*np.sqrt(m), len(x))
def _bitir(x):
    x = x.copy(); k = min(len(x)//4, 240); x[-k:] *= np.linspace(1, 0, k); x[:24] *= np.linspace(0, 1, 24)
    return x/np.abs(x).max()
def _vurus(L, f, sonme, gurultu, seed, bant=(1500, 9000)):
    t = _t(L); return np.sin(2*np.pi*f*t)*np.exp(-t*sonme) + gurultu*_bant(_r(seed).standard_normal(len(t)), *bant)*np.exp(-t*sonme*1.6)
def _ekle(o, x, T, g=1.0):
    i = int(T*SR); n = min(len(x), len(o)-i); o[i:i+n] += g*x[:n]

def sayac(adet=12, ara=.085):
    "Rakam sayarken ya da şerit dolarken yumuşak tık dizisi"
    o = np.zeros(int((adet*ara+.12)*SR))
    for i in range(adet): _ekle(o, _vurus(.05, 1500+35*i, 150, .25, i), i*ara, .6+.4*i/adet)
    return _bitir(o)
def klavye(adet=7):
    "Yazı yazılırken yumuşak tuş sesi"
    r = _r(5); o = np.zeros(int((adet*.13+.2)*SR)); T = .01
    for i in range(adet):
        _ekle(o, _vurus(.07, 210+r.uniform(-25, 25), 75, 1.1, 20+i, (900, 5200)), T, r.uniform(.7, 1))
        _ekle(o, _vurus(.03, 900, 170, .7, 60+i, (1500, 6000)), T+.055, .22); T += r.uniform(.095, .15)
    return _bitir(o)
def kalem(L=.42):
    "Fosforlu kalem ya da üstünü çizme"
    t = _t(L); u = t/L; x = _bant(_r(8).standard_normal(len(t)), 1800, 7000)
    return _bitir(x*np.sin(np.pi*u)**.6*(.75+.25*np.sin(2*np.pi*23*t))*(.5+.5*u))
def disli():
    "Bir adım ileri: tok, mekanik tık"
    o = np.zeros(int(.2*SR)); _ekle(o, _vurus(.09, 420, 70, .8, 31, (1200, 6000)), 0, .7); _ekle(o, _vurus(.1, 260, 60, .9, 32, (900, 5000)), .062)
    return _bitir(o)
def onay():
    "Onay işareti: iki notalı kısa dokunuş"
    o = np.zeros(int(.5*SR))
    for T, f, g in ((0, 784, .75), (.085, 1175, 1)):
        t = _t(.4); _ekle(o, (np.sin(2*np.pi*f*t)+.18*np.sin(4*np.pi*f*t))*np.exp(-t*15)*np.minimum(1, t/.004), T, g)
    return _bitir(o)
def yukselis(L=1.1):
    "Önemli cümleden önce hafif yükselen hava"
    t = _t(L); u = t/L; w = _r(9).standard_normal(len(t)); o = np.zeros(len(t)); n = 10
    for i in range(n): o += _bant(w, 260*7**(i/n), 420*7**(i/n))*np.exp(-((u-(i+.7)/n)**2)/(2*.075**2))
    o = o/np.abs(o).max()+.22*np.sin(2*np.pi*np.cumsum(180+260*u**2)/SR)*u
    return _bitir(o*u**1.7*np.minimum(1, (1-u)/.06))
def derin(L=1.2):
    "Hikâyeye girişte alçak, sıcak uğultu"
    t = _t(L); u = t/L; f = 70+45*u
    x = np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(2.01*f)/SR)+.25*np.sin(2*np.pi*np.cumsum(3.02*f)/SR)
    return _bitir(x*np.sin(np.pi*u**1.3)**1.5)
def parilti(L=1.4):
    "Ampul yanması, fikir anı: cam parıltısı"
    o = np.zeros(int(L*SR))
    for i, f in enumerate((1568, 2093, 2637, 3136, 4186)):
        t = _t(L-.06*i); _ekle(o, (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*1.005*t))*np.exp(-t*(4+i))*np.minimum(1, t/.006), .06*i, 1/(1+.45*i))
    return _bitir(o)
def yumusak_vurus(L=.7):
    "Başlık yerine otururken yumuşak, tok vuruş"
    t = _t(L); x = np.sin(2*np.pi*np.cumsum(48+75*np.exp(-t*22))/SR)*np.exp(-t*7)
    x += .35*np.sin(2*np.pi*np.cumsum(96+150*np.exp(-t*22))/SR)*np.exp(-t*11) + .12*_bant(_r(4).standard_normal(len(t)), 200, 1800)*np.exp(-t*28)
    return _bitir(x)
PAKET = dict(sayac=sayac, klavye=klavye, kalem=kalem, disli=disli, onay=onay, yukselis=yukselis, derin=derin, parilti=parilti, yumusak_vurus=yumusak_vurus)
def yaz(p, x):
    w = wave.open(p, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32767).astype('<i2').tobytes()); w.close()
if __name__ == '__main__':
    k = sys.argv[1]; os.makedirs(k, exist_ok=True)
    for ad, f in PAKET.items(): yaz(f'{k}/{ad}.wav', f()*.7)
