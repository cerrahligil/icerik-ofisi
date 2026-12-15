const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}});
 p.on('pageerror',e=>console.log('ERR',e.message)); p.on('console',m=>console.log(m.text()));
 await p.goto('file://'+process.cwd()+'/gfx.html'); await p.evaluate(()=>document.fonts.ready);
 const args=process.argv.slice(2);
 if(args[0]==='all'){ const SC=JSON.parse(fs.readFileSync('scenes.json')); fs.mkdirSync('g',{recursive:true});
   for(const [a,b2,mode,name] of SC){ if(mode!=='split'||(args[1]&&!args.slice(1).includes(name))) continue;
     for(let i=Math.round(a*30);i<Math.round(b2*30);i++){ await p.evaluate(([n,t])=>render(n,t),[name,i/30]); await p.screenshot({path:`g/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90,clip:{x:0,y:0,width:1080,height:1920}}); } }
 } else { for(const s of args){ const [n,t]=s.split('@'); await p.evaluate(([n,t])=>render(n,t),[n,+t]); await p.screenshot({path:`t_${n}_${t}.jpg`,type:'jpeg',quality:80}); } }
 await b.close(); })();
