// Gercek fotografli kapak (Ferhat'in begendigi duzen). node kapak.js <klasor: kisi.png (arka plansiz) + inter woff2>
// Marka logosu isim etiketiyle, kol cizgileri alt karartmayla kapatilir; kisi degistirilmez.
const {chromium}=require('playwright'),fs=require('fs');const W=process.argv[2];
const K=[
 {ad:'01',a:'#f0782a',b:'#8f3208',d:'#2c0d02',ust:'HER GÜN KÜÇÜK BİR HAREKET',s1:'En yakın spor salonu',buyuk:'MUTFAĞIN',s3:'Pazartesiyi <b>bekleme!</b> 🏠',l:'“Salon<br>uzak.”',r:'“Vaktim<br>yok.”'},
 {ad:'02',a:'#ee3f86',b:'#8d0f45',d:'#2b0214',ust:'HER GÜN KÜÇÜK BİR HAREKET',s1:'Diş fırçalarken',buyuk:'AYAKLARIN',s3:'<b>ne yapıyor?</b> 🤔',l:'“Hiçbir<br>şey.”',r:'10 tekrar!'},
 {ad:'03',a:'#1fa871',b:'#0b5c3d',d:'#03200f',ust:'HER GÜN KÜÇÜK BİR HAREKET',s1:'Kahve makinesi çalışıyor',buyuk:'SEN NEDEN',s3:'<b>duruyorsun?</b> ☕',l:'“Kahve<br>olsun da.”',r:'10 tane<br>yap!'}];
const Z=1.85,X0=540-545*Z,Y0=748-510*Z;
const ff=[600,800,900].map(w=>`@font-face{font-family:I;font-weight:${w};src:url(inter-latin-${w}-normal.woff2);unicode-range:U+0-FF,U+131,U+2000-206F}@font-face{font-family:I;font-weight:${w};src:url(inter-latin-ext-${w}-normal.woff2);unicode-range:U+100-130,U+132-24F}`).join('');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of K){fs.writeFileSync(W+'/k.html',`<!doctype html><meta charset=utf-8><style>${ff}
*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:I,'Noto Color Emoji';color:#fff;background:repeating-linear-gradient(90deg,#ffffff12 0 36px,transparent 36px 72px),radial-gradient(circle at 50% 42%,${k.a},${k.b} 58%,${k.d})}
.o{position:absolute;left:0;right:0;text-align:center;white-space:nowrap}.g{text-shadow:0 4px 14px #0006}
.y{display:inline-block;background:#ffd21f;color:#111;border-radius:18px;box-shadow:0 9px 0 #0004}
.c{position:absolute;padding:24px 32px;border-radius:26px;font-weight:800;font-size:56px;line-height:1.12;text-align:center;white-space:nowrap;box-shadow:0 10px 26px #0005}b{color:#ffd21f;font-weight:800}</style>
<div class=o style="top:290px"><span style="display:inline-block;border:3px solid #ffd21f;color:#ffd21f;border-radius:40px;padding:11px 28px;font-weight:800;font-size:33px;letter-spacing:2.5px">${k.ust}</span></div>
<div class="o g" style="top:388px;font-weight:800;font-size:72px;letter-spacing:-2px">${k.s1}</div>
<div class=o style="top:486px"><span class=y style="font-weight:900;font-size:112px;line-height:1;padding:14px 32px 16px;letter-spacing:-3px;transform:rotate(-1.5deg)">${k.buyuk}</span></div>
<img src=kisi.png style="position:absolute;left:${X0}px;top:${Y0}px;width:${1086*Z}px;filter:drop-shadow(0 0 18px #0007)">
<div class="o g" style="top:644px;font-weight:800;font-size:56px;letter-spacing:-1px">${k.s3}</div>
<div style="position:absolute;left:0;right:0;top:1440px;bottom:0;background:linear-gradient(${k.d}00,${k.d}b0 45%,${k.d} 62%)"></div>
<div class=c style="left:60px;top:880px;background:#fff;color:#111;transform:rotate(-4deg)">${k.l}</div><div class=c style="right:52px;top:985px;background:#2a2d3a;transform:rotate(3deg)">${k.r}</div>
<div class=o style="left:-24px;top:1348px"><span class=y style="font-weight:800;font-size:52px;padding:16px 34px;transform:rotate(-1.5deg)">Esra Gökçen</span></div>
<div class="o g" style="top:1742px;font-weight:800;font-size:46px">TrioFit24</div>`);
 await p.goto('file://'+W+'/k.html');await p.evaluate(async()=>{await document.fonts.ready;await document.querySelector('img').decode()});await p.waitForTimeout(200);await p.screenshot({path:`${W}/kapak_${k.ad}.png`})}
await b.close()})()
