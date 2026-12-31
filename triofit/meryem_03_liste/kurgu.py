"""python3 kurgu.py <up.mp4 1080x1920> <maske kl.> <gfx kl.> <stok kl.> <ses.wav|-> <cikti.mp4|onizleme.png> [sn,sn/..]"""
import cv2,sys,os,subprocess,numpy as np
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak')]
from zaman import m,SON,N
from stok import Klip,kes
HAM,MK,GF,ST,SES,O=sys.argv[1:7];w,h=1080,1920;al=Klip(ST);c=cv2.VideoCapture(HAM);KV=[c.read()[1] for _ in range(226)]
E=lambda x:1-(1-min(1,max(0,x)))**3
def aff(g,s,sx,sy,dx,dy):return cv2.warpAffine(g,np.float32([[s,0,dx-sx*s],[0,s,dy-sy*s]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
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
KR=yv(40,1090,1040,1870,44);PN=yv(80,340,1000,830,40);KN=np.zeros((h,w,1),'f4');KN[1040:1100]=1
GL=np.ones((h,1,1),'f4');yy=np.arange(h)[:,None,None];GL*=1-.55*np.clip(1-yy/620,0,1)-.4*np.exp(-((yy-1280)/170.)**2)
def kare(i):
    t=i/30+.001;b,o=f'{GF}/b{i:04d}.png',f'{GF}/t{i:04d}.png'
    if t<m(7.42):
        j=i if t<1.72 else round((t-1.72+2.38)*30-.03);j=min(j,225)
        if m(3.66)<=t<m(5.88):   # bolunmus ekran, ustte servis goruntusu
            z=cv2.imread(b)[...,:3]*1.;u=t-m(3.66);k=kes(al('otobus',1+u),.66,.45,1.02+.02*u,920,490);q=E(u/.22);R=np.zeros((h,w,3));R[340:830,80:1000]=k;d=z[340:830,80:1000]
            top=cv2.imread(b);a=PN*q
            if not hasattr(kare,'zem'):kare.zem=cv2.imread(f'{GF}/b{round(m(4.3)*30):04d}.png')*1.
            fark=(np.abs(z-kare.zem).max(2,keepdims=True)>22)*1.;fark=cv2.GaussianBlur(fark.astype('f4'),(3,3),0)[...,None]*(np.arange(h)[:,None,None]>680)*(np.arange(w)[None,:,None]<560)*(t>m(4.6))
            z=z*(1-a)+(R*(1-fark)+z*fark)*a
            s=1.32+.012*u;p=E(u/.2);G=renk(aff(KV[j],s,545,555,540,1052));A=np.maximum(KR,aff(maske(j),s,545,555,540,1052)[...,None]/255.*KN);k=int((1-p)*880)
            if k:G,A=np.roll(G,k,0),np.roll(A,k,0);A[:k]=0
            return ust((z*(1-A)+G*A).astype('u1'),o)
        s0,a0,dy=(1.12,0,440) if t<1.72 else (1.5,1.72,410) if t<m(3.66) else (1.62,m(5.88),410);s=s0+.022*(t-a0);sx=530 if t<1.72 else 545;G=renk(aff(KV[j],s,sx,545,540,dy))
        if os.path.exists(b):q=E((t+.1 if t<1.72 else t-m(6.68))/.25);M=aff(maske(j),s,sx,545,540,dy)[...,None]/255.;kr=G*(1-.42*q*np.clip(1.6-yy/700,0,1));G=(ust(kr.astype('u1'),b)*(1-M)+G*M).astype('u1')
        y=np.ones((h,1,1),'f4')
        if t>1.72:y[1050:1430,0,0]=1-.3*np.sin(np.pi*np.arange(380)/380)
        return ust((G*y).astype('u1'),o)
    for a,b2,ad,bas,x,yk,z in((13.12,15.71,'sohbet',7,.3,.5,1.),(32.82,34.07,'salata',1,.5,.5,1.),(34.08,35.63,'canli',10,.68,.55,1.12),(35.64,37.4,'nefes',10,.56,.4,1.)):
        if m(a)<=t<(SON if a>35.6 else m(34.08) if a==32.82 else m(35.64) if a==34.08 else m(15.72)):
            u=t-m(a)
            if ad=='canli':   # yatay kart: hareketin tamami gorunsun
                g=al(ad,bas+u);z0=cv2.GaussianBlur(kes(g,x,yk,1.2,270,480),(0,0),12);z0=cv2.resize(z0,(w,h))*.4;q=E(u/.22);s=1000/g.shape[1]*(1+.02*u);C=cv2.resize(g,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);H=round(1000*g.shape[0]/g.shape[1]);y0,x0=(C.shape[0]-H)//2,(C.shape[1]-1000)//2;R=np.zeros((h,w,3));R[430:430+H,40:1040]=renk(C[y0:y0+H,x0:x0+1000],1.12);A=yv(40,430,1040,429+H,40);return ust((z0*(1-A*q)+R*A*q).clip(0,255).astype('u1'),o)
            return ust((renk(kes(al(ad,bas+u),x,yk,z+.035*u),1.12)*GL).clip(0,255).astype('u1'),o)
    return ust(ust(np.zeros((h,w,3),'u1'),b),o)
if SES=='kapak':
    j=36;s=1.12;G=renk(aff(KV[j],s,530,545,540,440));M=aff(maske(j),s,530,545,540,440)[...,None]/255.;kr=G*(1-.45*np.clip(1.6-yy/700,0,1));G=(ust(kr.astype('u1'),f'{GF}/kapak.png')*(1-M)+G*M).astype('u1')
    from stok import etiket,bas
    e=etiket(58,(30,14));bas(G,e,540-e.shape[1]//2,1560);cv2.imwrite(O,G);sys.exit()
if len(sys.argv)>7:cv2.imwrite(O,np.vstack([np.hstack([cv2.resize(kare(round(float(x)*30)),(378,672),interpolation=cv2.INTER_AREA) for x in r.split(',')]) for r in sys.argv[7].split('/')]));sys.exit()
P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',SES,'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',O],stdin=subprocess.PIPE)
for i in range(N):P.stdin.write(kare(i).tobytes())
P.stdin.close();P.wait();print('kare',N,N/30)
