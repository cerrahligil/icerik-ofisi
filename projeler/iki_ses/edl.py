import numpy as np, json
db=np.load('db.npy'); SP=db>-44
# (src_a, src_b, lead, tail)
SEG=[(0.0,13.96,.05,.10),(14.30,17.60,.06,.06),(19.45,21.32,.04,.06),(24.20,25.42,.04,.10),
     (35.40,58.95,.06,.10),(59.02,88.72,.05,.45)]
MAXGAP=.26; KEEP_A=.08; KEEP_B=.10
def snap(t): return round(t*30)/30
def speech(a,b):
    i0,i1=int(a*100),int(b*100); s=SP[i0:i1]; reg=[];i=0
    while i<len(s):
        if s[i]:
            j=i
            while j<len(s) and s[j]: j+=1
            if reg and (i-reg[-1][1])<12: reg[-1][1]=j
            else: reg.append([i,j])
            i=j
        else: i+=1
    return [((i0+x)/100,(i0+y)/100) for x,y in reg if y-x>6]
keep=[]
for k,(a,b,lead,tail) in enumerate(SEG):
    r=speech(a,b); s0=max(a,r[0][0]-lead); pieces=[];cur=s0
    for (x0,x1),(n0,n1) in zip(r,r[1:]):
        if n0-x1>MAXGAP: pieces.append((cur,x1+KEEP_A)); cur=n0-KEEP_B
    pieces.append((cur,min(b,r[-1][1]+tail)))
    for x,y in pieces: keep.append([snap(x),snap(y),k])
out=[];T=0
for x,y,k in keep:
    if y-x<0.05: continue
    out.append(dict(a=x,b=y,seg=k,t0=round(T,4))); T+=y-x
json.dump(out,open('edl.json','w'),indent=0)
print('total',round(T,2),'pieces',len(out))
for e in out: print(e)
