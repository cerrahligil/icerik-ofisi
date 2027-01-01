# (kayit bas, bit, sonrasinda birakilan sessizlik). gfx.html bu dosyadan uretilen zaman.js'i okur: python3 zaman.py
KEEP=[(1.55,3.3,.12),(3.56,4.42,.25),(5.6,6.84,.14),(7.18,7.96,.14),(8.2,9.4,.25),(10.24,12.12,.1),(12.26,13.0,.12),(13.15,15.08,.3),(15.8,17.52,.2),(17.82,18.95,.25),(19.38,20.16,.2),(20.5,21.84,.3),(22.48,24.0,.15),(24.36,25.72,.12),(25.88,27.1,.1),(27.25,28.52,.25),(28.74,30.6,.12),(30.75,34.15,.25),(34.83,35.6,.25),(36.05,37.26,.2),(37.56,38.84,.2)];ON=.08
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
SON=m(99);N=round((SON+2.7)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const KEEP={json.dumps(KEEP)},ON={ON};');print(SON,N,T)
