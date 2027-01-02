"""Esra'nin videosunu ses kaydina eslestirir. python3 kurgu.py <calisma> <v30.mp4> <cikti.mp4> [onizleme saniyeleri]
Yalniz gercek goruntu + yazi (Ferhat: karakter olmasin). Logo silinmez (Ferhat)."""
import sys,json,subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
W,V,O=sys.argv[1:4]; D=json.load(open(W+'/ses.json')); KEEP=D['keep']; T=D['T']
def m(s):
    o=0
    for a,b,e in KEEP:
        if s<=b: return o+max(0,s-a)
        o+=b-a+e
    return o
# (ses zamani -> video zamani) noktalari, yakinlastirma
P=[([(1.55,4.0),(4.6,7.05)],1),([(5.1,7.05),(8.95,10.9)],1.14),([(8.95,10.9),(10.35,12.3)],1),
 ([(11.2,2.4),(14.0,3.85)],1.06),([(14.1,32.9),(15.75,34.55),(16.85,35.65),(17.3,35.8),(18.2,36.7)],1),
 ([(18.45,37.45),(19.55,38.5),(21.1,38.66),(21.5,38.95)],1.12),
 ([(22.2,14.9),(23.35,16.6)],1,[(0,16.6),(3.5,23.0)]),([(23.8,23.0),(24.85,23.6)],1.1),([(25.3,40.35),(26.4,42.1)],1,[(0,42.1),(2.6,45.3)]),
 ([(27.25,1.62),(28.85,2.38)],1),([(29.15,12.3),(32.65,14.85)],1.08),([(33.2,29.9),(35.65,32.1)],1),([(36.2,45.4),(39.85,47.75)],1)]
SEG=[]
for q in P:
    n=[(m(a),b) for a,b in q[0]]
    if len(q)>2: b0=n[-1][0]; n=n[:-1]+[(b0+a,b) for a,b in q[2]]
    SEG.append((n,q[1]))
def kaynak(t):
    i=max(k for k in range(len(SEG)) if t>=SEG[k][0][0][0]-1e-6); n,z=SEG[i]
    return float(np.interp(t,[a for a,_ in n],[b for _,b in n])),z+.02*(t-n[0][0])/3
c=cv2.VideoCapture(V); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
lut=np.clip((np.arange(256)/255.)**.86*262,0,255).astype(np.uint8)
def renk(f):
    x=cv2.LUT(f,lut).astype(np.float32); x*=np.array([1.05,.985,1.0],np.float32); return x.clip(0,255).astype(np.uint8)
# yazilar: tek satir, kelime kelime, vurgu sari kutu
Y=[([('Kahve',1.68,0),('makinesinin',2.14,1),('başında',2.7,0)],3.2),([('neyi',3.26,0),('bekliyorsun?',3.64,1)],4.6),([('Kahveyi.',5.2,1)],6.65),([('Peki',6.7,0),('o',6.96,0),('sırada',7.22,0)],7.55),([('makine',7.6,1),('çalışıyorken',7.98,0)],8.95),([('sen',9.0,0),('neden',9.24,0),('duruyorsun?',9.56,1)],10.4),
([('Ayaklarını',11.5,0),('omuz',12.52,1),('genişliğinde',12.82,1),('aç',13.48,0)],14.1),([('Arkanda',14.3,0),('sandalye',15.0,1),('varmış',15.8,0),('gibi',16.26,0)],16.45),([('otur',16.45,1)],17.2),([('ve',17.25,0),('kalk',17.45,1)],18.3),([('Sırtın',18.7,0),('düz',19.3,1)],19.95),([('Topukların',20.0,0),('yerde',20.5,1),('olsun',20.9,0)],21.6),
([('10',22.35,1),('tane',22.6,0),('yap',22.95,0)],23.36),([('Biraz',23.94,0),('dinlen',24.3,1)],24.9),([('10',25.43,1),('tane',25.68,0),('daha',25.93,1),('yap',26.1,0)],26.41),([('Bugün',27.4,0),('canın',27.68,0),('istemiyor',28.0,1),('mu?',28.45,0)],28.9),([('Kollarını',29.7,0),('yukarı',30.42,1),('uzat',30.78,1)],31.4),([('güzelce',31.6,0),('esne',32.1,1)],32.8),
([('İşte',33.4,0),('kahven',33.78,0),('hazır',34.12,1),('☕',34.4,0)],35.05),([('Sen',35.1,0),('de!',35.25,1)],35.7),([('Videoyu',36.3,0),('kaydet',36.75,1)],37.45),([('yarın',37.6,0),('sabah',38.0,0)],38.36),([('makinenin',38.38,1),('başında',38.9,0),('aç',39.34,0)],99)]
DURUM=[]
for ws,son in Y:
    for i in range(len(ws)): DURUM.append((m(ws[i][1]),(m(ws[i+1][1]) if i+1<len(ws) else m(son) if son<99 else T+1),ws,i+1))
