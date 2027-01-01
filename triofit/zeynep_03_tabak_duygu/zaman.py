# (kayit bas, bit, sonrasinda birakilan sessizlik). gfx.html bu dosyadan uretilen zaman.js'i okur: python3 zaman.py
KEEP=[(.84,2.66,.14),(3.1,4.42,.24),(5.16,6.84,.08),(6.92,8.8,.2),(9.76,11.02,.24),(11.56,13.42,.2),(13.92,15.36,.25),(15.9,17.78,.12),(17.9,19.62,.25),(20.2,21.5,.18),(21.7,23.3,.25),(23.74,25.02,.25),(25.48,27.48,.2),(27.8,29.94,.3),(30.64,31.28,.2),(31.66,33.44,.1)];ON=.08
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
SON=m(99);N=round((SON+2.3)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const KEEP={json.dumps(KEEP)},ON={ON};');print(SON,N,T)
