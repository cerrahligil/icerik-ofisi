// Spor salonu kampanyasi kalitesinde kapak: tek canli renk, studyo netligi, zeminle ayni renkte 3B nesneler, az yazi.
// node kapak_tekrenk.js <klasor: kisi_hd.png (Z=2.05), nesne3b.out.js, m/beyin.png, montserrat woff2>. Baska markanin logosu/sekli kullanilmaz, kisi degistirilmez.
const {chromium}=require('playwright'),fs=require('fs');const W=process.argv[2],R='#ff5a1c',NR='#ff5012';
const K=[{ad:'01',ust:'EN YAKIN SPOR SALONU',buyuk:['MUTFAĞIN'],alt:'PAZARTESİYİ BEKLEME!',kay:36,ana:'tava',ar:[.8,-.4,.35],ab:[600,1130,480]},
 {ad:'02',ust:'DİŞ FIRÇALARKEN',buyuk:['AYAKLARIN','NE YAPIYOR?'],ana:'firca',ar:[.1,-.75,-.4],ab:[640,1010,480]},
 {ad:'03',ust:'KAHVE MAKİNESİ ÇALIŞIYOR',buyuk:['SEN NEDEN','DURUYORSUN?'],ana:'fincan',ar:[.62,-.35,.08],ab:[625,1090,440]}];
const Z=2.05,X0=540-553*Z,Y0=742-510*Z;
const ff=[700,900].map(w=>`@font-face{font-family:M;font-weight:${w};src:url(montserrat-latin-${w}-normal.woff2);unicode-range:U+0-FF,U+131,U+2000-206F}@font-face{font-family:M;font-weight:${w};src:url(montserrat-latin-ext-${w}-normal.woff2);unicode-range:U+100-130,U+132-24F}`).join('');
const n=(f,x,y,b,c=0,g=1)=>`<img src="m/${f}.png" style="position:absolute;left:${x}px;top:${y}px;width:${b}px;transform:rotate(${c}deg);filter:drop-shadow(${-14*g}px ${26*g}px ${22*g}px #7a1c0099)">`;
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent('');await p.addScriptTag({path:W+'/nesne3b.out.js'});
const yap=async(ad,f,r)=>fs.writeFileSync(`${W}/m/${f}.png`,Buffer.from((await p.evaluate(([a,c,r])=>ciz(a,c,900,r),[ad,NR,r])).split(',')[1],'base64'));
await yap('elma','elma',[.3,.2,-.15]);await yap('dambil','dambil',[.35,.6,.35]);for(const k of K)await yap(k.ana,'ana'+k.ad,k.ar);
for(const k of K){fs.writeFileSync(W+'/k.html',`<!doctype html><meta charset=utf-8><style>${ff}
body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:M;color:#fff;background:radial-gradient(900px 900px at 38% 42%,#ff6d30,${R} 60%,#f84c0e)}
.o{position:absolute;left:0;right:0;text-align:center;white-space:nowrap}.h{font-weight:900;letter-spacing:-.045em;line-height:.93}.h span{display:inline-block}</style>
<div class=o style="top:282px;font-weight:700;font-size:50px;letter-spacing:-.5px">${k.ust}</div>
<div class=o style="top:${356+(k.kay||0)}px">${k.buyuk.map(s=>`<div class=h><span>${s}</span></div>`).join('')}${k.alt?`<div style="font-weight:700;font-size:62px;letter-spacing:-1px;margin-top:14px">${k.alt}</div>`:''}</div>
${n('elma',10,1000,220,-8)}${n('beyin',812,770,205,10)}${n('dambil',-6,690,330,-6)}
<img src=kisi_hd.png style="position:absolute;left:${X0}px;top:${Y0}px;width:${1086*Z}px;filter:drop-shadow(-18px 24px 30px #7a1c0080)">
<div style="position:absolute;left:0;right:0;top:1440px;bottom:0;background:linear-gradient(#f84c0e00,#f84c0ee0 42%,#f84c0e 60%)"></div>
${n('ana'+k.ad,...k.ab,0,1.3)}
<div style="position:absolute;left:296px;top:${Y0+826*Z}px;width:300px;background:#17181c;border-radius:16px;padding:22px 0 24px;text-align:center"><div style="font-weight:900;font-size:35px;letter-spacing:-1px;white-space:nowrap">ESRA GÖKÇEN</div><div style="font-weight:700;font-size:25px;color:#ffb08c;margin-top:5px">Spor eğitmeni</div></div>
<div class=o style="top:1738px;font-weight:900;font-size:50px;letter-spacing:-1.5px">TrioFit24</div>`);
 await p.goto('file://'+W+'/k.html');await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));
  for(const s of document.querySelectorAll('.h span')){s.style.fontSize='100px';s.style.fontSize=Math.min(210,100*980/s.offsetWidth)+'px'}});
 await p.waitForTimeout(200);await p.screenshot({path:`${W}/tek_${k.ad}.png`})}
await b.close()})()
