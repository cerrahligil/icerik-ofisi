import json
exec(open('remap.py').read())
W=json.load(open('words_v1.json')); NW=[]
for s,e,w in W:
    a=M(s,'start'); b=M(e,'end')
    if b<=a: b=a+0.12
    NW.append([a,b,w])
json.dump(NW,open('words.json','w'),ensure_ascii=False)
S=json.load(open('scenes_v1.json'))
NS=[[M(a),M(b) if b<82.19 else TOT_N,m,n] for a,b,m,n in S]
NS[-1][1]=round(TOT_N,3)
# full-screen covers over look-away moments: [start,end,scene,fixed_old_t or None]
COV=[[10.60,11.20,'ortak',15.4],[21.05,22.74,'bagaj',None],[27.23,28.20,'satis',None],[40.67,41.23,'kart',42.92],[61.90,63.57,'kart',62.3]]
out=[]
for a,b,m,n in NS:
    segs=[[a,b,m,n,None]]
    for ca,cb,cn,ct in COV:
        nxt=[]
        for x in segs:
            if x[2]=='full' or cb<=x[0] or ca>=x[1]: nxt.append(x); continue
            if ca>x[0]: nxt.append([x[0],ca]+x[2:])
            nxt.append([max(ca,x[0]),min(cb,x[1]),'full',cn,ct])
            if cb<x[1]: nxt.append([cb,x[1]]+x[2:])
        segs=nxt
    out+=segs
out=[[round(a,3),round(b,3),m,n,ct] for a,b,m,n,ct in out if b-a>0.02]
mg=[]
for x in out:
    if mg and mg[-1][2:]==x[2:]: mg[-1][1]=x[1]
    else: mg.append(x)
for i in range(1,len(mg)): mg[i][0]=mg[i-1][1]
out=mg
json.dump([x[:4] for x in out],open('scenes.json','w'))
json.dump(out,open('scenes_full.json','w'))
for x in out: print(x)
# slide frame tasks
tasks=[]
for a,b,m,n,ct in out:
    if m=='face': continue
    for i in range(round(a*30),round(b*30)):
        t=i/30; to=ct if ct is not None else INV(t)
        if ct is not None and n=='satis': to=INV(t)
        tasks.append([i,n,round(to,3),m=='full'])
json.dump(tasks,open('tasks.json','w'))
print('tasks',len(tasks),'TOT',TOT_N)
print('punch',[M(p) for p in [6.88,12.41,20.16,34.52,41.10,49.04,56.28,63.79,69.28]])
