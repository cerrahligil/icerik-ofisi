// node render.js <calisma_klasoru> [saniye,saniye,...]  -> onizleme kareleri ya da tam video
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
(async()=>{const W=process.argv[2],d=JSON.parse(fs.readFileSync(W+'/ses.json')),pv=process.argv[3];
const n=Math.round(d.T*30),K=pv?1:4;await Promise.all([...Array(K).keys()].map(async k=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('HATA',e.message));
await p.goto('file://'+W+'/sahne.html');await p.evaluate(d=>init(d),d);const shot=t=>p.evaluate(t=>render(t),t).then(()=>p.screenshot({type:'jpeg',quality:93}));
if(pv){for(const t of pv.split(','))fs.writeFileSync(`${W}/p_${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(+t))}
else{if(!k){await p.evaluate(()=>kapak());await p.screenshot({path:W+'/kapak.png'})}
const f=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-frames:v',String(Math.floor(n*(k+1)/K)-Math.floor(n*k/K)),`${W}/k${k}.mp4`]);f.stdin.on('error',()=>{});const end=new Promise(r=>f.on('close',r));
for(let i=Math.floor(n*k/K);i<Math.floor(n*(k+1)/K);i++)if(!f.stdin.write(await shot(i/30)))await new Promise(r=>f.stdin.once('drain',r));f.stdin.write(await shot((Math.floor(n*(k+1)/K)-1)/30));f.stdin.end();await end}
await b.close()}))})()
