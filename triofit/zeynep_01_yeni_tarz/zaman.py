# (kayit bas, bit, sonrasinda birakilan sessizlik). gfx.html bu dosyadan uretilen zaman.js'i okur: python3 zaman.py
KEEP=[(.77,1.14,.16),(1.64,2.52,.14),(2.84,4.60,.2),(5.64,6.89,.14),(7.18,8.25,.2),(8.78,9.65,.25),(10.61,11.59,.12),(11.82,14.22,.22),(14.98,15.90,.14),(16.28,18.30,.25),(18.99,19.72,.12),(19.95,21.89,.25),(23.08,23.98,.16),(24.29,25.80,.2),(26.23,27.68,.14),(27.89,31.30,.25),(31.98,34.65,.18),(35.09,36.21,.22),(36.95,39.11,.16),(39.37,40.90,.25),(41.88,42.62,.18),(42.98,45.95,.1)];ON=.25
def m(s):
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
SON=m(99);N=round((SON+2.3)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const KEEP={json.dumps(KEEP)},ON={ON};');print(SON,N,T)
