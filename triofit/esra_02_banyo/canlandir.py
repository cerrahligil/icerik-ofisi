"""Banyo bolumu: topuk kaldirma ve tek ayak kareleri. python3 canlandir.py <cizim_klasoru> <cikti_klasoru>
Ortak islevler 1. bolumden gelir (esra_01_evde_hareket/canlandir.py)."""
import os
kaynak=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../esra_01_evde_hareket/canlandir.py')).read()
exec(kaynak[:kaynak.index("N=10;")])
N=10; ex=ThreadPoolExecutor(4); jobs=[]; P=(.62,410,385)
im,a=yukle('lavabo1'); arka('lavabo1',im,a,*P); os.replace(f'{O}/bg_lavabo1.jpg',f'{O}/bg_genis.jpg'); arka('lavabo1',im,a,1,0,0)
gl=kas(im,a,[(440,1270,42,105,4),(505,1270,28,95,4)])
YP=np.array([[300,1100],[474,1100],[474,1478],[500,1494],[522,1525],[560,1545],[612,1572],[640,1640],[300,1640]],np.int32)
k=np.zeros((H,Wd),np.uint8); cv2.fillPoly(k,[YP],255); yakin=np.where(Y<1440,0,1)*(k/255.); a_y=(a*yakin).astype(np.uint8); a_u=(a*(1-np.where(Y<1472,0,1)*(k/255.))).astype(np.uint8)
tb=np.zeros((H,Wd,4),np.uint8); yol=np.array([[498,1500],[524,1531],[560,1550],[580,1556]],np.int32)  # uzak ayakkabinin gorunmeyen alt kenari
for kl,rn in ((62,(40,70,20)),(54,(238,240,242)),(30,(35,110,235))): cv2.polylines(tb,[yol],False,rn+(255,),kl,cv2.LINE_AA)
def lav(i):
    k=i/(N-1); d=64*k; src=im*(1-k)+gl*k; body=1-sm((X-600)/150)*sm((Y-600)/120)
    def kat_(al,pv,an):
        r=np.clip((pv-X)/(pv-an),0,1.35); v=sm((Y+d*.9-1440)/60); return warp(src,al,-d*np.where(Y<1300,body,(1-v)+v*r))
    t=np.clip((612-X)/107,0,1.35)*d; t=cv2.remap(tb.astype(np.float32),X,(Y+t).astype(np.float32),cv2.INTER_LINEAR,borderValue=0)*min(1,k*4)
    u,y=kat_(a_u,612,505),kat_(a_y,556,445); u=t*(1-u[...,3:]/255.)+u; p=u*(1-y[...,3:]/255.)+y
    yaz(f'lavabo_{i}',p,*P); yaz(f'yakin_{i}',p,1,0,0)
jobs+=[ex.submit(lav,i) for i in range(N)]
i2,a2=yukle('tekayak'); g2=kas(i2,a2,[(478,1290,48,100,2)])
def tek(i):
    k=i/(N-1); s=np.cos(np.pi*k); el=1-sm((X-600)/150)*sm((Y-600)/120)
    ayak=sm((520-X)/160)*sm((Y-960)/60)*(1-sm((Y-1190)/60))
    yaz(f'tek_{i}',warp(i2*(1-.45-.5*k)+g2*(.45+.5*k),a2,ayak*12*s,9*s*np.clip((1440-Y)/1250,0,1)*el),*P)
jobs+=[ex.submit(tek,i) for i in range(N)]
for j in jobs: j.result()
