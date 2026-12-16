const { chromium } = require('playwright');
const AY=["01_Ocak","02_Subat","03_Mart","04_Nisan","05_Mayis","06_Haziran","07_Temmuz","08_Agustos","09_Eylul","10_Ekim","11_Kasim","12_Aralik"];
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(let i=0;i<12;i++){ await p.goto('file://'+process.cwd()+'/story.html?s'+(i+1)); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({path:'out/Story_Soz_'+AY[i]+'.png'}); }
 await b.close(); })();
