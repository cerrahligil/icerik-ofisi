// Studyo tarzi kapak: az yazi, basin arkasinda dev baslik, tek ana nesne, ucgen isik (yesil beslenme, turuncu spor, mor zihin).
// node kapak_studyo.js <klasor: kisi.png, inter woff2, uc/*.png>. 3B nesneler: microsoft/fluentui-emoji (MIT lisansi). Kisi degistirilmez.
// kahve.png: lila fincan sicak beyaza cevrildi.
const {chromium}=require('playwright'),fs=require('fs');const W=process.argv[2];
const K=[{ad:'03',ust:'Kahve makinesi çalışıyor.',buyuk:['SEN NEDEN','DURUYORSUN?'],ana:'kahve',buhar:1}];
const T={koyu:{zemin:`radial-gradient(400px 720px at 0% 60%,#14c56ab8,transparent),radial-gradient(400px 720px at 100% 60%,#7c4dffd0,transparent),radial-gradient(470px 560px at 50% 47%,#ff5e1ae0,transparent),#0c0a12`,yazi:'#fff',vur:'#ffc83a',alt:'#0c0a12',golge:'0 10px 50px #0009',sekil:''},
 acik:{zemin:'radial-gradient(circle at 50% 30%,#fffaf1,#efe6d8)',yazi:'#17130f',vur:'#e64a14',alt:'#f3ebdf',golge:'none',
 sekil:`<svg width=1080 height=1920 style="position:absolute;inset:0"><circle cx=540 cy=1100 r=430 fill="#ff6a22"/></svg>`}};
const Z=2.05,X0=540-553*Z,Y0=728-510*Z;
const ff=[600,800,900].map(w=>`@font-face{font-family:I;font-weight:${w};src:url(inter-latin-${w}-normal.woff2);unicode-range:U+0-FF,U+131,U+2000-206F}@font-face{font-family:I;font-weight:${w};src:url(inter-latin-ext-${w}-normal.woff2);unicode-range:U+100-130,U+132-24F}`).join('');
const n=(ad,x,y,b,c,bl,on)=>`<img src="uc/${ad}.png" style="position:absolute;left:${x}px;top:${y}px;width:${b}px;transform:rotate(${c}deg);filter:${bl?`blur(${bl}px)`:''} drop-shadow(0 ${on?34:18}px ${on?34:24}px #0007)">`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of K)for(const [ts,t] of Object.entries(T)){fs.writeFileSync(W+'/k.html',`<!doctype html><meta charset=utf-8><style>${ff}
body{margin:0;width:1080px;height:1920px;position:relative;overflow:hidden;font-family:I;color:${t.yazi};background:${t.zemin}}
.o{position:absolute;left:0;right:0;text-align:center;white-space:nowrap}.h{font-weight:900;letter-spacing:-.045em;line-height:.95;text-shadow:${t.golge}}.h span{display:inline-block}</style>${t.sekil}
<div class=o style="top:290px;font-weight:600;font-size:58px;letter-spacing:-1.5px;opacity:.92">${k.ust}</div>
<div class=o style="top:382px">${k.buyuk.map((s,i)=>`<div class=h ${i?`style="color:${t.vur}"`:''}><span>${s}</span></div>`).join('')}</div>
${n('salata',36,850,220,-12,1.2)}${n('beyin',835,800,205,12,1.2)}
<img id=kisi src=kisi.png style="position:absolute;left:${X0}px;top:${Y0}px;width:${1086*Z}px;filter:drop-shadow(0 0 30px #0008)">
<div style="position:absolute;left:0;right:0;top:1420px;bottom:0;background:linear-gradient(${t.alt}00,${t.alt}d0 45%,${t.alt} 66%)"></div>
${n(k.ana,640,1165,370,6,0,1)}
${k.buhar?`<svg width=1080 height=1920 style="position:absolute;inset:0;filter:blur(8px)"><g fill=none stroke="#fff" stroke-linecap=round stroke-width=20 opacity=.55><path d="M795 1215c-34-45 34-70 0-125"/><path d="M860 1210c-36-55 38-85 0-150"/></g></svg>`:''}
<div style="position:absolute;left:300px;top:${Y0+828*Z}px;background:#fff;color:#17130f;border-radius:20px;padding:20px 30px;box-shadow:0 14px 34px #0006"><div style="font-weight:800;font-size:46px;letter-spacing:-1px;white-space:nowrap">Esra Gökçen</div><div style="font-weight:600;font-size:30px;color:#5d564e;margin-top:4px">Spor eğitmeni</div></div>
<div class=o style="top:1742px;font-weight:800;font-size:46px;letter-spacing:-.5px">TrioFit24</div>`);
 await p.goto('file://'+W+'/k.html');await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));
  for(const s of document.querySelectorAll('.h span')){s.style.fontSize='100px';s.style.fontSize=Math.min(200,100*960/s.offsetWidth)+'px'}});
 await p.waitForTimeout(200);await p.screenshot({path:`${W}/studyo_${k.ad}_${ts}.png`})}
await b.close()})()
