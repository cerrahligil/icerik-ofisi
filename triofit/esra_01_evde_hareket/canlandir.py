"""Sabit çizim karelerinden hareketli karakter kareleri üretir. python3 canlandir.py <cizim_klasoru> <cikti_klasoru>
Girdi: mutfak1/koridor2/banyo2 .png ve _m.png (rembg isnet-anime maskesi)."""
import sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
C,O=sys.argv[1:3]; H,Wd=1920,1080
Y,X=np.mgrid[0:H,0:Wd].astype(np.float32)
sm=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1))
def yukle(n):
    im=cv2.imread(f'{C}/{n}.png'); m=cv2.imread(f'{C}/{n}_m.png',0)
    k=(m>110).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9)))
    c,l,s,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    f=cv2.bitwise_not(cv2.floodFill(cv2.copyMakeBorder(k*255,1,1,1,1,cv2.BORDER_CONSTANT),None,(0,0),255)[1])[1:-1,1:-1]
    a=np.where((m>110)&(k>0),255,np.minimum(m,k*255)).astype(np.uint8)
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3))),(3,3),0)
    return im,a
def arka(n,im,a,s,x0,y0):
    q=cv2.resize(im,(540,960)); mk=cv2.dilate(cv2.resize(a,(540,960)),np.ones((13,13)))
    b=cv2.resize(cv2.inpaint(q,(mk>20).astype(np.uint8)*255,5,cv2.INPAINT_TELEA),(Wd,H)); w=cv2.dilate(a,np.ones((21,21)))[...,None]/255.
    b=(b*w+im*(1-w)).astype(np.uint8); b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,wd=b.shape[:2]
    b=cv2.copyMakeBorder(b,max(0,y0),max(0,H-y0-h),x0,max(0,Wd-x0-wd),cv2.BORDER_REPLICATE)[:H,:Wd]
    cv2.imwrite(f'{O}/bg_{n}.jpg',b,[1,94])
def kas(im,a,el):
    g=np.zeros((H,Wd),np.uint8)
    for (cx,cy,rx,ry,an) in el: cv2.ellipse(g,(cx,cy),(rx,ry),an,0,360,255,-1)
    d=cv2.GaussianBlur(((im.max(2)<80)&(a>0)).astype(np.uint8)*255,(5,5),0)/255.
    m=(cv2.GaussianBlur(g,(0,0),24)/255.*d*.88)[...,None]
    return im*(1-m)+(np.array([35,130,255])*.82+im*.9)*m
def warp(im,a,dy,dx=0):
    mx,my=(X-dx).astype(np.float32),(Y-dy).astype(np.float32); p=np.dstack([im.astype(np.float32)*(a[...,None]/255.),a.astype(np.float32)])
    return cv2.remap(p,mx,my,cv2.INTER_LINEAR,borderValue=0)
def yaz(ad,p,s,x0,y0):
    M=np.float32([[s,0,x0],[0,s,y0]]); p=cv2.warpAffine(p,M,(Wd,H),flags=cv2.INTER_AREA); al=p[...,3:]; c=p[...,:3]/np.maximum(al/255.,1e-3)
    cv2.imwrite(f'{O}/{ad}.webp',np.dstack([c,al[...,0]]).clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
N=10; ex=ThreadPoolExecutor(4); jobs=[]
P={'mutfak1':(.60,432,413),'koridor2':(.80,108,325),'banyo2':(.66,367,388)}
im,a=yukle('mutfak1'); arka('mutfak1',im,a,*P['mutfak1']); gl=kas(im,a,[(400,1290,55,110,0),(560,1290,55,110,0)])
def mut(i):
    k=i/(N-1); d=62*k; lf=X<508+(Y-1470)*.05
    toe=np.where(lf,505,650); heel=np.where(lf,385,500); ramp=np.clip((toe-X)/(toe-heel),0,1)
    v=sm((Y-1430)/110); body=1-sm((X-655)/120)*sm((Y-420)/330)
    yaz(f'mutfak_{i}',warp(im*(1-k)+gl*k,a,-d*np.where(Y<1430,body,(1-v)+v*ramp)),*P['mutfak1'])
jobs+=[ex.submit(mut,i) for i in range(N)]
def yuk(n,ad,el,ust,alt,mik):
    i2,a2=yukle(n); arka(n,i2,a2,*P[n]); g2=kas(i2,a2,el)
    def f(i):
        k=i/(N-1); w=1-sm((Y-ust)/(alt-ust)); yaz(f'{ad}_{i}',warp(i2*(1-k)+g2*k,a2,-mik*(1-k)*w),*P[n])
    return [ex.submit(f,i) for i in range(N)]
jobs+=yuk('koridor2','koridor',[(690,985,105,48,0)],900,1230,75)
jobs+=yuk('banyo2','banyo',[(445,1048,58,38,40),(655,1022,62,36,35)],880,1360,80)
# dans: sag kolu omuzdan ayirip dondur
pol=np.array([[585,338],[650,352],[705,420],[770,600],[805,730],[925,790],[925,850],[765,840],[700,775],[655,752],[652,640],[646,520],[618,470],[596,400]],np.int32)
km=np.zeros((H,Wd),np.uint8); cv2.fillPoly(km,[pol],255); arm=cv2.bitwise_and(a,km); gov=cv2.bitwise_and(a,cv2.bitwise_not(cv2.erode(km,np.ones((5,5)))))
_c,_l,_s,_=cv2.connectedComponentsWithStats((gov>30).astype(np.uint8)); gov=np.where(_l==1+np.argmax(_s[1:,4]),gov,0).astype(np.uint8)
D=16
def dans(i):
    f=i/D*2*np.pi; sw,bo=np.sin(f),abs(np.sin(f)); ang=62+38*np.sin(f)
    M=cv2.getRotationMatrix2D((632,428),ang,1); q=np.dstack([im.astype(np.float32)*(arm[...,None]/255.),arm.astype(np.float32)]); kol=cv2.warpAffine(q,M,(Wd,H),flags=cv2.INTER_LINEAR)
    g=np.dstack([im.astype(np.float32)*(gov[...,None]/255.),gov.astype(np.float32)]); p=g*(1-kol[...,3:]/255.)+kol
    al=p[...,3].clip(0,255).astype(np.uint8); al=cv2.morphologyEx(al,cv2.MORPH_CLOSE,np.ones((5,5))); ot=cv2.GaussianBlur(cv2.dilate(al,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),(3,3),0).astype(np.float32)
    ot=np.dstack([ot*(40/255.),ot*(32/255.),ot*(30/255.),ot]); p=ot*(1-p[...,3:]/255.)+p
    up=np.clip((1560-Y)/1460,0,1); hip=np.exp(-((Y-820)/300)**2)
    dx=70*sw*up**1.3-46*sw*hip; dy=34*(1-bo)*(1-sm((Y-800)/650))
    p=cv2.remap(p,(X-dx).astype(np.float32),(Y-dy).astype(np.float32),cv2.INTER_LINEAR,borderValue=0); yaz(f'dans_{i}',p,.56,235,420)
jobs+=[ex.submit(dans,i) for i in range(D)]
for j in jobs: j.result()
