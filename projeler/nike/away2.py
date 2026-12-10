import json,numpy as np
exec(open('away.py').read().split("E=json.load")[0])
db=np.load('db.npy'); E=json.load(open('edl.json'))
rows=[]
for e in E:
    n=round((e['b']-e['a'])*30)
    for k in range(n):
        s=e['a']+k/30; rows.append((e['t0']+k/30,s,away_src(s),db[int(s*100)]>-46))
iv=[];cur=None
for t,s,v,sp in rows:
    if v>=0.5:
        if cur and t-cur[1]<=0.2: cur[1]=t+1/30; cur[2]+=sp
        else: cur=[t,t+1/30,int(sp),s]; iv.append(cur)
for a,b,nsp,s in iv: print(f'new {a:6.2f}-{b:6.2f} ({b-a:.2f}s) src {s:6.2f} speechframes {nsp}')
json.dump([[a,b] for a,b,n,s in iv if b-a>0.15],open('away_new.json','w'))
