"""7. gun: cocukla oyun. Video yok; 3D (../blender/salon.py) + Esra'nin ses kaydi. Sondaki telefon 4. bolumden.
python3 kurgu.py <calisma> <kareler: cocuk,saklan,parkur,balon,egil> <cikti.mp4> [onizleme saniyeleri, virgullu]"""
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
CO=oku('cocuk');SK=oku('saklan');PK=oku('parkur');BL=oku('balon');EG=oku('egil')
YY=np.arange(1920,dtype=np.float32)[:,None,None];GOL=1-.42*(1-np.clip((YY-120)/330,0,1)**1.3)
def buyut(q,z=1.,cx=.5,cy=.5,dy=0):   # cx,cy: yakinlasmanin merkezi (0-1)
    k=1080/q.shape[1]*z;g=cv2.warpAffine(q,np.float32([[k,0,cx*1080*(1-z)],[0,k,cy*1920*(1-z)+dy]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    g=cv2.addWeighted(g,1.45,cv2.GaussianBlur(g,(0,0),2.2),-.45,0);return (g*GOL).astype(np.uint8)
# --- telefon (4. bolum)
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
    d.rounded_rectangle((40,900,720,1150),46,fill=(255,255,255),outline=(28,110,65),width=5);d.text((80,955),'Bizim evin oyunu',font=FT(36,'Medium'),fill=(90,110,100),anchor='lm')
    s_='Yastık parkuru! 🎈'.replace(' 🎈','');n=int(np.clip((t-m(29.95))/.115,0,len(s_)));d.text((80,1055),s_[:n]+('|' if int(t*2.5)%2 and not ok else ''),font=FT(62),fill=(22,40,32),anchor='lm')
    s=1-.07*bas;w,h=310*s,82*s;d.rounded_rectangle((380-w,1310-h,380+w,1310+h),int(80*s),fill=(255,210,31) if ok else (28,110,65))
    if ok:d.line([(140,1312),(168,1340),(216,1282)],fill=(20,30,24),width=16,joint='curve')
    d.text((430 if ok else 380,1310),'Paylaşıldı' if ok else 'Yorum yap',font=FT(60),fill=(20,30,24) if ok else 'white',anchor='mm');return np.array(im)[...,::-1]
_f=buyut(PK[13],1.35,.35,.45);KUC=Image.fromarray(cv2.resize(_f[0:1920],(340,606),interpolation=cv2.INTER_AREA)[...,::-1])
def telefon(ui,isik,tit,zoom,t):
    b=TK*(1-isik)+TA*isik
    b=b*(1-MK)+TK*MK
    if ui is not None:
        q=cv2.warpPerspective(ui,HM,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32);b=b*(1-MK*isik)+MK*isik*(255-(255-q*.97)*(255-TK*.38)/255)
    k=zoom;dx=4*tit*np.sin(t*2*np.pi*23);a=.35*tit*np.sin(t*2*np.pi*19)*np.pi/180
    M=np.float32([[k*np.cos(a),-k*np.sin(a),0],[k*np.sin(a),k*np.cos(a),0]]);p=M[:,:2]@np.float32([430,1000]);M[:,2]=np.float32([500+dx,912])-p
    return (cv2.warpAffine(b.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)*GOL2).astype(np.uint8)
B=[m(q) for q in(5.65,6.87,10.3,12.1,13.53,15.0,16.75,20.05,22.1,23.25,26.42,29.75)];GN=m(33.2)
def polaroid(q,z,cx,cy):   # sahneden hatira fotografi
    g=buyut(q,z,cx,cy).astype(np.float32);g=(g/GOL).clip(0,255)[430:1390].astype(np.uint8);g=cv2.resize(g,(620,551),interpolation=cv2.INTER_AREA);f=np.full((760,700,3),(238,246,250),np.uint8);f[40:591,40:660]=g;return f
P1,P2=polaroid(BL[14],1.0,.5,.6),polaroid(EG[30],1.15,.3,.6);P1=polaroid(PK[13],1.25,.35,.24);ARK=None
def yapistir(g,f,x,y,don,ol,o):   # hafif donuk, golgeli
    if o<=0:return g
    h,w=f.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),don,ol);M[:,2]+=(x-w/2,y-h/2);a=cv2.warpAffine(np.full((h,w),255,np.uint8),M,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255*o;q=cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_AREA)
    M2=M.copy();M2[1,2]+=26;sh=cv2.GaussianBlur(cv2.resize(cv2.warpAffine(np.full((h,w),255,np.uint8),M2,(1080,1920)),(270,480)),(0,0),7);sh=cv2.resize(sh,(1080,1920)).astype(np.float32)[...,None]/255*.45*o
    g=g*(1-sh);return (g*(1-a)+q*a).astype(np.uint8)
def sahne(t):
    i=int(round(t*30))
    if t<B[0]:return buyut(CO[i%24],1.0+.05*yum(t/B[0]),.5,.3,100)
    if t<B[1]:u=t-B[0];return buyut(CO[i%24],1.34-.10*np.exp(-u*9),.5,.2,210)
    if t<B[2]:u=(t-B[1])/(B[2]-B[1]);return buyut(CO[i%24],1.06-.05*u,.5,.3,100)
    if t<B[3]:return buyut(PK[int(np.clip((t-B[2])*22,0,35))],1.05,.5,.55)
    if t<B[4]:u=(t-B[3]);return buyut(BL[int(round(u*30))%30],1.0+.04*u,.4,.5,90)
    if t<B[5]:return buyut(SK[2*int(np.clip((t-B[4]-.12)*12,0,10))],1.0+.06*(t-B[4]),.5,.42)
    if t<B[6]:return buyut(PK[int(np.clip((t-B[5])*22,0,35))],1.12,.5,.6)
    if t<B[7]:u=(t-B[6])/(B[7]-B[6]);return buyut(BL[int(round((t-B[6])*30))%30],1.0+.06*yum(u),.42,.4,95)
    if t<B[8]:
        a=yum((t-B[7])/.85) if t<m(21.2) else 1-yum((t-m(21.2))/.8);return buyut(EG[2*int(round(18*a))],1.02,.4,.6)
    if t<B[9]:return buyut(PK[int(np.clip((t-B[8])*36,0,35))],1.2,.5,.55)
    if t<B[10]:u=(t-B[9])/(B[10]-B[9]);return buyut(BL[int(round((t-B[9])*30))%30],1.07-.05*u,.45,.4,95)
    if t<B[11]:
        g=cv2.convertScaleAbs(cv2.GaussianBlur(cv2.resize(buyut(BL[8],1.15+.02*(t-B[10])),(270,480)),(0,0),6),alpha=.80);g=cv2.resize(g,(1080,1920),interpolation=cv2.INTER_LINEAR)
        for f,x,y,d_,q in((P1,430,860,6,B[10]+.02),(P2,560,1130,-7,m(28.0))):u=t-q;g=yapistir(g,f,x,y,d_,1.0+.35*np.exp(-u*11)+.012*u,float(np.clip(u/.08,0,1)))
        return g
    u=(t-B[11])/(T-B[11]);return telefon(gonder_ui(t,float(np.exp(-((t-GN)/.09)**2)),t>=GN),1,0,1.0+.07*u,t)
# --- yazilar
Y=[([('Evdeki',-9,0),('en',2.4,0),('acımasız',2.62,1)],3.17),([('antrenör',3.18,1),('kaç',3.93,0),('yaşında?',4.2,0)],5.65),([('Beş!',5.7,1)],6.87),([('Ve',6.93,0),('bir',7.28,1),('daha',7.68,1)],7.98),([('demekten',8.0,0),('hiç',8.68,0)],8.98),([('yorulmuyor',9.0,1)],10.3),
([('Bugün',10.38,0),('onu',10.98,0),('izleme,',11.22,1)],12.1),([('oyuna',12.2,1),('gir!',12.58,1)],13.5),([('Saklambaç',13.6,1),('oyna,',14.48,0)],15.0),([('yastıklardan',15.08,1),('parkur',15.76,1),('kur,',16.32,0)],16.78),([('bir',16.8,0),('balonu',16.98,1),('yere',17.38,0)],17.5),([('düşürmemeye',17.52,1),('çalış',18.28,0)],18.46),([('birlikte.',18.48,1)],20.0),
([('Eğilirsin,',20.15,1)],21.18),([('kalkarsın,',21.2,1)],22.1),([('koşarsın.',22.14,1)],23.25),([('Adı',23.3,0),('spor',23.62,1),('değil',23.88,0),('bunun:',24.22,0)],25.08),([('Oyun!',25.15,1)],26.42),([('O',26.48,0),('da',26.62,0),('bugünü',26.78,1),('hatırlar,',27.18,0)],27.95),([('sen',28.0,1),('de.',28.28,1)],29.7),
([('Sizin',29.8,0),('evin',30.38,0),('favori',30.88,1)],31.3),([('oyunu',31.32,1),('hangisi?',31.62,0)],32.54),([('Yorumlara',32.6,1),('yaz!',33.16,1)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
html=lambda ws,n:'<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
ok=lambda y:f'<svg width=92 height=92 viewBox="0 0 100 100" style="{"" if y else "transform:scaleX(-1)"}"><path d="M86 50 A36 36 0 1 1 50 14" fill=none stroke="#ffd21f" stroke-width=13 stroke-linecap=round /><path d="M44 -6 L74 14 L44 34 Z" fill="#ffd21f" transform="translate(4 0)"/></svg>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['m']='<div id=m>TrioFit<b>24</b></div>'
say['t']='<div id=t>Esra Gökçen</div>'
say['bes']='<div id=r><span><b>5</b> yaşında</span></div>'
for q in range(1,9):say[f'b{q}']=f'<div id=r><span>Bir daha! <b>×{q}</b></span></div>'
say['no']='<div id=r class=ki><span>✕ Spor</span></div>';say['ok']='<div id=r class=ye><span>✓ Oyun</span></div>'
json.dump(say,open(W+'/yazi.json','w'))
js=open(__file__.replace('esra_07_oyun','esra_04_telefon')).read();a=js.index('r"""const')+4;js=js[a:js.index('"""',a)]
js=js.replace('#m{','#g{position:absolute;left:330px;top:560px;background:#fff;color:#1c3a2a;font-size:56px;padding:20px 38px;border-radius:44px}#g:after{content:"";position:absolute;left:90px;bottom:-34px;border:20px solid transparent;border-top-color:#fff}#r{display:flex;align-items:center;gap:22px;top:1230px!important;font-size:58px!important}.ye{background:#1c6e41!important}.ki{background:#d2382c!important}#m{',1)
open(W+'/yazi.js','w').write(js);subprocess.run(['node',W+'/yazi.js',W],check=True);YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32);r=np.where(a[...,3].max(1)>0)[0];YZ[k]=(r[0],r[-1]+1,a[r[0]:r[-1]+1,:,:3],a[r[0]:r[-1]+1,:,3:]/255.)
def bas(im,k,o=1.):y0,y1,c_,a=YZ[k];a=a*o;im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
def kare(i):
    t=i/30;g=sahne(t)
    if m(5.73)<=t<B[1]:bas(g,'bes')
    if m(7.3)<=t<B[2]:bas(g,f'b{min(8,1+int((t-m(7.3))/.4))}')
    if B[2]<=t<B[5]:bas(g,'t')
    if m(23.65)<=t<m(25.1):bas(g,'no')
    if m(25.1)<=t<B[10]:bas(g,'ok')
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
