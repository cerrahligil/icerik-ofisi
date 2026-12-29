// Gercek fotografli kapak (Ferhat'in begendigi duzen). node kapak.js <klasor: kisi.png (arka plansiz) + inter woff2>
// Arka plan TrioFit24'e ozel: beslenme (yesil), spor (turuncu), zihin (mor) dilimleri. Ustteki buyuk dilim videonun konusudur (konu alani).
// Ikonlar: npm lucide-static (ISC lisansi), <klasor>/ikonlar/ icine kopyalanir.
// Marka logosu isim etiketiyle, kol cizgileri alt karartmayla kapatilir; kisi degistirilmez.
const {chromium}=require('playwright'),fs=require('fs');const W=process.argv[2];
const K=[
 {ad:'01',konu:'spor',ust:'HER GÜN KÜÇÜK BİR HAREKET',s1:'En yakın spor salonu',buyuk:'MUTFAĞIN',s3:'Pazartesiyi <b>bekleme!</b> 🏠',l:'“Salon<br>uzak.”',r:'“Vaktim<br>yok.”'},
 {ad:'02',konu:'spor',ust:'HER GÜN KÜÇÜK BİR HAREKET',s1:'Diş fırçalarken',buyuk:'AYAKLARIN',s3:'<b>ne yapıyor?</b> 🤔',l:'“Hiçbir<br>şey.”',r:'10 tekrar!'},
 {ad:'03',konu:'spor',ust:'HER GÜN KÜÇÜK BİR HAREKET',s1:'Kahve makinesi çalışıyor',buyuk:'SEN NEDEN',s3:'<b>duruyorsun?</b> ☕',l:'“Kahve<br>gelsin.”',r:'10 tane<br>yap!'}];
const A={beslenme:{r:['#2fb45f','#0c6b39'],i:['apple','carrot','salad','glass-water','banana','cherry','egg','leaf','grape','wheat']},
 spor:{r:['#e9531d','#b92f0c'],i:['dumbbell','timer','heart-pulse','footprints','bike','medal','volleyball','trophy','dumbbell','timer']},
 zihin:{r:['#7a5be0','#40279c'],i:['brain','moon','lightbulb','smile','book-open','flower-2','sun','sparkles','target','heart']}};
const CX=540,CY=1010,D='#1c1430';
// [x,y,boy,aci]: ust dilim, sol dilim, sag dilim
const YER={u:[[80,80,145,-14],[320,50,125,10],[545,95,130,-8],[755,45,130,12],[905,170,120,-8],[60,262,110,12]],
 s:[[25,742,118,-10],[195,1072,95,8],[28,1100,140,-8],[18,1275,92,14]],
 g:[[930,742,118,8],[785,848,112,-12],[910,1205,130,8],[985,1365,82,-8]]};
const ikon=(ad,[x,y,b,c])=>b?`<g transform="translate(${x} ${y}) rotate(${c} ${b/2} ${b/2}) scale(${b/24})" fill="none" stroke="#fff" opacity=".42" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">${fs.readFileSync(W+'/ikonlar/'+ad+'.svg','utf8').replace(/<!--[\s\S]*?-->/g,'').replace(/<\/?svg[^>]*>/g,'')}</g>`:'';
const kut=(a,r)=>[CX+r*Math.sin(a*Math.PI/180),CY-r*Math.cos(a*Math.PI/180)].map(v=>v.toFixed(1)).join(' ');
function zemin(konu){const [sol,sag]=Object.keys(A).filter(x=>x!=konu),dl=[[konu,-54,54,'u'],[sag,54,180,'g'],[sol,180,306,'s']];
 return `<svg width=1080 height=1920 style="position:absolute;inset:0"><defs>${dl.map(([n])=>`<radialGradient id="${n}" gradientUnits="userSpaceOnUse" cx="${CX}" cy="${CY}" r="1150"><stop stop-color="${A[n].r[0]}"/><stop offset="1" stop-color="${A[n].r[1]}"/></radialGradient>`).join('')}</defs>`
 +dl.map(([n,a,z])=>`<path fill="url(#${n})" stroke="#fff" stroke-width="10" d="M${CX} ${CY}L${kut(a,2200)}L${kut((a+z)/2,4500)}L${kut(z,2200)}Z"/>`).join('')
 +dl.map(([n,,,y])=>YER[y].map((q,i)=>ikon(A[n].i[i],q)).join('')).join('')
 +'</svg>'}
const Z=1.85,X0=540-545*Z,Y0=748-510*Z;
const ff=[600,800,900].map(w=>`@font-face{font-family:I;font-weight:${w};src:url(inter-latin-${w}-normal.woff2);unicode-range:U+0-FF,U+131,U+2000-206F}@font-face{font-family:I;font-weight:${w};src:url(inter-latin-ext-${w}-normal.woff2);unicode-range:U+100-130,U+132-24F}`).join('');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of K){fs.writeFileSync(W+'/k.html',`<!doctype html><meta charset=utf-8><style>${ff}
*{box-sizing:border-box}body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:I,'Noto Color Emoji';color:#fff;background:${D}}
.o{position:absolute;left:0;right:0;text-align:center;white-space:nowrap}.g{text-shadow:0 4px 14px #0006}
.y{display:inline-block;background:#ffd21f;color:#111;border-radius:18px;box-shadow:0 9px 0 #0004}
.c{position:absolute;padding:24px 32px;border-radius:26px;font-weight:800;font-size:56px;line-height:1.12;text-align:center;white-space:nowrap;box-shadow:0 10px 26px #0005}b{color:#fff;font-weight:800}</style>${zemin(k.konu)}
<div class=o style="top:290px"><span style="display:inline-block;border:3px solid #ffd21f;color:#ffd21f;border-radius:40px;padding:11px 28px;font-weight:800;font-size:33px;letter-spacing:2.5px">${k.ust}</span></div>
<div class="o g" style="top:388px;font-weight:800;font-size:72px;letter-spacing:-2px">${k.s1}</div>
<div class=o style="top:486px"><span class=y style="font-weight:900;font-size:112px;line-height:1;padding:14px 32px 16px;letter-spacing:-3px;transform:rotate(-1.5deg)">${k.buyuk}</span></div>
<img src=kisi.png style="position:absolute;left:${X0}px;top:${Y0}px;width:${1086*Z}px;filter:drop-shadow(0 0 18px #0007)">
<div class="o g" style="top:644px;font-weight:800;font-size:56px;letter-spacing:-1px">${k.s3}</div>
<div style="position:absolute;left:0;right:0;top:1440px;bottom:0;background:linear-gradient(${D}00,${D}b0 45%,${D} 62%)"></div>
<div class=c style="left:60px;top:880px;background:#fff;color:#111;transform:rotate(-4deg)">${k.l}</div><div class=c style="right:52px;top:985px;background:#2a2d3a;transform:rotate(3deg)">${k.r}</div>
<div class=o style="left:-24px;top:1348px"><span class=y style="font-weight:800;font-size:52px;padding:16px 34px;transform:rotate(-1.5deg)">Esra Gökçen</span></div>
<div class="o g" style="top:1742px;font-weight:800;font-size:46px">TrioFit24</div>`);
 await p.goto('file://'+W+'/k.html');await p.evaluate(async()=>{await document.fonts.ready;await document.querySelector('img').decode()});await p.waitForTimeout(200);await p.screenshot({path:`${W}/kapak_${k.ad}.png`})}
await b.close()})()
