"""Gün 4 v2 kesimi (elle): takılıp tekrarlanan 7 yer, bardak sesi ve masa gıcırtıları çıkarıldı.
Her parça: ham başlangıç, ham bitiş, sonrasındaki temiz sessizlik (sn). Aralar oda sesi değil, sessizliktir."""
import json, numpy as np, wave, subprocess
L=[(0.03,2.36,.10),(2.74,4.31,.22),(6.04,8.52,.12),(9.02,9.74,.12),(9.90,10.72,.34),(11.86,13.04,.24),(14.22,17.62,.20),(17.96,18.56,.05),(18.76,19.68,.20),
(20.10,21.45,.14),(21.65,23.64,.26),(25.80,26.92,.08),(26.97,29.38,.34),(29.70,30.80,.20),(31.27,31.82,.12),(32.01,34.26,.12),(34.45,35.66,.38),(36.63,37.88,.22),
(38.31,39.02,.10),(39.25,40.40,.32),(40.83,42.35,.16),(42.74,43.86,.12),(44.05,44.98,.38),(45.30,46.28,.22),(46.51,47.73,.08),(47.85,49.34,.26),(49.56,50.62,.24),
(52.08,55.74,.38),(56.28,56.80,.14),(57.00,57.80,.08),(57.90,59.99,.30),(60.34,60.68,.08),(60.76,61.93,.20),(62.15,63.25,.10),(63.40,64.67,.18),(64.97,65.75,.26),
(66.10,67.54,.30),(68.20,69.44,.14),(69.72,70.90,.14),(71.04,72.04,.38),(72.52,73.30,.12),(73.43,74.20,.42),(75.75,78.27,.08),(78.36,79.23,.06),(79.31,79.96,.48),(82.46,85.56,.22)]
r=subprocess.run(['ffmpeg','-v','error','-i','ses_temiz.wav','-f','s16le','-ac','1','-ar','48000','-'],capture_output=True).stdout
x=np.frombuffer(r,np.int16).astype(np.float32); x=x.copy()
# 12,3-13,4 sn: "hikâye"nin altındaki tiz gıcırtı (ölçülen dar tonlar) çentik filtreyle bastırılır
from scipy.signal import iirnotch, filtfilt
a0,b0=int(12.25*48000),int(13.10*48000); y=x[a0-9600:b0+9600].astype(float)
for fr in (2250,3539,4582,5461,6322,8801,9668,10184): bb,aa=iirnotch(fr,18,48000); y=filtfilt(bb,aa,y)
k=np.clip(np.minimum(np.arange(b0-a0),np.arange(b0-a0)[::-1])/960,0,1); x[a0:b0]=x[a0:b0]*(1-k)+y[9600:-9600]*k
out=[];E=[];T=0;f=int(.012*48000)
for a,b,g in L:
    n=round((b-a+g)*30); y=np.zeros(n*1600,np.float32); s=x[int(a*48000):int(b*48000)].copy(); s=s[:len(y)]
    s[:f]*=np.linspace(0,1,f); s[-2*f:]*=np.linspace(1,0,2*f); y[:len(s)]=s; out.append(y)
    E.append(dict(a=a,b=a+n/30,konus=b,t0=round(T,4))); T+=n/30
json.dump(E,open('edl.json','w')); print('toplam',round(T,2))
o=np.concatenate(out).astype(np.int16); w=wave.open('cut.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes(o.tobytes());w.close()
