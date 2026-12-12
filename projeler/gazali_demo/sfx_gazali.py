import numpy as np, wave, json
exec(open('/home/user/icerik-ofisi/projeler/nike/sfx_nike2.py').read().split("SC=json.load")[0].split("exec(open('remap.py').read())")[1].replace("TOT=79.0","TOT=88.1"))
SC=json.load(open('scenes.json'))
for k in range(1,len(SC)):
    if not (SC[k][2]=='face' and SC[k-1][2]=='face'): put(whoosh(),SC[k][0]-.22,.18)
for a in [3.3,8.18,10.3,15.3,17.32,19.86,23.32,26.42,36.52,70.88,72.6,80.18,85.28]: put(pop(),a,.16)
for a in [54.7,61.48,83.7,84.46,67.6,6.6]: put(click(),a,.20); put(pop(500,1100),a+.02,.10)
put(boom(),4.42,.40); put(boom(),32.72,.40); put(boom(),47.82,.50)
for i in range(12): put(click(),44.0+i*0.35,.06)       # ışıklar sönüyor
for i in range(8): put(pop(900,1500,.05),77.5+i*0.18,.07)  # ışıklar yanıyor
put(ding(1568,.9),61.48,.10); put(ding(1320,1.0),79.2,.10); put(ding(),85.28,.14)
for a in [2.44,30.56,40.46,50.58,65.14,75.82]: put(boom(),a,.42)
o=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())
