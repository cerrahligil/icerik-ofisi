"""Hazir videoya konusan avatar ekler. python3 avatar.py <video> <avatar.png 3x kesilmis, seffaf> <ses 16k mono wav> - <onizleme.png> sn,sn | parca <onek> k n
Video icerigi yukari toplanir, altta sari halkali daire icinde avatar; agzi sesin yuksekligine gore acilir, arada goz kirpar."""
import cv2,sys,subprocess,wave,numpy as np
V,AV,WV,MOD,O=sys.argv[1:6];w,h=1080,1920;FPS=30
c=cv2.VideoCapture(V);KR=[]
while 1:
    ok,g=c.read()
    if not ok:break
    KR.append(g)
KR=np.stack(KR);N=len(KR);UST,ALT=66,686;S=1.63;Y0=205   # kaynak satirlari; olcek; yerlesim
ZM=KR[::6].min(0);ZM[686:745,8:145]=ZM[686:745,-145:-8][:,::-1];ZM=cv2.GaussianBlur(ZM,(0,0),14)            # icerigin altindaki bos zemin
M=np.float32([[S,0,(w-KR.shape[2]*S)/2],[0,S,Y0-UST*S]])
ZB=cv2.warpAffine(ZM,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('f4');ZB=cv2.GaussianBlur(ZB,(0,0),30)
mk=np.zeros(KR.shape[1:3],'f4');mk[UST+6:ALT-6,8:-8]=1;mk=cv2.GaussianBlur(mk,(0,0),4);mk=cv2.warpAffine(mk,M,(w,h))[...,None]
a=np.frombuffer(wave.open(WV).readframes(10**9),'i2')/32768.
a=np.concatenate([a,np.zeros(16000)]);env=np.array([np.sqrt((a[int(i*16000/FPS):int((i+1.6)*16000/FPS)]**2).mean()+1e-12) for i in range(N)]);env=np.clip(env/np.percentile(env,92),0,1);env=np.where(env<.13,0,env)
ag=np.zeros(N)
for i in range(N):ag[i]=env[i]*.75+(ag[i-1] if i else 0)*.25
ag*=.72+.28*np.sin(np.arange(N)*1.9)
Q=2.;I=cv2.imread(AV,-1);I=cv2.resize(I,None,fx=Q/3,fy=Q/3,interpolation=cv2.INTER_AREA).astype('f4');H_,W_=I.shape[:2];yy,xx=np.mgrid[0:H_,0:W_].astype('f4');X,Y=xx/Q,yy/Q
KIR=[1.9,4.6,7.7,10.4,13.3,16.2,19.4]
def goz(t):
    b=0
    for k in KIR:b=max(b,1-abs(t-k)/.11)
    return max(0,min(1,b*1.25))
def yuz(i):
    t=i/FPS;sy=Y.copy();b=goz(t);ic=None
    if b>0:
        for x0,y0,x1,y1,tu,ta in((256,211,313,224,20,15),(374,228,438,232,20,14)):
            u=(X-x0)/(x1-x0);v=np.clip(1-(2*u-1)**2,0,1);dg=y0+(y1-y0)*u;ust=dg-tu*v**.6;alt=dg+(ta+1.5)*v**.7;L=ust+3+(alt-ust-3)*b;A=14.;m=(u>0)&(u<1)&(Y>ust-A)&(Y<L)
            sy=np.where(m,ust-A+(Y-ust+A)*((A+3)/np.maximum(L-ust+A,1)),sy)
    g=ag[i]*17
    u=(X-292)/(382-292);v=np.sqrt(np.clip(1-(2*u-1)**2,0,1));yl=307+8.5*u+17*np.clip(1-(2*u-1)**2,0,1)-1
    gx=g*np.clip(v*1.15-.15,0,1);al=Y-yl-gx
    sy=np.where((al>=0)&(al<62)&(u>0)&(u<1),Y-gx*np.clip(1-al/62,0,1),sy)
    r=cv2.remap(I,xx,(sy*Q).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if g>1:
        d=np.minimum(Y-yl,yl+gx-Y);m=np.clip(d/1.1,0,1)*((u>0)&(u<1));k=np.clip((Y-yl)/np.maximum(gx,1),0,1)[...,None]
        ic=np.array([38,26,92],'f4')*(1-k)+np.array([88,84,186],'f4')*k          # agiz ici -> dil
        ds=(np.clip((min(5.5,g*.42)*v-(Y-yl))/1.,0,1)*(g>4))[...,None];ic=ic*(1-ds)+np.array([214,222,230],'f4')*ds
        r[...,:3]=r[...,:3]*(1-m[...,None])+ic*m[...,None]
    return r.clip(0,255)
R=186;CX,CY=540,1398;Yh,Xh=np.mgrid[0:h,0:w].astype('f4');UZ=np.sqrt((Xh-CX)**2+(Yh-CY)**2)
DZ=np.stack([30+30*np.clip(1-UZ/R,0,1),74+48*np.clip(1-UZ/R,0,1),22+22*np.clip(1-UZ/R,0,1)],-1)
IC=np.clip(R-4-UZ,0,1)[...,None];HL=(np.clip(6.5-abs(UZ-R),0,1))[...,None];SR=np.array([31,210,255],'f4')
import os
def etiket():   # TrioFit24 etiketi: kaynaktan alinir, keskin kalsin diye yeniden cizilir
    p='/tmp/none';f=os.environ.get('ETIKET');return cv2.imread(f,-1).astype('f4') if f else None
ET=etiket()
def kare(i):
    t=i/FPS;g=KR[i].astype('f4');f=cv2.warpAffine(np.clip(g,0,255).astype('u1'),M,(w,h),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE);f=cv2.addWeighted(f,1.35,cv2.GaussianBlur(f,(0,0),1.6),-.35,0).astype('f4')
    o=ZB*(1-mk)+f*mk
    e=ag[i];pr=min(1,.6+t/.35) if t<.14 else 1
    gl=np.exp(-np.maximum(0,UZ-R)/(26+34*e))*(UZ>R)*(.28+.35*e);o=o*(1-gl[...,None]*.55)+SR*gl[...,None]*.55
    o=o*(1-IC)+DZ*IC
    r=yuz(i);s=.735/Q*(1+.006*np.sin(t*1.7));ac=np.deg2rad(1.3*np.sin(t*1.25)+.5*np.sin(t*2.9));cs,sn=s*np.cos(ac),s*np.sin(ac);px,py=345*Q,420*Q   # omuzdan hafif sallanma
    tx,ty=CX,CY+118+1.5*np.sin(t*2.2)-2.5*e
    A=np.float32([[cs,-sn,tx-cs*px+sn*py],[sn,cs,ty-sn*px-cs*py]])
    al=cv2.warpAffine(r[...,3],A,(w,h),flags=cv2.INTER_AREA)[...,None]/255.;rg=cv2.warpAffine(r[...,:3],A,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    al=al*IC;o=o*(1-al)+rg*al;o=o*(1-HL)+SR*HL
    if ET is not None:q=ET[...,3:]/255.;o=o*(1-q)+ET[...,:3]*q
    return o.clip(0,255).astype('u1')
if MOD=='-':
    cv2.imwrite(O,np.hstack([cv2.resize(kare(min(N-1,int(float(x)*FPS))),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[6].split(',')]));z=kare(int(float(sys.argv[6].split(',')[0])*FPS));cv2.imwrite(O.replace('.png','_y.png'),np.hstack([kare(int(float(x)*FPS))[1190:1610,300:780] for x in sys.argv[6].split(',')]));sys.exit()
k,n=int(sys.argv[6]),int(sys.argv[7]);P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-threads','2',f'{O}{k}.mp4'],stdin=subprocess.PIPE)
for i in range(N*k//n,N*(k+1)//n):P.stdin.write(kare(i).tobytes())
P.stdin.close();P.wait()
