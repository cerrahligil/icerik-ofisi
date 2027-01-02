"""10. gun: ogle molasinda 10 dakika yuruyus. Video yok; 3D (../blender/mola.py) + Esra'nin ses kaydi. Saat ibreleri ve haritadaki yol burada cizilir.
python3 kurgu.py <calisma> <kareler: saat,harita,masa,yemek,sandalye,yan,iki> <cikti.mp4> [onizleme saniyeleri, virgullu]"""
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
AYN=lambda d:{k:q[:,::-1].copy() for k,q in oku(d).items()}
SA=oku('saat')[0];HR=oku('harita')[0];MA,YE,IK=[AYN(q) for q in('masa','yemek','iki')];SN=oku('sandalye');YB=oku('yan');YA={k:q[:,::-1].copy() for k,q in YB.items()}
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
def gonder_ui(u,bas,ok):
    im=Z2.copy();d=ImageDraw.Draw(im);d.text((380,150),'Videoyu gönder',font=FT(66),fill=(22,40,32),anchor='mm');im.paste(KUC,(210,240));d.rounded_rectangle((206,236,554,850),30,outline=(28,110,65),width=8);d.ellipse((310,470,450,610),fill=(255,255,255));d.polygon([(360,502),(360,578),(420,540)],fill=(28,110,65))
    for i,(ad,r) in enumerate((('Yarınki yol arkadaşım',(244,206,92)),)):
        y=1010;d.rounded_rectangle((50,y-90,710,y+90),46,fill=(255,255,255),outline=(28,110,65),width=5);d.ellipse((80,y-60,200,y+60),fill=r);d.ellipse((118,y-38,162,y+6),fill=(120,78,32));d.pieslice((98,y+10,182,y+94),180,360,fill=(120,78,32))
        d.text((228,y-18),ad,font=FT(41),fill=(22,40,32),anchor='lm');d.text((228,y+36),'Mola 12:00, yürüyoruz!' ,font=FT(33,'Medium'),fill=(90,110,100),anchor='lm')
    s=1-.07*bas;w,h=310*s,82*s;d.rounded_rectangle((380-w,1310-h,380+w,1310+h),int(80*s),fill=(255,210,31) if ok else (28,110,65))
    if ok:d.line([(150,1312),(178,1340),(226,1282)],fill=(20,30,24),width=16,joint='curve')
    else:d.polygon([(500,1262),(604,1310),(500,1358),(518,1318),(560,1310),(518,1302)],fill='white')
    d.text((440 if ok else 330,1310),'Gönderildi' if ok else 'Gönder',font=FT(60),fill=(20,30,24) if ok else 'white',anchor='mm');return np.array(im)[...,::-1]
_f=buyut(IK[4],1.05);KUC=Image.fromarray(cv2.resize(_f[0:1920],(340,606),interpolation=cv2.INTER_AREA)[...,::-1])
def telefon(ui,isik,tit,zoom,t):
    b=TK*(1-isik)+TA*isik
    b=b*(1-MK)+TK*MK
    if ui is not None:
        q=cv2.warpPerspective(ui,HM,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32);b=b*(1-MK*isik)+MK*isik*(255-(255-q*.97)*(255-TK*.38)/255)
    k=zoom;dx=4*tit*np.sin(t*2*np.pi*23);a=.35*tit*np.sin(t*2*np.pi*19)*np.pi/180
    M=np.float32([[k*np.cos(a),-k*np.sin(a),0],[k*np.sin(a),k*np.cos(a),0]]);p=M[:,:2]@np.float32([430,1000]);M[:,2]=np.float32([500+dx,912])-p
    return (cv2.warpAffine(b.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)*GOL2).astype(np.uint8)
B=[m(q) for q in(5.77,6.98,9.33,12.05,13.3,15.06,16.92,18.86,22.89,24.35,27.08,28.88)];GN=m(29.55)+.15
KF=lambda K,t:K[int(round(t*30))%24]
# --- saat: ibre + dilim, kadran duzlemine cizilip oturtulur
KS=np.float32(np.float32(json.load(open(R+'/saat/kose.json')))*[SA.shape[1],SA.shape[0]]);TW=1200;TM=cv2.getPerspectiveTransform(np.float32([[0,0],[TW,0],[TW,TW],[0,TW]]),KS)
def saat(dk,dilim,renk,z,cx,cy,dy=0):   # dk: 12:00'dan beri dakika; dilim: boyali dakika
    im=Image.new('RGBA',(TW,TW),(0,0,0,0));d=ImageDraw.Draw(im);c=TW/2;N_=lambda a,r:(c+r*np.sin(a),c-r*np.cos(a))
    if dilim>0:d.polygon([(c,c)]+[N_(2*np.pi*q/60,.95*c) for q in np.linspace(0,dilim,80)],fill=renk+(235,))
    for i in range(60):a=2*np.pi*i/60;d.line([N_(a,.90*c),N_(a,(.80 if i%15==0 else .84 if i%5==0 else .88)*c)],fill=(44,51,64,255),width=16 if i%5==0 else 5)
    for h in range(1,13):d.text(N_(2*np.pi*h/12,.68*c),str(h),font=FT(108),fill=(44,51,64,255),anchor='mm')
    for a,r,w_ in((2*np.pi*(dk/720),.44,34),(2*np.pi*dk/60,.74,24)):d.line([N_(a+np.pi,.10*c),N_(a,r*c)],fill=(44,51,64,255),width=w_);x,y=N_(a,r*c);d.ellipse((x-w_/2,y-w_/2,x+w_/2,y+w_/2),fill=(44,51,64,255))
    d.ellipse((c-34,c-34,c+34,c+34),fill=(245,138,85,255));u=np.array(im).astype(np.float32);u[...,:3]*=u[...,3:]/255;h_,w_=SA.shape[:2];u=cv2.warpPerspective(u,TM,(w_,h_),flags=cv2.INTER_AREA);al=u[...,3:]/255
    return buyut((SA*(1-al)+u[...,2::-1]).clip(0,255).astype(np.uint8),z,cx,cy,dy)