def html(ws,n):
    ic=' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws)); return f'<div id=y><div id=i>{ic}</div></div>'
say={i:html(d[2],d[3]) for i,d in enumerate(DURUM)}
say['t']='<div id=t>Esra Gökçen</div>'
say['r1']='<div id=r><b>10</b> tekrar</div>'; say['r2']='<div id=r>2. set · <b>10</b> tekrar</div>'
say['m']='<div style="position:absolute;left:44px;top:1506px"><span style="display:inline-block;background:rgba(20,92,58,.92);color:#fff;font:800 50px Inter;padding:9px 30px;border-radius:40px;letter-spacing:.5px">TrioFit<b style="color:#ffd41e;font-weight:900">24</b></span></div>'  # marka: video boyunca
json.dump(say,open(W+'/yazi.json','w'))
open(W+'/yazi.js','w').write(r"""const {chromium}=require('playwright'),fs=require('fs');(async()=>{const W=process.argv[2],s=JSON.parse(fs.readFileSync(W+'/yazi.json')),b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(`<style>*{box-sizing:border-box}body{margin:0;background:transparent;font-family:Inter,'Noto Color Emoji';font-weight:800;color:#fff;width:1080px;height:1920px;position:relative;overflow:hidden}#y{position:absolute;top:212px;left:30px;right:30px;height:110px;display:flex;align-items:center;justify-content:center}#i{white-space:nowrap;font-size:74px;letter-spacing:-1.5px;text-shadow:0 4px 14px #000b,0 0 4px #0008}.v{background:#ffd21f;color:#111;text-shadow:none;border-radius:14px;padding:4px 16px;display:inline-block;line-height:1.1}#t{position:absolute;left:44px;top:1215px;background:#1c6e41;border-radius:30px;padding:10px 24px;font-size:32px}#r{position:absolute;left:44px;top:1130px;background:#111d;border-radius:22px;padding:16px 28px;font-size:46px}#r b{color:#ffd21f}</style><div id=k></div>`);
for(const k in s){await p.evaluate(h=>{document.getElementById('k').innerHTML=h;const i=document.getElementById('i');if(i){let z=74;while(i.offsetWidth>1000){z-=2;i.style.fontSize=z+'px'}}},s[k]);await p.screenshot({path:`${W}/y_${k}.png`,omitBackground:true})}await b.close()})()""")
subprocess.run(['node',W+'/yazi.js',W],check=True)
YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32); r=np.where(a[...,3].max(1)>0)[0]; y0,y1=(r[0],r[-1]+1) if len(r) else (0,1); YZ[k]=(y0,y1,a[y0:y1,:,:3],a[y0:y1,:,3:]/255.)
def bas(im,k,dy=0):
    y0,y1,c_,a=YZ[k]; y0+=dy; y1+=dy; im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
R=[('r1',m(23.35)+.05,m(23.35)+3.5),('r2',m(26.4)+.05,m(26.4)+2.6)]
# Giris (v4): Blender ile mutfakta ev tipi kahve makinesi. ../blender/kahve.py: SAHNE=4 KARE=69 -> <calisma>/kahve3b/g1, SAHNE=5 KARE=68 -> g2 (720 genislik, 16 ornek, HIZLI=1 ADIM=2; DOLUM=0,.5 ve .5,1; sonra birlestir.py doldur)
# (klasor, bas, bit, duman: ilk ve son karede fincan agzinin x,y'si ve olcek, 1080x1920 icinde)
KH=[('g1',0,2.3,((540,1235,.42),(540,1235,.46))),('g2',2.3,m(10.35 if KEEP[1][1]<7 else 6.62),((540,1165,.95),(540,1165,1.))),
 # kapanis: ayni kahve goruntuleri yeniden (yeni cizim yok), son cekim yavas
 ('g2',m(33.2),m(36.2),((540,1165,.95),(540,1165,1.))),('g1',m(36.2),99,((540,1235,.42),(540,1235,.46)))]
