"""Ham videonun saniyeleri (konusma parcalari). python3 zaman.py -> zaman.js"""
SEG=[(.3,1.9),(2.05,3.8),(4.05,7.45),(7.55,9.4),(9.75,11.7),(12.0,13.4),(13.65,15.72),(15.8,17.75),(19.3,20.42),(20.68,22.5),(23.78,26.98),(27.28,29.05),(29.32,32.5),(33.12,34.98),(35.32,38.1),(38.7,40.28),(40.48,41.45)]
def m(s):
    o=0
    for a,b in SEG:
        if s<=b:return o+max(0,s-a)
        o+=b-a
    return o
def ham(t):
    for a,b in SEG:
        if t<b-a:return a+t
        t-=b-a
    return SEG[-1][1]-.03
SON=m(99);N=round((SON+2.7)*30);T=N/30
if __name__=='__main__':import json,os;open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'zaman.js'),'w').write(f'const SEG={json.dumps(SEG)};');print(SON,N,T)
