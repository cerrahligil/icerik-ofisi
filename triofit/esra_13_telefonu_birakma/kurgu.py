"""python3 kurgu.py <up.mp4: 1080x1920 dik> <maske kl.> <gfx kl.> <stok kl.> <kapak kl.: kisi_hd.png+fontlar> <ses.wav|-> <onizleme.png> sn,sn/..  |  ... parca <onek> k n"""
import cv2,sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak')]
from zaman import m,ham,SON,N
from stok import Klip,kes
from kapanis import Kapanis,KISI
HAM,MK,GF,ST,KD,SES,O=sys.argv[1:8];w,h=1080,1920;al=Klip(ST);c=cv2.VideoCapture(HAM);_o=[-1,None]
def KA(j):   # sirali okuma
    if j<_o[0] or j>_o[0]+40:c.set(1,j);_o[0]=j-1
    while _o[0]<j:
        ok_,g_=c.read();_o[0]+=1
        if ok_:_o[1]=g_
    return _o[1]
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
KR=yv(40,1090,1040,1870,44);PN=yv(80,345,1000,875,40);KN=np.zeros((h,w,1),'f4');KN[1020:1100]=1
yy=np.arange(h)[:,None,None];UST=1-.5*np.clip(1-yy/640,0,1)
def yuz(t,s0,a,sx,sy,dy):   # yakin cekim, kelime kisinin arkasinda
    j=int(ham(t)*30+.01);s=s0+.03*(t-a);G=renk(aff(KA(j),s,sx,sy,540,dy));M=aff(maske(j),s,sx,sy,540,dy)[...,None]/255.;kr=G*(1-.45*np.clip(1.6-yy/700,0,1));i=round((t-.001)*30)
    G=ust(kr.astype('u1'),f'{GF}/b{i:04d}.png')*(1-M)+G*M;return (G*(1-.3*np.exp(-((yy-1275)/130.)**2))).astype('u1')
def kart(z,t,a):   # altta kart, bas ust kenardan tasar
    u=t-a;p=E(u/.22);s=1.5+.012*u;j=int(ham(t)*30+.01);G=renk(aff(KA(j),s,475,590,540,1275));A=np.maximum(KR,aff(maske(j),s,475,590,540,1275)[...,None]/255.*KN);k=int((1-p)*880)
    if k:G,A=np.roll(G,k,0),np.roll(A,k,0);A[:k]=0
    return (z*(1-A)+G*A).astype('u1')
def kare(i):
    t=i/30+.001;b,o=f'{GF}/b{i:04d}.png',f'{GF}/t{i:04d}.png'
    if t>=SON:
        u=t-SON;q=E((u-.05)/.4);z=1.04+.014*u;W=cv2.warpAffine(KP,np.float32([[z,0,540*(1-z)],[0,z,738-300*z+110*(1-q)]]),(w,h))*min(1,q*1.6);g=cv2.imread(b)[...,:3]*1.
        return ust((g*(1-W[...,3:]/255)+W[...,:3]).clip(0,255).astype('u1'),o)
    if t<m(1.9):return ust(yuz(t,1.55,0,640,630,830),o)
    if t<m(13.65):   # hareket: butun beden gorunur
        u=t-m(2.05);s=1.03+.004*u;return ust((renk(aff(KA(int(ham(t)*30+.01)),s,540,960,540,985))*UST).astype('u1'),o)
    if m(33.12)<=t<m(35.32):return ust(yuz(t,1.55,m(33.12),470,590,830),o)
    z=cv2.imread(b)[...,:3]*1.
    if m(25.84)<=t<m(27.28):u=t-m(25.84);q=E(u/.22);R=np.zeros((h,w,3));R[345:875,80:1000]=renk(kes(al('canli',10+u),.55,.5,1+.03*u,920,530),1.12);A=PN*q;return ust((z*(1-A)+R*A).astype('u1'),o)
    for a,e in((29.32,33.12),(35.32,99)):
        if m(a)<=t<m(e):return ust(kart(z,t,m(a)),o)
    return ust(z.astype('u1'),o)
if SES=='parca':
    k,n=int(sys.argv[8]),int(sys.argv[9]);P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-threads','2',f'{O}{k}.mp4'],stdin=subprocess.PIPE)
    for i in range(N*k//n,N*(k+1)//n):P.stdin.write(kare(i).tobytes())
    P.stdin.close();P.wait();sys.exit()
cv2.imwrite(O,np.vstack([np.hstack([cv2.resize(kare(round(float(x)*30)),(324,576),interpolation=cv2.INTER_AREA) for x in r.split(',')]) for r in sys.argv[8].split('/')]))
