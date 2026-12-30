"""Ortak kapanis karti: her TrioFit24 videosunun sonunda Esra'nin gercek fotografi + adi (~2,3 sn). Fotograf degistirilmez, yalniz zemini ayrilmistir.
Kullanim (kurgu.py): from kapanis import Kapanis; KP=Kapanis(<calisma>,<kapak klasoru: kisi_hd.png + fontlar>,'esra'|'zeynep'); KP(u) -> u saniyesindeki kare (BGR). Ses: ses.py TAIL'e KAP eklenir."""
import subprocess,json,cv2,numpy as np
JS=r"""const {chromium}=require('playwright'),fs=require('fs');const [,,W,K,A_]=process.argv,A=JSON.parse(A_);
const ff=[700,900].map(w=>`@font-face{font-family:M;font-weight:${w};src:url(montserrat-latin-${w}-normal.woff2);unicode-range:U+0-FF,U+131,U+2000-206F}@font-face{font-family:M;font-weight:${w};src:url(montserrat-latin-ext-${w}-normal.woff2);unicode-range:U+100-130,U+132-24F}`).join('');
const Z=A.z,G=A.g*Z,X=A.x,Y=A.y;
const L={kz:`<div style="position:absolute;inset:0;background:radial-gradient(1000px 1000px at 50% 40%,${A.zemin})"></div>`,
kk:`<div style="position:absolute;left:0;top:0;width:1080px;height:1420px;overflow:hidden"><img src=kisi_hd.png style="position:absolute;left:${X}px;top:${Y}px;width:${G}px;filter:drop-shadow(-14px 22px 30px ${A.golge}80)"></div>`,
kb:`<div style="position:absolute;left:0;right:0;top:1190px;height:800px;border-radius:70px 70px 0 0;background:linear-gradient(${A.serit});box-shadow:0 -16px 40px ${A.golge}55"></div>`,
ky:`<div style="position:absolute;left:0;right:0;top:${1246+(96-A.punto)*.6}px;text-align:center;font-weight:900;font-size:${A.punto}px;letter-spacing:-.04em;color:#fff">${A.ad}</div><div style="position:absolute;left:0;right:0;top:1382px;text-align:center;font-weight:900;font-size:68px;letter-spacing:-.03em;color:#fff">TrioFit<span style="color:#ffd21f">24</span></div>`};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k in L){fs.writeFileSync(K+'/kap.html',`<!doctype html><meta charset=utf-8><style>${ff}body{margin:0;font-family:M;background:transparent}</style>${L[k]}`);await p.goto('file://'+K+'/kap.html');await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});await p.waitForTimeout(150);await p.screenshot({path:W+'/'+k+'.png',omitBackground:true})}await b.close()})()"""
KISI=dict(esra=dict(ad='ESRA GÖKÇEN',punto=96,g=2226,z=1.06,x=540-1112*1.06,y=300-1044*1.06,zemin='#ff6a2c,#f04a10 55%,#d93803',serit='#1f7a49,#155434',golge='#6a1600'),
    zeynep=dict(ad='ZEYNEP GÖKÇEN DÜZOVA',punto=70,g=1512,z=.95,x=540-850*.95,y=1440-1486*.95,zemin='#8257ee,#5f36cc 55%,#4620a4',serit='#1f7a49,#155434',golge='#1c0a50'))
class Kapanis:
    def __init__(s,W,K,kim='esra'):
        open(W+'/kapanis.js','w').write(JS);subprocess.run(['node',W+'/kapanis.js',W,K,json.dumps(KISI[kim])],check=True);s.z=cv2.imread(W+'/kz.png').astype(np.float32);s.L=[]
        for k in('kk','kb','ky'):a=cv2.imread(f'{W}/{k}.png',-1).astype(np.float32);a[...,:3]*=a[...,3:]/255;s.L.append(a)
    def __call__(s,u):
        g=s.z.copy();y=lambda a,L:1-(1-float(np.clip((u-a)/L,0,1)))**3
        for a,(b0,L,dy,z0) in zip(s.L,((0,.40,110,1.0+.022*u),(-1,.4,0,1.0),(.14,.38,120,1.0))):   # once fotograf (yesil serit onunde), sonra isim yukselir
            q=y(b0,L);M=np.float32([[z0,0,540*(1-z0)],[0,z0,1290*(1-z0)+dy*(1-q)]]);w=cv2.warpAffine(a,M,(1080,1920),flags=cv2.INTER_LINEAR)*min(1,q*1.6);g=g*(1-w[...,3:]/255)+w[...,:3]
        return g.clip(0,255).astype(np.uint8)
