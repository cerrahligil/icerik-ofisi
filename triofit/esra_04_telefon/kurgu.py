"""4. bolum: telefonla konusurken yuru. python3 kurgu.py <calisma> <v30.mp4> <cikti.mp4> [onizleme saniyeleri]
Videonun kendi sesi kullanilmaz; Esra'nin ses kaydi akar (ses.py). Telefon: ../blender/telefon.py SAHNE=7 -> <calisma>/tel/{a,k}/t.png + kose.json"""
import sys,json,subprocess,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1);W,V,O=sys.argv[1:4];D=json.load(open(W+'/ses.json'));KEEP=D['keep'];T=D['T']
def m(s):
    o=0
    for a,b,e in KEEP:
        if s<=b:return o+max(0,s-a)
        o+=b-a+e
    return o
yum=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
FT=lambda b,w='ExtraBold':ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',b)
# --- Esra: (video bas, video bit, kaynak bas, kaynak bit, yakinlik)
P=[(m(3.82),m(7.0),21.2,24.4,1.12),(m(7.0),m(10.62),4.6,8.2,1.0),(m(10.62),m(14.0),10.0,13.55,1.0),(m(14.0),m(17.68),17.3,20.3,1.18),(m(17.68),m(22.14),20.3,24.6,1.05),(m(22.14),m(26.0),26.1,29.05,1.0)]
c=cv2.VideoCapture(V);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
lut=np.clip((np.arange(256)/255.)**.86*262,0,255).astype(np.uint8)
def esra(t):
    for a,b,s0,s1,z in P:
        if a-1e-6<=t<b-1e-6:
            u=(t-a)/(b-a);f=cv2.LUT(F[int(min(round((s0+(s1-s0)*u)*30),len(F)-1))],lut).astype(np.float32)*np.float32([1.05,.985,1.]);k=1.875*z*(1+.02*u)
            g=cv2.warpAffine(f.clip(0,255).astype(np.uint8),np.float32([[k,0,540-288*k],[0,k,(420-224*k)if z>1.01 else 78*(1-yum(u/.34)) if s0==10.0 else 78-8*u if s0==26.1 else -8*u]]),(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
            g=cv2.addWeighted(g,1.3,cv2.GaussianBlur(g,(0,0),1.8),-.3,0);return (g*GOL).astype(np.uint8)
YY=np.arange(1920,dtype=np.float32)[:,None,None];GOL=1-.22*(1-yum((YY-300)/260));GOL2=1-.42*(1-yum((YY-290)/240))
# --- telefon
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
def ara_ui(sn,bas=0,bitti=False):
    im=Z1.copy();d=ImageDraw.Draw(im);d.ellipse((260,250,500,490),fill=(244,206,92));d.ellipse((335,300,425,390),fill=(120,78,32));d.pieslice((295,400,465,570),180,360,fill=(120,78,32))
    d.text((380,585),'Arkadaşım',font=FT(76),fill='white',anchor='mm');d.text((380,690),'Arama sonlandı' if bitti else f'{sn//60:02d}:{sn%60:02d}',font=FT(58 if bitti else 84,'SemiBold'),fill=(255,150,140) if bitti else (200,240,220),anchor='mm')
    for x,y,ad in((160,960,'Sessiz'),(380,960,'Tuşlar'),(600,960,'Hoparlör')):
        d.ellipse((x-72,y-72,x+72,y+72),fill=(56,120,92));d.text((x,y+112),ad,font=FT(34,'Medium'),fill=(210,235,222),anchor='mm')
    e=ImageDraw.Draw(im);e.line((145,925,145,975),fill='white',width=26);e.arc((122,930,168,1000),0,180,fill='white',width=8);e.line((145,1000,145,1016),fill='white',width=8);e.line((185,918,118,1010),fill='white',width=9)
    [e.ellipse((352+i*28-7,932+j*28-7,352+i*28+7,932+j*28+7),fill='white') for i in range(3) for j in range(3)]
    e.polygon([(565,945),(585,945),(608,922),(608,998),(585,975),(565,975)],fill='white');e.arc((600,930,640,990),-60,60,fill='white',width=8)
    r=int(98*(1-.16*bas));d.ellipse((380-r,1350-r,380+r,1350+r),fill=(150,60,55) if bitti else (232,62,52));ahize(d,380,1340,62,'white',0);d.text((380,1500),'Kapat',font=FT(40,'SemiBold'),fill='white',anchor='mm');return np.array(im)[...,::-1]
def gonder_ui(u,bas,ok):
    im=Z2.copy();d=ImageDraw.Draw(im);d.text((380,150),'Videoyu gönder',font=FT(66),fill=(22,40,32),anchor='mm');im.paste(KUC,(210,240));d.rounded_rectangle((206,236,554,850),30,outline=(28,110,65),width=8);d.ellipse((310,470,450,610),fill=(255,255,255));d.polygon([(360,502),(360,578),(420,540)],fill=(28,110,65))
    for i,(ad,r) in enumerate((('Arkadaşım',(244,206,92)),)):
        y=1010;d.rounded_rectangle((50,y-90,710,y+90),46,fill=(255,255,255),outline=(28,110,65),width=5);d.ellipse((80,y-60,200,y+60),fill=r);d.ellipse((118,y-38,162,y+6),fill=(120,78,32));d.pieslice((98,y+10,182,y+94),180,360,fill=(120,78,32))
        d.text((228,y-18),ad,font=FT(50),fill=(22,40,32),anchor='lm');d.text((228,y+36),'Telefonu kapatamayan :)' ,font=FT(33,'Medium'),fill=(90,110,100),anchor='lm')
    s=1-.07*bas;w,h=310*s,82*s;d.rounded_rectangle((380-w,1310-h,380+w,1310+h),int(80*s),fill=(255,210,31) if ok else (28,110,65))
    if ok:d.line([(150,1312),(178,1340),(226,1282)],fill=(20,30,24),width=16,joint='curve')
    else:d.polygon([(500,1262),(604,1310),(500,1358),(518,1318),(560,1310),(518,1302)],fill='white')
    d.text((440 if ok else 330,1310),'Gönderildi' if ok else 'Gönder',font=FT(60),fill=(20,30,24) if ok else 'white',anchor='mm');return np.array(im)[...,::-1]
_f=cv2.LUT(F[int(22.2*30)],lut);KUC=Image.fromarray(cv2.resize(_f[40:40+984],(340,606),interpolation=cv2.INTER_AREA)[...,::-1])
def telefon(ui,isik,tit,zoom,t):
    b=TK*(1-isik)+TA*isik
    b=b*(1-MK)+TK*MK
    if ui is not None:
        q=cv2.warpPerspective(ui,HM,(1080,1920),flags=cv2.INTER_AREA).astype(np.float32);b=b*(1-MK*isik)+MK*isik*(255-(255-q*.97)*(255-TK*.38)/255)
    k=zoom;dx=4*tit*np.sin(t*2*np.pi*23);a=.35*tit*np.sin(t*2*np.pi*19)*np.pi/180
    M=np.float32([[k*np.cos(a),-k*np.sin(a),0],[k*np.sin(a),k*np.cos(a),0]]);p=M[:,:2]@np.float32([430,1000]);M[:,2]=np.float32([500+dx,912])-p
    return (cv2.warpAffine(b.clip(0,255).astype(np.uint8),M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)*GOL2).astype(np.uint8)
KP=m(28.6)-.02;GN=m(35.2)
def sahne(t):
    if t<m(3.82):return telefon(ara_ui(int(3+t)),1,float(t<.5)*(1-t/.5),1.0+.06*t/2.4,t)
    if m(26.0)<=t<m(31.66):
        u=(t-m(26.0))/(m(31.66)-m(26.0));bs=float(np.exp(-((t-KP)/.09)**2));s=t-KP
        return telefon(ara_ui(1200+int(t-m(26.0)),bs,s>0),1-yum((s-.75)/.25),0,1.0+.07*u,t)
    if t>=m(31.66):
        u=(t-m(31.66))/(T-m(31.66));return telefon(gonder_ui(u,float(np.exp(-((t-GN)/.09)**2)),t>=GN),1,0,1.0+.07*u,t)
# --- yazilar
Y=[([('Kapatıyorum,',1.3,0),('kapatıyorum',2.5,1)],3.62),([('dedin…',3.84,0)],4.55),([('20',4.6,1),('dakika',4.88,1),('daha',5.28,0),('konuştun!',5.58,0)],6.95),([('Bu',7.05,0),('huyunu',7.2,0),('değiştirme',7.46,1)],8.5),([('Sadece',8.64,0),('oturarak',9.06,1),('yapma',9.56,0)],10.5),
([('Telefonun',10.7,0),('çaldığında',11.14,0)],11.94),([('ayağa',11.96,1),('kalk',12.46,1)],13.15),([('Salondan',13.22,0),('mutfağa',13.94,1)],14.56),([('mutfaktan',14.62,0),('koridora',15.5,1)],15.9),([('gez',15.92,1),('dur',16.26,1)],17.3),
([('Sen',17.74,0),('sohbet',18.06,1),('edersin',18.48,0)],19.4),([('adımlar',19.42,1),('kendi',19.94,0),('kendine',20.26,0)],20.62),([('birikir',20.64,1)],22.1),([('Farkına',22.18,0),('bile',22.54,0),('varmadan',22.78,0)],23.55),([('günlük',23.56,0),('adımın',24.14,0),('artar',24.48,1)],25.9),
([('Dışarıdaysan',26.04,0)],27.1),([('yola',27.14,0),('çıkmadan',27.26,0),('önce',27.74,0)],27.94),([('telefonu',27.96,0),('kapat',28.5,1)],29.26),([('Güvenlik',29.3,1),('önce',30.02,0),('gelir',30.32,0)],31.5),
([('Şimdi',31.7,0),('bu',31.92,0),('videoyu',32.2,0)],32.64),([('telefonu',32.66,0),('bir',33.26,0),('türlü',33.52,0)],33.78),([('kapatamayan',33.8,1)],34.42),([('arkadaşına',34.44,0),('gönder',35.14,1)],99)]
DU=[]
for ws,son in Y:
    for i in range(len(ws)):DU.append((m(ws[i][1]),m(ws[i+1][1]) if i+1<len(ws) else(m(son) if son<99 else T+1),ws,i+1))
def html(ws,n):return '<div id=y><div id=i>'+' '.join(f'<span style="visibility:{"visible" if i<n else "hidden"}" class="{"v" if v else ""}">{w}</span>' for i,(w,_,v) in enumerate(ws))+'</div></div>'
say={str(i):html(d[2],d[3]) for i,d in enumerate(DU)};say['t']='<div id=t>Esra Gökçen</div>';say['m']='<div id=m>TrioFit<b>24</b></div>'
SAY=[(k,f'{k//60:02d}:{k%60:02d}') for k in range(0,1201,60)]
for i,(k,s) in enumerate(SAY):say[f's{i}']=f'<div id=r>Görüşme <b>{s}</b></div>'
AD=list(range(0,61))
for k in AD:say[f'a{k}']=f'<div id=r class=b><small>Adım</small><br><b>{k}</b></div>'
json.dump(say,open(W+'/yazi.json','w'))
open(W+'/yazi.js','w').write(r"""const {chromium}=require('playwright'),fs=require('fs');(async()=>{const W=process.argv[2],s=JSON.parse(fs.readFileSync(W+'/yazi.json')),b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(`<style>*{box-sizing:border-box}body{margin:0;background:transparent;font-family:Inter,'Noto Color Emoji';font-weight:800;color:#fff;width:1080px;height:1920px;position:relative;overflow:hidden}#y{position:absolute;top:212px;left:30px;right:30px;height:110px;display:flex;align-items:center;justify-content:center}#i{white-space:nowrap;font-size:74px;letter-spacing:-1.5px;text-shadow:0 4px 14px #000b,0 0 4px #0008}.v{background:#ffd21f;color:#111;text-shadow:none;border-radius:14px;padding:4px 16px;display:inline-block;line-height:1.1}#t{position:absolute;left:44px;top:1424px;background:#1c6e41;border-radius:30px;padding:10px 24px;font-size:32px}#r{position:absolute;left:44px;top:1130px;background:#111d;border-radius:22px;padding:16px 28px;font-size:46px;font-variant-numeric:tabular-nums}#r b{color:#ffd21f}#r.b{line-height:1;padding:24px 34px;min-width:200px;text-align:center}#r.b small{font-size:36px}#r.b b{font-size:104px}#m{position:absolute;left:44px;top:1506px;background:rgba(20,92,58,.94);font-size:50px;padding:9px 30px;border-radius:40px;line-height:1.0;letter-spacing:.5px}#m b{color:#ffd41e;font-weight:900}</style><div id=k></div>`);await p.evaluate(()=>document.fonts.ready);
for(const k in s){await p.evaluate(h=>{document.getElementById('k').innerHTML=h;const i=document.getElementById('i');if(i){let z=74;while(i.offsetWidth>1000){z-=2;i.style.fontSize=z+'px'}}},s[k]);await p.screenshot({path:`${W}/y_${k}.png`,omitBackground:true})}
await b.close()})()""")
subprocess.run(['node',W+'/yazi.js',W],check=True);YZ={}
for k in say:
    a=cv2.imread(f'{W}/y_{k}.png',-1).astype(np.float32);r=np.where(a[...,3].max(1)>0)[0];y0,y1=(r[0],r[-1]+1) if len(r) else(0,1);YZ[k]=(y0,y1,a[y0:y1,:,:3],a[y0:y1,:,3:]/255.)
def bas(im,k,dy=0):y0,y1,c_,a=YZ[k];y0+=dy;y1+=dy;im[y0:y1]=(im[y0:y1]*(1-a)+c_*a).astype(np.uint8)
def kare(i):
    t=i/30;g=sahne(t)
    if g is None:g=esra(t)
    if m(4.55)<=t<m(7.0):bas(g,f's{int(round(20*yum((t-m(4.62))/.85)))}')
    if m(17.68)<=t<m(26.0):bas(g,f'a{int(np.clip(60*(t-m(18.0))/(m(25.4)-m(18.0)),0,60))}')
    if m(7.0)<=t<m(12.4):bas(g,'t')
    for j,d in enumerate(DU):
        if d[0]<=t<d[1]:bas(g,str(j),1010 if m(11.9)<=d[0]<m(13.1) else 0)  # kameraya yakinken yuzu kapatmasin
    bas(g,'m');return g
if len(sys.argv)>4:
    L=[float(q) for q in sys.argv[4].split(',')];r=[cv2.resize(kare(int(t*30)),(270,480),interpolation=cv2.INTER_AREA) for t in L];r+=[r[0]*0]*(-len(r)%8);cv2.imwrite(W+'/on.jpg',np.vstack([np.hstack(r[q:q+8]) for q in range(0,len(r),8)]));sys.exit()
n=round(T*30);ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',W+'/final.wav','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',O],stdin=subprocess.PIPE)
with ThreadPoolExecutor(4) as ex:
    for q in range(0,n,40):
        for g in ex.map(kare,range(q,min(n,q+40))):ff.stdin.write(g.tobytes())
ff.stdin.close();ff.wait();print('kare',n)
