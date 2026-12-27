import numpy as np, json
db=np.load('db.npy'); SP=db>-42
A,B=0.05,85.62           # PLAN cümlesi (86.1+) videoda yok: açıklama ve sabit yorumda
MAXGAP=.26; KA=.09; KB=.10
OZEL={11.9:.38,29.74:.34,40.87:.34,45.34:.34,80.51:.50}   # bilerek bırakılan nefesler (sonraki sözün başı: sn)
snap=lambda t: round(t*30)/30
r=[];i=int(A*100);e=int(B*100)
while i<e:
    if SP[i]:
        j=i
        while j<e and SP[j:j+12].any(): j+=1
        if j-i>6: r.append((i/100,j/100))
        i=j
    else: i+=1
p=[];cur=max(0,r[0][0]-.05)
for (a0,a1),(b0,b1) in zip(r,r[1:]):
    o=next((v for k,v in OZEL.items() if abs(k-b0)<.12),None)
    if o: p.append((cur,min(a1+o-KB,b0-KB))); cur=b0-KB
    elif b0-a1>MAXGAP: p.append((cur,a1+KA)); cur=b0-KB
p.append((cur,r[-1][1]+.10))
out=[];T=0
for x,y in p:
    x,y=snap(x),snap(y)
    if y-x<.05: continue
    out.append(dict(a=x,b=y,t0=round(T,4))); T+=y-x
json.dump(out,open('edl.json','w')); print('toplam',round(T,2),len(out))
