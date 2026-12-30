"""5. gun: alarm calinca ayak bilekleri. Video yok; tamami 3D (../blender/yatak.py) + Esra'nin ses kaydi.
python3 kurgu.py <calisma> <kareler: saat,ayak,ayak2,otur klasorleri> <cikti.mp4> [onizleme saniyeleri]"""
import sys,json,glob,subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);W,R,O=sys.argv[1:4];D=json.load(open(W+'/ses.json'));KEEP=D['keep'];T=D['T'];ON=D['on']
def m(s):
    if s<0:return 0.
    o=ON
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
yum=lambda x:(lambda q:q*q*(3-2*q))(float(np.clip(x,0,1)))
def oku(d):
    f=sorted(glob.glob(f'{R}/{d}/k_*.png'));return {int(q[-8:-4]):cv2.imread(q) for q in f}
def akis(a,b):
    g=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(a,b)];return cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(g[0],g[1],None)
def ara(a,b,fa,fb,w):   # iki yonlu akisla ara kare
    h,g=a.shape[:2];X,Y=np.meshgrid(np.arange(g,dtype=np.float32),np.arange(h,dtype=np.float32))
    p=cv2.remap(a,X-fa[...,0]*w,Y-fa[...,1]*w,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);q=cv2.remap(b,X-fb[...,0]*(1-w),Y-fb[...,1]*(1-w),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return cv2.addWeighted(p,1-w,q,w,0)
def doldur(d,don=0,ust=999):
    """Ara kareler: karakter (maske) akisla kaydirilir, arkasi sabit zeminden gelir; boylece kenarda hale olmaz."""
    K={k:v for k,v in oku(d).items() if k<=ust};M={k:v[...,:1].astype(np.float32)/255 for k,v in oku(d+'_m').items()};n=sorted(K);c=list(zip(n,n[1:]))+([(n[-1],n[0]+don)] if don else [])
    st=np.stack([K[k] for k in n]).astype(np.float32);w=np.stack([(cv2.dilate(M[k],np.ones((9,9)))[...,None]<.02) for k in n]).astype(np.float32)+1e-4;Z=(st*w).sum(0)/w.sum(0);bos=(w.sum(0)[...,0]<.5).astype(np.uint8);Z=cv2.inpaint(Z.clip(0,255).astype(np.uint8),bos,4,cv2.INPAINT_TELEA).astype(np.float32);del st,w   # karaktersiz zemin; hic gorunmeyen yer cevreden doldurulur
    def is_(ab):
        a,b=ab;b_=b%don if don else b;x,y=K[a].astype(np.float32),K[b_].astype(np.float32);ma,mb=M[a],M[b_]
        A,B=[(q*m_+20*(1-m_)).astype(np.uint8) for q,m_ in((x,ma),(y,mb))];fa,fb=akis(A,B),akis(B,A);ga,gb=[(lambda D_:q*(1-D_)+Z*D_)(cv2.GaussianBlur(cv2.dilate(m_,np.ones((9,9))),(0,0),2.5)[...,None]) for q,m_ in((x,ma),(y,mb))];L=[(a,K[a])]
        for i in range(1,b-a):
            v=i/(b-a);on=ara(np.dstack([x*ma,ma]),np.dstack([y*mb,mb]),fa,fb,v);L.append((a+i,(on[...,:3]+(ga*(1-v)+gb*v)*(1-on[...,3:])).clip(0,255).astype(np.uint8)))
        return L
    with ThreadPoolExecutor(4) as ex:L=dict(q for r in ex.map(is_,c) for q in r)
    if not don:L[n[-1]]=K[n[-1]]
    return L
SA=oku('saat');A1,A2=[doldur(q,60) for q in('ayak','ayak2')];OT=doldur('otur',0,48)
def kamerali(d,alt):   # kamera da donuyor: duz akis
    K={k:v for k,v in oku(d).items() if k>=alt};n=sorted(K);L=dict(K)
    for a,b in zip(n,n[1:]):
        fa,fb=akis(K[a],K[b]),akis(K[b],K[a])
        for i in range(1,b-a):L[a+i]=ara(K[a],K[b],fa,fb,i/(b-a))
    return L
OT.update(kamerali('otur',52));OT.update({q:OT[48] for q in(49,50,51)})
YY=np.arange(1920,dtype=np.float32)[:,None,None];GOL=1-.42*(1-np.clip((YY-120)/330,0,1)**1.3)
def buyut(q,z=1.,cx=.5,cy=.5):   # cx,cy: yakinlasmanin merkezi (0-1)
    k=1080/q.shape[1]*z;g=cv2.warpAffine(q,np.float32([[k,0,cx*1080*(1-z)],[0,k,cy*1920*(1-z)]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    g=cv2.addWeighted(g,1.45,cv2.GaussianBlur(g,(0,0),2.2),-.45,0);return (g*GOL).astype(np.uint8)
B1,B2,B3,B4,B5,B6=m(7.36),m(10.65),m(17.42),m(20.6),m(24.95),m(30.5);SG,SL=m(17.45),m(18.93)
def saat(t,cal,z):
    f=int(t*30);return buyut(SA[(1,3)[f%2] if f%3 else 0] if cal else SA[0],z,.45,.52)
def sahne(t):
    if t<B1:return saat(t,t<m(4.72),1+.10*yum(t/B1))
    if t<B2:   # gunaydin: ayak uclari hafifce one arkaya
        u=t-B1;return buyut(A1[int(round(15*(.5-.5*np.cos(u*2*np.pi/1.7))))%60],1.02+.05*u/(B2-B1),.5,.55)
    if t<B3:return buyut(A2[int((t-B2)*30*.95)%60],1.02+.06*(t-B2)/(B3-B2),.5,.5)
    if t<B4:   # ekranda saga = saat yonu
        f=-(t-SG)*36 if t<SL else -(SL-SG)*36+(t-SL)*36;return buyut(A1[int(f)%60],1.09,.5,.55)
    if t<B5:return buyut(A2[int(-(t-B4)*30*.8)%60],1.22-.10*(t-B4)/(B5-B4),.62,.52)
    if t<B6:
        a,b,d=m(27.35),m(28.55),m(29.9);f=48*np.clip((t-B5-.25)/(a-B5-.25),0,1) if t<b else 52+48*np.clip((t-b)/(d-b),0,1);return buyut(OT[int(round(min(f,100)))],1+.15*yum((f-60)/40),.74,.25)   # kalkarken yaklas: belden yukarisi
    return saat(t,t>=m(32.5),1.10-.06*(t-B6)/(T-B6))
# --- yazilar
Y=[([('⏰',-9,0),('Zırrr!',-9,1)],2.97),([('Alarm',3.0,1),('çaldı',3.7,0)],4.4),([('Dur!',4.78,1)],5.45),([('Hemen',5.5,0),('kalkma',5.8,1)],6.65),([('Önce',7.4,0),('ayaklarına',8.0,0)],9.0),([('günaydın',9.02,1),('de',9.75,0)],10.4),
([('Ayak',10.75,0),('bileklerini',11.3,1)],12.45),([('daire',12.5,1),('çizerek',13.0,0),('çevir',13.6,0)],14.5),([('Büyük,',14.6,1),('yavaş',15.4,1),('daireler',15.9,0)],17.3),
([('10',17.45,1),('kere',17.8,0),('sağa',18.2,1)],18.85),([('10',18.95,1),('kere',19.2,0),('sola',19.55,1)],20.2),([('Bugün',20.65,0),('bütün',21.3,0),('gün',21.6,0)],21.85),([('seni',21.87,0),('taşıyacaklar',22.1,1)],23.2),([('Güne',23.3,0),('hazırlansınlar',23.6,1)],24.9),
([('Sonra',25.05,0),('yavaşça',25.95,1),('doğrul',26.7,0)],27.45),([('bir',27.6,0),('an',27.85,0),('otur',28.1,1)],28.6),([('ve',28.62,0),('öyle',29.0,0),('kalk',29.3,1)],30.4),
([('Şimdi',30.6,0),('bunu',30.85,0),('kaydet',31.1,1)],32.0),([('Yarın',32.05,0),('alarm',32.45,1),('çalınca',32.75,0)],33.55),([('ilk',33.6,0),('bunu',33.85,0),('hatırla',34.05,1)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
html=lambda ws,n:'<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
ok=lambda y:f'<svg width=92 height=92 viewBox="0 0 100 100" style="{"" if y else "transform:scaleX(-1)"}"><path d="M86 50 A36 36 0 1 1 50 14" fill=none stroke="#ffd21f" stroke-width=13 stroke-linecap=round /><path d="M44 -6 L74 14 L44 34 Z" fill="#ffd21f" transform="translate(4 0)"/></svg>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['m']='<div id=m>TrioFit<b>24</b></div>';say['t']='<div id=t>Esra Gökçen</div>';say['g']='<div id=g>Günaydın! ☀️</div>'
say['sg']=f'<div id=r>{ok(1)}<span><b>10</b> kere sağa</span></div>';say['sl']=f'<div id=r>{ok(0)}<span><b>10</b> kere sola</span></div>'
json.dump(say,open(W+'/yazi.json','w'))
js=open(__file__.replace('esra_05_alarm','esra_04_telefon')).read();a=js.index('r"""const')+4;js=js[a:js.index('"""',a)]
js=js.replace('#m{','#g{position:absolute;left:330px;top:560px;background:#fff;color:#1c3a2a;font-size:56px;padding:20px 38px;border-radius:44px}#g:after{content:"";position:absolute;left:90px;bottom:-34px;border:20px solid transparent;border-top-color:#fff}#r{display:flex;align-items:center;gap:22px;top:1230px!important;font-size:58px!important}#m{',1)
open(W+'/yazi.js','w').write(js);subprocess.run(['node',W+'/yazi.js',W],check=True);YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32);r=np.where(a[...,3].max(1)>0)[0];YZ[k]=(r[0],r[-1]+1,a[r[0]:r[-1]+1,:,:3],a[r[0]:r[-1]+1,:,3:]/255.)
def bas(im,k,o=1.):y0,y1,c_,a=YZ[k];a=a*o;im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
def dugme(dolu):
    im=Image.new('RGBA',(1040,340));d=ImageDraw.Draw(im);d.rounded_rectangle((20,20,1020,320),110,fill=(18,18,18,238));p=[(150,75),(310,75),(310,265),(230,198),(150,265)]
    if dolu:d.polygon(p,fill=(255,212,30,255))
    d.line(p+[p[0],p[1]],fill=(255,212,30,255) if dolu else (255,255,255,255),width=20,joint='curve');d.text((390,170),'Kaydedildi' if dolu else 'Kaydet',font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',96),fill='white',anchor='lm');return np.array(im).astype(np.float32)[...,[2,1,0,3]]
DG=[dugme(0),dugme(1)]
def kaydet(g,t):
    a,b=m(30.7),m(31.3)
    if t<a:return
    u=min(1,(t-a)/.3);k=.56*(1+2.7*(u-1)**3+1.7*(u-1)**2)*(1-.13*np.exp(-((t-b)/.07)**2));q=cv2.resize(DG[int(t>=b)],None,fx=max(k,.02),fy=max(k,.02),interpolation=cv2.INTER_AREA)
    h,w=q.shape[:2];X,Y_=520-w//2,1395-h//2;al=q[...,3:]/255*min(1,u*2);g[Y_:Y_+h,X:X+w]=(g[Y_:Y_+h,X:X+w]*(1-al)+q[...,:3]*al).astype(np.uint8)
def kare(i):
    t=i/30;g=sahne(t)
    if m(9.0)<=t<B2:bas(g,'g',yum((t-m(9.0))/.15))
    if SG<=t<SL:bas(g,'sg')
    if SL<=t<B4:bas(g,'sl')
    if B1<=t<m(14.5):bas(g,'t')
    kaydet(g,t)
    for j,d in enumerate(DU):
        if d[0]<=t<d[1]:bas(g,str(j))
    bas(g,'m');return g
if len(sys.argv)>4:
    L=[float(q) for q in sys.argv[4].split(',')];r=[cv2.resize(kare(int(t*30)),(270,480),interpolation=cv2.INTER_AREA) for t in L];r+=[r[0]*0]*(-len(r)%8);cv2.imwrite(W+'/on.jpg',np.vstack([np.hstack(r[q:q+8]) for q in range(0,len(r),8)]));sys.exit()
n=round(T*30);ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',W+'/final.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE)
with ThreadPoolExecutor(4) as ex:
    for q in range(0,n,40):
        for g in ex.map(kare,range(q,min(n,q+40))):ff.stdin.write(g.tobytes())
ff.stdin.close();sys.exit(print('kare',n) or ff.wait())
