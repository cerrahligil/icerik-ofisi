# (kayit bas, bit, sonrasinda birakilan sessizlik). gfx.html bu dosyadan uretilen zaman.js'i okur: python3 zaman.py
KEEP=[(.9,3.06,.15),(3.24,4.72,.2),(4.94,6.32,.3),(6.88,8.0,.06),(8.08,9.56,.25),(9.82,11.02,.1),(11.08,13.26,.35),(13.9,16.98,.35),(17.64,19.84,.06),(19.88,21.62,.3),(22.56,25.46,.35),(26.02,29.36,.35),(31.6,34.32,.3),(34.74,37.4,.25),(37.6,39.05,.3)];ON=.06
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
SON=m(99);N=round((SON+2.6)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const KEEP={json.dumps(KEEP)},ON={ON};');print(SON,N,T)
