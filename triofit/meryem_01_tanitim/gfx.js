// node gfx.js <cikti klasoru> <k> <n> [sn,sn..]  : her karenin arka (b) ve on (t) katmani
const{chromium}=require('playwright'),fs=require('fs');const[,,O,k,n,ls]=process.argv;const F=Math.round((11.667-11/30)*30)+57,A=11/30;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/gfx.html');await p.evaluate(()=>document.fonts.load('40px IS'));await p.evaluate(()=>{render(1.7,'b')});await p.evaluate(()=>document.fonts.ready);
if(k=='kapak'){await p.evaluate(()=>render(0,'k'));await p.screenshot({path:O+'/kapak.png',omitBackground:true});return b.close()}
const K=ls?ls.split(',').map(s=>Math.round((s-A)*30)):[...Array(F).keys()].filter(i=>i%n==k);let e={};
for(const i of K)for(const c of'bt'){await p.evaluate(([t,c])=>render(t,c),[A+i/30+.001,c]);const h=await p.evaluate(()=>document.getElementById('k').innerHTML);const f=`${O}/${c}${String(i).padStart(4,'0')}.png`;
if(!h){fs.rmSync(f,{force:true});continue}if(e[c]&&e[c][0]==h){fs.copyFileSync(e[c][1],f);continue}await p.screenshot({path:f,omitBackground:true});e[c]=[h,f]}
await b.close()})()
