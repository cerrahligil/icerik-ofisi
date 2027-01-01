# (kayit bas, bit, sonrasinda birakilan sessizlik). gfx.html bu dosyadan uretilen zaman.js'i okur: python3 zaman.py
KEEP=[(1.72,3.1,.14),(3.6,5.35,.3),(6.2,9.55,.2),(10.2,11.98,.14),(12.4,13.95,.14),(14.25,16.5,.35),(17.55,19.4,.12),(19.75,20.9,.25),(21.5,24.02,.1),(24.25,26.0,.3),(26.6,28.1,.1),(28.15,29.25,.4),(30.1,33.75,.15)];ON=.08
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
SON=m(99);N=round((SON+2.7)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const KEEP={json.dumps(KEEP)},ON={ON};');print(SON,N,T)
