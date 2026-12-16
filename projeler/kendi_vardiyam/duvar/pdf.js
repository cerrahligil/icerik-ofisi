const { chromium } = require('playwright');
const [inp,out]=process.argv.slice(2);
(async()=>{ const b=await chromium.launch(); const p=await b.newPage();
 await p.goto('file://'+process.cwd()+'/'+inp); await p.evaluate(()=>document.fonts.ready);
 await p.pdf({path:out,printBackground:true,preferCSSPageSize:true}); await b.close(); })();
