SEG=[(1.6,2.92),(3.2,4.04),(4.14,5.08),(5.16,7.42),(7.48,8.76),(8.82,9.66),(9.7,11.58)]   # ham sn; gfx.html ile ayni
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
SON=m(99);N=round((SON+2.6)*30);T=N/30
