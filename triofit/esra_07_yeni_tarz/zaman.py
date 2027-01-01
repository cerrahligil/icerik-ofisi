# (kayit bas, bit, sonrasinda birakilan sessizlik). gfx.html bu dosyadan uretilen zaman.js'i okur: python3 zaman.py
KEEP=[(1.65,4.9,.25),(5.65,6.6,.2),(6.87,9.8,.2),(10.3,11.9,.1),(12.1,12.95,.2),(13.53,19.25,.2),(20.05,23.05,.1),(23.25,24.7,.2),(25.08,25.7,.35),(26.42,27.85,.1),(27.95,28.7,.35),(29.75,32.3,.1),(32.54,33.65,.2)];ON=.08
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
SON=m(99);N=round((SON+2.7)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const KEEP={json.dumps(KEEP)},ON={ON};');print(SON,N,T)
