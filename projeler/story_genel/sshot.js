const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 const names={s1:'Story_Zaman_Bulunmaz_Ayrilir.png',s2:'Story_Test_168_Saat.png',s3:'Story_Soru_Kutusu.png',s4:'Story_Anket_Yan_Is_Engeli.png'};
 for(const k of Object.keys(names)){ await p.goto('file://'+process.cwd()+'/story.html?'+k); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300); await p.screenshot({path:names[k]}); }
 await b.close(); })();
