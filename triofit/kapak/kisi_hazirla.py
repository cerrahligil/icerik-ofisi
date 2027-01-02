"""python3 kisi_hazirla.py <klasor>: kisi.png -> kisi_hd.png (buyutme + hafif netlik/isik), uc/beyin.png -> m/beyin.png (turuncu).
Yuz ve beden degistirilmez; kontrast fazla acilirsa kas ve ten koyulasiyor, bu ayarlar hafif tutulur."""
import sys,cv2,numpy as np
W=sys.argv[1]+'/';Z=2.05
i=cv2.imread(W+'kisi.png',-1);s=(round(i.shape[1]*Z),round(i.shape[0]*Z))
b=cv2.resize(i[...,:3],s,interpolation=cv2.INTER_LANCZOS4);a=cv2.resize(i[...,3],s,interpolation=cv2.INTER_CUBIC)
b=cv2.bilateralFilter(b,7,12,5).astype(np.float32)
L=cv2.cvtColor((b/255).clip(0,1),cv2.COLOR_BGR2LAB);l=L[...,0]
l=l+.5*(l-cv2.GaussianBlur(l,(0,0),2))+.05*(l-cv2.GaussianBlur(l,(0,0),40))
L[...,0]=((l/100).clip(0,1)**.92*100)
o=(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255).clip(0,255)
a=((cv2.GaussianBlur(a,(0,0),1.2).astype(np.float32)-70)*255/150).clip(0,255)
cv2.imwrite(W+'kisi_hd.png',np.dstack([o,a]).astype(np.uint8))
g=cv2.imread(W+'uc/beyin.png',-1);gr=cv2.cvtColor(g[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)
m=gr[g[...,3]>200];lo,hi=np.percentile(m,1),np.percentile(m,99);t=((gr-lo)/(hi-lo)).clip(0,1)[...,None]**.8
c=np.array([0,40,190.])*(1-t)+np.array([70,125,255.])*t
cv2.imwrite(W+'m/beyin.png',cv2.resize(np.dstack([c,g[...,3]]).astype(np.uint8),(600,600),interpolation=cv2.INTER_CUBIC))
