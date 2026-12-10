import numpy as np, json
exec(open('away.py').read().split("E=json.load")[0])
db=np.load('db.npy'); SP=db>-46
# (src_a, src_b, lead, tail) ; lead/tail = silence kept before first / after last speech
SEG=[(1.30,12.95,.06,.07),(15.75,28.85,.06,.08),(54.40,56.30,.06,.06),(57.62,61.05,0,.08),(62.28,66.75,.06,.08),
     (73.16,80.22,.06,.08),(84.70,87.85,.06,.06),(96.15,103.15,.06,.06),(104.40,108.98,.06,.08),(113.25,115.92,.06,.08),
     (115.95,117.00,.37,.08),(130.40,137.50,.06,.08),(146.75,162.45,.06,.62),(182.72,186.10,.08,.12)]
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
    return [((i0+x)/100,(i0+y)/100) for x,y in reg if y-x>10]
keep=[]
for k,(a,b,lead,tail) in enumerate(SEG):
    r=speech(a,b)
    if k==3: r[0]=(57.62,r[0][1])           # hard cut point before "bu parayla"
    s0=r[0][0]-lead if k!=3 else 57.62
    pieces=[];cur=s0
    for (x0,x1),(n0,n1) in zip(r,r[1:]):
        if n0-x1>MAXGAP: pieces.append((cur,x1+KEEP_A)); cur=n0-KEEP_B
    pieces.append((cur,r[-1][1]+tail))
    for x,y in pieces: keep.append([snap(x),snap(y),k])
out=[];T=0
for x,y,k in keep:
    out.append(dict(a=x,b=y,seg=k,t0=round(T,4))); T+=y-x
json.dump(out,open('edl.json','w'),indent=0)
print('total',round(T,2),'pieces',len(out))
