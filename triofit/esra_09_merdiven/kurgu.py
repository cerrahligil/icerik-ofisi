"""9. gun: asansor yerine merdiven. Video yok; 3D (../blender/merdiven.py) + Esra'nin ses kaydi. Merdiven kareleri aynalanir (saga dogru cikar).
python3 kurgu.py <calisma> <kareler: asansor,bekle,cik,ayak,trabzan,yuruyen,bina> <cikti.mp4> [onizleme saniyeleri, virgullu]"""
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
AYN=lambda d:{k:q[:,::-1].copy() for k,q in oku(d).items()}   # ara kare uretme: ayaklar bulaniklasiyor, 32 karenin hepsi cizilir
AS=oku('asansor');BK=oku('bekle')[100];CK,AY,TR,YR=[AYN(q) for q in('cik','ayak','trabzan','yuruyen')];BN=oku('bina');BN[11]=BN[1]
def isik(L):   # yanan katlari sicak sariya boya + hale
    z=np.min(np.stack(list(L.values())),0).astype(np.float32)
    def f(g):
        g=g.astype(np.float32);d=np.clip(((g-z).max(2)-14)/40,0,1);d=cv2.GaussianBlur(d,(0,0),.8)[...,None];h=cv2.GaussianBlur(d,(0,0),13)[...,None];o=z*.93;o=o*(1-.88*d)+np.float32((62,200,255))*.88*d*(.62+.38*g/255);return (o+h*np.float32((20,110,170))*(1-d)).clip(0,255).astype(np.uint8)
    return {k:f(g) for k,g in L.items()}
BN=isik(BN)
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
    d.rounded_rectangle((40,900,720,1150),46,fill=(255,255,255),outline=(28,110,65),width=5);d.text((80,955),'Kaçıncı kattasın?',font=FT(36,'Medium'),fill=(90,110,100),anchor='lm')
    s_='3. kattayım!';n=int(np.clip((t-m(29.95))/.075,0,len(s_)));d.text((80,1055),s_[:n]+('|' if int(t*2.5)%2 and not ok else ''),font=FT(62),fill=(22,40,32),anchor='lm')
    s=1-.07*bas;w,h=310*s,82*s;d.rounded_rectangle((380-w,1310-h,380+w,1310+h),int(80*s),fill=(255,210,31) if ok else (28,110,65))
    if ok:d.line([(140,1312),(168,1340),(216,1282)],fill=(20,30,24),width=16,joint='curve')
    d.text((430 if ok else 380,1310),'Paylaşıldı' if ok else 'Yorum yap',font=FT(60),fill=(20,30,24) if ok else 'white',anchor='mm');return np.array(im)[...,::-1]
_f=buyut(BN[13],1.0);KUC=Image.fromarray(cv2.resize(_f[0:1920],(340,606),interpolation=cv2.INTER_AREA)[...,::-1])
def telefon(ui,isik,tit,zoom,t):
    b=TK*(1-isik)+TA*isik
    b=b*(1-MK)+TK*MK
    if ui is not None:
        q=cv2.warpPerspective(ui,HM,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32);b=b*(1-MK*isik)+MK*isik*(255-(255-q*.97)*(255-TK*.38)/255)
    k=zoom;dx=4*tit*np.sin(t*2*np.pi*23);a=.35*tit*np.sin(t*2*np.pi*19)*np.pi/180
    M=np.float32([[k*np.cos(a),-k*np.sin(a),0],[k*np.sin(a),k*np.cos(a),0]]);p=M[:,:2]@np.float32([430,1000]);M[:,2]=np.float32([500+dx,912])-p
    return (cv2.warpAffine(b.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)*GOL2).astype(np.uint8)
B=[m(q) for q in(3.24,4.33,6.05,8.55,10.84,12.39,13.45,15.08,17.0,19.72,22.66,28.13,29.9)];GN=m(30.76)+.25
KF=lambda K,t:K[int(round(t*30))%32]   # adimlar sesle ayni saatte
def sahne(t):
    if t<B[0]:return buyut(BK,2.5+.25*np.exp(-t*9)+.05*t,0,0)
    if t<B[1]:return buyut(BK,1.06+.03*(t-B[0]),.5,0,130)
    if t<B[2]:return buyut(KF(CK,t),1.04+.04*(t-B[1]),.5,.6)
    if t<B[3]:return buyut(AS[int((t-B[2])*15)%8],1.80+.07*(t-B[2]),.80,.36)
    if t<B[4]:return buyut(BK,2.6+.20*(t-B[3]),0,0)
    if t<B[5]:return buyut(KF(CK,t),1.12+.04*(t-B[4]),.5,.6)
    if t<B[6]:return buyut(BN[5],1.04,.5,.6,60)
    if t<B[7]:u=t-B[6];return buyut(BN[1],1.40+.25*yum(u/.9),.45,1.0)
    if t<B[8]:return buyut(KF(AY,t),1.02+.03*(t-B[7]),.5,.7)
    if t<B[9]:return buyut(KF(TR,t),1.02+.02*(t-B[8]),.5,.6,235)
    if t<B[10]:return buyut(BN[1 if t<m(20.92) else 2],1.65-.10*yum((t-m(20.7))/.5),.45,1.0)
    if t<B[11]:u=(t-B[10])/(B[11]-B[10]);return buyut(KF(YR,t),1.0+.10*u+(.10*yum((t-m(26.57))/.2)),.5,.5)
    if t<B[12]:return buyut(BN[(11,13,15,12,14,13)[min(5,int((t-B[11])/.27))]],1.04+.03*(t-B[11]),.5,.6,60)
    u=(t-B[12])/(T-B[12]);return telefon(gonder_ui(t,float(np.exp(-((t-GN)/.09)**2)),t>=GN),1,0,1.0+.07*u,t)
