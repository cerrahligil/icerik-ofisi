import json,numpy as np
g=np.array(json.load(open('gaze.json')),float)
def away_src(t):
    i=int(round(t*10)); i=min(max(i,0),len(g)-1); r=g[i]
    if r[6]>0.5: return 0   # blink
    sc=0
    if r[1]>2: sc=max(sc,(r[1]-2)/6)
    if r[4]>0.48: sc=max(sc,(r[4]-0.48)/0.2)
    if r[7]>0.45: sc=max(sc,(r[7]-0.45)/0.2)
    return min(sc,1)
E=json.load(open('edl.json')); W=json.load(open('words.json'))
rows=[]
for e in E:
    n=round((e['b']-e['a'])*10)
    for k in range(n):
        rows.append((e['t0']+k/10, e['a']+k/10, away_src(e['a']+k/10)))
# intervals in cut time with score>=0.5
iv=[];cur=None
for t,s,v in rows:
    if v>=0.5:
        if cur and t-cur[1]<=0.25: cur[1]=t+0.1; cur[2]=max(cur[2],v)
        else:
            cur=[t,t+0.1,v,s]; iv.append(cur)
for a,b,v,s in iv:
    ws=' '.join(w for x,y,w in W if y>a and x<b)
    print(f'cut {a:6.2f}-{b:6.2f} ({b-a:.1f}s) src {s:6.1f}  max {v:.2f}  | {ws}')