# --- harita: yol noktalari
YP=np.float32(json.load(open(R+'/harita/yol.json')))*[1080,1920]
def harita(t):
    z=1.0;g=buyut(HR,z,.5,.5,70).copy();u=(t-B[7])/(m(20.3)-B[7]);q=float(np.clip(u*2,0,2));im=Image.fromarray(g[...,::-1]);d=ImageDraw.Draw(im);P=lambda s:YP[min(60,int(round(s*60)))]+[0,70]
    n=int(np.clip(q,0,1)*15)
    for i in range(n+1):x,y=P(i/15);r=9;d.ellipse((x-r,y-r*.75,x+r,y+r*.75),fill=(245,138,85))
    x,y=P(q if q<=1 else 2-q);y-=14+10*abs(np.sin(t*9));d.ellipse((x-30,y-88,x+30,y-28),fill=(28,110,65));d.polygon([(x-25,y-44),(x+25,y-44),(x,y+6)],fill=(28,110,65));d.ellipse((x-12,y-70,x+12,y-46),fill='white')
    for s_,tx,a in((0.,'12:00' if q<1.98 else '12:10 ✓'.replace(' ✓',''),1),(1.,'5 dk',q>=.98)):
        if a:
            x,y=P(s_);x=x+125 if s_==0 else x+150;y=y+(70 if s_==0 else 10);w_=d.textlength(tx,font=FT(46))/2+26;d.rounded_rectangle((x-w_,y-40,x+w_,y+40),40,fill=(255,255,255),outline=(28,110,65),width=5);d.text((x,y),tx,font=FT(46),fill=(28,60,42),anchor='mm')
    return np.array(im)[...,::-1].copy()
def sahne(t):
    if t<B[0]:u=yum(t/(m(4.75)));dk=60*(.25*t/m(4.75)+.75*u) if t<m(4.75) else 60;return saat(min(60,dk),min(60,dk),(232,96,70),1.12+.05*t/B[0],.5,.38,60)
    if t<B[1]:u=t-B[0];f=int(u*15)%4 if u<.38 else int(np.clip(4+(u-.38)/.62*14,4,18));return buyut(MA[f],1.12+.04*u,.42,.6)
    if t<B[2]:u=t-B[1];return buyut(YE[int(np.clip(u/.62*14,0,14))],1.12+.05*u,.42,.6)
    if t<B[4]:a=yum((t-m(9.6))/1.0);return saat(10*a,10*a,(76,170,106),1.08+.10*yum((t-B[2])/2.2),.55,.0,20)
    if t<B[5]:
        k_=float(np.clip((t-m(13.88))/.18,0,1));return telefon(bildirim(t),1-k_,.6*(1-k_)*(np.sin((t-B[4])*9)>0),1.02+.05*(t-B[4]),t)
    if t<B[6]:return buyut(KF(YA,t),1.03+.03*(t-B[5]),.5,.55,20)
    if t<B[7]:return buyut(KF(YB,t),1.03+.03*(t-B[6]),.5,.55,20)
    if t<B[8]:return harita(t)
    if t<B[9]:return buyut(KF(YB,t),1.18+.05*(t-B[8]),.5,.45,40)
    if t<B[10]:u=(t-B[9])*30*.55;p=int(u)%30;return buyut(SN[p if p<=15 else 30-p],1.12+.03*(t-B[9]),.70,.65)
    if t<B[11]:return buyut(KF(IK,t),1.03+.04*(t-B[10]),.5,.55,30)
    u=(t-B[11])/(T-B[11]);return telefon(gonder_ui(t,float(np.exp(-((t-GN)/.09)**2)),t>=GN),1,0,1.0+.07*u,t)
