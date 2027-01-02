"""python3 kurgu.py <gfx kl.> <stok kl.> <foto.jpg> - <onizleme.png> sn,sn/..   |   <gfx> <stok> <kisi> parca <cikti_onek> k n  (k. parca; sonra birlestir)"""
import cv2,sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak')]
from zaman import m,SON,N
from stok import Klip,kes
GF,ST,KI,MOD,O=sys.argv[1:6];w,h=1080,1920;al=Klip(ST);FO=cv2.imread(KI)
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
C=[(0,4.08,'yorgun',3.,.52,.5,1.),(8.22,12.64,'nefes',6.,.48,.5,1.),(16.95,19.95,'deniz',1.,.42,.5,1.),(29.63,33.03,'kosan',.5,.42,.5,1.)]
def kare(i):
    t=i/30+.001;b,o=f'{GF}/b{i:04d}.png',f'{GF}/t{i:04d}.png'
    if t>=SON:return ust(cv2.imread(b)[...,:3],o)
    for a,c,ad,s,x,y,z in C:
        A=0 if a==0 else m(a)
        if A<=t<(SON if c>90 else m(c)):
            u=t-A;g=renk(kes(al(ad,s+u*(.68 if ad=='kosan' else 1)),x,y,z+.03*u))
            if ad=='yorgun':g=g.mean(2,keepdims=True)*.88+g*.08;g=np.concatenate([np.repeat(g[:1],130,0),g[:-130]])   # gergin an: gri
            return ust((g*GL).clip(0,255).astype('u1'),o)
    z=cv2.imread(b)[...,:3]*1.
    if m(33.03)<=t<m(34.26):   # Zeynep Hanim: degistirilmemis foto, kendi zemini, sari halkali daire
        u=t-m(33.03);q=min(1,u/.4);q=1+2.2*(q-1)**3+1.2*(q-1)**2;r=max(1,int(262*q));s=.84+.012*u;cy=825
        R=cv2.warpAffine(FO,np.float32([[s,0,540-487*s],[0,s,cy-425*s]]),(w,h),flags=cv2.INTER_CUBIC);M=np.zeros((h,w),'u1');cv2.circle(M,(540,cy),r,255,-1,cv2.LINE_AA);H=cv2.GaussianBlur(M,(0,0),34)[...,None]/255.
        z=z+(np.array([31,210,255.])-z)*H*.28;M=M[...,None]/255.;z=(z*(1-M)+R*M).copy();cv2.circle(z,(540,cy),r,(31,210,255),14,cv2.LINE_AA)
    return ust(z.clip(0,255).astype('u1'),o)
if MOD=='-':cv2.imwrite(O,np.vstack([np.hstack([cv2.resize(kare(round(float(x)*30)),(324,576),interpolation=cv2.INTER_AREA) for x in r.split(',')]) for r in sys.argv[6].split('/')]));sys.exit()
k,n=int(sys.argv[6]),int(sys.argv[7]);P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-threads','2',f'{O}{k}.mp4'],stdin=subprocess.PIPE)
for i in range(N*k//n,N*(k+1)//n):P.stdin.write(kare(i).tobytes())
P.stdin.close();P.wait()
