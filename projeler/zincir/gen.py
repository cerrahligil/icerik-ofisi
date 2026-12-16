import calendar, datetime
Y=2027
AY=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
GN=["Pt","Sa","Ça","Pe","Cu","Ct","Pz"]
rows=""
for m in range(1,13):
    n=calendar.monthrange(Y,m)[1]
    cells=""
    for d in range(1,32):
        if d>n: cells+='<td class="x"></td>'; continue
        wd=datetime.date(Y,m,d).weekday()
        cls=' class="we"' if wd>=5 else ''
        cells+=f'<td{cls}><i>{GN[wd]}</i></td>'
    rows+=f'<tr><th class="m">{AY[m-1]}</th>{cells}<td class="t"></td></tr>'
head="".join(f"<th>{d}</th>" for d in range(1,32))
html=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:A4 landscape;margin:9mm 10mm 8mm 10mm}}
body{{font-family:"Inter",sans-serif;color:#1b1b1b;font-size:9pt;margin:0}}
.page{{position:relative;height:192mm}}
.top{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:3px solid #FFD21F;padding-bottom:2mm;margin-bottom:3mm}}
h1{{margin:0;font-size:22pt;font-weight:900;color:#0B4A2A;letter-spacing:-.01em}} h1 i{{font-weight:600;color:#555;font-size:11pt;letter-spacing:0}}
.badge{{background:#0B4A2A;color:#FFD21F;font-weight:900;font-size:9pt;letter-spacing:.12em;padding:5px 12px;border-radius:999px}}
.fields{{display:flex;gap:4mm;margin-bottom:3mm}}
.f{{flex:1;border:1.5px solid #cfcfcf;border-radius:2.5mm;padding:2mm 3mm;height:13mm;box-sizing:border-box}}
.f b{{display:block;font-size:8.4pt;color:#0B4A2A}} .f span{{font-size:7.4pt;color:#777}}
.f.y{{border-color:#FFD21F;background:#FFFBE6}}
table{{border-collapse:collapse;width:100%;table-layout:fixed}}
td,th{{border:1px solid #cfcfcf;padding:0}}
thead th{{background:#0B4A2A;color:#fff;font-size:7.6pt;height:5.5mm;font-weight:700}}
th.m{{width:19mm;text-align:left;padding-left:2mm;font-size:8.4pt;background:#F4F6F5;color:#0B4A2A}}
thead th.m{{background:#0B4A2A;color:#FFD21F}}
td{{height:10.4mm;position:relative}}
td i{{position:absolute;top:.6mm;left:.9mm;font-style:normal;font-size:5.8pt;color:#9a9a9a;font-weight:600}}
td.we{{background:#F7F8F7}}
td.x{{background:repeating-linear-gradient(45deg,#eee 0 2px,#fff 2px 5px)}}
td.t,th.t{{width:13mm}} thead th.t{{background:#FFD21F;color:#0B4A2A}}
.bot{{display:flex;gap:4mm;margin-top:3mm;align-items:stretch}}
.rule{{flex:1.4;background:#0B4A2A;color:#fff;border-radius:2.5mm;padding:2.4mm 4mm;font-size:8.6pt;line-height:1.45}}
.rule b{{color:#FFD21F}}
.sc{{flex:1;display:flex;gap:3mm}}
.s{{flex:1;border:1.5px solid #cfcfcf;border-radius:2.5mm;padding:2mm 3mm;font-size:8pt;color:#0B4A2A;font-weight:700}}
.foot{{position:absolute;bottom:0;left:0;right:0;text-align:center;font-size:7.6pt;color:#777}}
</style></head><body><div class="page">
<div class="top"><h1>Zinciri Kırma <i>{Y} · her gün tek bir çarpı</i></h1><div class="badge">HAFTADA 168 SAAT</div></div>
<div class="fields">
 <div class="f"><b>Zincirim (tek iş):</b><span>Örn. "45 dakika yan işime çalışmak"</span></div>
 <div class="f"><b>Ne zaman, nerede:</b><span>Örn. "Vardiya dönüşü 20:00, mutfak masası"</span></div>
 <div class="f y"><b>Yorgun gün hali (en küçük adım):</b><span>Örn. "5 dakika, bir mesaj"</span></div>
</div>
<table><thead><tr><th class="m">{Y}</th>{head}<th class="t">Toplam</th></tr></thead><tbody>{rows}</tbody></table>
<div class="bot">
 <div class="rule"><b>Nasıl:</b> Yaptığın her gün kutuya büyük bir <b>X</b> at. Birkaç gün sonra bir zincir oluşur; işin artık o zinciri kırmamak.<br><b>Kural:</b> Bir gün kaçırırsan olur. <b>İki gün üst üste kaçırma.</b> Yorgun günlerde "en küçük adım" da X sayılır.</div>
 <div class="sc"><div class="s">En uzun zincirim:<br><br>______ gün</div><div class="s">Yıl toplamı:<br><br>______ gün</div></div>
</div>
<div class="foot">@ferhat.cerrahligil · Bağımsız Herbalife Distribütörü</div>
</div></body></html>'''
open("zincir.html","w").write(html)
