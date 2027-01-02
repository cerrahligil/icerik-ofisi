"""python3 kurgu.py <gfx kl.> <stok kl.> <kapak kl.: kisi_hd.png+fontlar> - <onizleme.png> sn,sn/..   |   <gfx> <stok> <kisi> parca <cikti_onek> k n  (k. parca; sonra birlestir)"""
import cv2,sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak')]
from zaman import m,SON,N
from stok import Klip,kes
from kapanis import Kapanis,KISI
GF,ST,KI,MOD,O=sys.argv[1:6];w,h=1080,1920;al=Klip(ST);KISI['esra']['golge']='#000000';KP=Kapanis(GF,KI,'esra').L[0]   # sabit fotograf
E=lambda x:1-(1-min(1,max(0,x)))**3
def ust(g,p):
    if not os.path.exists(p):return g   # bos katman cizilmez
    o=cv2.imread(p,-1);a=o[...,3:]/255.;return (g*(1-a)+o[...,:3]*a).astype('u1') if o.shape[2]==4 else o
def renk(g,k=1.1):x=(255*(g/255.)**.95).astype('f4');y=x.mean(2,keepdims=True);return (y+(x-y)*k).clip(0,255)
def yv(x0,y0,x1,y1,r):
    M=np.zeros((h,w),'u1');cv2.rectangle(M,(x0+r,y0),(x1-r,y1),255,-1);cv2.rectangle(M,(x0,y0+r),(x1,y1-r),255,-1)
    for x,y in((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)):cv2.circle(M,(x,y),r,255,-1,cv2.LINE_AA)
    return M[...,None]/255.
yy=np.arange(h)[:,None,None];GL=1-.5*np.clip(1-yy/620,0,1)-.4*np.exp(-((yy-1290)/170.)**2);PN=yv(80,345,1000,985,44)
# tam ekran stok: (kayit bas, bit, klip, klip basi, x, y, yakinlik)
C=[(0,5.6,'salon',1.,.5,.5,1.),(5.6,7.18,'mutfak',1.,.4,.5,1.),(7.18,8.2,'evtur',9.6,.5,.5,1.),(8.2,10.24,'evtur',14.2,.55,.5,1.),(36.05,99,'fircasu',2.,.5,.5,1.)]
def kare(i):
    t=i/30+.001;b,o=f'{GF}/b{i:04d}.png',f'{GF}/t{i:04d}.png'
    if t>=SON:
        u=t-SON;q=E((u-.05)/.4);z=1.04+.014*u;W=cv2.warpAffine(KP,np.float32([[z,0,540*(1-z)],[0,z,738-300*z+110*(1-q)]]),(w,h))*min(1,q*1.6);g=cv2.imread(b)[...,:3]*1.
        return ust((g*(1-W[...,3:]/255)+W[...,:3]).clip(0,255).astype('u1'),o)
    for a,c,ad,s,x,y,z in C:
        A=0 if a==0 else m(a)
        if A<=t<(SON if c>90 else m(c)):
            u=t-A
            if ad in('salon','fircasu'):   # yatay kart
                f=al(ad,s+u);H_,W_=f.shape[:2];cw=int(H_*920/640);x0=int(np.clip(x*W_-cw/2,0,W_-cw));q=renk(cv2.resize(f[:,x0:x0+cw],(920,640),interpolation=cv2.INTER_AREA));z=cv2.imread(b)[...,:3]*1.;G=z.copy();G[345:985,80:1000]=q*1.12;z=z*(1-PN)+G*PN;return ust(z.clip(0,255).astype('u1'),o)
            if ad in('mutfak','evtur'):GK=.62   # figur one ciksin
            else:GK=.9
            g=GK*renk(kes(al(ad,s+u),x,y,z+.03*u))
            return ust(ust((g*GL).clip(0,255).astype('u1'),b),o)
    z=cv2.imread(b)[...,:3]*1.
    if m(22.48)<=t<m(28.74):   # tanitim: sabit fotograf
        u=t-m(22.48);q=E(u/.4);s=.98+.008*u;W=cv2.warpAffine(KP,np.float32([[s,0,540*(1-s)],[0,s,440-300*s+90*(1-q)]]),(w,h))*min(1,q*1.6);z=z*(1-W[...,3:]/255)+W[...,:3]
    return ust(z.clip(0,255).astype('u1'),o)
if MOD=='-':cv2.imwrite(O,np.vstack([np.hstack([cv2.resize(kare(round(float(x)*30)),(324,576),interpolation=cv2.INTER_AREA) for x in r.split(',')]) for r in sys.argv[6].split('/')]));sys.exit()
k,n=int(sys.argv[6]),int(sys.argv[7]);P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-threads','2',f'{O}{k}.mp4'],stdin=subprocess.PIPE)
for i in range(N*k//n,N*(k+1)//n):P.stdin.write(kare(i).tobytes())
P.stdin.close();P.wait()
