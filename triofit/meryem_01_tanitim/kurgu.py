"""python3 kurgu.py <ham.mp4> <maske kl.> <gfx kl.> <ses.wav|-> <cikti.mp4|onizleme.png> [sn,sn,..]"""
import cv2,sys,os,subprocess,numpy as np
HAM,MK,GF,SES,O=sys.argv[1:6];w,h,A=1080,1920,11/30;NV=339;N=NV+57;c=cv2.VideoCapture(HAM);KV=[]
while 1:
    ok,g=c.read()
    if not ok:break
    KV.append(g)
E=lambda x:1-(1-min(1,max(0,x)))**3
def aff(g,s,sx,sy,dx,dy,W=w,H=h):return cv2.warpAffine(g,np.float32([[s,0,dx-sx*s],[0,s,dy-sy*s]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def maske(i):m=np.zeros((h,w),'u1');m[:1080]=cv2.imread(f'{MK}/{i:04d}.png',0);return cv2.GaussianBlur(m,(3,3),0)
def ust(g,p):
    if not os.path.exists(p):return g
    o=cv2.imread(p,-1)
    if o.shape[2]==3:return o
    a=o[...,3:]/255.;return (g*(1-a)+o[...,:3]*a).astype('u1')
LUT=np.array([255*np.clip(x+.05*np.sin(2*np.pi*(x-.5))*.9+.012,0,1) for x in np.arange(256)/255.],'u1')   # hafif kontrast
def renk(g):x=cv2.LUT(g,LUT).astype('f4');y=x.mean(2,keepdims=True);return (y+(x-y)*1.06).clip(0,255).astype('u1')
KR=np.zeros((h,w),'u1');cv2.rectangle(KR,(84,1090),(996,1870),255,-1);cv2.rectangle(KR,(40,1134),(1040,1826),255,-1)
for x,y in((84,1134),(996,1134),(84,1826),(996,1826)):cv2.circle(KR,(x,y),44,255,-1,cv2.LINE_AA)
KR=KR[...,None]/255.;KN=np.zeros((h,w,1),'f4');KN[960:1100]=1
def kare(i):
    t=A+i/30+.001;b,o=f'{GF}/b{i:04d}.png',f'{GF}/t{i:04d}.png'
    if i>=NV:return ust(ust(np.zeros((h,w,3),'u1'),b),o)
    j=i+11;g=KV[j]
    if 1.5<=t<4.4 or 5.95<=t<7.74 or t>=10.08:   # bolunmus ekran; bas karttan tasar
        s=1.15+.012*(t%3);G=renk(aff(g,s,490,390,540,1090));m=aff(maske(j),s,490,390,540,1090)[...,None]/255.*KN;z=cv2.imread(b)*1.;a=np.maximum(KR,m);return ust((z*(1-a)+G*a).astype('u1'),o)
    s0,a0=(1.34,.37) if t<1.5 else (1.42,4.4) if t<5.6 else (1.62,5.6) if t<5.95 else (1.34,7.74) if t<9.1 else (1.34,7.74);s=s0+.022*(t-a0)
    dy=440 if s0<1.4 else 380;G=renk(aff(g,s,490,338,540,dy))
    if 5.6<=t<5.95:G=cv2.cvtColor(cv2.LUT(cv2.cvtColor(G,cv2.COLOR_BGR2GRAY),np.array([np.clip((x-128)*1.18+118,0,255) for x in range(256)],'u1')),cv2.COLOR_GRAY2BGR)
    if os.path.exists(b):q=E((t-(.4 if t<2 else 9.1))/.3);m=aff(maske(j),s,490,338,540,dy)[...,None]/255.;kr=G*(1-.38*q);G=(ust(kr.astype('u1'),b)*(1-m)+G*m).astype('u1')
    y=np.ones((h,1,1),'f4');y[1040:1420,0,0]=1-.3*np.sin(np.pi*np.arange(380)/380);return ust((G*y).astype('u1'),o)
if SES=='kapak':   # python3 kurgu.py ham mk gfx kapak kapak.png  (once: node gfx.js <gfx> kapak)
    j=344;s=1.42;G=renk(aff(KV[j],s,490,338,540,440));m=aff(maske(j),s,490,338,540,440)[...,None]/255.;G=(ust((G*.66).astype('u1'),f'{GF}/b0025.png')*(1-m)+G*m);y=np.arange(h)[:,None,None]/h;G=G*(1-.6*np.clip((y-.5)/.2,0,1));cv2.imwrite(O,ust(G.astype('u1'),f'{GF}/kapak.png'));sys.exit()
if O.endswith('.png') and len(sys.argv)>6:
    cv2.imwrite(O,np.vstack([np.hstack([cv2.resize(kare(round((float(x)-A)*30)),(432,768),interpolation=cv2.INTER_AREA) for x in r.split(',')]) for r in sys.argv[6].split('/')]));sys.exit()
P=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',SES,'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',O],stdin=subprocess.PIPE)
for i in range(N):P.stdin.write(kare(i).tobytes())
P.stdin.close();P.wait();print('kare',N,N/30)
