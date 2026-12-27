// Müşteri sayfası kapakları. Stil: ../gun4/kapak.html (Ferhat'ın standart kapağı). node kapak.js -> teslim/
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const T=path.join(__dirname,'../../teslim');
const css=fs.readFileSync(path.join(__dirname,'../gun4/kapak.html'),'utf8').match(/<style>([\s\S]*?)<\/style>/)[1]
 .replace('ferhat_cut.png','data:image/png;base64,'+fs.readFileSync(T+'/ferhat_portre.png').toString('base64'));
const R={b:'background:#fff;color:#111',k:'background:#2a2f3a;color:#fff',s:'background:#FFD21F;color:#111'};
// ad, üst satır, sarı kutu, kutu punto, alt satır, sol balon [renk, metin], sağ balon
const V=[
['1_Diyetisyen_Degilim','Ben diyetisyen','DEĞİLİM',108,'Peki <b>ne yapıyorum?</b> 🤔',['k','Liste ✗'],['s','Düzen ✓']],
['2_Pazartesi','“Pazartesi','BAŞLIYORUM”',104,'Peki ya <b>çarşamba?</b> 😅',['b','Pazartesi<br>💪'],['k','Çarşamba<br>😴']],
['3_Bayat_Misir','Bir haftalık','BAYAT MISIR',104,'Peki <b>neden yediler?</b> 🍿',['b','“Tadı<br>kötü.”'],['k','“Ama<br>yedim.”']],
['4_Dolap','Dolabı yine mi','AÇTIN?',108,'Aslında <b>ne arıyorsun?</b> 👀',['b','“Aç<br>mıyım?”'],['k','“Canım mı<br>sıkıldı?”']],
['5_Dun_Aksam','Dün akşam','NE YEDİN?',106,'Tadını <b>hatırlıyor musun?</b> 📺',['b','“Şey…”'],['k','“Dizi<br>vardı.”']],
['6_Lastik','Bir lastiğin','PATLADI',108,'Diğer üçünü de <b>patlatma!</b> 🚗',['k','“Nasılsa<br>bozuldu.”'],['s','Stepnen<br>var.']]];
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}}),u=[];
for(const [ad,a,b,f,c,l,r] of V){
const bl=(y,st)=>`<div class="bl" style="${st};${R[y[0]]};font-size:${y[1].includes("<br>")?52:62}px;font-weight:900;text-align:center;white-space:nowrap">${y[1]}</div>`;
await p.setContent(`<html lang="tr"><style>${css}.t2 span{font-size:${f}px;padding:16px 30px 12px}.t1{top:372px}.badge{top:276px}.t2{top:474px}.t3{top:652px}.foot small{color:#E4F0E8}</style><div class="bg"></div><div class="curt"></div><div class="photo"></div><div class="shade"></div>
${bl(l,'left:36px;top:890px;transform:rotate(-4deg)')}${bl(r,'right:36px;top:1000px;transform:rotate(3deg)')}
<div class="badge">ÖNCE ALIŞKANLIK</div><div class="t t1">${a}</div><div class="t t2"><span>${b}</span></div><div class="t t3">${c}</div>
<div class="foot">Ferhat Cerrahlıgil<small>@ferhatcerrahligilcoach · Bağımsız Herbalife Distribütörü</small></div>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
console.log(ad,JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.t2 span,.bl')].map(e=>{const q=e.getBoundingClientRect();return[Math.round(q.left),Math.round(q.right),Math.round(q.top),Math.round(q.bottom)]}))));
const o=`${T}/Musteri_Kapak_${ad}.png`;await p.screenshot({path:o});u.push('data:image/png;base64,'+fs.readFileSync(o).toString('base64'));}
await p.setViewportSize({width:1080,height:966});
await p.setContent(`<style>body{margin:0;background:#0c0f14;display:grid;grid-template-columns:repeat(3,1fr);gap:6px}div{height:480px;background-size:100% auto;background-position:center}</style>`+u.map(x=>`<div style="background-image:url(${x})"></div>`).join(''));
await p.waitForTimeout(300);await p.screenshot({path:T+'/Musteri_Kapak_profil_onizleme.jpg',type:'jpeg',quality:92});await br.close()})();
