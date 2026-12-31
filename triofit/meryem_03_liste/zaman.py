SEG=[(0,1.72),(2.38,7.42),(7.72,10.92),(13.12,15.64),(15.72,18.56),(30.6,33.86),(34.08,37.32)]   # ham sn; gfx.html ile ayni
def m(s):
    o=0
    for a,b in SEG:
        if s<=b:return o+max(0,s-a)
        o+=b-a
    return o
SON=m(99);N=round((SON+2.18)*30);T=N/30
