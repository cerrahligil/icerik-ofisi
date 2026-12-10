const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.goto('file://'+process.cwd()+'/gfx.html'); await p.evaluate(()=>document.fonts.ready);
 const T=JSON.parse(fs.readFileSync(process.argv[2])); fs.mkdirSync('g2',{recursive:true});
 const only=process.argv[3]?new Set(process.argv[3].split(',').map(Number)):null;
 for(const [i,n,t,full] of T){ if(only&&!only.has(i)) continue;
   await p.evaluate(([n,t,full])=>{document.body.classList.toggle('full',full);render(n,t);},[n,t,full]);
   await p.screenshot({path:`g2/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90,clip:{x:0,y:0,width:1080,height:1920}}); }
 await b.close(); })();
