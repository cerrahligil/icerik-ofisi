// Müşteri sayfası kapakları: node kapak.js  -> teslim/Musteri_Kapak_*.png + profil önizleme
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const T=path.join(__dirname,'../../teslim');
const P='data:image/png;base64,'+fs.readFileSync(T+'/ferhat_portre.png').toString('base64');
const s='stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"';
const ik={
liste:`<g ${s} stroke="V"><rect x="45" y="25" width="150" height="190" rx="14"/><path d="M75 75h90M75 115h90M75 155h55"/></g><path d="M30 205L210 35" stroke="K" stroke-width="16" stroke-linecap="round"/>`,
takvim:`<g ${s} stroke="V"><rect x="30" y="45" width="180" height="165" rx="14"/><path d="M30 95h180M75 25v40M165 25v40"/></g><rect x="55" y="115" width="42" height="36" rx="6" fill="K"/><g fill="V"><circle cx="135" cy="133" r="8"/><circle cx="178" cy="133" r="8"/><circle cx="76" cy="180" r="8"/><circle cx="135" cy="180" r="8"/><circle cx="178" cy="180" r="8"/></g>`,
misir:`<g fill="K"><circle cx="75" cy="75" r="26"/><circle cx="118" cy="52" r="30"/><circle cx="164" cy="75" r="27"/><circle cx="120" cy="85" r="26"/></g><g ${s} stroke="V"><path d="M45 100h150l-22 115H67z"/><path d="M95 100l8 115M145 100l-8 115"/></g>`,
dolap:`<g ${s} stroke="V"><rect x="60" y="20" width="120" height="195" rx="14"/><path d="M60 90h120M82 45v25M82 112v45"/></g><rect x="112" y="112" width="52" height="52" fill="K" transform="rotate(6 138 138)"/>`,
tabak:`<g ${s} stroke="V"><circle cx="120" cy="120" r="68"/><path d="M22 50v45M40 50v45M31 95v100M215 50c-20 20-20 60 0 75v70"/></g><text x="120" y="153" font-family="Inter" font-weight="900" font-size="92" text-anchor="middle" fill="K">?</text>`,
lastik:`<g ${s} stroke="V"><circle cx="120" cy="120" r="46"/><path d="M120 74v92M74 120h92M88 88l64 64M152 88l-64 64"/></g><circle cx="120" cy="120" r="80" fill="none" stroke="V" stroke-width="34"/><path d="M186 8l9 28 28-9-9 28 24 15-28 9 3 29-23-18-23 18 3-29-28-9 24-15-9-28 28 9z" fill="K"/>`};
const V=[['1_Diyetisyen_Degilim','Ben diyetisyen','DEĞİLİM','liste',150],['2_Pazartesi','“Pazartesi','BAŞLIYORUM”','takvim',132],['3_Bayat_Misir','1 haftalık','BAYAT MISIR','misir',132],['4_Dolap','Dolabı yine mi','AÇTIN?','dolap',176],['5_Dun_Aksam','Dün akşam','NE YEDİN?','tabak',160],['6_Lastik','Bir lastik','PATLADI','lastik',170]];
const R=[{b:'#123C2E',y:'#FFF8EA',k:'#F6B93B',i:'#123C2E',g:'#2B6A52'},{b:'#F6EEDD',y:'#123C2E',k:'#F6B93B',i:'#123C2E',g:'#FFFFFF'}];
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});const u=[];
for(let n=0;n<V.length;n++){const [ad,a,b,ic,f]=V[n],r=R[n%2];
await p.setContent(`<html lang="tr"><style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter;background:radial-gradient(circle at 50% 62%,${r.g},${r.b} 62%)}
.t{position:absolute;top:300px;width:1080px;text-align:center}.a{font:italic 600 84px Inter;color:${r.y};letter-spacing:-2px}.b{display:inline-block;margin-top:22px;padding:34px 38px 20px;border-radius:22px;background:${r.k};color:${r.i};font-weight:900;font-size:${f*.94}px;line-height:1.05;letter-spacing:-4px;white-space:nowrap}
img{position:absolute;left:-10px;top:${1920-1218}px;width:1100px}.i{position:absolute;right:50px;top:735px;width:270px}
.d{position:absolute;left:0;right:0;bottom:0;height:425px;background:#123C2E;border-top:10px solid #F6B93B}.n{position:absolute;top:1535px;width:1080px;text-align:center;color:#FFF8EA;font-weight:800;font-size:46px}.n div{font-weight:500;font-size:32px;margin-top:8px}</style>
<div class="t"><div class="a">${a}</div><div class="b">${b}</div></div><svg class="i" viewBox="0 0 240 240">${ik[ic].replaceAll('"V"',`"${r.y}"`).replaceAll('"K"',`"${r.k}"`)}</svg><img src="${P}"><div class="d"></div><div class="n">Ferhat Cerrahlıgil<div>Bağımsız Herbalife Distribütörü</div></div>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
const w=await p.evaluate(()=>document.querySelector('.b').getBoundingClientRect().width);if(w>980)console.log('GENİŞ',ad,w);
const o=`${T}/Musteri_Kapak_${ad}.png`;await p.screenshot({path:o});u.push('data:image/png;base64,'+fs.readFileSync(o).toString('base64'));}
await p.setViewportSize({width:1080,height:966});
await p.setContent(`<style>body{margin:0;background:#0c0f14;display:grid;grid-template-columns:repeat(3,1fr);gap:6px}div{height:480px;background-size:100% auto;background-position:center}</style>`+u.map(x=>`<div style="background-image:url(${x})"></div>`).join(''));
await p.waitForTimeout(300);await p.screenshot({path:T+'/Musteri_Kapak_profil_onizleme.jpg',type:'jpeg',quality:92});await br.close()})();
