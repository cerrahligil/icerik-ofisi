// "Beni Tanı" ve "Nasıl İşler" story'leri. node story.js -> teslim/Story_*.png  (üst 250 / alt 300 px boş kalır)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const T=path.join(__dirname,'../../teslim'),P='data:image/png;base64,'+fs.readFileSync(T+'/ferhat_portre.png').toString('base64');
const h=(u,k,f=112)=>`<div class="u">${u}</div><div class="k"><span style="font-size:${f}px">${k}</span></div>`;
const kart=(...x)=>x.map(([e,t,a])=>`<div class="kart"><i>${e}</i><div><b>${t}</b>${a?`<p>${a}</p>`:''}</div></div>`).join('');
const foto=`<img src="${P}"><div class="golge"></div>`;
const adim=n=>`<div class="adim">${n}</div>`;
const V={Beni_Tani:['BENİ TANI',[
 [h('Merhaba, ben','FERHAT',130)+`<div class="alt">Burada <em>beslenme alışkanlıklarını</em><br>konuşuyoruz 👋</div>`,foto],
 [h('Ben diyetisyen','DEĞİLİM')+kart(['❌','Liste yazmam'],['❌','Teşhis koymam'],['✅','Günlük düzenini konuşurum','Küçük ve yapılabilir alışkanlıklar.'])+`<div class="not">Sağlığınla ilgili bir durum varsa<br>adres doktorun ve diyetisyenin.</div>`],
 [h('Neden','BU SAYFA?')+`<div class="metin">Çoğumuz ne yememiz gerektiğini<br>aşağı yukarı <em>biliyoruz.</em></div><div class="metin">Zor olan, yoğun bir günün akşamında<br>bildiğini <em>yapabilmek.</em></div><div class="metin buyuk">Bu sayfa<br>o akşamlar için. 🌙</div>`],
 [h('Baştan','SÖYLEYEYİM')+kart(['🤝','Bağımsız Herbalife Distribütörüyüm','Sonradan öğrenmeni istemem.'],['💬','Bana yazınca ürün anlatarak başlamam','Önce bir gününün nasıl geçtiğini sorarım.'],['👌','Karar her zaman senin'])],
 [h('Şimdi','SIRA SENDE',108)+`<div class="metin buyuk">En çok hangi öğünde<br><em>zorlanıyorsun?</em></div><div class="bos"></div>`]]],
Nasil_Isler:['NASIL İŞLER',[
 [h('“DÜZEN” yazınca','NE OLUYOR?')+`<div class="alt">Üç adımda <em>anlatayım</em> 👇</div>`,foto],
 [adim(1)+h('Önce gününü','SORARIM')+`<div class="balon sag">DÜZEN</div><div class="balon sol">Merhaba 🙂 Sıradan bir günün nasıl geçiyor?</div><div class="balon sol">En çok hangi öğünde zorlanıyorsun?</div>`],
 [adim(2)+h('Birlikte tek bir şey','SEÇERİZ')+kart(['🍳','Kahvaltıyı oturarak yapmak'],['🍽️','Paketi değil, tabağı getirmek'],['📵','İlk beş lokmada ekransız kalmak'])+`<div class="not">Bunlar örnek. Seninkini sen seçersin.</div>`],
 [adim(3)+h('Üç gün sonra','YAZARIM')+`<div class="balon sol">Seçtiğin şey nasıl gitti?</div><div class="metin">Olduysa <em>devam ederiz.</em></div><div class="metin">Olmadıysa <em>biraz daha küçültürüz.</em></div>`],
 [h('Merak','ETTİKLERİN',108)+kart(['💸','Yazmak ücretli mi?','Hayır, konuşmak ücretsiz.'],['📦','Ürün almak zorunda mıyım?','Hayır. Merak edersen anlatırım.'],['📋','Diyet listesi verir misin?','Hayır, o diyetisyenin işi.'])+`<div class="cta">💬 Mesajla <b>“DÜZEN”</b> yaz</div>`]]]};
const css=`*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter;color:#fff;background:radial-gradient(120% 60% at 50% 35%,#137A45 0%,#08311D 60%,#04170D 100%)}.c{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.04) 0 36px,rgba(0,0,0,.06) 36px 72px)}
.g{position:absolute;top:262px;left:70px;right:70px;text-align:center;display:flex;flex-direction:column;align-items:center}
.r{border:3px solid #FFD21F;color:#FFD21F;font-weight:900;font-size:32px;letter-spacing:.14em;padding:10px 26px;border-radius:99px;margin-bottom:34px}
.u{font-weight:900;font-size:72px;letter-spacing:-2px}.k span{display:inline-block;margin:16px 0 44px;background:#FFD21F;color:#111;font-weight:900;letter-spacing:-3px;line-height:1.05;padding:18px 32px 14px;border-radius:14px;transform:rotate(-1.5deg);box-shadow:0 10px 0 rgba(0,0,0,.3)}
em{font-style:normal;color:#FFD21F}.alt{font-weight:800;font-size:50px;line-height:1.25}
.kart{width:100%;display:flex;gap:30px;align-items:center;text-align:left;background:#fff;color:#111;border-radius:30px;padding:34px 38px;margin-bottom:24px;box-shadow:0 12px 24px rgba(0,0,0,.3)}.kart i{font-style:normal;font-size:66px;width:80px;flex:none;text-align:center}.kart b{font-weight:800;font-size:46px;line-height:1.18;letter-spacing:-1px}.kart p{font-size:37px;margin-top:10px;color:#3a3f47;font-weight:500;line-height:1.25}
.not{margin-top:24px;font-size:38px;font-weight:600;line-height:1.35;color:#DDEBE3}.metin{font-weight:700;font-size:48px;line-height:1.35;margin:26px 0;white-space:nowrap}.buyuk{font-size:72px;font-weight:900;line-height:1.15;letter-spacing:-2px}
.balon{font-weight:700;font-size:48px;line-height:1.25;padding:32px 40px;border-radius:40px;margin-bottom:26px;max-width:800px;text-align:left}.sol{align-self:flex-start;background:#fff;color:#111;border-bottom-left-radius:8px}.sag{align-self:flex-end;background:#FFD21F;color:#111;border-bottom-right-radius:8px;font-weight:900}
.adim{width:120px;height:120px;border-radius:50%;background:#fff;color:#08311D;font-weight:900;font-size:76px;line-height:120px;margin-bottom:26px}
.bos{width:860px;height:430px;margin-top:40px}.cta{margin-top:18px;font-size:54px;font-weight:700}.cta b{color:#FFD21F;font-weight:900}
img{position:absolute;left:65px;bottom:0;width:950px}.golge{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(transparent,rgba(4,23,13,.97))}
.f{position:absolute;left:0;right:0;bottom:250px;text-align:center;font-weight:600;font-size:32px;color:#E4F0E8}`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [ad,[r,L]] of Object.entries(V))for(let i=0;i<L.length;i++){
await p.setContent(`<html lang="tr"><style>${css}</style><div class="c"></div>${L[i][1]||''}<div class="g"><div class="r">${r} · ${i+1}/${L.length}</div>${L[i][0]}</div><div class="f">Ferhat Cerrahlıgil · Bağımsız Herbalife Distribütörü</div>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
console.log(ad,i+1,'alt',await p.evaluate(()=>Math.round(document.querySelector('.g').getBoundingClientRect().bottom)));
await p.screenshot({path:`${T}/Story_${ad}_${i+1}.png`});}await b.close()})();
