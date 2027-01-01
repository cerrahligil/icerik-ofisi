// node kare.js <html> <klasor> <ad> <kare> <hiz> [parca toplam] : hiz 1 = uzun, 2 = kisa
const{chromium}=require('playwright');const[,,h,d,ad,N,hz,k=0,m=1]=process.argv;(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+h);
for(let i=+k;i<+N;i+=+m){await p.evaluate(t=>ciz(t),(i+1)/30*hz);await p.screenshot({path:`${d}/${ad}_${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:95})}await b.close()})()
