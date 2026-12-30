"""11. gun: bir durak once in / uzaga park et. Video yok; 3D (../blender/durak.py + mola.py yan) + Esra'nin ses kaydi. Otoparktaki yol ve isaretler burada cizilir.
python3 kurgu.py <calisma> <kareler: durak,araba,otobus,otopark,gece,yan> <cikti.mp4> [onizleme saniyeleri, virgullu]"""
import sys,os,json,glob,subprocess,cv2,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','ortak'));from kapanis import Kapanis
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
def doldur(d,don=0,ust=999,alt=0):
    """Ara kareler: karakter (maske) akisla kaydirilir, arkasi sabit zeminden gelir; boylece kenarda hale olmaz."""
    K={k:v for k,v in oku(d).items() if alt<=k<=ust};M={k:v[...,:1].astype(np.float32)/255 for k,v in oku(d+'_m').items() if alt<=k<=ust};n=sorted(K);c=list(zip(n,n[1:]))+([(n[-1],n[0]+don)] if don else [])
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
AYN=lambda d:{k:q[:,::-1].copy() for k,q in oku(d).items()}
DR,AR,OT,GC=[AYN(q) for q in('durak','araba','otobus','gece')];OP=oku('otopark');YB=oku('yan');YA={k:q[:,::-1].copy() for k,q in YB.items()}
YY=np.arange(1920,dtype=np.float32)[:,None,None];GOL=1-.42*(1-np.clip((YY-120)/330,0,1)**1.3)
def buyut(q,z=1.,cx=.5,cy=.5,dy=0):   # cx,cy: yakinlasmanin merkezi (0-1)
    k=1080/q.shape[1]*z;g=cv2.warpAffine(q,np.float32([[k,0,cx*1080*(1-z)],[0,k,cy*1920*(1-z)+dy]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    g=cv2.addWeighted(g,1.45,cv2.GaussianBlur(g,(0,0),2.2),-.45,0);return (g*GOL).astype(np.uint8)
FT=lambda b,w='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',b)
GOL2=1-.42*(1-np.clip((YY-290)/240,0,1)**1)
TA,TK=[cv2.imread(f'{W}/tel/{q}/t.png').astype(np.float32) for q in'ak'];KO=np.float32(json.load(open(W+'/tel/k/kose.json')))*[1080,1920]
for q in(TA,TK):q[975:1025,706:745]=q[975:1025,752:791]   # arkada kalan kahve yuzeyi lekesi
UW,UH=760,1700;HM=cv2.getPerspectiveTransform(np.float32([[0,0],[UW,0],[UW,UH],[0,UH]]),np.float32(KO));_m=Image.new('L',(UW,UH));ImageDraw.Draw(_m).rounded_rectangle((0,0,UW-1,UH-1),66,fill=255);MK=cv2.warpPerspective(np.array(_m),HM,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255
def zemin(ust,alt):
    a=np.linspace(0,1,UH)[:,None,None];return Image.fromarray((np.array(ust)*(1-a)+np.array(alt)*a).repeat(UW,1).astype(np.uint8)),
Z1=zemin((24,92,62),(8,30,22))[0];Z2=zemin((250,250,248),(232,236,233))[0]
def ahize(d,x,y,r,renk,don):   # ahize simgesi
    im=Image.new('RGBA',(r*4,r*4));e=ImageDraw.Draw(im);q=r*2;w=int(r*.30);e.arc((q-r*.72,q-r*.45,q+r*.72,q+r*.99),200,340,fill=renk,width=w)
    for s in(-1,1):e.rounded_rectangle((q+s*r*.62-r*.2,q-r*.12,q+s*r*.62+r*.2,q+r*.3),int(r*.1),fill=renk)
    im=im.rotate(don,center=(q,q),resample=3);d._image.paste(im,(int(x-q),int(y-q)),im)
def gonder_ui(t,bas,ok):   # yorum kutusu
    im=Z2.copy();d=ImageDraw.Draw(im);d.text((380,150),'Yorumlar',font=FT(70),fill=(22,40,32),anchor='mm');im.paste(KUC,(210,240));d.rounded_rectangle((206,236,554,850),30,outline=(28,110,65),width=8)
    d.rounded_rectangle((40,900,720,1150),46,fill=(255,255,255),outline=(28,110,65),width=5);d.text((80,955),'Otobüs mü, araba mı?',font=FT(36,'Medium'),fill=(90,110,100),anchor='lm')
    s_='Otobüs ekibi!';n=int(np.clip((t-m(30.24)-.18)/.06,0,len(s_)));d.text((80,1055),s_[:n]+('|' if int(t*2.5)%2 and not ok else ''),font=FT(62),fill=(22,40,32),anchor='lm')
    s=1-.07*bas;w,h=310*s,82*s;d.rounded_rectangle((380-w,1310-h,380+w,1310+h),int(80*s),fill=(255,210,31) if ok else (28,110,65))
    if ok:d.line([(140,1312),(168,1340),(216,1282)],fill=(20,30,24),width=16,joint='curve')
    d.text((430 if ok else 380,1310),'Paylaşıldı' if ok else 'Yorum yap',font=FT(60),fill=(20,30,24) if ok else 'white',anchor='mm');return np.array(im)[...,::-1]
_f=buyut(DR[4],1.0);KUC=Image.fromarray(cv2.resize(_f[0:1920],(340,606),interpolation=cv2.INTER_AREA)[...,::-1])
def telefon(ui,isik,tit,zoom,t):
    b=TK*(1-isik)+TA*isik
    b=b*(1-MK)+TK*MK
    if ui is not None:
        q=cv2.warpPerspective(ui,HM,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32);b=b*(1-MK*isik)+MK*isik*(255-(255-q*.97)*(255-TK*.38)/255)
    k=zoom;dx=4*tit*np.sin(t*2*np.pi*23);a=.35*tit*np.sin(t*2*np.pi*19)*np.pi/180
    M=np.float32([[k*np.cos(a),-k*np.sin(a),0],[k*np.sin(a),k*np.cos(a),0]]);p=M[:,:2]@np.float32([430,1000]);M[:,2]=np.float32([500+dx,912])-p
    return (cv2.warpAffine(b.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)*GOL2).astype(np.uint8)
B=[m(q) for q in(5.77,9.18,10.79,13.96,17.32,18.45,19.74,22.77,26.65,28.66,30.24)];GN=B[10]+1.0
KF=lambda K,t,n=24:K[int(round(t*30))%n]
_y=json.load(open(R+'/otopark/yol.json'));YP,DP,UZ=[np.float32(_y[q])*[1080,1920]+[0,70] for q in('yol','dip','uzak')]
def hap(d,x,y,tx,renk,s=1.):   # yuvarlak etiket
    f=FT(int(46*s));w_=d.textlength(tx,font=f)/2+28*s;d.rounded_rectangle((x-w_,y-42*s,x+w_,y+42*s),int(42*s),fill=renk,outline=(255,255,255),width=5);d.text((x,y),tx,font=f,fill='white',anchor='mm')
yay=lambda u:0 if u<=0 else 1+(-np.exp(-9*u)*np.cos(16*u))   # ziplayarak belirme
def otopark(t):
    f=int(np.clip((t-B[2])/(m(13.1)-B[2])*20,0,20));im=Image.fromarray(buyut(OP[f],1.0,.5,.5,70)[...,::-1]);d=ImageDraw.Draw(im)
    a,b=yay(t-m(11.25)),yay(t-m(12.55))
    if a>.05 and t<B[3]:[hap(d,DP[0][0]+q,DP[0][1]+w_,'Dolu',(210,56,44),a) for q,w_ in((-235,-85),(255,-70))]
    if b>.05 and t<B[3]:hap(d,UZ[0][0]+10,UZ[0][1]+165,'Burası boş!',(28,110,65),b)
    if t>=B[3]:
        q=float(np.clip((t-m(14.1))/(m(16.1)-m(14.1)),0,1));P=lambda s:YP[min(60,int(round(s*60)))];n=int(q*14)
        for i in range(n+1):x,y=P(i/14);d.ellipse((x-11,y-8,x+11,y+8),fill=(255,210,31))
        x,y=P(q);y-=14+12*abs(np.sin(t*9));d.ellipse((x-34,y-98,x+34,y-30),fill=(28,110,65),outline='white',width=4);d.polygon([(x-27,y-46),(x+27,y-46),(x,y+6)],fill=(28,110,65));d.ellipse((x-13,y-77,x+13,y-51),fill='white')
    return np.array(im)[...,::-1].copy()
def gunluk(t):   # iki kucuk yuruyus listesi
    im=Z2.copy();d=ImageDraw.Draw(im);d.text((380,190),'Bugün',font=FT(100),fill=(22,40,32),anchor='mm');n=0
    for i,(ad,q) in enumerate((('Gidişte yürüyüş',20.45),('Dönüşte yürüyüş',21.1))):
        y=470+i*270;v=t>=m(q);n+=v;d.rounded_rectangle((40,y-105,720,y+105),50,fill=(226,243,232) if v else (255,255,255),outline=(28,110,65) if v else (205,214,208),width=6);s=54*(yay(t-m(q)) if v else 1);d.ellipse((130-s,y-s,130+s,y+s),fill=(28,110,65) if v else (236,240,237),outline=(28,110,65),width=5)
        if v:d.line([(104,y+2),(124,y+24),(160,y-22)],fill='white',width=15,joint='curve')
        d.text((212,y),ad,font=FT(56),fill=(22,40,32),anchor='lm')
    d.text((380,1080),f'{n}/2',font=FT(190),fill=(28,110,65),anchor='mm');d.text((380,1230),'küçük yürüyüş',font=FT(56,'Medium'),fill=(90,110,100),anchor='mm');return np.array(im)[...,::-1]
def sahne(t):
    if t<B[0]:return buyut(DR[int(np.clip(t*14,0,20))],1.0+.16*yum((t-.9)/2.6),.55,.42,10)
    if t<B[1]:return buyut(KF(YA,t),1.03+.04*(t-B[0]),.5,.5,20)
    if t<B[2]:return buyut(KF(AR,t,12),1.03+.03*(t-B[1]),.5,.55,0)
    if t<B[4]:return otopark(t)
    if t<B[5]:return buyut(KF(YA,t),1.12+.03*(t-B[4]),.5,.45,30)
    if t<B[6]:return buyut(KF(YB,t),1.12+.03*(t-B[5]),.5,.45,30)
    if t<B[7]:return telefon(gunluk(t),1,0,1.0+.04*(t-B[6]),t)
    if t<B[8]:return buyut(KF(GC,t),1.02+.03*(t-B[7]),.5,.5,20)
    if t<B[9]:return buyut(KF(OT,t,12),1.03+.03*(t-B[8]),.5,.55,0)
    if t<B[10]:return buyut(KF(AR,t,12),1.03+.03*(t-B[9]),.5,.55,0)
    return telefon(gonder_ui(t,float(np.exp(-((t-GN)/.09)**2)),t>=GN),1,0,1.0+.03*(t-B[10]),t)
# --- yazilar
Y=[([('Hımm…',-9,0)],2.72),([('Bugün',2.75,0),('bilerek',3.28,1)],3.72),([('yanlış',3.72,1),('duraktayım.',4.04,1)],5.77),([('Kaybolmadın,',5.8,1)],6.72),([('kendine',6.74,0),('kısa',7.12,1),('bir',7.4,0)],7.56),([('yürüyüş',7.58,1),('hediye',7.84,0),('ettin.',8.12,0)],9.18),
([('Arabayla',9.2,1),('mı',9.72,0),('gidiyorsun?',9.86,0)],10.79),([('Kapının',10.82,0),('dibine',11.22,1),('değil',11.64,0),('de',11.9,0)],12.22),([('biraz',12.24,0),('uzağa',12.52,1),('park',12.88,1),('et.',13.12,0)],13.96),
([('Hem',14.0,0),('yer',14.26,1),('aramazsın',14.5,1)],15.54),([('hem',15.56,0),('yürümüş',15.76,1),('olursun.',16.1,0)],17.32),([('Gidişte',17.36,1),('biraz,',17.84,0)],18.45),([('dönüşte',18.5,1),('biraz.',18.98,0)],19.74),
([('Gününe',19.8,0),('iki',20.38,1),('küçük',20.7,0)],21.02),([('yürüyüş',21.04,1),('girdi.',21.48,0)],22.77),([('Hava',22.8,0),('karardıysa',23.14,1)],23.96),([('aydınlık,',23.98,1),('kalabalık',24.82,1)],25.32),([('yolu',25.34,0),('seç.',25.6,1)],26.65),
([('Sen',26.68,0),('otobüs',26.94,1),('ekibinden',27.38,0),('misin?',27.84,0)],28.66),([('araba',28.7,1),('ekibinden',29.08,0),('misin?',29.52,0)],30.24),([('Yaz.',30.24,1)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
html=lambda ws,n:'<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
ok=lambda y:f'<svg width=92 height=92 viewBox="0 0 100 100" style="{"" if y else "transform:scaleX(-1)"}"><path d="M86 50 A36 36 0 1 1 50 14" fill=none stroke="#ffd21f" stroke-width=13 stroke-linecap=round /><path d="M44 -6 L74 14 L44 34 Z" fill="#ffd21f" transform="translate(4 0)"/></svg>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['m']='<div id=m>TrioFit<b>24</b></div>'
say['t']='<div id=t>Esra Gökçen</div>'
for q,x in dict(a='Bir durak <b>erken</b>',b='Kısa yürüyüş <b>hediyesi</b>',c='<b>Gidişte</b> biraz',d='<b>Dönüşte</b> biraz',e='<b>Aydınlık + kalabalık</b> yol',f='<b>Otobüs</b> ekibi',g='<b>Araba</b> ekibi').items():say[q]=f'<div id=r class=ye><span>{x}</span></div>'
json.dump(say,open(W+'/yazi.json','w'))
js=open(__file__.replace('esra_11_durak','esra_04_telefon')).read();a=js.index('r"""const')+4;js=js[a:js.index('"""',a)]
js=js.replace('#m{','#g{position:absolute;left:330px;top:560px;background:#fff;color:#1c3a2a;font-size:56px;padding:20px 38px;border-radius:44px}#g:after{content:"";position:absolute;left:90px;bottom:-34px;border:20px solid transparent;border-top-color:#fff}#r{display:flex;align-items:center;gap:22px;top:1230px!important;font-size:58px!important}.ye{background:#1c6e41!important}.ki{background:#d2382c!important}#m{',1)
open(W+'/yazi.js','w').write(js);subprocess.run(['node',W+'/yazi.js',W],check=True);YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32);r=np.where(a[...,3].max(1)>0)[0];YZ[k]=(r[0],r[-1]+1,a[r[0]:r[-1]+1,:,:3],a[r[0]:r[-1]+1,:,3:]/255.)
def bas(im,k,o=1.):y0,y1,c_,a=YZ[k];a=a*o;im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
KP=Kapanis(W,W+'/kapak');TK0=T-D['kap']   # kapanis: Esra'nin fotografi
def kare(i):
    t=i/30
    if t>=TK0:return KP(t-TK0)
    g=sahne(t)
    for q,a_,b_ in(('a',3.75,5.77),('b',7.6,9.18),('c',17.32,18.45),('d',18.45,19.74),('e',24.0,26.65),('f',26.95,28.66),('g',28.75,30.24)):
        if m(a_)<=t<m(b_):bas(g,q)
    if B[0]<=t<B[1]:bas(g,'t')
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
