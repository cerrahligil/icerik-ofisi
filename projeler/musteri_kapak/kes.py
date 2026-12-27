"""Beyaz fonlu portreden şeffaf fonlu PNG. Yüz ve beden değiştirilmez. Kullanım: python3 kes.py foto.jpg cikti.png"""
import sys, cv2, numpy as np
im=cv2.imread(sys.argv[1]).astype(np.float32)
k=2; im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4).clip(0,255)
h,w=im.shape[:2]
yakin=(im.min(2)>236).astype(np.uint8)
n,l=cv2.connectedComponents(yakin,connectivity=4)
kenar=set(l[0])|set(l[:,0])|set(l[:,-1]); kenar.discard(0)
arka=np.isin(l,list(kenar)).astype(np.uint8)
on=1-arka
n,l,st,_=cv2.connectedComponentsWithStats(on); on=(l==1+st[1:,4].argmax()).astype(np.uint8)
ic=cv2.erode(on,np.ones((3,3),np.uint8),iterations=2)
a=cv2.GaussianBlur(ic.astype(np.float32),(0,0),1.3)
# kenardaki beyaz sızıntıyı içerideki en yakın renkle değiştir
derin=cv2.erode(on,np.ones((3,3),np.uint8),iterations=5)
_,lab=cv2.distanceTransformWithLabels(1-derin,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
ys,xs=np.where(derin==1); m=np.zeros((lab.max()+1,2),int); m[lab[ys,xs]]=np.c_[ys,xs]
yer=m[lab]; dolgu=im[yer[...,0],yer[...,1]]
renk=np.where(derin[...,None]==1,im,dolgu)
cv2.imwrite(sys.argv[2],np.dstack([renk,a*255]).round().astype(np.uint8))
