"""python3 kurgu.py <ham.mp4> <maske kl.> <gfx kl.> <stok kl.> <kapak kl.: kisi_hd.png+fontlar> <ses.wav|-> <cikti.mp4|onizleme.png> [sn,sn/..]"""
import cv2,sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak')]
from zaman import m,ham,SON,N
from stok import Klip,kes
from kapanis import Kapanis,KISI
HAM,MK,GF,ST,KD,SES,O=sys.argv[1:8];w,h=1080,1920;al=Klip(ST);c=cv2.VideoCapture(HAM);KV=[]
while 1:
    ok_,g_=c.read()
    if not ok_:break
    KV.append(g_)
KISI['esra']['golge']='#000000';KP=Kapanis(GF,KD,'esra').L[0]   # sabit fotograf katmani; zemin ve yazilar gfx.html'de (videonun tarzi)
E=lambda x:1-(1-min(1,max(0,x)))**3
def aff(g,s,sx,sy,dx,dy):   # ust kenar: duvar deseni yukari uzatilir (basin kadrajda oldugu sahnelerde)
    return cv2.warpAffine(g,np.float32([[s,0,dx-sx*s],[0,s,dy-sy*s]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def maske(j):return cv2.GaussianBlur(cv2.imread(f'{MK}/{j:04d}.png',0),(3,3),0)
def ust(g,p):
    if not os.path.exists(p):return g
    o=cv2.imread(p,-1)
    if o.shape[2]==3:return o
    a=o[...,3:]/255.;return (g*(1-a)+o[...,:3]*a).astype('u1')
def renk(g,k=1.06):x=(255*(g/255.)**.92).astype('f4');y=x.mean(2,keepdims=True);x=y+(x-y)*k;return (x+(x-cv2.GaussianBlur(x,(0,0),1.8))*.4).clip(0,255).astype('u1')
def yv(x0,y0,x1,y1,r):
    M=np.zeros((h,w),'u1');cv2.rectangle(M,(x0+r,y0),(x1-r,y1),255,-1);cv2.rectangle(M,(x0,y0+r),(x1,y1-r),255,-1)
    for x,y in((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)):cv2.circle(M,(x,y),r,255,-1,cv2.LINE_AA)
    return M[...,None]/255.
KR=yv(40,1080,1040,1870,44);PN=yv(80,345,1000,875,40)
yy=np.arange(h)[:,None,None];GL=1-.35*np.clip(1-yy/620,0,1)-.4*np.exp(-((yy-1280)/170.)**2)
def yuz(t,s0,a,sy,gri=0,kis=.4):
    j=int(ham(t)*30+.01);s=s0+.03*(t-a);G=renk(aff(KV[j],s,520,265,540,sy))
    if gri:G=np.repeat(cv2.cvtColor(G,cv2.COLOR_BGR2GRAY)[...,None],3,2)
    M=aff(maske(j),s,520,265,540,sy);M[:max(0,int(sy-265*s))]=0;M=M[...,None]/255.;kr=G*(1-kis*np.clip(1.6-yy/700,0,1));i=round((t-.001)*30)
    G=ust(kr.astype('u1'),f'{GF}/b{i:04d}.png')*(1-M)+G*M;return (G*(1-.28*np.exp(-((yy-1240)/130.)**2))).astype('u1')
def kart(z,t,a):   # altta duz kart; ust kenari kaynagin ust kenari
    u=t-a;p=E(u/.22);s=1.08+.012*u;G=renk(aff(KV[int(ham(t)*30+.01)],s,520,0,540,1079));A=KR;k=int((1-p)*880)
    if k:G,A=np.roll(G,k,0),np.roll(A,k,0);A[:k]=0
    return (z*(1-A)+G*A).astype('u1')
def kare(i):
    t=i/30+.001;b,o=f'{GF}/b{i:04d}.png',f'{GF}/t{i:04d}.png'
    if t>=SON:
        u=t-SON;q=E((u-.05)/.4);z=1.04+.014*u;W=cv2.warpAffine(KP,np.float32([[z,0,540*(1-z)],[0,z,738-300*z+110*(1-q)]]),(w,h))*min(1,q*1.6);g=cv2.imread(b)[...,:3]*1.
        return ust((g*(1-W[...,3:]/255)+W[...,:3]).clip(0,255).astype('u1'),o)
    if t<m(2.92):return ust(yuz(t,1.3,0,770,1),o)
    if t<m(4.04):return ust(yuz(t,1.5,m(3.2),800),o)
    if m(7.48)<=t<m(8.82):u=t-m(7.48);return ust((renk(kes(al('salata',2+u),.5,.5,1+.04*u),1.12)*GL).clip(0,255).astype('u1'),o)
    if t>=m(11.0):return ust(yuz(t,1.5,m(11.0),800),o)
    z=cv2.imread(b)[...,:3]*1.
    if t<m(5.16):return ust(kart(z,t,m(4.14)),o)
    if m(6.74)<=t<m(7.48):return ust(kart(z,t,m(6.74)),o)
    if m(8.82)<=t<m(9.7):
        u=t-m(8.82);q=E(u/.22);R=np.zeros((h,w,3));R[345:875,80:1000]=renk(kes(al('canli',11+u),.55,.5,1+.03*u,920,530),1.12);A=PN*q;return ust(kart(z*(1-A)+R*A,t,m(8.82)),o)
    return ust(z.astype('u1'),o)
if len(sys.argv)>8:cv2.imwrite(O,np.vstack([np.hstack([cv2.resize(kare(round(float(x)*30)),(378,672),interpolation=cv2.INTER_AREA) for x in r.split(',')]) for r in sys.argv[8].split('/')]));sys.exit()
P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',SES,'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',O],stdin=subprocess.PIPE)
for i in range(N):P.stdin.write(kare(i).tobytes())
P.stdin.close();P.wait();print('kare',N,N/30)
