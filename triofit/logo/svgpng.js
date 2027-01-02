// node svgpng.js <boy> a.svg b.svg ... : yanina png yazar
const{chromium}=require('playwright'),fs=require('fs');(async()=>{const n=+process.argv[2],b=await chromium.launch(),p=await b.newPage({viewport:{width:n,height:n}});
for(const f of process.argv.slice(3)){await p.setContent('<style>*{margin:0}svg{width:100vw;height:100vh;display:block}</style>'+fs.readFileSync(f,'utf8'));await p.screenshot({path:f.replace('.svg','.png')})}await b.close()})()
