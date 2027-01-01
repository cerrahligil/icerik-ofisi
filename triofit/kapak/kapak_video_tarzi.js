// Esra kapagi, video tarzinda (koyu yesil, kisinin arkasinda buyuk sari kelime). node kapak_video_tarzi.js <klasor> foto|kare <cikti.png>
//   istege bagli 4. arguman JSON: {ust,b:[satirlar],ad,kisi,z,x,y,punto} (x,y: bas ortasi/ustu, foto pikseli)
// foto: kisi_hd.png (sabit fotograf)   kare: kare_kisi.py ciktilari
const {chromium}=require('playwright'),fs=require('fs');const [,,W,T,O,J]=process.argv;const S={ust:'“Spora',b:['VAKTİM','YOK”'],ad:'Esra Gökçen',kisi:'kisi_hd.png',z:1.13,x:1112,y:1044,w:2226,punto:236,...JSON.parse(J||'{}')};
const Z=S.z,kisi=T=='foto'?`<img src=${S.kisi} class=a style="left:${540-S.x*Z}px;top:${800-S.y*Z}px;width:${S.w*Z}px;filter:drop-shadow(0 0 40px #000a)">`:'<img src=kisi.png class=a style="left:0;top:0">';
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
fs.writeFileSync(W+'/kv.html',`<!doctype html><meta charset=utf-8><style>@font-face{font-family:IS;src:url(InstrumentSerif-Italic.ttf)}*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter;font-weight:800;color:#fff;background:#06110b}
.a{position:absolute}.c{left:0;width:1080px;text-align:center;white-space:nowrap}.z{inset:0;background:radial-gradient(1000px 900px at 540px 760px,#1d6a43 0,#0d2c1c 58%,#06110b 100%)}
.z:after{content:'';position:absolute;inset:0;background-image:linear-gradient(#ffffff0d 1px,transparent 1px),linear-gradient(90deg,#ffffff0d 1px,transparent 1px);background-size:54px 54px;-webkit-mask:radial-gradient(800px 800px at 540px 700px,#000,transparent)}
.k{font-weight:900;letter-spacing:-.045em;line-height:1;padding-top:.16em;margin-top:-.16em;background:linear-gradient(#ffe873,#ffc400);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 34px #ffd21f88)}
i{font-family:IS;font-weight:400;color:#ffd21f}</style>
${T=='foto'?'<div class="a z"></div>':'<img src=arka.png class=a style="left:0;top:0"><div class=a style="inset:0;background:linear-gradient(#06110bd9,#06110b80 45%,#06110b30 70%)"></div>'}
<div class="a c" style="top:232px;font-size:104px;letter-spacing:-.03em">${S.ust}</div><div class="a c k" style="top:362px;font-size:${S.punto}px">${S.b[0]}</div><div class="a c k" style="top:582px;font-size:${S.punto}px">${S.b[1]}</div>
${kisi}<div class=a style="left:0;right:0;bottom:0;height:760px;background:linear-gradient(transparent,#06110bd0 45%,#06110b)"></div>
<div class="a c" style="top:1530px;font-size:0"><span style="display:inline-block;background:#1c6e41;border-radius:99px;font-size:62px;padding:14px 40px">TrioFit<span style="color:#ffd21f">24</span></span></div><div class="a c" style="top:1408px;font-family:IS;font-weight:400;font-size:100px;color:#ffd21f;text-shadow:0 4px 18px #000c">${S.ad}</div>`);
await p.goto('file://'+W+'/kv.html');await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))});await p.waitForTimeout(200);await p.screenshot({path:O});await b.close()})()
