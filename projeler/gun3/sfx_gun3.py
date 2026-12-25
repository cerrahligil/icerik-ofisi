import numpy as np, wave, json
exec(open('/home/user/icerik-ofisi/projeler/nike/sfx_nike2.py').read().split("SC=json.load")[0].split("exec(open('remap.py').read())")[1].replace("TOT=79.0","TOT=67.8"))
SC=json.load(open('scenes.json'))
for k in range(1,len(SC)):
    if SC[k][3]==SC[k-1][3] and SC[k][3]: continue
    put(whoosh(),SC[k][0]-.22,.16)
for a in [8.62,11.8,20.86,25.3,44.2,66.42]: put(pop(),a,.16)
for a in [14.12,14.26,14.40,15.46,17.76,22.2,24.6,26.8,41.28,41.6,42.24,45.8,46.42]: put(click(),a,.20); put(pop(500,1100),a+.02,.10)
for i in range(7): put(click(),51.6+i*.28,.14)
for i in range(7): put(click(),30.55+i*.16,.12)
for i in range(16): put(click(),3.0+i*.075,.05)
put(whoosh(.3),8.18,.22)
for a in [32.78,35.14]: put(whoosh(.5),a,.12)
put(whoosh(.55),37.8,.2); put(boom(),38.3,.42); put(ding(1320,1.0),38.3,.10)
for a in [1.42,6.8,10.14,49.02,59.42,62.56]: put(boom(),a,.40)
put(ding(1568,.9),42.94,.08); put(ding(),66.42,.13)
o=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())
