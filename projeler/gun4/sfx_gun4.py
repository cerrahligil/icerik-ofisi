# Gün 4 efektleri: Kallaway temel efektleri + araclar/sfx_paket.py (hepsi kendi üretimimiz)
import sys; sys.path.insert(0,'/home/user/icerik-ofisi/araclar'); sys.path.insert(0,'/home/user/icerik-ofisi/projeler/gun4')

import numpy as np, wave, json, sys
sys.path.insert(0,'.')
SR=48000; TOT=72.13; rng=np.random.default_rng(11)
out=np.zeros(int((TOT+1)*SR))
def put(x,T,g):
    i=max(0,int(T*SR)); out[i:i+len(x)]+=x[:len(out)-i]*g
def whoosh(L=.45):
    n=int(L*SR);x=rng.standard_normal(n);X=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/SR);o=np.zeros(n);seg=8
    for i in range(seg):
        c=300*(12**(i/seg));m=np.exp(-((np.log(f+1)-np.log(c))**2)/.5);y=np.fft.irfft(X*m,n)
        w=np.exp(-((np.arange(n)/n-(i+.5)/seg)**2)/(2*(.6/seg)**2));o+=y*w
    o*=np.sin(np.linspace(0,np.pi,n))**1.5;return o/np.abs(o).max()
def click():
    n=int(.04*SR);t=np.arange(n)/SR;x=np.sin(2*np.pi*2400*t)*np.exp(-t*220)+.5*rng.standard_normal(n)*np.exp(-t*500)
    return x/np.abs(x).max()
def pop(f0=650,f1=1400,L=.08):
    n=int(L*SR);t=np.arange(n)/SR;ph=2*np.pi*np.cumsum(f0+(f1-f0)*t/L)/SR;e=np.exp(-t*45);e[:150]*=np.linspace(0,1,150);return np.sin(ph)*e
def thump():
    n=int(.35*SR);t=np.arange(n)/SR;f=110*np.exp(-t*12)+45;x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*12);x[:80]*=np.linspace(0,1,80);return x
def ding(f0=1320,L=1.1):
    n=int(L*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*f0*t)+.4*np.sin(2*np.pi*f0*2.76*t)*np.exp(-t*6))*np.exp(-t*4)/1.4
def draw(L):  # soft pencil/line draw texture
    n=int(L*SR);x=rng.standard_normal(n);x=np.convolve(x,np.ones(3)/3,'same');x*=np.sin(np.linspace(0,np.pi,n))**.5;return x/np.abs(x).max()
def putm(x,T,g): put(x,M(T),g)
def boom():
    n=int(.6*SR);t=np.arange(n)/SR;f=110*np.exp(-t*10)+48
    ph=2*np.pi*np.cumsum(f)/SR; env=np.exp(-t*6.5)
    x=np.tanh(3.2*np.sin(ph))*env            # doygun alt ton: telefonda da duyulur
    x+=0.45*np.sin(2*ph)*np.exp(-t*12)
    hit=rng.standard_normal(n)*np.exp(-t*70); hit=np.convolve(hit,np.ones(10)/10,'same')
    x=x+0.5*hit/np.abs(hit).max(); x[:48]*=np.linspace(0,1,48); return x/np.abs(x).max()

from sfx_paket import PAKET as K
SC=json.load(open('scenes.json'))
for a,b,m,n in SC[1:]: put(whoosh(),a-.22,.11)
from harita import M  # aşağıdaki zamanlar v1 zamanı; putm yeni kesime çevirir
v=K['yumusak_vurus']()
for a in (.02,8.70,67.42): putm(v,a,.42)
for a in (5.7,6.56,7.3,24.5,25.32,34.2,34.5,43.75): putm(pop(),a,.12)
putm(K['derin'](),9.70,.34)
for i in range(5): putm(click(),13.4+i*.44,.09)
putm(K['parilti'](),16.62,.17)
putm(K['sayac'](12,(M(24.0)-M(21.3))/12),21.45,.15)
putm(thump(),30.85,.16)
putm(K['yukselis'](.8),35.6,.12)
for i in range(12): putm(click(),41.62+i*.19,.08)  # dişli/kalem efektleri masa gıcırtısına benzediği için çıkarıldı
putm(K['parilti'](),52.0,.15)
putm(thump(),58.72,.22); putm(thump(),60.52,.22)
for a in (61.5,62.55,63.6): putm(click(),a,.14)
putm(K['yukselis'](.9),65.1,.13); putm(v,66.0,.38)
putm(v,72.0,.36); putm(K['onay'](),72.05,.17)
putm(pop(),76.5,.13); putm(whoosh(.6),76.95,.13)
o=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes()); print('sfx tepe',abs(out).max())
