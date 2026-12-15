const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage();
 await p.goto('file://'+process.cwd()+'/rehber.html'); await p.evaluate(()=>document.fonts.ready);
 await p.pdf({path:'Icerik_Ofisi_Rehberi.pdf',format:'A4',printBackground:true,preferCSSPageSize:true}); await b.close(); })();
