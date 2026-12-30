# Bir atlanarak islenen kareleri (ADIM=2) optik akisla 30 kareye tamamlar, dumani ekler.
# python3 birlestir.py <cikti.mp4> <yukseklik> <klasor1> <kare1> <klasor2> <kare2>   |  cikti .jpg ise ilk/son kareler
# python3 birlestir.py doldur <klasor> <kare>  |  yalniz eksik ara kareleri klasore yazar (kurgu.py bunlari okur)
import sys,os,cv2,subprocess,numpy as np
DOL=sys.argv[1]=='doldur'
if not DOL:OUT,H=sys.argv[1],int(sys.argv[2]);W=H*9//16//2*2;SAH=[(sys.argv[3],int(sys.argv[4])),(sys.argv[5],int(sys.argv[6]))]
DU=[((540,1235,.42),(540,1235,.46)),((540,1165,.95),(540,1165,1.))]  # fincan agzi x,y ve olcek (1080x1920)
def duman(g,t,x0,y0,k):
    H_,W_=560,420;y,x=np.mgrid[0:H_,0:W_].astype(np.float32);u=1-y/H_;a=0
    for x1,f,s in((-88,0,1),(6,4.,.6),(96,2.1,.9)):
        c=W_/2+x1+u**1.1*(46*np.sin(5.2*u-4*t+f)+22*np.sin(10.5*u-6*t+f*2))
        a=a+s*np.exp(-((x-c)/(11+34*u))**2)*(.72+.28*np.sin(7*u-5*t+f*3))/(1+.5*u)
    a=cv2.GaussianBlur((a*np.clip(u*9,0,1)*np.clip((1-u)*1.25,0,1)**1.1).astype(np.float32),(0,0),4)*.8
    a=cv2.resize(a.clip(0,.8),None,fx=k,fy=k);h,w=a.shape;X,Y=int(x0-w/2),int(y0-h);b=g[Y:Y+h,X:X+w].astype(np.float32)
    g[Y:Y+h,X:X+w]=(b+(np.float32([246,250,255])-b)*a[...,None]).astype(np.uint8)
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
def oku(d,n):return cv2.imread(f'{d}/k_{n:04d}.png')
def ara(a,b,w=.5):
    ga,gb=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(a,b)];h,w=ga.shape;x,y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    f,r=dis.calc(ga,gb,None),dis.calc(gb,ga,None);w1,w2=[cv2.remap(q,x-e*z[...,0],y-e*z[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) for q,z,e in((a,f,w),(b,r,1-w))]
    return cv2.addWeighted(w1,1-w,w2,w,0)
def kare(s,i):
    d,n=SAH[s];k=i+1;g=oku(d,k)
    if g is None:g=ara(oku(d,k-1),oku(d,k+1))
    g=cv2.resize(g,(1080,1920),interpolation=cv2.INTER_CUBIC);v=i/n;duman(g,i/30+s*2.3,*[p+(q-p)*v for p,q in zip(*DU[s])]);return cv2.resize(g,(W,H),interpolation=cv2.INTER_AREA)
if DOL:
    d,n=sys.argv[2],int(sys.argv[3])
    V=sorted(int(q[2:6]) for q in os.listdir(d) if q[:2]=='k_')
    for a,b in zip(V,V[1:]):
        for k in range(a+1,b):cv2.imwrite(f'{d}/k_{k:04d}.png',ara(oku(d,a),oku(d,b),(k-a)/(b-a)))
else:
    if OUT.endswith('jpg'):cv2.imwrite(OUT,np.hstack([kare(s,i) for s,i in((0,0),(0,3),(1,0),(1,3))]));sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    for s,(d,n) in enumerate(SAH):
        for i in range(n):p.stdin.write(kare(s,i).tobytes())
    p.stdin.close();p.wait()
