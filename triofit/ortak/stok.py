"""Stok goruntu kurgusu icin ortak parcalar: klip okuma, dikey kirpma, sade yazi, TrioFit24 etiketi, efektler."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
w,h=1080,1920;yum=lambda x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,float(x))));FT=lambda b,k='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{k}.otf',b)
class Klip:
    def __init__(s,kl):s.kl=kl;s.K={}
    def __call__(s,ad,t):
        if ad not in s.K:s.K[ad]=[cv2.VideoCapture(f'{s.kl}/{ad}.mp4'),-1,None]
        k=s.K[ad];f=max(0,int(t*k[0].get(cv2.CAP_PROP_FPS)+.01))
        if f<k[1] or f>k[1]+60:k[0].set(cv2.CAP_PROP_POS_FRAMES,f);k[1]=f-1
        while k[1]<f:
            ok,g=k[0].read()
            if not ok:break
            k[1]+=1;k[2]=g
        return k[2]
def kes(g,x,y,z=1.,W_=w,H_=h):   # x,y: odak (0-1), z: yakinlik
    H,B=g.shape[:2];s=max(W_/B,H_/H)*z;a,b=W_/s,H_/s;x0=min(max(x*B-a/2,0),B-a);y0=min(max(y*H-b/2,0),H-b);return cv2.warpAffine(g,np.float32([[s,0,-x0*s],[0,s,-y0*s]]),(W_,H_),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA)
class Yazi:   # Y=[([(kelime,kayit sn,vurgu)],bitis kayit sn)], m: kayit->video saniyesi
    def __init__(s,Y,m,son):s.Y=[(L,m(L[0][1]),m(b) if b<99 else son,[m(q[1]) for q in L]) for L,b in Y];s.H={}
    def __call__(s,t):
        for i,(L,a,b,z) in enumerate(s.Y):
            if a<=t<b:
                n=sum(q<=t for q in z)
                if(i,n) not in s.H:s.H[i,n]=s.ciz(L,n)
                return s.H[i,n]
    def ciz(s,L,n):
        f=FT(80);S=[];sat=[];gen=0
        for k,(x_,_,v) in enumerate(L):
            q=f.getlength(x_)
            if sat and gen+q+20>800:S.append((sat,gen));sat=[];gen=0
            x=gen+(20 if sat else 0);sat.append((x_,v,k,x));gen=x+q
        S.append((sat,gen));g=Image.new('RGBA',(w,260));l=Image.new('RGBA',(w,260));a,b=ImageDraw.Draw(l),ImageDraw.Draw(g)
        for r,(sat,gen) in enumerate(S):
            for x_,v,k,x in sat:
                if k<n:p=(540-gen/2+x,20+r*100);a.text((p[0],p[1]+5),x_,font=f,fill=(0,0,0,235),stroke_width=5,stroke_fill=(0,0,0,200));b.text(p,x_,font=f,fill=(255,217,122,255) if v else (255,255,255,255))
        return np.array(Image.alpha_composite(l.filter(ImageFilter.GaussianBlur(9)),g))
def bas(g,o,x,y,op=1):a=o[...,3:]/255.*op;H,B=o.shape[:2];r=g[y:y+H,x:x+B];r[:]=(r*(1-a)+o[...,2::-1]*a).astype('u1')
def etiket(b=42,p=(22,10)):
    f=FT(b);a,c=f.getlength('TrioFit'),f.getlength('24');g=Image.new('RGBA',(int(a+c+2*p[0]),int(b*1.2+2*p[1])));d=ImageDraw.Draw(g);d.rounded_rectangle((0,0,g.width-1,g.height-1),g.height//2,fill=(28,110,65,245));d.text((p[0],g.height/2),'TrioFit',font=f,fill='white',anchor='lm');d.text((p[0]+a,g.height/2),'24',font=f,fill=(255,210,31),anchor='lm');return np.array(g)
GR=np.ones((h,1,1),'f4');GR[1050:1700,0,0]=1-.34*np.sin(np.pi*np.arange(650)/650)   # yazi arkasina hafif golge
def kart(ad=None):   # son kart: fotografsiz, TrioFit24 (+ istege bagli isim)
    g=Image.new('RGB',(w,h),(20,86,50));d=ImageDraw.Draw(g);f=FT(168);a,b=f.getlength('TrioFit'),f.getlength('24');x=540-(a+b)/2;d.text((x,860),'TrioFit',font=f,fill='white',anchor='lm');d.text((x+a,860),'24',font=f,fill=(255,210,31),anchor='lm');d.rounded_rectangle((430,980,650,988),4,fill=(255,210,31));d.text((540,1060),'Spor · Beslenme · Zihin',font=FT(56,'Medium'),fill=(222,238,228),anchor='mm')
    if ad:d.text((540,1180),ad,font=FT(58),fill='white',anchor='mm')
    return np.array(g)[...,::-1].copy()
def kapak(g,L,cikti,et=1380):   # g: 1080x1920 kare, L: [(yazi, punto, y, renk)]
    g=g.astype('f4');y=np.arange(h)[:,None,None]/h;g*=1-.55*np.clip((y-.42)/.25,0,1);im=Image.fromarray(g.clip(0,255).astype('u1')[...,::-1]).convert('RGBA');gl=Image.new('RGBA',im.size);a=ImageDraw.Draw(gl)
    for t,b,Y,c in L:a.text((540,Y+6),t,font=FT(b),fill=(0,0,0,210),anchor='mm',stroke_width=4,stroke_fill=(0,0,0,160))
    im=Image.alpha_composite(im,gl.filter(ImageFilter.GaussianBlur(12)));d=ImageDraw.Draw(im)
    for t,b,Y,c in L:d.text((540,Y),t,font=FT(b),fill=c,anchor='mm')
    e=Image.fromarray(etiket(58,(30,14)));im.alpha_composite(e,(540-e.width//2,et));im.convert('RGB').save(cikti)
