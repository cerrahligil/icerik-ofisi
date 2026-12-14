import json,numpy as np
g=json.load(open('gaze.json')); W=json.load(open('words.json')); SC=json.load(open('scenes.json'))
def mode(t):
    for a,b,m,n in SC:
        if a<=t<b: return m
def score(r):
    if r[1] is None: return 1
    if r[6]>0.5: return 0
    s=0
    s=max(s,(r[7]-0.28)/0.15, (-r[2]-1)/4, (r[4]-0.40)/0.12, (-r[1]-5.5)/3)
    return float(np.clip(s,0,1))
iv=[];cur=None
for r in g:
    t=r[0]
    if mode(t)=='full': continue
    v=score(r)
    if v>=0.5:
        if cur and t-cur[1]<=0.25: cur[1]=t+0.1; cur[2]=max(cur[2],v)
        else: cur=[t,t+0.1,v]; iv.append(cur)
out=[]
for a,b,v in iv:
    ws=' '.join(w for x,y,w in W if y>a and x<b)
    print(f'{a:6.2f}-{b:6.2f} ({b-a:.1f}s) {mode(a)} max {v:.2f} | {ws}')
    out.append([round(a,2),round(b,2)])
json.dump(out,open('away.json','w'))
