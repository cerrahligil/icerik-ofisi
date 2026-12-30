"""ZIHIN 1: Zeynep Gokcen Duzova tanisma. Karakter yok, konu nesneleri (../blender/zihin.py) + saat kadrani (mola.py) + gercek fotograf.
python3 kurgu.py <calisma> <kareler: el,kase,bos,kurabiye,buyutec,filiz,dolap,duygu,saat> <cikti.mp4> [onizleme saniyeleri, virgullu]"""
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
EL,KS_,BO,KU,BY,FI,DO,DG=[oku(q) for q in('el','kase','bos','kurabiye','buyutec','filiz','dolap','duygu')];SA=oku('saat')[0];KP=Kapanis(W,W+'/kapak','zeynep')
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
_k=Image.open(W+'/kapak/kisi_hd.png');_b=Image.new('RGB',_k.size,(116,78,224));_b.paste(_k,(0,0),_k);PF=_b.crop((480,340,1220,1080)).resize((330,330),Image.LANCZOS);PM=Image.new('L',(1320,1320));ImageDraw.Draw(PM).ellipse((0,0,1319,1319),fill=255);PM=PM.resize((330,330),Image.LANCZOS)
def takip_ui(u,bas,ok):
    im=Z2.copy();d=ImageDraw.Draw(im);d.ellipse((203,203,557,557),fill=(91,50,196));im.paste(PF,(215,215),PM)
    d.text((380,650),'Zeynep Gökçen',font=FT(72),fill=(22,40,32),anchor='mm');d.text((380,735),'Düzova',font=FT(72),fill=(22,40,32),anchor='mm');d.text((380,825),'TrioFit24',font=FT(50),fill=(28,110,65),anchor='mm')
    s=1-.07*bas;w,h=310*s,82*s;d.rounded_rectangle((380-w,1010-h,380+w,1010+h),int(80*s),fill=(255,210,31) if ok else (91,50,196));d.text((380,1010),'Takiptesin' if ok else 'Takip et',font=FT(62),fill=(20,30,24) if ok else 'white',anchor='mm')
    for i in range(6):x=52+(i%3)*224;y=1190+(i//3)*224;d.rounded_rectangle((x,y,x+208,y+208),26,fill=((222,212,250),(255,226,206),(214,236,222))[(i+i//3)%3])
    return np.array(im)[...,::-1]
def telefon(ui,isik,tit,zoom,t):
    b=TK*(1-isik)+TA*isik
    b=b*(1-MK)+TK*MK
    if ui is not None:
        q=cv2.warpPerspective(ui,HM,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32);b=b*(1-MK*isik)+MK*isik*(255-(255-q*.97)*(255-TK*.38)/255)
    k=zoom;dx=4*tit*np.sin(t*2*np.pi*23);a=.35*tit*np.sin(t*2*np.pi*19)*np.pi/180
    M=np.float32([[k*np.cos(a),-k*np.sin(a),0],[k*np.sin(a),k*np.cos(a),0]]);p=M[:,:2]@np.float32([430,1000]);M[:,2]=np.float32([500+dx,912])-p
    return (cv2.warpAffine(b.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)*GOL2).astype(np.uint8)
B=[m(q) for q in(7.18,10.61,11.82,14.98,18.99,23.08,26.23,31.98,36.95,39.37,41.88,42.98)];GN=m(42.35)
yay=lambda u:0 if u<=0 else 1+(-np.exp(-9*u)*np.cos(16*u))   # ziplayarak belirme
kr=lambda K,u:K[int(np.clip(u,0,len(K)-1))]   # tek yonlu kare secimi
def hap(d,x,y,tx,renk,s=1.,b=54,yz='white'):
    f=FT(max(4,int(b*s)));w_=d.textlength(tx,font=f)/2+34*s;h_=b*.92*s;d.rounded_rectangle((x-w_,y-h_,x+w_,y+h_),int(h_),fill=renk,outline=(255,255,255),width=5);d.text((x,y),tx,font=f,fill=yz,anchor='mm');return w_,h_
def etiketle(g,L):   # (x,y,yazi,renk,belirme) balonlari
    im=Image.fromarray(g[...,::-1].copy());d=ImageDraw.Draw(im)
    for x,y,tx,renk,u in L:
        s=yay(u)
        if s>.06:hap(d,x,y,tx,renk,s)
    return np.array(im)[...,::-1].copy()
def dur(g,t):   # duraklat isareti
    u=(t-m(.77))/(m(2.6)-m(.77))
    if not 0<=u<=1:return g
    o=min(1,(1-u)*5)*min(1,u*12);r=int(120*(1+.25*max(0,1-u*7)));im=Image.fromarray(g[...,::-1].copy());k_=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(k_);x,y=540,620;a=int(235*o);d.ellipse((x-r,y-r,x+r,y+r),fill=(91,50,196,a),outline=(255,255,255,a),width=8)
    for e in(-1,1):d.rounded_rectangle((x+e*36-17,y-55,x+e*36+17,y+55),10,fill=(255,255,255,a))
    im.paste(k_,(0,0),k_);return np.array(im)[...,::-1].copy()
# --- aclik gostergesi: saat kadranina cizilir
KS=np.float32(np.float32(json.load(open(R+'/saat/kose.json')))*[SA.shape[1],SA.shape[0]]);TW=1200;TM=cv2.getPerspectiveTransform(np.float32([[0,0],[TW,0],[TW,TW],[0,TW]]),KS)
def ibre(t):
    u=t-B[1];im=Image.new('RGBA',(TW,TW),(0,0,0,0));d=ImageDraw.Draw(im);c=TW/2;cy=c+110;a0=-52+34*np.sin(u*7.5)*np.exp(-u*.7)
    for i,q in enumerate(((112,183,140),(178,205,122),(247,207,92),(245,166,90),(238,116,84))):d.arc((c-440,cy-440,c+440,cy+440),180+36*i+2,180+36*(i+1)-2,fill=q+(255,),width=120)
    x,y=c+380*np.sin(np.radians(a0)),cy-380*np.cos(np.radians(a0));d.line([(c,cy),(x,y)],fill=(44,36,64,255),width=30);d.ellipse((x-15,y-15,x+15,y+15),fill=(44,36,64,255));d.ellipse((c-52,cy-52,c+52,cy+52),fill=(91,50,196,255))
    d.text((c-345,cy+75),'TOK',font=FT(104),fill=(44,36,64,255),anchor='mm');d.text((c+345,cy+75),'AÇ',font=FT(104),fill=(44,36,64,255),anchor='mm');d.text((c,cy+220),'Açlık',font=FT(96),fill=(91,50,196,255),anchor='mm')
    q=np.array(im).astype(np.float32);q[...,:3]*=q[...,3:]/255;h_,w_=SA.shape[:2];q=cv2.warpPerspective(q,TM,(w_,h_),flags=cv2.INTER_AREA);al=q[...,3:]/255;return buyut((SA*(1-al)+q[...,2::-1]).clip(0,255).astype(np.uint8),1.10+.05*u,.5,.38,60)
def yargi(g,t):   # 'Suclama' ve 'Yasak' ustu cizilip dusuyor
    im=Image.fromarray(g[...,::-1].copy());d=ImageDraw.Draw(im)
    for x,y,tx,a,b in((330,600,'Suçlama',36.98,37.35),(720,760,'Yasak',38.12,38.55)):
        u=t-m(b);s=yay((t-m(a))*1.6+.05) if t>=m(a) else 0
        if s<.06:continue
        y+=0 if u<.35 else 1900*(u-.35)**2;w_,h_=hap(d,x,y,tx,(210,56,44) if u<0 else (150,146,160),s,70)
        if u>0:q=min(1,u/.15);d.line([(x-w_-14,y+18),(x-w_-14+(2*w_+28)*q,y+18-36*q)],fill=(255,210,31),width=16)
    return np.array(im)[...,::-1].copy()
def sahne(t):
    if t<B[0]:u=t-m(2.88);f=np.clip(t/ON*5,0,5) if u<0 else 5+u/1.15*9;return dur(buyut(kr(EL,f),1.02+.05*yum(t/B[0]),.45,.45,30),t)
    if t<B[1]:
        f=0 if t<m(8.80) else 1 if t<m(9.30) else 2;g=buyut(KU[f],1.02+.05*(t-B[0]),.5,.55,20)
        return etiketle(g,[(270,560,'Tatlı mı?',(91,50,196),t-m(8.9)),(790,470,'Çıtır mı?',(28,110,65),t-m(9.25))])
    if t<B[2]:return ibre(t)
    if t<B[3]:u=(t-B[2])*13%18;return buyut(kr(KS_,u if u<9 else 18-u),1.04+.03*(t-B[2]),.55,.42,60)
    if t<B[4]:return buyut(kr(BO,(t-m(15.1))/.36),1.03+.03*(t-B[3]),.5,.45,40)
    if t<B[5]:return etiketle(buyut(KU[0],1.02+.03*(t-B[4]),.5,.6,130),[(270,650,'Yorgunum',(91,50,196),t-m(20.1)),(800,590,'Sıkıldım',(28,110,65),t-m(20.65)),(530,475,'Stresliyim',(214,92,52),t-m(21.25))])
    if t<B[6]:return KP(t-B[5])
    if t<B[7]:u=(t-B[6])/(B[7]-B[6]);return buyut(kr(FI,yum(u*1.08)*18.4),1.0+.03*u,.5,.75,130)
    if t<B[8]:return buyut(kr(DO,(t-B[7]-.1)/1.3*14),1.0+.16*yum((t-B[7])/(B[8]-B[7])),.42,.5,30)
    if t<B[9]:return yargi(buyut(KU[1],1.02+.03*(t-B[8]),.5,.6,60),t)
    if t<B[10]:return buyut(kr(BY,(t-B[9])/.85*12),1.0+.06*(t-B[9]),.45,.42,60)
    if t<B[11]:return telefon(takip_ui(t,float(np.exp(-((t-GN)/.09)**2)),t>=GN),1,0,1.0+.05*(t-B[10]),t)
    return buyut(DG[int((t-B[11])*17)%16],1.0+.03*(t-B[11]),.45,.45,60)
# --- yazilar
Y=[([('Dur,',-9,1),('bir',1.64,0),('saniye.',1.98,0)],2.84),([('Şimdi',2.88,0),('ağzına',3.22,1)],3.68),([('ne',3.7,1),('atıyorsun?',3.92,1)],5.64),([('Bırakmana',5.66,0),('gerek',6.2,0),('yok.',6.54,1)],7.18),([('Sadece',7.2,0),('fark',7.7,1),('et.',8.0,1)],8.78),([('Tadı',8.8,1),('nasıl?',9.24,0)],10.61),
([('Acıktın',10.65,1),('mı,',11.36,0)],11.82),([('yoksa',11.86,0),('elin',12.38,1)],12.8),([('kendiliğinden',12.82,1),('mi',13.58,0),('gitti?',13.84,0)],14.98),([('Biliyor',15.0,0),('musun,',15.38,0)],16.28),([('çoğu',16.3,0),('zaman',16.62,0)],16.9),([('bunu',16.92,0),('düşünmeyiz',17.32,1),('bile.',17.92,0)],18.99),
([('Oysa',19.0,0)],19.95),([('o',19.98,0),('küçük',20.2,1),('an',20.46,1)],20.72),([('bize',20.74,0),('bir',20.96,0),('şey',21.16,0),('anlatıyor.',21.32,1)],23.08),([('Ben',23.1,0),('Zeynep.',23.46,1)],24.29),([('Theta',24.3,1),('Healing',24.62,1),('eğitmeniyim.',25.02,0)],26.23),
([("TrioFit24'te",26.25,1)],27.89),([('beslenmeyle',27.9,1),('ilgili',28.58,0)],29.04),([('farkındalık',29.06,1),('ve',29.72,0),('dönüşüm',29.88,1)],30.28),([('desteği',30.3,0),('sunuyorum.',30.7,0)],31.98),([('Burada',32.0,0),('yaşadığımız',32.64,0)],33.32),([('o',33.34,0),('küçük',33.56,0),('kriz',33.86,1),('anlarına',34.1,1)],35.09),([('birlikte',35.1,1),('bakacağız.',35.46,0)],36.95),
([('Suçlamadan,',36.97,1)],38.08),([('yasaklamadan,',38.1,1)],39.37),([('sadece',39.4,0),('merak',39.96,1),('ederek.',40.4,1)],41.88),([('Takip',41.9,1),('et.',42.3,0)],42.98),([('Yarın',43.0,1)],43.74),([('tabağındaki',43.76,0),('duygularınla',44.44,1)],45.14),([('tanışıyoruz.',45.16,0)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
html=lambda ws,n:'<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
ok=lambda y:f'<svg width=92 height=92 viewBox="0 0 100 100" style="{"" if y else "transform:scaleX(-1)"}"><path d="M86 50 A36 36 0 1 1 50 14" fill=none stroke="#ffd21f" stroke-width=13 stroke-linecap=round /><path d="M44 -6 L74 14 L44 34 Z" fill="#ffd21f" transform="translate(4 0)"/></svg>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['m']='<div id=m>TrioFit<b>24</b></div>'
say['t']='<div id=t>Zeynep Gökçen Düzova</div>'
for q,x in dict(a='<b>Bırakmana</b> gerek yok',b='Otomatik <b>pilot?</b>',c='Kase ne ara <b>azaldı?</b>',d='<b>Farkındalık</b> + dönüşüm',e='O küçük <b>kriz anları</b>',f='Sadece <b>merak</b>').items():say[q]=f'<div id=r class=ye><span>{x}</span></div>'
json.dump(say,open(W+'/yazi.json','w'))
js=open(__file__.replace('zeynep_01_tanisma','esra_04_telefon')).read();a=js.index('r"""const')+4;js=js[a:js.index('"""',a)]
js=js.replace('#m{','#g{position:absolute;left:330px;top:560px;background:#fff;color:#1c3a2a;font-size:56px;padding:20px 38px;border-radius:44px}#g:after{content:"";position:absolute;left:90px;bottom:-34px;border:20px solid transparent;border-top-color:#fff}#r{display:flex;align-items:center;gap:22px;top:1230px!important;font-size:58px!important}.ye{background:#5b32c4!important}.ki{background:#d2382c!important}#m{',1)
open(W+'/yazi.js','w').write(js);subprocess.run(['node',W+'/yazi.js',W],check=True);YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32);r=np.where(a[...,3].max(1)>0)[0];YZ[k]=(r[0],r[-1]+1,a[r[0]:r[-1]+1,:,:3],a[r[0]:r[-1]+1,:,3:]/255.)
def bas(im,k,o=1.):y0,y1,c_,a=YZ[k];a=a*o;im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
TK0=T-D['kap']   # kapanis: Esra'nin fotografi
def kare(i):
    t=i/30
    if t>=TK0:return KP(t-TK0)
    g=sahne(t)
    for q,a_,b_ in(('a',5.66,7.18),('b',12.4,14.98),('c',16.3,18.99),('d',29.06,31.98),('e',33.5,36.95),('f',39.96,41.88)):
        if m(a_)<=t<m(b_):bas(g,q)
    if B[5]<=t<B[6]:
        for j,d in enumerate(DU):
            if d[0]<=t<d[1]:bas(g,str(j))
        return g
    if B[6]<=t<B[7]:bas(g,'t')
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