def duman(g,t,x0,y0,k):  # yukari kivrilarak cikan iki ince duman
    H_,W_=560,420; y,x=np.mgrid[0:H_,0:W_].astype(np.float32); u=1-y/H_; a=0
    for x1,f_,g_ in((-88,0,1),(6,4.,.6),(96,2.1,.9)):
        c_=W_/2+x1+u**1.1*(46*np.sin(5.2*u-4*t+f_)+22*np.sin(10.5*u-6*t+f_*2)); s_=11+34*u
        a=a+g_*np.exp(-((x-c_)/s_)**2)*(.72+.28*np.sin(7*u-5*t+f_*3))/(1+.5*u)
    a=cv2.GaussianBlur((a*np.clip(u*9,0,1)*np.clip((1-u)*1.25,0,1)**1.1).astype(np.float32),(0,0),4)*.8
    a=cv2.resize(a.clip(0,.8),None,fx=k,fy=k); h,w=a.shape; X,Y=int(x0-w/2),int(y0-h); b=g[Y:Y+h,X:X+w].astype(np.float32); g[Y:Y+h,X:X+w]=(b+(np.float32([246,250,255])-b)*a[...,None]).astype(np.uint8)
def oku3(d,k): return cv2.imread(f'{W}/kahve3b/{d}/k_{k:04d}.png')
def ara(a,b,w):  # iki kare arasi (yavas cekim)
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)  # is parcacigi basina ayri; ortak kullanilirsa coker
    ga,gb=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(a,b)]; h,l=ga.shape; x,y=np.meshgrid(np.arange(l,dtype=np.float32),np.arange(h,dtype=np.float32))
    p,q=[cv2.remap(u,x-e*z[...,0],y-e*z[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE) for u,z,e in((a,dis.calc(ga,gb,None),w),(b,dis.calc(gb,ga,None),1-w))]; return cv2.addWeighted(p,1-w,q,w,0)
# Kaydet dugmesi: kendi cizimimiz, "kaydet" denince basilir ve dolar
from PIL import Image,ImageDraw,ImageFont
def dugme(dolu):
    im=Image.new('RGBA',(1040,400)); d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,1020,380),110,fill=(18,18,18,235))
    p=[(150,90),(330,90),(330,310),(240,232),(150,310)]
    if dolu: d.polygon(p,fill=(255,212,30,255))
    d.line(p+[p[0],p[1]],fill=(255,212,30,255) if dolu else (255,255,255,255),width=22,joint='curve')
    d.text((400,200),'Kaydedildi' if dolu else 'Kaydet',font=ImageFont.truetype(YTF,98),fill=(255,255,255,255),anchor='lm'); return np.array(im).astype(np.float32)[...,[2,1,0,3]]
import glob as _g
YTF=[q for q in _g.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True)+_g.glob('/usr/share/fonts/**/*Bold*.otf',recursive=True) if 'Italic' not in q and 'Oblique' not in q]; YTF=([q for q in YTF if 'Inter' in q] or [q for q in YTF if 'LiberationSans-' in q] or [q for q in YTF if 'DejaVuSans-' in q] or YTF)[0]
DG=[dugme(0),dugme(1)]
def kaydet(g,t):
    a,b=m(36.3),m(36.85)
    if KEEP[-1][1]<36 or t<a: return
    u=min(1,(t-a)/.3); k=.5*(1+2.7*(u-1)**3+1.7*(u-1)**2)*(1-.13*np.exp(-((t-b)/.07)**2)); q=cv2.resize(DG[int(t>=b)],None,fx=max(k,.02),fy=max(k,.02),interpolation=cv2.INTER_AREA)
    h,w=q.shape[:2]; X,Y=540-w//2,1415-h//2; al=q[...,3:]/255*min(1,u*2); g[Y:Y+h,X:X+w]=(g[Y:Y+h,X:X+w]*(1-al)+q[...,:3]*al).astype(np.uint8)
