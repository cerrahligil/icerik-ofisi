import re
h=open('yaprak.html').read()
eco='''
@page{size:A4;margin:0}
.a4{width:210mm;height:297mm;position:relative;page-break-after:always;overflow:hidden}
.a4:last-child{page-break-after:auto}
.a4 .pg{page-break-after:auto;height:148.5mm}
.cut{position:absolute;left:0;right:0;top:148.5mm;border-top:1px dashed #bbb;z-index:9}
.cut span{position:absolute;left:4mm;top:-2.2mm;background:#fff;padding:0 1.5mm;font-size:6pt;color:#999;letter-spacing:.1em}
/* mürekkep tasarrufu */
.q{background:#fff;color:#0B4A2A;border:1.8px solid #0B4A2A}
.q small{color:#9a7a00}
.mn i{background:#fff;color:#0B4A2A;border:1.6px solid #0B4A2A}
.cvb{background:#fff;color:#0B4A2A;border-bottom:3px solid #FFD21F}
.cvb .kick{color:#9a7a00} .sub{color:#555} .yr{color:#EEF3EF}
.lg{background:#fff;color:#0B4A2A;border:1.6px solid #0B4A2A} .lg b{color:#0B4A2A}
.r{border-color:#0B4A2A} .r.full{background:#0B4A2A} .r.half{background:linear-gradient(90deg,#0B4A2A 50%,#fff 50%)}
.big{background:#fff;border:2px solid #FFD21F}
.st thead th{background:#fff;color:#0B4A2A;border-bottom:2px solid #0B4A2A}
.wm{color:#F0F4F1}
'''
h=h.replace('</style>',eco+'</style>')
# kapaktaki saat ikonu beyaz akrep -> yeşil
h=h.replace('stroke="#FFFFFF"','stroke="#0B4A2A"')
pages=re.findall(r'<div class="pg[ "].*?(?=<div class="pg[ "]|</body>)',h,re.S)
body=h[:h.index('<body>')+6]
CUT='<div class="cut"><span>✂ KES</span></div>'
for i in range(0,len(pages),2):
    body+='<div class="a4">'+pages[i]+(pages[i+1] if i+1<len(pages) else '')+CUT+'</div>'
open('eko.html','w').write(body+'</body></html>')
print(len(pages))
