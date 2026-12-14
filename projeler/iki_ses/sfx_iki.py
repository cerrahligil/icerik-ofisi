import numpy as np, wave, json
exec(open('/home/user/icerik-ofisi/projeler/nike/sfx_nike2.py').read().split("SC=json.load")[0].split("exec(open('remap.py').read())")[1].replace("TOT=79.0","TOT=67.5"))
SC=json.load(open('scenes.json'))
for k in range(1,len(SC)):
    if SC[k][3]==SC[k-1][3] and SC[k][3]: continue
    if not (SC[k][2]=="face" and SC[k-1][2]=="face"): put(whoosh(),SC[k][0]-.22,.18)
for a in [16.6,16.84,17.84,28.8,40.88,39.32,40.12,52.78]: put(pop(),a,.16)
for a in [1.98,2.52,7.0,10.9,20.36,20.68,24.5,21.66,32.84,34.76,41.58,43.92,45.64,50.15,50.65,51.15,59.26,61.02]: put(click(),a,.20); put(pop(500,1100),a+.02,.10)
put(boom(),28.04,.45); put(ding(1568,.9),34.76,.10); put(ding(1320,1.0),12.38,.08)
for a in [5.9,14.06,48.58,55.04]: put(boom(),a,.42)
put(ding(),61.75,.14)
o=(np.clip(out,-1,1)*32767).astype(np.int16)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(o.tobytes())
