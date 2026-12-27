// Öne çıkan kapakları (1080x1920, içerik ortadaki dairede). node one_cikan.js -> teslim/One_Cikan_*.png
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const T=path.join(__dirname,'../../teslim'),P='data:image/png;base64,'+fs.readFileSync(T+'/ferhat_portre.png').toString('base64');
const Y='#FFD21F',W='#fff',s=c=>`fill="none" stroke="${c}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"`;
const V=[
['1_Beni_Tani','Beni Tanı',null],
['2_Nasil_Isler','Nasıl İşler',`<path ${s(W)} d="M34 196h50v-46h50v-46h50V58h26"/><path ${s(Y)} d="M50 104L112 46M74 42h40v40"/>`],
['3_Aliskanlik','Alışkanlık',`<path ${s(W)} d="M200 88A86 86 0 1 0 206 126"/><path ${s(W)} d="M206 44v46h-46"/><path ${s(Y)} d="M84 122l26 26 48-52"/>`],
['4_Sofra','Sofra',`<circle cx="122" cy="120" r="46" ${s(Y)}/><circle cx="122" cy="120" r="18" fill="${Y}"/><path ${s(W).replace("13","10")} d="M14 48v34q0 18 20 18t20-18V48M34 48v146M214 194V48q-22 20-22 72h22"/>`],
['5_Sorular','Sorular',`<path ${s(W)} d="M52 40h136q20 0 20 20v88q0 20-20 20h-70l-44 36v-36H52q-20 0-20-20V60q0-20 20-20z"/><path ${s(Y)} d="M98 84q4-20 23-20t22 20c0 18-22 18-22 34"/><circle cx="121" cy="141" r="9" fill="${Y}"/>`],
['6_Fit_Maraton','Fit Maraton',`<path ${s(W)} d="M58 30v184"/><path d="M58 40h134l-30 42 30 42H58z" fill="${Y}" stroke="${Y}" stroke-width="13" stroke-linejoin="round"/>`]];
const css=`*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;background:radial-gradient(circle at 50% 50%,#168A4F 0%,#0A4427 34%,#04170D 85%)}.c{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.04) 0 36px,rgba(0,0,0,.06) 36px 72px)}svg{position:absolute;left:230px;top:650px;width:620px}.d{position:absolute;left:0;top:420px;width:1080px;height:1080px}.d img{position:absolute;width:1500px;left:-240px;top:120px}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}}),u=[];
for(const [ad,n,g] of V){await p.setContent(`<style>${css}</style><div class="c"></div>`+(g?`<svg viewBox="0 0 240 240">${g}</svg>`:`<div class="d"><img src="${P}"></div>`));await p.waitForTimeout(150);
const o=`${T}/One_Cikan_${ad}.png`;await p.screenshot({path:o});u.push([n,'data:image/png;base64,'+fs.readFileSync(o).toString('base64')]);}
await p.setViewportSize({width:1080,height:300});
await p.setContent(`<style>body{margin:0;background:#0c0f14;display:flex;justify-content:space-evenly;padding-top:45px;font:500 23px Inter;color:#fff;text-align:center}i{display:block;width:150px;height:150px;border-radius:50%;background-size:100% auto;background-position:center;box-shadow:0 0 0 5px #0c0f14,0 0 0 9px #30353c;margin-bottom:22px}</style>`+u.map(([n,x])=>`<div><i style="background-image:url(${x})"></i>${n}</div>`).join(''));
await p.waitForTimeout(300);await p.screenshot({path:T+'/One_Cikan_onizleme.png'});await b.close()})();
