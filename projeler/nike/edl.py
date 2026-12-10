import numpy as np, json
db=np.load('db.npy'); SP=db>-46
# [src_a, src_b, gap_before_override]
SEG=[(1.30,12.95,None),(15.75,28.85,None),(54.40,56.30,None),(57.62,61.05,None),(62.28,66.75,None),
     (73.16,80.22,None),(84.70,88.15,.35),(96.15,103.15,.30),(104.40,108.98,None),(113.25,115.92,.30),
     (115.55,117.00,0),(130.40,137.50,None),(146.75,163.05,.35),('CTA',),(182.72,186.10,1.0)]
def snap(t): return round(t*30)/30
def speech(a,b):
    i0,i1=int(a*100),int(b*100); s=SP[i0:i1]
    # merge gaps<0.12
    reg=[];i=0
    while i<len(s):
        if s[i]:
            j=i
            while j<len(s) and s[j]: j+=1
            if reg and (i-reg[-1][1])<12: reg[-1][1]=j
            else: reg.append([i,j])
            i=j
        else: i+=1
    return [((i0+x)/100,(i0+y)/100) for x,y in reg if y-x>10]
keep=[]; marks={}
for k,sg in enumerate(SEG):
    if sg[0]=='CTA': marks['cta_src_idx']=len(keep); continue
    a,b,gap=sg; r=speech(a,b)
    pieces=[]; cur=a
    for (s0,s1),(n0,n1) in zip(r,r[1:]):
        if n0-s1>0.40: pieces.append((cur,s1+0.14)); cur=n0-0.14
    pieces.append((cur,b))
    for j,(x,y) in enumerate(pieces): keep.append([snap(x),snap(y),k,(gap if j==0 else None)])
# build timeline
out=[];T=0
for x,y,k,gap in keep:
    out.append(dict(a=x,b=y,seg=k,t0=round(T,4))); T+=y-x
json.dump(out,open('edl.json','w'),indent=0)
print('total',round(T,2),'pieces',len(out))
for o in out: print(o)
