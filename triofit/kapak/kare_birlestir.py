"""Dusuk cozunurluklu videodan kapak fotografi: komsu kareleri hizalayip ortalar (sikistirma gurultusu azalir), buyutur, arka plani keser.
Yuz ve beden degistirilmez. python3 kare_birlestir.py <video> <kare no> <cikti.png> x0 y0 x1 y1 [buyutme]"""
import sys,cv2,numpy as np
from rembg import remove,new_session
V,N,O=sys.argv[1],int(sys.argv[2]),sys.argv[3];x0,y0,x1,y1=map(int,sys.argv[4:8]);Z=float(sys.argv[8]) if len(sys.argv)>8 else 3.
c=cv2.VideoCapture(V);c.set(cv2.CAP_PROP_POS_FRAMES,N-1);F=[c.read()[1][y0:y1,x0:x1] for _ in range(3)]
B=[cv2.resize(f,None,fx=Z,fy=Z,interpolation=cv2.INTER_LANCZOS4) for f in F];g=[cv2.GaussianBlur(cv2.cvtColor(b,cv2.COLOR_BGR2GRAY),(0,0),2) for b in B]
h,w=g[0].shape;X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32));d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);T=B[1].astype(np.float32);S=T.copy();K=np.ones((h,w,1),np.float32)
for i in(0,2):
    f=d.calc(g[1],g[i],None);q=cv2.remap(B[i],X+f[...,0],Y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    k=np.exp(-(cv2.GaussianBlur(np.abs(q-T).mean(2),(0,0),3)/9)**2)[...,None];S+=q*k;K+=k
b=S/K;a=np.array(remove(F[1][...,::-1].copy(),session=new_session('isnet-general-use'),only_mask=True))
a=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC);a=((cv2.GaussianBlur(a,(0,0),Z*.55).astype(np.float32)-140)*255/100).clip(0,255)
L=cv2.cvtColor((b/255).clip(0,1),cv2.COLOR_BGR2LAB);l=L[...,0];l=l+.9*(l-cv2.GaussianBlur(l,(0,0),2.4))+.12*(l-cv2.GaussianBlur(l,(0,0),30));L[...,0]=(l/100).clip(0,1)**.74*100;L[...,1:]*=1.06
cv2.imwrite(O,np.dstack([(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255).clip(0,255),a]).astype(np.uint8))
