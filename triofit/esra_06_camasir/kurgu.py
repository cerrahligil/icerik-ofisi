"""6. gun: camasir asarken hareket. Video yok; 3D (../blender/balkon.py) + Esra'nin ses kaydi. Sondaki telefon 4. bolumden.
python3 kurgu.py <calisma> <kareler: makine,ip,egil,topuk,as + _m maskeleri> <cikti.mp4> [onizleme saniyeleri]"""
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
MA=oku('makine');TO=doldur('topuk');EG=doldur('egil');AS=doldur('as',0,47);AE=doldur('as',0,999,60);IP=oku('ip')[0];YA=doldur('yanlis')
for f in YA.values():   # kazagin karanlikta kalan ic yuzu siyah gorunmesin
    h_,w_=f.shape[:2];q=f[int(.36*h_):int(.55*h_),int(.6*w_):int(.86*w_)];M=((q.max(2)<95)&(q[...,2].astype(int)>q[...,1]+7)).astype(np.uint8)*255
    M=cv2.GaussianBlur(cv2.morphologyEx(M,cv2.MORPH_OPEN,np.ones((3,3))),(5,5),0)[...,None]/255.;q[:]=(q*(1-M)+np.array([168,132,146])*M).astype(np.uint8)
YY=np.arange(1920,dtype=np.float32)[:,None,None];GOL=1-.42*(1-np.clip((YY-120)/330,0,1)**1.3)
def buyut(q,z=1.,cx=.5,cy=.5):   # cx,cy: yakinlasmanin merkezi (0-1)
    k=1080/q.shape[1]*z;g=cv2.warpAffine(q,np.float32([[k,0,cx*1080*(1-z)],[0,k,cy*1920*(1-z)]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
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
def gonder_ui(u,bas,ok):
    im=Z2.copy();d=ImageDraw.Draw(im);d.text((380,150),'Videoyu gönder',font=FT(66),fill=(22,40,32),anchor='mm');im.paste(KUC,(210,240));d.rounded_rectangle((206,236,554,850),30,outline=(28,110,65),width=8);d.ellipse((310,470,450,610),fill=(255,255,255));d.polygon([(360,502),(360,578),(420,540)],fill=(28,110,65))
    for i,(ad,r) in enumerate((('Ev halkı',(244,206,92)),)):
        y=1010;d.rounded_rectangle((50,y-90,710,y+90),46,fill=(255,255,255),outline=(28,110,65),width=5);d.ellipse((80,y-60,200,y+60),fill=r);d.ellipse((118,y-38,162,y+6),fill=(120,78,32));d.pieslice((98,y+10,182,y+94),180,360,fill=(120,78,32))
        d.text((228,y-18),ad,font=FT(50),fill=(22,40,32),anchor='lm');d.text((228,y+36),'Çamaşırı kim asıyorsa :)' ,font=FT(33,'Medium'),fill=(90,110,100),anchor='lm')
    s=1-.07*bas;w,h=310*s,82*s;d.rounded_rectangle((380-w,1310-h,380+w,1310+h),int(80*s),fill=(255,210,31) if ok else (28,110,65))
    if ok:d.line([(150,1312),(178,1340),(226,1282)],fill=(20,30,24),width=16,joint='curve')
    else:d.polygon([(500,1262),(604,1310),(500,1358),(518,1318),(560,1310),(518,1302)],fill='white')
    d.text((440 if ok else 330,1310),'Gönderildi' if ok else 'Gönder',font=FT(60),fill=(20,30,24) if ok else 'white',anchor='mm');return np.array(im)[...,::-1]
_f=buyut(AS[47],1.25,.5,.35);KUC=Image.fromarray(cv2.resize(_f[0:1920],(340,606),interpolation=cv2.INTER_AREA)[...,::-1])
def telefon(ui,isik,tit,zoom,t):
    b=TK*(1-isik)+TA*isik
    b=b*(1-MK)+TK*MK
    if ui is not None:
        q=cv2.warpPerspective(ui,HM,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32);b=b*(1-MK*isik)+MK*isik*(255-(255-q*.97)*(255-TK*.38)/255)
    k=zoom;dx=4*tit*np.sin(t*2*np.pi*23);a=.35*tit*np.sin(t*2*np.pi*19)*np.pi/180
    M=np.float32([[k*np.cos(a),-k*np.sin(a),0],[k*np.sin(a),k*np.cos(a),0]]);p=M[:,:2]@np.float32([430,1000]);M[:,2]=np.float32([500+dx,912])-p
    return (cv2.warpAffine(b.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)*GOL2).astype(np.uint8)
B=[m(q) for q in(6.2,10.2,12.4,14.25,17.55,19.75,21.5,26.6,28.15,30.1)];GN=m(33.15)
def sahne(t):
    if t<B[0]:return buyut(MA[int(t*30*.62)%24],1.0+.10*yum(t/B[0]),.56,.60)
    if t<B[1]:u=(t-B[0])/(B[1]-B[0]);return buyut(IP,1.16-.13*yum(u),.5,.42)
    if t<B[2]:u=(t-B[1])/(B[2]-B[1]);return buyut(EG[int(round(36*(1-yum((u-.25)/.75))))],1.0+.03*u,.4,.8)
    if t<B[3]:return buyut(TO[int(round(30*np.clip((t-m(12.85))/.85,0,1)))],1.02+.05*(t-B[2])/(B[3]-B[2]),.4,.6)
    if t<B[4]:return buyut(AS[int(round(24+23*np.clip((t-B[3]-.35)/(m(15.75)-B[3]-.35),0,1)))],1.0+.07*yum((t-B[3])/(B[4]-B[3])),.42,.35)
    if t<B[5]:return buyut(TO[int(round(30*(1-np.clip((t-m(17.95))/1.25,0,1))))],1.07-.04*(t-B[4])/(B[5]-B[4]),.4,.6)
    if t<B[6]:u=(t-B[5])/(B[6]-B[5]);return buyut(IP,1.42,.25+.35*yum(u),.36)
    if m(24.27)<=t<B[7]:u=(t-m(24.27))/(B[7]-m(24.27));return buyut(YA[int(round(16+20*yum(u/.6)))],1.0+.04*u,.4,.6)
    if t<B[7]:return buyut(EG[int(round(36*yum((t-B[6]-.15)/(m(23.7)-B[6]))))],1.0+.10*yum((t-m(23.7))/2.5),.45,.62)
    if t<B[8]:u=(t-B[7])/(B[8]-B[7]);return buyut(IP,1.03+.05*u,.5,.42)
    if t<B[9]:u=(t-B[8])/(B[9]-B[8]);return buyut(AE[int(round(60+40*yum(u)))],1.0+.05*u,.42,.4)
    u=(t-B[9])/(T-B[9]);return telefon(gonder_ui(u,float(np.exp(-((t-GN)/.09)**2)),t>=GN),1,0,1.0+.07*u,t)
# --- yazilar
Y=[([('Bir',-9,0),('makine',2.15,0),('çamaşır',2.5,1)],3.3),([('Acaba',3.66,0),('kaç',4.1,1),('hareket',4.4,1),('eder?',4.85,0)],5.9),([('20',6.25,1),('parça',6.6,1),('varsa',7.05,0)],7.8),([('bu',8.05,0),('20',8.2,1),('hareket',8.46,1),('demektir',8.85,0)],10.0),
([('Şimdi',10.25,0),('parçayı',10.6,0),('eline',11.2,1),('al',11.65,1)],12.1),([('parmak',12.45,1),('ucuna',12.9,1),('yüksel',13.3,0)],14.1),([('kolunu',14.3,0),('yukarı',14.9,1),('uzat',15.28,1)],15.78),([('ve',15.8,0),('as!',16.1,1)],17.2),
([('Topuklarını',17.6,0),('yavaşça',18.2,1),('indir',18.75,0)],19.6),([('sıradaki',19.8,1),('gelsin',20.3,0)],21.2),([('Sepete',21.55,0),('eğilirken',22.1,0)],22.95),([('dizlerini',22.97,1),('bük',23.6,1)],24.1),([('yükü',24.3,0),('belinden',24.78,0),('alma!',25.38,1)],26.3),
([('Çamaşırlar',26.65,0),('asıldı',27.35,1)],28.1),([('sen',28.2,0),('de',28.5,0),('esnedin',28.66,1)],29.8),([('Evde',30.15,0),('çamaşırı',30.7,1)],31.3),([('kim',31.32,0),('asıyorsa',31.5,1)],32.18),([('bu',32.2,0),('videoyu',32.5,0),('ona',32.88,0),('gönder',33.1,1)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
html=lambda ws,n:'<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
ok=lambda y:f'<svg width=92 height=92 viewBox="0 0 100 100" style="{"" if y else "transform:scaleX(-1)"}"><path d="M86 50 A36 36 0 1 1 50 14" fill=none stroke="#ffd21f" stroke-width=13 stroke-linecap=round /><path d="M44 -6 L74 14 L44 34 Z" fill="#ffd21f" transform="translate(4 0)"/></svg>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['m']='<div id=m>TrioFit<b>24</b></div>'
say['t']='<div id=t>Esra Gökçen</div>'
K2=list(range(0,21))
for q in K2:say[f'n{q}']=f'<div id=r><span><b>{q}</b> parça</span></div>'
say['h']='<div id=r><span><b>20</b> parça = <b>20</b> hareket</span></div>';say['s1']='<div id=r><span><b>1</b> / 20 ✓</span></div>';say['s2']='<div id=r><span><b>2</b> / 20</span></div>';say['s20']='<div id=r><span><b>20</b> / 20 ✓</span></div>'
say['ok']='<div id=r class=ye><span>✓ Dizlerini bük</span></div>';say['no']='<div id=r class=ki><span>✕ Belinden alma</span></div>'
json.dump(say,open(W+'/yazi.json','w'))
js=open(__file__.replace('esra_06_camasir','esra_04_telefon')).read();a=js.index('r"""const')+4;js=js[a:js.index('"""',a)]
js=js.replace('#m{','#g{position:absolute;left:330px;top:560px;background:#fff;color:#1c3a2a;font-size:56px;padding:20px 38px;border-radius:44px}#g:after{content:"";position:absolute;left:90px;bottom:-34px;border:20px solid transparent;border-top-color:#fff}#r{display:flex;align-items:center;gap:22px;top:1230px!important;font-size:58px!important}.ye{background:#1c6e41!important}.ki{background:#d2382c!important}#m{',1)
open(W+'/yazi.js','w').write(js);subprocess.run(['node',W+'/yazi.js',W],check=True);YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32);r=np.where(a[...,3].max(1)>0)[0];YZ[k]=(r[0],r[-1]+1,a[r[0]:r[-1]+1,:,:3],a[r[0]:r[-1]+1,:,3:]/255.)
def bas(im,k,o=1.):y0,y1,c_,a=YZ[k];a=a*o;im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
def kare(i):
    t=i/30;g=sahne(t)
    if B[0]<=t<m(8.15):bas(g,f'n{int(np.clip((t-m(6.35))/.052,0,20))}')
    if m(8.15)<=t<B[1]:bas(g,'h')
    if B[5]<=t<B[6]:bas(g,'s1' if t<m(20.0) else 's2')
    if m(23.0)<=t<m(24.27):bas(g,'ok')
    if m(24.27)<=t<B[7]:bas(g,'no')
    if m(27.35)<=t<B[8]:bas(g,'s20')
    if B[1]<=t<B[3]:bas(g,'t')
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
