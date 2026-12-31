"""Video karesinden kapak katmanlari. python3 kare_kisi.py <ham.mp4> <maske kl.> <kare> <olcek> <odak x> <odak y> <hedef y> <cikti kl.> -> arka.png (duvar yukari uzatilmis), kisi.png (saydam)"""
import cv2,sys,numpy as np
H,M,j,s,x,y,Y,O=sys.argv[1],sys.argv[2],int(sys.argv[3]),*map(float,sys.argv[4:8]),sys.argv[8]
c=cv2.VideoCapture(H)
for _ in range(j+1):g=c.read()[1]
A=np.float32([[s,0,540-x*s],[0,s,Y-y*s]]);f=lambda a,b:cv2.warpAffine(a,A,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=b)
G=f(g,cv2.BORDER_REPLICATE);v=255*(G/255.)**.92;v=v.mean(2,keepdims=True)*-.08+v*1.08;v=(v+(v-cv2.GaussianBlur(v,(0,0),1.8))*.4).clip(0,255).astype('u1')
m=f(cv2.GaussianBlur(cv2.imread(f'{M}/{j:04d}.png',0),(3,3),0),cv2.BORDER_CONSTANT)
cv2.imwrite(O+'/arka.png',v);cv2.imwrite(O+'/kisi.png',np.dstack([v,m]))