# --- yazilar
Y=[([('Asansör',-9,0),('5.',2.05,1),('katta.',2.4,1)],3.24),([('Bekler',3.27,1),('misin?',3.72,0)],4.33),([('Çıkar',4.36,1),('mısın?',4.80,0)],6.05),([('Çoğumuz',6.08,0),('düğmeye',6.58,1)],7.06),([('bir',7.08,1),('daha',7.44,1),('basarız.',7.64,0)],8.55),([('Sanki',8.58,0),('hızlanacakmış',8.93,1),('gibi.',9.70,0)],10.84),
([('Bugün',10.87,0),('merdiveni',11.15,1),('seç.',11.76,1)],12.39),([('Hepsini',12.42,0),('değil,',12.9,0)],13.45),([('bir',13.47,1),('kat',13.76,1),('yeter.',13.90,0)],15.08),([('Ayağını',15.11,0),('basamağa',15.62,1)],16.23),([('tam',16.25,1),('bas.',16.44,1)],17.0),([('Trabzan',17.03,1),('elinin',17.6,0)],17.97),([('altında',17.99,1),('olsun.',18.42,0)],19.72),
([('Alışınca',19.75,0)],20.56),([('bir',20.58,1),('kat',20.9,1),('daha',21.08,1),('ekle.',21.28,0)],22.66),([('Alışveriş',22.69,1),('merkezinde',23.28,1)],23.86),([('de',23.88,0),('aynı.',24.08,0)],24.74),([('Yürüyen',24.77,0),('merdiven',25.22,1)],25.68),([('yürüsün,',25.7,1)],26.57),([('sen',26.59,1),('de',26.82,1),('yürü.',26.96,1)],28.13),
([('Sen',28.16,0),('kaçıncı',28.34,1),('katta',28.74,1)],29.08),([('oturuyorsun?',29.1,0)],29.9),([('Yorumlara',29.93,1),('yaz.',30.44,1)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
html=lambda ws,n:'<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
ok=lambda y:f'<svg width=92 height=92 viewBox="0 0 100 100" style="{"" if y else "transform:scaleX(-1)"}"><path d="M86 50 A36 36 0 1 1 50 14" fill=none stroke="#ffd21f" stroke-width=13 stroke-linecap=round /><path d="M44 -6 L74 14 L44 34 Z" fill="#ffd21f" transform="translate(4 0)"/></svg>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['m']='<div id=m>TrioFit<b>24</b></div>'
say['t']='<div id=t>Esra Gökçen</div>'
for q,x in dict(b1='<b>1 kat</b> yeter',b2='Bir kat <b>daha</b>',a='Ayağını <b>tam bas</b>',tr='<b>Trabzan</b> elinin altında',yr='Merdiven yürüsün, <b>sen de yürü</b>').items():say[q]=f'<div id=r class=ye><span>{x}</span></div>'
json.dump(say,open(W+'/yazi.json','w'))
js=open(__file__.replace('esra_09_merdiven','esra_04_telefon')).read();a=js.index('r"""const')+4;js=js[a:js.index('"""',a)]
js=js.replace('#m{','#g{position:absolute;left:330px;top:560px;background:#fff;color:#1c3a2a;font-size:56px;padding:20px 38px;border-radius:44px}#g:after{content:"";position:absolute;left:90px;bottom:-34px;border:20px solid transparent;border-top-color:#fff}#r{display:flex;align-items:center;gap:22px;top:1230px!important;font-size:58px!important}.ye{background:#1c6e41!important}.ki{background:#d2382c!important}#m{',1)
open(W+'/yazi.js','w').write(js);subprocess.run(['node',W+'/yazi.js',W],check=True);YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32);r=np.where(a[...,3].max(1)>0)[0];YZ[k]=(r[0],r[-1]+1,a[r[0]:r[-1]+1,:,:3],a[r[0]:r[-1]+1,:,3:]/255.)
def bas(im,k,o=1.):y0,y1,c_,a=YZ[k];a=a*o;im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
def kare(i):
    t=i/30;g=sahne(t)
    for q,a_,b_ in(('b1',13.45,15.08),('a',15.4,17.0),('tr',17.2,19.72),('b2',20.95,22.66),('yr',25.7,28.13)):
        if m(a_)<=t<m(b_):bas(g,q)
    if B[1]<=t<B[2]:bas(g,'t')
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
