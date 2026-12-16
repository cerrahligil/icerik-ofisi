const { chromium } = require('playwright');
const AY=["01_Ziglar","02_Rohn","03_Vanderkam","04_Clear","05_Ziglar","06_Hardy","07_Sharma","08_Hormozi","09_Tracy","10_Rohn","11_Clear","12_Dweck"];
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(let i=0;i<12;i++){ await p.goto('file://'+process.cwd()+'/story.html?s'+(i+1)); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(200);
  await p.screenshot({path:'out/Story_Soz_'+AY[i]+'.png'}); }
 await b.close(); })();
