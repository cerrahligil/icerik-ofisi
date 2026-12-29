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
say['t']='<div id=t>Esra Gökçen · TrioFit24</div>'
say['r1']='<div id=r><b>10</b> tekrar</div>'; say['r2']='<div id=r>2. set · <b>10</b> tekrar</div>'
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
# Giris (v4): Blender ile 3B kahve. ../blender/kahve.py: SAHNE=2 dokme cekimi <calisma>/kahve3b/b, cekirdekli cekim <calisma>/kahve3b/a (kare kare png)
# (klasor, bas, bit, kahve yuzeyi: ilk ve son karedeki x,y,olcek 1080x1920 icinde; None = duman yok)
KH=[('b',0,2.0,None),('a',2.0,m(6.62),((587,1100,1.07),(595,1075,1.26)))]
def duman(g,t,x0,y0,k):  # yukari kivrilarak cikan iki ince duman
    H_,W_=560,420; y,x=np.mgrid[0:H_,0:W_].astype(np.float32); u=1-y/H_; a=0
    for x1,f_,g_ in((-42,0,1),(38,2.1,.85)):
        c_=W_/2+x1+u**1.1*(46*np.sin(5.2*u-1.7*t+f_)+22*np.sin(10.5*u-2.6*t+f_*2)); s_=9+44*u
        a=a+g_*np.exp(-((x-c_)/s_)**2)*(.72+.28*np.sin(7*u-2.2*t+f_*3))/(1+1.6*u)
    a=cv2.GaussianBlur((a*np.clip(u*9,0,1)*np.clip((1-u)*1.3,0,1)**1.3).astype(np.float32),(0,0),5)*.5
    a=cv2.resize(a.clip(0,.7),None,fx=k,fy=k); h,w=a.shape; X,Y=int(x0-w/2),int(y0-h); b=g[Y:Y+h,X:X+w].astype(np.float32); g[Y:Y+h,X:X+w]=(b+(np.float32([225,238,255])-b)*a[...,None]).astype(np.uint8)
def kahve(t):
    for d_,a_,b_,du in KH:
        if a_<=t<b_:
            g=cv2.resize(cv2.imread(f'{W}/kahve3b/{d_}/k_{int(round((t-a_)*30))+1:04d}.png'),(1080,1920),interpolation=cv2.INTER_LANCZOS4); g=cv2.resize(g,None,fx=1.07,fy=1.07,interpolation=cv2.INTER_CUBIC)[:1920,:1080] if d_=='a' else g; g=cv2.addWeighted(g,1.3,cv2.GaussianBlur(g,(0,0),1.6),-.3,0)
            if du: v_=(t-a_)/(b_-a_); duman(g,t,*[p_+(q_-p_)*v_ for p_,q_ in zip(*du)])
            return g
# Esneme: Esra'nin videosunda bu hareket yok, yalniz burada cizim karakter var (Ferhat istedi)
EA,EB=m(29.15),m(33.2); EZ=cv2.imread(W+'/esne.png'); XX,YY=np.meshgrid(np.arange(1080,dtype=np.float32),np.arange(1920,dtype=np.float32))
def yum(x): x=np.clip(x,0,1); return x*x*(3-2*x)
UST=yum((830-YY)/760); YAN=yum((XX-120)/200)*(1-yum((XX-700)/170))  # kalcadan yukari artar; kahve makinesine degmez
GOLGE=(1-.62*(1-yum((YY-300)/170)))[...,None]  # yazi okunsun diye ustte koyuluk
def esne(t):
    if not EA<=t<EB: return None
    u=t-EA; uz=-34+62*yum(u/1.6); e0=m(31.56)-EA; eg=55*np.sin(np.pi*2*np.clip((u-e0+.35)/(EB-EA-e0+.35),0,1))
    g=cv2.remap(EZ,(XX-eg*UST*YAN).astype(np.float32),(YY+uz*UST*YAN).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); k=.9+.006*u
    g=cv2.warpAffine(g,np.float32([[k,0,1080-1080*k],[0,k,1812-1630*k]]),(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return (g*GOLGE).astype(np.uint8)
def kare(i):
    t=i/30; g=kahve(t)
    if g is None: g=esne(t)
    if g is not None:
        for j,d in enumerate(DURUM):
            if d[0]<=t<d[1]: bas(g,j)
        return g
    s,z=kaynak(t); x=s*30; a=int(min(x,len(F)-1)); f=F[int(min(round(x),len(F)-1))]
    f=renk(f); k=1.5*z; M=np.float32([[k,0,540-360*k],[0,k,(330-220*k) if z>1.03 else 0]])
    g=cv2.warpAffine(f,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); g=cv2.addWeighted(g,1.25,cv2.GaussianBlur(g,(0,0),1.6),-.25,0)
    for j,d in enumerate(DURUM):
        if d[0]<=t<d[1]: bas(g,j,1060 if m(27.25)<=t<m(28.85) or t>=m(37.5) else 0)  # kameraya yakinken yuzu kapatmasin
    for k_,a_,b_ in R:
        if a_<=t<b_: bas(g,k_)
    if t<m(10.35) or m(36.2)<t<m(37.5): bas(g,'t')
    return g
if len(sys.argv)>4:
    L=[float(q) for q in sys.argv[4].split(',')]; r=[cv2.resize(kare(int(t*30)),(270,480),interpolation=cv2.INTER_AREA) for t in L]; r+=[r[0]*0]*(-len(r)%10)
    cv2.imwrite(W+'/on.jpg',np.vstack([np.hstack(r[q:q+10]) for q in range(0,len(r),10)])); sys.exit()
n=round(T*30); ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',W+'/final.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE)
with ThreadPoolExecutor(4) as ex:
    for q in range(0,n,40):
        for g in ex.map(kare,range(q,min(n,q+40))): ff.stdin.write(g.tobytes())
ff.stdin.close(); ff.wait(); print('kare',n)
