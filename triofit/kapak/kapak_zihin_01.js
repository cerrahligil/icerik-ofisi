// Zihin bolumu 1: mor zemin + Zeynep + on katman (KAPAK=1 SAHNE=15 blender/kahve.py: isirilmis kurabiye). node kapak_zihin_01.js <klasor>  -> kapak_z01.png
const {chromium}=require('playwright'),fs=require('fs');const W=process.argv[2];
const K={ust:'DUR, BİR SANİYE',buyuk:['ACIKTIN MI?']},Z=.72,G=1512*Z,X0=412-850*Z,Y0=1500-1486*Z;
const ff=[700,900].map(w=>`@font-face{font-family:M;font-weight:${w};src:url(montserrat-latin-${w}-normal.woff2);unicode-range:U+0-FF,U+131,U+2000-206F}@font-face{font-family:M;font-weight:${w};src:url(montserrat-latin-ext-${w}-normal.woff2);unicode-range:U+100-130,U+132-24F}`).join('');
const n=(f,x,y,b,c)=>`<img src="m/${f}.png" style="position:absolute;left:${x}px;top:${y}px;width:${b}px;transform:rotate(${c}deg);filter:hue-rotate(238deg) saturate(.75) brightness(1.15) drop-shadow(-12px 22px 20px #1c0a5099)">`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
fs.writeFileSync(W+'/k.html',`<!doctype html><meta charset=utf-8><style>${ff}
body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:M;color:#fff;background:radial-gradient(1000px 1000px at 45% 48%,#7d52ea,#5f36cc 55%,#4620a4)}
.o{position:absolute;left:0;right:0;text-align:center;white-space:nowrap}.h{font-weight:900;letter-spacing:-.045em;line-height:.93}.h span{display:inline-block}.h+.h{margin-top:26px}</style>
<div class=o style="top:300px;font-weight:700;font-size:52px;letter-spacing:-.5px">${K.ust}</div><div class=o style="top:398px">${K.buyuk.map(s=>`<div class=h><span>${s}</span></div>`).join('')}</div>
${n('dambil',12,925,180,-6)}${n('beyin',20,720,165,-8)}${n('elma',905,700,130,8)}
<div style="position:absolute;left:0;top:0;width:1080px;height:1500px;overflow:hidden"><img src=kisi_hd.png style="position:absolute;left:${X0}px;top:${Y0}px;width:${G}px;filter:drop-shadow(-18px 24px 30px #1c0a5080)"></div>
<div style="position:absolute;left:0;right:0;top:1330px;height:170px;background:linear-gradient(#2a107000,#2a107066)"></div>
<img src=on.png style="position:absolute;left:0;top:0;width:1080px">
<div class=o style="top:1712px"><span style="font-weight:900;font-size:42px;letter-spacing:-1px">ZEYNEP GÖKÇEN DÜZOVA</span></div>
<div class=o style="top:1776px;font-weight:900;font-size:38px;letter-spacing:-1px;opacity:.9">TrioFit24</div>`);
await p.goto('file://'+W+'/k.html');await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));for(const s of document.querySelectorAll('.h span')){s.style.fontSize='100px';s.style.fontSize=Math.min(230,100*980/s.offsetWidth)+'px'}});
await p.waitForTimeout(200);await p.screenshot({path:W+'/kapak_z01.png'});await b.close()})()
