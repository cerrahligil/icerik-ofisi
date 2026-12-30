// 4. gun kapagi: turuncu zemin + Esra + on katman (KAPAK=1 SAHNE=7 blender/kahve.py). node kapak_telefon.js <klasor>  -> kapak_04.png
const {chromium}=require('playwright'),fs=require('fs');const W=process.argv[2];
const K={ust:'TELEFONU BİR TÜRLÜ KAPATAMIYORSAN',buyuk:['KONUŞURKEN','YÜRÜ!']},Z=1.9,G=1086*Z,X0=385-553*Z,Y0=735-510*Z;
const ff=[700,900].map(w=>`@font-face{font-family:M;font-weight:${w};src:url(montserrat-latin-${w}-normal.woff2);unicode-range:U+0-FF,U+131,U+2000-206F}@font-face{font-family:M;font-weight:${w};src:url(montserrat-latin-ext-${w}-normal.woff2);unicode-range:U+100-130,U+132-24F}`).join('');
const n=(f,x,y,b,c)=>`<img src="m/${f}.png" style="position:absolute;left:${x}px;top:${y}px;width:${b}px;transform:rotate(${c}deg);filter:drop-shadow(-12px 22px 20px #6a160099)">`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
fs.writeFileSync(W+'/k.html',`<!doctype html><meta charset=utf-8><style>${ff}
body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:M;color:#fff;background:radial-gradient(1000px 1000px at 45% 48%,#ff6024,#f04a10 55%,#d93803)}
.o{position:absolute;left:0;right:0;text-align:center;white-space:nowrap}.h{font-weight:900;letter-spacing:-.045em;line-height:.93}.h span{display:inline-block}.h+.h{margin-top:34px}</style>
<div class=o style="top:272px;font-weight:700;font-size:44px;letter-spacing:-.5px">${K.ust}</div><div class=o style="top:334px">${K.buyuk.map(s=>`<div class=h><span>${s}</span></div>`).join('')}</div>
${n('dambil',12,925,180,-6)}${n('beyin',20,720,165,-8)}${n('elma',905,700,130,8)}
<div style="position:absolute;left:0;top:0;width:1080px;height:1500px;overflow:hidden"><img src=kisi_hd.png style="position:absolute;left:${X0}px;top:${Y0}px;width:${G}px;filter:drop-shadow(-18px 24px 30px #6a160080)"></div>
<div style="position:absolute;left:0;right:0;top:1330px;height:170px;background:linear-gradient(#8a240000,#8a240066)"></div>
<img src=on.png style="position:absolute;left:0;top:0;width:1080px">
<div class=o style="top:1712px"><span style="font-weight:900;font-size:42px;letter-spacing:-1px">ESRA GÖKÇEN</span><span style="font-weight:700;font-size:32px;margin-left:16px">Spor eğitmeni</span></div>
<div class=o style="top:1776px;font-weight:900;font-size:38px;letter-spacing:-1px;opacity:.9">TrioFit24</div>`);
await p.goto('file://'+W+'/k.html');await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));for(const s of document.querySelectorAll('.h span')){s.style.fontSize='100px';s.style.fontSize=Math.min(165,100*980/s.offsetWidth)+'px'}});
await p.waitForTimeout(200);await p.screenshot({path:W+'/kapak_04.png'});await b.close()})()
