"""8. gun: sporu biraktiran 3 hata. Video yok; 3D (../blender/hata.py) + Esra'nin ses kaydi. Takvim tikleri burada cizilir.
python3 kurgu.py <calisma> <kareler: takvim,sayi,fidan,halter,yuru,tabak> <cikti.mp4> [onizleme saniyeleri, virgullu]"""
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
TV=oku('takvim')[0];SY=oku('sayi');FI=oku('fidan');HL={k:q[:,::-1].copy() for k,q in oku('halter').items()};YU=oku('yuru');TB=oku('tabak')
YY=np.arange(1920,dtype=np.float32)[:,None,None];GOL=1-.42*(1-np.clip((YY-120)/330,0,1)**1.3)
def buyut(q,z=1.,cx=.5,cy=.5,dy=0):   # cx,cy: yakinlasmanin merkezi (0-1)
    k=1080/q.shape[1]*z;g=cv2.warpAffine(q,np.float32([[k,0,cx*1080*(1-z)],[0,k,cy*1920*(1-z)+dy]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    g=cv2.addWeighted(g,1.45,cv2.GaussianBlur(g,(0,0),2.2),-.45,0);return (g*GOL).astype(np.uint8)
FT=lambda b,w='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',b)
# --- takvim: 28 gun, tikler kurguda
KS=np.float32(json.load(open(R+'/takvim/kose.json')))*[TV.shape[1],TV.shape[0]];TW,TH=1200,1290;TM=cv2.getPerspectiveTransform(np.float32([[0,0],[TW,0],[TW,TH],[0,TH]]),np.float32(KS))
def takvim_ui(tik,bos=0.):   # tik: kac gun isaretli (kesirli); bos: bos kalan gunlerin soluklugu
    im=Image.new('RGB',(TW,TH),(253,250,242));d=ImageDraw.Draw(im);d.rounded_rectangle((50,46,TW-50,196),34,fill=(28,110,65));d.text((TW/2,122),'SPOR TAKVİMİM',font=FT(78),fill='white',anchor='mm')
    for i,g in enumerate(('Pt','Sa','Ça','Pe','Cu','Ct','Pz')):d.text((50+(i+.5)*(TW-100)/7,250),g,font=FT(44,'Bold'),fill=(120,135,125),anchor='mm')
    w=(TW-100)/7
    for i in range(28):
        x,y=50+(i%7)*w,296+(i//7)*w*1.5;d.rounded_rectangle((x+8,y+8,x+w-8,y+w*1.5-10),22,fill=(255,243,205) if i<tik else (243,238,226),outline=(228,219,200),width=3);d.text((x+26,y+18),str(i+1),font=FT(36,'Bold'),fill=(130,140,130))
        q=min(1,max(0,tik-i));cx,cy=x+w/2,y+w*.86
        if q>0:
            P=[(cx-40,cy+2),(cx-12,cy+32),(cx+44,cy-34)];a=min(1,q/.35);d.line([P[0],(P[0][0]+(P[1][0]-P[0][0])*a,P[0][1]+(P[1][1]-P[0][1])*a)],fill=(28,110,65),width=19)
            if q>.35:a=(q-.35)/.65;d.line([P[0],P[1],(P[1][0]+(P[2][0]-P[1][0])*a,P[1][1]+(P[2][1]-P[1][1])*a)],fill=(28,110,65),width=19,joint='curve')
        elif bos>0:
            b_=min(1,max(0,bos*24-(i-4)));c_=tuple(int(243+(v-243)*b_) for v in(200,190,172))
            if b_>0:d.line([(cx-30,cy),(cx+30,cy)],fill=c_,width=12)
    return np.array(im)[...,::-1]
def takvim(tik,bos,z,cx,cy,dy=0):
    g=TV.astype(np.float32);u=cv2.warpPerspective(takvim_ui(tik,bos),TM,(TV.shape[1],TV.shape[0]),flags=cv2.INTER_AREA).astype(np.float32);mk=cv2.warpPerspective(np.full((TH,TW),255,np.uint8),TM,(TV.shape[1],TV.shape[0]),flags=cv2.INTER_AREA).astype(np.float32)[...,None]/255
    return buyut((g*(1-mk)+mk*u*np.clip(g/KGT,0,1.04)).clip(0,255).astype(np.uint8),z,cx,cy,dy)
SF=cv2.imread(W+'/salata.jpg')   # gercek fotograf (CC0): kaynak paylasim.txt icinde
def salata(w,h,z,cx=.475,cy=.485):
    H_,W_=SF.shape[:2];k=max(w/W_,h/H_)*z*(1.0 if h>1000 else 1.28);x=np.clip(cx*W_*k-w/2,0,W_*k-w);y=np.clip(cy*H_*k-h/2,0,H_*k-h);g=cv2.warpAffine(SF,np.float32([[k,0,-x],[0,k,-y]]),(w,h),flags=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA)
    return cv2.addWeighted(g,1.08,cv2.GaussianBlur(g,(0,0),2.),-.08,0)
KGT=np.percentile(TV[int(KS[0,1])+60:int(KS[2,1])-60,int(KS[0,0])+60:int(KS[2,0])-60].reshape(-1,3),90,axis=0).astype(np.float32)
B=[m(q) for q in(6.65,9.32,11.45,12.13,18.1,18.87,21.58,24.42,25.07,31.2,35.76,36.77,38.36)];RAK={1:(.245,.565),2:(.5,.53),3:(.755,.49)}
def rakam(n,t,q):u=t-q;return buyut(SY[26],2.45+.15*min(1,u)+.45*np.exp(-u*14),*RAK[n])
def sahne(t):
    if t<B[0]:
        tk=float(np.clip((t-m(1.6))/.38,0,4));bs=yum((t-m(4.9))/1.0);return takvim(tk,bs,1.0+.10*yum(t/B[0]),.5,.42)
    if t<B[1]:u=(t-B[0])/(B[1]-B[0]);return takvim(4,1,1.75-.12*u,.18,.80)
    if t<B[2]:u=(t-B[1])/(B[2]-B[1]);return buyut(SY[int(np.clip((t-m(9.42))*30,0,26))],1.12+.06*u,.5,.55)
    if t<B[3]:return rakam(1,t,B[2])
    if t<B[4]:
        f=int(np.clip(5*yum((t-m(13.9))/1.4),0,5)) if t<m(16.4) else int(round(5+25*yum((t-m(16.45))/1.35)));return buyut(FI[f],1.0+.05*(t-B[3])/(B[4]-B[3]),.5,.6)
    if t<B[5]:return rakam(2,t,B[4])
    if t<B[6]:u=(t-B[5])/(B[6]-B[5]);return buyut(HL[int(round((t-B[5])*30))%36],1.0+.06*u,.5,.55)
    if t<B[7]:return buyut(YU[int(round((t-B[6])*30))%24],1.0+.04*(t-B[6]),.5,.5)
    if t<B[8]:return rakam(3,t,B[7])
    if t<m(26.58):return buyut(TB[0],1.10+.05*(t-B[8]),.45,.50)
    if t<m(27.22):return buyut(YU[int(round((t-m(26.58))*30))%24],1.03+.05*(t-m(26.58)),.5,.5)
    if t<m(28.42):u=t-m(27.22);return (salata(1080,1920,1.0+.04*u+.10*np.exp(-u*10))*GOL).astype(np.uint8)
    if t<B[9]:   # iki oyuncu: ustte hareket, altta gercek tabak
        u=t-m(28.42);k=yum(u/.35);a=buyut(YU[int(round(u*30))%24],1.0+.02*u,.5,.5);g=np.empty((1920,1080,3),np.uint8);h=int(1920-960*k);g[:h]=a[int(30*k):int(30*k)+h] if h+int(30*k)<=1920 else a[1920-h:]
        if h<1920:g[h:]=salata(1080,960,1.0+.03*u)[:1920-h];g[max(0,h-5):h+5]=255
        return g
    if t<B[10]:
        for n,q in((3,34.4),(2,33.72),(1,32.98)):
            if t>=m(q):return rakam(n,t,m(q))
        return buyut(SY[26],1.12+.05*(t-B[9]),.5,.55)
    if t<B[11]:return takvim(4,0,1.04,.5,.42)
    if t<B[12]:return buyut(YU[int(round((t-B[11])*30))%24],1.04+.04*(t-B[11]),.5,.5)
    return takvim(float(np.clip(4+(t-m(38.42))/.055,4,28)),0,1.04+.05*(t-B[12]),.5,.42)
# --- yazilar
Y=[([('Spora',-9,0),('kaç',2.05,1),('kere',2.38,1),('başladın?',2.63,0)],3.92),([('Peki,',3.95,0)],4.8),([('kaç',4.85,1),('kere',5.17,1),('bıraktın?',5.47,0)],6.65),([('Sorun',6.72,0),('sende',7.38,1),('değil,',7.92,1)],8.65),([('çoğu',8.7,0),('zaman',9.02,0)],9.42),([('şu',9.44,0),('üç',9.72,1),('hatada.',9.95,1)],11.45),
([('Çok',12.15,1),('fazla',12.48,1),('beklemek.',12.82,1)],13.9),([('İlk',13.95,0),('haftadan',14.28,1)],14.9),([('her',14.92,0),('şey',15.27,0),('değişmez.',15.48,1)],16.4),([('Küçük',16.45,1),('küçük',16.78,1),('başla.',17.03,0)],18.1),
([('İsteksiz',18.9,1),('günde',19.58,0)],19.96),([('kendini',19.98,0),('zorlamak.',20.43,1)],21.58),([('O',21.6,0),('gün',21.82,0),('5',22.03,1),('dakika',22.27,1)],22.66),([('yürü,',22.68,1),('yeterli.',23.05,0)],24.42),
([('Tabağı',25.1,1),('unutmak.',25.53,1)],26.55),([('Hareket',26.62,1),('ve',27.08,0)],27.22),([('dengeli',27.24,1),('beslenme',27.68,1)],28.42),([('aynı',28.44,0),('ekibin',28.88,0)],29.46),([('iki',29.48,1),('oyuncusu.',29.78,1)],31.2),([('Sende',31.25,0),('hangisi',31.68,1),('vardı?',32.03,0)],32.95),
([('Kaydet!',35.8,1)],36.77),([('Bu',36.82,0),('kez',37.02,1),('başlarken',37.28,1)],38.36),([('aklında',38.42,1),('bulunsun.',38.83,1)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
html=lambda ws,n:'<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
ok=lambda y:f'<svg width=92 height=92 viewBox="0 0 100 100" style="{"" if y else "transform:scaleX(-1)"}"><path d="M86 50 A36 36 0 1 1 50 14" fill=none stroke="#ffd21f" stroke-width=13 stroke-linecap=round /><path d="M44 -6 L74 14 L44 34 Z" fill="#ffd21f" transform="translate(4 0)"/></svg>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['m']='<div id=m>TrioFit<b>24</b></div>'
say['t']='<div id=t>Esra Gökçen</div>'
for q,x in dict(h1='<b>1.</b> Çok fazla beklemek',h2='<b>2.</b> Kendini zorlamak',h3='<b>3.</b> Tabağı unutmak',f1='<b>1.</b> hafta',f2='Küçük küçük, <b>adım adım</b>',ek='Hareket <b>+</b> dengeli beslenme',s1='<b>1</b> Çok fazla beklemek',s2='<b>2</b> Kendini zorlamak',s3='<b>3</b> Tabağı unutmak').items():say[q]=f'<div id=r><span>{x}</span></div>'
say['no']='<div id=r class=ki><span>✕ Sorun sende değil</span></div>'
for q in range(6):say[f'd{q}']=f'<div id=r class=ye><span>{q} dakika yürüyüş</span></div>'
json.dump(say,open(W+'/yazi.json','w'))
js=open(__file__.replace('esra_08_hata','esra_04_telefon')).read();a=js.index('r"""const')+4;js=js[a:js.index('"""',a)]
js=js.replace('#m{','#g{position:absolute;left:330px;top:560px;background:#fff;color:#1c3a2a;font-size:56px;padding:20px 38px;border-radius:44px}#g:after{content:"";position:absolute;left:90px;bottom:-34px;border:20px solid transparent;border-top-color:#fff}#r{display:flex;align-items:center;gap:22px;top:1230px!important;font-size:58px!important}.ye{background:#1c6e41!important}.ki{background:#d2382c!important}#m{',1)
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
    a,b=m(35.7),m(36.0)
    if t<a:return
    u=min(1,(t-a)/.3);k=.56*(1+2.7*(u-1)**3+1.7*(u-1)**2)*(1-.13*np.exp(-((t-b)/.07)**2));q=cv2.resize(DG[int(t>=b)],None,fx=max(k,.02),fy=max(k,.02),interpolation=cv2.INTER_AREA)
    h,w=q.shape[:2];X,Y_=520-w//2,1395-h//2;al=q[...,3:]/255*min(1,u*2);g[Y_:Y_+h,X:X+w]=(g[Y_:Y_+h,X:X+w]*(1-al)+q[...,:3]*al).astype(np.uint8)
def kare(i):
    t=i/30;g=sahne(t)
    if B[3]<=t<m(13.9):bas(g,'h1')
    if m(13.9)<=t<m(16.4):bas(g,'f1')
    if m(16.4)<=t<B[4]:bas(g,'f2')
    if B[5]<=t<B[6]:bas(g,'h2')
    if B[6]<=t<B[7]:bas(g,f'd{int(np.clip(1+(t-B[6])/(m(23.2)-B[6])*4,1,5))}')
    if B[8]<=t<m(26.6):bas(g,'h3')
    if m(28.8)<=t<B[9]:bas(g,'ek')
    for q,a_,b_ in(('s1',32.98,33.72),('s2',33.72,34.4),('s3',34.4,35.76)):
        if m(a_)<=t<m(b_):bas(g,q)
    if B[0]<=t<B[2]:bas(g,'t')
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