def kahve(t):
    for d_,a_,b_,du in (KH[:2] if KEEP[-1][1]<33 else KH):
        if a_-1e-6<=t<b_-1e-6:
            n_=(t-a_)/(min(b_,T)-a_)*68 if a_>10 else min((t-a_)*30,68); k_=int(n_); g=oku3(d_,k_+1)
            if n_-k_>.05 and a_>10: g=ara(g,oku3(d_,min(k_+2,69)),n_-k_)
            g=cv2.resize(g,(1080,1920),interpolation=cv2.INTER_LANCZOS4); g=cv2.addWeighted(g,1.3,cv2.GaussianBlur(g,(0,0),1.6),-.3,0)
            if du: v_=(t-a_)/(min(b_,T)-a_); duman(g,t,*[p_+(q_-p_)*v_ for p_,q_ in zip(*du)])
            return (g*(1-.42*(1-yum((YY-300)/260)))).astype(np.uint8)  # yazi okunsun
# Esneme: Esra'nin videosunda bu hareket yok; mutfakta arkadan gorunen 3D karakter. ../blender/esneme.py: SAHNE=6 KARE=107 -> <calisma>/kahve3b/g3
KISA=KEEP[-1][1]<33  # kisa surum: esneme ile biter, g4-g6 kullanilmaz
EA,EB=m(29.15),(T+1 if KISA else m(33.2)); YY=np.arange(1920,dtype=np.float32)[:,None,None]
def yum(x): x=np.clip(x,0,1); return x*x*(3-2*x)
GOLGE=1-.5*(1-yum((YY-300)/260))  # yazi okunsun diye ustte koyuluk
def esne(t):
    if not EA<=t<EB: return None
    k=min(int(round((t-EA)*30))+1,107); g=cv2.resize(cv2.imread(f'{W}/kahve3b/g3/k_{k:04d}.png'),(1080,1920),interpolation=cv2.INTER_LANCZOS4)
    return (g*GOLGE).astype(np.uint8)
def kare(i):
    g=kare_(i); bas(g,'m'); return g
def kare_(i):
    t=i/30; g=kahve(t)
    if g is None: g=esne(t)
    if g is not None:
        kaydet(g,t)
        for j,d in enumerate(DURUM):
                if d[0]<=t<d[1] and not(KISA and d[2][0][1]>33): bas(g,j)
        return g
    s,z=kaynak(t); x=s*30; a=int(min(x,len(F)-1)); f=F[int(min(round(x),len(F)-1))]
    f=renk(f); k=1.5*z; M=np.float32([[k,0,540-360*k],[0,k,(330-220*k) if z>1.03 else 0]])
    g=cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); g=cv2.addWeighted(g,1.25,cv2.GaussianBlur(g,(0,0),1.6),-.25,0)
    for j,d in enumerate(DURUM):
        if d[0]<=t<d[1]: bas(g,j,1060 if m(27.25)<=t<m(28.85) else 0)  # kameraya yakinken yuzu kapatmasin
    for k_,a_,b_ in R:
        if a_<=t<b_: bas(g,k_)
    if t<m(14.0): bas(g,'t')
    return g
if len(sys.argv)>4:
    L=[float(q) for q in sys.argv[4].split(',')]; r=[cv2.resize(kare(int(t*30)),(270,480),interpolation=cv2.INTER_AREA) for t in L]; r+=[r[0]*0]*(-len(r)%10)
    cv2.imwrite(W+'/on.jpg',np.vstack([np.hstack(r[q:q+10]) for q in range(0,len(r),10)])); sys.exit()
n=round(T*30); ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',W+'/final.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE)
with ThreadPoolExecutor(4) as ex:
    for q in range(0,n,40):
        for g in ex.map(kare,range(q,min(n,q+40))): ff.stdin.write(g.tobytes())
ff.stdin.close(); ff.wait(); print('kare',n)
