// Halkali kapak: node kapak_halka.js <seffaf_kisi.png> <cikti.png> '{"b1":"KENDİNE","b2":"NE YAZDIN?","z":.8,"x":810,"y":125,"ky":690,"p1":222,"p2":150}'
// x,y = fotografta basin ortasi/tepesi (px), z = olcek, ky = kapakta basin tepesi
const {chromium}=require('playwright'),fs=require('fs');(async()=>{
const [,,kisi,out,js]=process.argv,S={z:.8,x:810,y:125,w:1500,ky:690,p1:222,p2:150,...JSON.parse(js)};
const im='data:image/png;base64,'+fs.readFileSync(kisi).toString('base64');
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(`<style>body{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Inter;background:radial-gradient(ellipse 900px 1000px at 50% 52%,#15653a 0,#0d4427 42%,#04190e 78%,#020f08 100%)}
div,img{position:absolute}.t{left:0;width:1080px;text-align:center;white-space:nowrap;line-height:1}</style>
<div style="left:93px;top:702px;width:894px;height:894px;border-radius:50%;box-sizing:border-box;border:5px solid #b4aa22;box-shadow:0 0 70px #c8c02a55,inset 0 0 60px #1d7a4655"></div>
<img src="${im}" style="width:${S.w*S.z}px;left:${540-S.x*S.z}px;top:${S.ky-S.y*S.z}px;filter:drop-shadow(0 0 26px #0008)">
<div style="left:0;top:1290px;width:1080px;height:630px;background:linear-gradient(#020f0800,#020f08cc 34%,#020f08 50%)"></div>
<div class="t" style="top:${382-S.p1/2}px;font-size:${S.p1}px;font-weight:900;letter-spacing:-.045em;padding:.12em 0;margin-top:-.12em;background:linear-gradient(#ffec6a 15%,#fbcb1c 85%);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 22px #f5c51888)">${S.b1}</div>
<div class="t" style="top:${583-S.p2/2}px;font-size:${S.p2}px;font-weight:900;letter-spacing:-.04em;color:#fff;text-shadow:0 6px 24px #0008">${S.b2}</div>
<div class="t" style="top:1466px;font-size:126px;font-weight:800;letter-spacing:-.05em;color:#fff;text-shadow:0 4px 22px #000a">TrioFit<span style="color:#ffd21f">24</span></div>
<div class="t" style="top:1602px;font-size:45px;font-weight:500;color:#fff">Beslenme · Spor · Zihin</div>`);
await p.waitForTimeout(400);await p.screenshot({path:out});await b.close()})()
