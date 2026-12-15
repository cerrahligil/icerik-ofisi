const { chromium } = require('playwright');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 const names={s1:'Iki_Ses_Story_1_Yeni_Video.png',s2:'Iki_Ses_Story_2_Anket.png',s3:'Iki_Ses_Story_3_Yontemler.png'};
 for(const k of Object.keys(names)){ await p.goto('file://'+process.cwd()+'/story.html?'+k); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300); await p.screenshot({path:names[k]}); }
 await b.close(); })();
