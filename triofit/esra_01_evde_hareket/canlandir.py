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
# dans: kolun omuzdan uzak kismi dondurulur; omuz ve koltuk alti her karede egriyle yeniden cizilir
KOL=np.array([[664,515],[720,508],[765,650],[772,700],[800,770],[930,775],[930,850],[765,832],[700,790],[648,692],[664,680]],np.int32)
GOV=np.array([[640,300],[1000,300],[1000,840],[634,840],[632,722],[645,712],[653,690],[653,600],[660,540],[660,340]],np.int32)
def maske(p,b):
    k=np.zeros((H,Wd),np.uint8); cv2.fillPoly(k,[p],255); return cv2.GaussianBlur(k,(0,0),b)/255. if b else k/255.
KZ=np.array(np.median(im[560:640,560:600].reshape(-1,3),0),np.float32); CZ=np.array([38,34,34],np.float32); PV=np.array([645.,425.])
arm=a*maske(KOL,1.2)*np.clip((Y-515)/60,0,1); gov=a*(1-maske(GOV,.8)); D=16
_c,_l,_s,_=cv2.connectedComponentsWithStats((gov>30).astype(np.uint8)); gov=np.where(cv2.dilate((_l==1+np.argmax(_s[1:,4])).astype(np.uint8),np.ones((5,5)))>0,gov,0)
W2=1320; Y2,X2=np.mgrid[0:H,0:W2].astype(np.float32)  # genis tuval: acilan el kesilmesin
im,arm,gov=[cv2.copyMakeBorder(v,0,0,0,W2-Wd,cv2.BORDER_CONSTANT) for v in (im,arm,gov)]
kat=lambda m:np.dstack([im.astype(np.float32)*(m[...,None]/255.),m.astype(np.float32)])
ust=lambda alt,on:alt*(1-on[...,3:]/255.)+on
def boya(m,c): return np.dstack([c*(m[...,None]/255.),m]).astype(np.float32)
def bez(p0,p1,p2,p3,n=60):
    t=np.linspace(0,1,n)[:,None]; return (1-t)**3*p0+3*t*(1-t)**2*p1+3*t*t*(1-t)*p2+t**3*p3
def ciz(yol,dolu,kal=2):
    m=np.zeros((H,W2),np.uint8); q=np.round(np.asarray(yol)*16).astype(np.int32)
    if dolu: cv2.fillPoly(m,[q],255,cv2.LINE_AA,4)
    else: cv2.polylines(m,[q],False,255,kal,cv2.LINE_AA,4)
    return m.astype(np.float32)
def dans(i):
    f=i/D*2*np.pi; sw,bo=np.sin(f),abs(np.sin(f)); ang=59+33*np.sin(f); r=np.deg2rad(ang)
    M=cv2.getRotationMatrix2D(tuple(PV),ang,1); dn=lambda x,y:M@np.array([x,y,1.])
    kol=cv2.warpAffine(kat(arm),M,(W2,H),flags=cv2.INTER_LINEAR)
    A=np.array([636.,356.]); B=dn(733,580); yon=np.array([np.sin(r),np.cos(r)]); L=np.linalg.norm(B-A)
    u1=bez(A,A+np.array([.97,.22])*L*.42,B-yon*L*.36,B)
    E,F=dn(652,694),np.array([651.,650.]); G=dn(662,590); al=np.vstack([bez(E,dn(654,665),dn(661,625),G,25),bez(G,dn(663,520),np.array([659.,515.]),F)[1:]])
    dol=np.vstack([u1,[dn(700,600)],[dn(690,680)],al,[[600,650],[600,380]]])
    p=ust(kat(gov),boya(ciz(dol,1),KZ)); p=ust(p,kol)
    p=ust(p,boya(cv2.GaussianBlur(ciz(al[8:-4]+np.array([-3,-5]),0,9),(0,0),3)*.35,np.array([190,205,215],np.float32)))
    p=ust(p,boya(ciz(u1,0),CZ)); p=ust(p,boya(ciz(al,0),CZ))
    m=p[...,3].clip(0,255).astype(np.uint8); p=ust(boya(cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))),(3,3),0).astype(np.float32),CZ),p)
    up=np.clip((1560-Y2)/1460,0,1); hip=np.exp(-((Y2-820)/300)**2)
    dx=70*sw*up**1.3-46*sw*hip; dy=34*(1-bo)*(1-sm((Y2-800)/650))
    p=cv2.remap(p,(X2-dx).astype(np.float32),(Y2-dy).astype(np.float32),cv2.INTER_LINEAR,borderValue=0); yaz(f'dans_{i}',p,.56,235,420)
jobs+=[ex.submit(dans,i) for i in range(D)]
for j in jobs: j.result()