def bildirim(t):
    im=Z2.copy();d=ImageDraw.Draw(im);d.text((380,230),'12:00',font=FT(150),fill=(22,40,32),anchor='mm')
    for i,q in enumerate((0,.16,.32,.48)):
        if t-B[4]>=q:y=430+i*200;d.rounded_rectangle((44,y,716,y+170),44,fill=(255,255,255),outline=(205,214,208),width=3);d.ellipse((74,y+37,170,y+133),fill=((245,138,85),(244,190,72),(120,176,208),(76,170,106))[i]);d.rounded_rectangle((200,y+48,(560,480,600,520)[i],y+76),14,fill=(150,164,156));d.rounded_rectangle((200,y+98,(660,620,540,650)[i],y+120),11,fill=(208,216,211))
    return np.array(im)[...,::-1]
# --- yazilar
Y=[([('Öğle',-9,0),('molan',2.08,1)],2.48),([('nereye',2.5,1),('gidiyor?',2.88,0)],3.75),([('Hiç',3.8,0),('düşündün',4.0,1),('mü?',4.52,0)],5.77),([('Masadan',5.8,1),('kalkıp',6.34,0)],6.98),([('başka',7.02,0),('bir',7.3,0),('masaya',7.48,1)],7.78),([('oturuyoruz.',7.8,0)],9.33),
([('İlk',9.38,1),('10',9.7,1),('dakikayı',10.03,1)],10.88),([('kendine',10.9,1),('ayır,',11.38,0)],12.05),([('yemekten',12.1,0),('önce',12.62,1)],13.3),([('telefona',13.34,1),('bakmadan.',13.75,0)],15.06),
([('5',15.1,1),('dakika',15.36,1)],15.78),([('uzağa',15.8,0),('yürü,',16.14,1)],16.92),([('5',16.96,1),('dakikada',17.22,1)],17.66),([('geri',17.68,0),('dön.',17.88,1)],18.86),([('Süre',18.9,0),('belli,',19.18,1)],19.89),([('yol',19.93,0),('belli.',20.13,1)],20.81),([('Düşünecek',20.85,0),('bir',21.38,0)],21.62),([('şey',21.64,0),('yok.',21.84,1)],22.89),
([('Döndüğünde',22.93,0)],23.68),([('bütün',23.7,1),('gün',24.08,1)],24.35),([('aynı',24.38,0),('sandalyede',24.76,1)],25.36),([('kalmamış',25.38,1),('olursun.',25.88,0)],27.08),([('Yarın',27.12,0),('kiminle',27.44,1)],27.84),([('yürüyeceksin?',27.86,1)],28.88),([('Videoyu',28.92,0),('ona',29.28,0),('gönder.',29.53,1)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
html=lambda ws,n:'<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
ok=lambda y:f'<svg width=92 height=92 viewBox="0 0 100 100" style="{"" if y else "transform:scaleX(-1)"}"><path d="M86 50 A36 36 0 1 1 50 14" fill=none stroke="#ffd21f" stroke-width=13 stroke-linecap=round /><path d="M44 -6 L74 14 L44 34 Z" fill="#ffd21f" transform="translate(4 0)"/></svg>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['m']='<div id=m>TrioFit<b>24</b></div>'
say['t']='<div id=t>Esra Gökçen</div>'
for q,x in dict(a='İlk <b>10 dakika</b> senin',b='<b>5 dakika</b> git',c='<b>5 dakika</b> dön',d='Süre belli, <b>yol belli</b>',f='Sandalye <b>biraz dinlensin</b>').items():say[q]=f'<div id=r class=ye><span>{x}</span></div>'
json.dump(say,open(W+'/yazi.json','w'))
js=open(__file__.replace('esra_10_mola','esra_04_telefon')).read();a=js.index('r"""const')+4;js=js[a:js.index('"""',a)]
js=js.replace('#m{','#g{position:absolute;left:330px;top:560px;background:#fff;color:#1c3a2a;font-size:56px;padding:20px 38px;border-radius:44px}#g:after{content:"";position:absolute;left:90px;bottom:-34px;border:20px solid transparent;border-top-color:#fff}#r{display:flex;align-items:center;gap:22px;top:1230px!important;font-size:58px!important}.ye{background:#1c6e41!important}.ki{background:#d2382c!important}#m{',1)
open(W+'/yazi.js','w').write(js);subprocess.run(['node',W+'/yazi.js',W],check=True);YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32);r=np.where(a[...,3].max(1)>0)[0];YZ[k]=(r[0],r[-1]+1,a[r[0]:r[-1]+1,:,:3],a[r[0]:r[-1]+1,:,3:]/255.)
def bas(im,k,o=1.):y0,y1,c_,a=YZ[k];a=a*o;im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
def kare(i):
    t=i/30;g=sahne(t)
    for q,a_,b_ in(('a',10.0,13.3),('b',15.06,16.92),('c',16.92,18.86),('d',20.0,22.89),('f',24.5,27.08)):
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
