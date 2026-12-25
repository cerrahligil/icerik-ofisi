// node gshot3.js all | node gshot3.js t1 t2 ...  (paralel 4 sayfa)
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{ const b=await chromium.launch(); let T=JSON.parse(fs.readFileSync('tasks.json')); const a=process.argv.slice(2); const all=a[0]==='all';
 if(!all){const w=new Set(a.map(x=>Math.round(+x*30)));T=T.filter(x=>w.has(x[0]));}
 fs.mkdirSync('g2',{recursive:true}); let n=0;
 await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
  await p.goto('file://'+process.cwd()+'/gfx.html');await p.evaluate(()=>document.fonts.ready);
  while(n<T.length){const [i,s,t,f]=T[n++];await p.evaluate(([s,t,f])=>{document.body.classList.toggle('full',f);render(s,t);},[s,t,f]);
   await p.screenshot({path:`g2/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}}));
 await b.close(); console.log(T.length);})();
