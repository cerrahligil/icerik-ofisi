"""python3 foto.py <foto.jpg> <maske1> <maske2> <kisi.png>: iki maskenin ortak alani + arkadaki kus/sandalye elle cikarilir; 2x buyutulur. Yuze dokunulmaz."""
import cv2,sys,numpy as np
g=cv2.imread(sys.argv[1]);a=np.minimum(cv2.imread(sys.argv[2],0),cv2.imread(sys.argv[3],0))
P=np.array([(599,300),(598,350),(593,385),(582,412),(573,433),(588,439),(640,441),(700,455),(800,455),(800,300)]);X=np.zeros_like(a);cv2.fillPoly(X,[P],255,cv2.LINE_AA);a=(a*(1-cv2.GaussianBlur(X,(3,3),0)/255.)).astype('u1')
n,L,st,_=cv2.connectedComponentsWithStats((a>40).astype('u1'));k=1+st[1:,4].argmax();a[cv2.dilate((L==k).astype('u1'),np.ones((5,5)))==0]=0
a=((cv2.GaussianBlur(a,(0,0),.8).astype('f4')-60)*255/160).clip(0,255)
b=cv2.resize(g,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).clip(0,255);cv2.imwrite(sys.argv[4],np.dstack([b,a.astype('u1')]))
