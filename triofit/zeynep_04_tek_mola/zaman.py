# (kayit bas, bit, sonrasinda birakilan sessizlik). gfx.html bu dosyadan uretilen zaman.js'i okur: python3 zaman.py
KEEP=[(.12,2.08,.14),(2.38,4.04,.25),(4.6,6.72,.25),(7.26,8.78,.18),(9.08,10.5,.18),(10.88,12.36,.3),(13.26,16.58,.25),(17.0,18.46,.2),(18.8,21.34,.3),(21.94,23.86,.2),(24.2,26.78,.3),(27.5,29.62,.2),(29.94,32.66,.3),(33.4,35.96,.25),(36.52,37.86,.15)];ON=.06
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
SON=m(99);N=round((SON+2.3)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const KEEP={json.dumps(KEEP)},ON={ON};');print(SON,N,T)
