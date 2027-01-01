# (kayit bas, bit, sonrasinda birakilan sessizlik). gfx.html bu dosyadan uretilen zaman.js'i okur: python3 zaman.py
KEEP=[(.55,3.46,.16),(4.08,4.7,.3),(5.34,7.38,.25),(8.22,10.96,.3),(12.64,16.03,.45),(16.95,19.04,.35),(19.95,24.92,.7),(25.9,28.94,1.1),(29.63,33.86,.25),(34.26,35.12,.2),(35.9,37.82,.1)];ON=.08
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
SON=m(99);N=round((SON+2.3)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const KEEP={json.dumps(KEEP)},ON={ON};');print(SON,N,T)
