// Gercek fotografli kapak. node kapak.js <klasor: foto.jpg + yazi tipleri>  -> kapak_<ad>.png
// Marka logosu isim etiketiyle, kol cizgileri alt seritle kapatilir; fotograf degistirilmez.
const {chromium}=require('playwright'),fs=require('fs');const W=process.argv[2];
const K=[
 {ad:'01',renk:'#1c6e41',s:['En yakın','spor salonu:','*mutfağın'],alt:'Evde küçük bir hareket',pz:112},
 {ad:'02',renk:'#e8357f',s:['Diş fırçalarken','*ayakların','ne yapıyor?'],alt:'Lavabo başında küçük bir hareket',pz:104}];
const N='#232d47',YE='#fbd259',Z=1.55,X0=540-545*Z;
const f=(a,b,c,u)=>`@font-face{font-family:${a};src:url(${b}-latin-${c}-normal.woff2);unicode-range:U+0-FF,U+131,U+2000-206F}@font-face{font-family:${a};src:url(${b}-latin-ext-${c}-normal.woff2);unicode-range:U+100-130,U+132-24F}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of K){const st=k.s.map((t,i)=>{const h=t[0]=='*',m=h?t.slice(1):t,y=395+i*k.pz*1.27,w=m.length*k.pz*.6;
 return (h?`<rect x="${540-w/2-20}" y="${y-k.pz*.82}" width="${w+40}" height="${k.pz*1.12}" rx="12" fill="${YE}"/>`:'')+`<text x="540" y="${y}" text-anchor="middle" font-family="CP" font-weight="700" font-size="${k.pz}" fill="${N}">${m}</text>`}).join('');
 fs.writeFileSync(W+'/k.html',`<!doctype html><meta charset=utf-8><style>${f('PH','patrick-hand',400)}${f('CP','courier-prime',700)}body{margin:0}svg{display:block}</style><svg width="1080" height="1920" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fdf5e4" stop-opacity=".9"/><stop offset=".75" stop-color="#fdf5e4" stop-opacity=".78"/><stop offset="1" stop-color="#fdf5e4" stop-opacity="0"/></linearGradient></defs>
 <image href="foto.jpg" x="${X0}" y="0" width="${1086*Z}" height="${1448*Z}"/><rect width="1080" height="800" fill="url(#g)" style="mix-blend-mode:normal"/>${st}
 <path d="M-20 1578Q540 1542 1100 1578V1940H-20Z" fill="${k.renk}" stroke="${N}" stroke-width="8"/>
 <g transform="rotate(-1.5 509 1331)"><rect x="184" y="1274" width="650" height="114" rx="14" fill="${YE}" stroke="${N}" stroke-width="7"/><text x="509" y="1352" text-anchor="middle" font-family="PH" font-size="64" fill="${N}">Esra Gökçen · TrioFit24</text></g>
 <text x="540" y="1656" text-anchor="middle" font-family="PH" font-size="72" fill="#fff">${k.alt}</text></svg>`);
 await p.goto('file://'+W+'/k.html');await p.evaluate(async()=>{await document.fonts.ready;await document.querySelector('image').decode()});await p.waitForTimeout(300);await p.screenshot({path:`${W}/kapak_${k.ad}.png`})}
await b.close()})()
