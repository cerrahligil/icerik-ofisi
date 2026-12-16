const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage();
 await p.goto('file://'+process.cwd()+'/yaprak.html'); await p.evaluate(()=>document.fonts.ready);
 await p.pdf({path:'Kendi_Vardiyam_2027_Masa_Takvimi.pdf',format:'A4',printBackground:true,preferCSSPageSize:true}); await b.close(); })();
