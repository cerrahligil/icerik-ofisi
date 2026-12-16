import calendar, datetime
Y=2027
AY=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
SOZ=[("Hiçbir şeyi hedeflemezsen, her seferinde onu vurursun.","Zig Ziglar"),
("Başarı, her gün uygulanan birkaç basit disiplinden ibarettir.","Jim Rohn"),
("\u201cVaktim yok\u201d demek, çoğu zaman \u201cbu benim önceliğim değil\u201d demektir.","Laura Vanderkam"),
("Hedeflerinin seviyesine yükselmezsin; sistemlerinin seviyesine düşersin.","James Clear"),
("Motivasyon kalıcı değil derler. Banyo da kalıcı değil; o yüzden her gün öneriyoruz.","Zig Ziglar"),
("Küçük, akıllı seçimler + istikrar + zaman = büyük fark.","Darren Hardy"),
("Her değişim başta zor, ortada dağınık, sonunda muhteşemdir.","Robin Sharma"),
("Yeterince çok tekrar, şansı devreden çıkarır.","Alex Hormozi"),
("İki kurbağa yemen gerekiyorsa, önce daha çirkin olanı ye.","Brian Tracy"),
("Disiplin, hedeflerle başarı arasındaki köprüdür.","Jim Rohn"),
("Asla iki kez üst üste kaçırma.","James Clear"),
("Yolda olmak, varmış olmaktan iyidir.","Carol Dweck")]
import sys
MODE=sys.argv[1] if len(sys.argv)>1 else "ekran"
Z=2**0.5; B=3 if MODE=="matbaa" else 0
WD=["Pt","Sa","Ça","Pe","Cu","Ct","Pz"]
def month(m):
    weeks=calendar.Calendar(0).monthdayscalendar(Y,m)
    while len(weeks)<6: weeks.append([0]*7)
    rows=""
    for w in weeks:
        cells=""
        first=next((i for i,d in enumerate(w) if d),None); last=max((i for i,d in enumerate(w) if d),default=None)
        for i,d in enumerate(w):
            if not d: cells+='<span class="c e"></span>'; continue
            cls="c we" if i>=5 else "c"
            cells+=f'<span class="{cls}"><em>{d}</em></span>'
        line=''.join(f'<b class="ln" style="left:calc({i} * var(--px) + var(--px)/2 + var(--d)/2);width:calc(var(--px) - var(--d))"></b>' for i in range(7) if i+1<7 and w[i] and w[i+1])
        rows+=f'<div class="wk">{line}{cells}<span class="tt">{"<u></u>" if any(w) else ""}</span></div>'
    hd="".join(f"<span>{x}</span>" for x in WD)+'<span class="th">saat</span>'
    return f'<div class="mo"><div class="mh"><h3>{AY[m-1]}</h3><small>____ saat</small></div><p class="qt">{SOZ[m-1][0]} <b>{SOZ[m-1][1]}</b></p><div class="wh">{hd}</div>{rows}</div>'
link='''<svg viewBox="0 0 40 40" class="lk"><circle cx="20" cy="20" r="16.5" fill="none" stroke="#FFD21F" stroke-width="4.5"/><path d="M20 20 L20 9.5" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/><path d="M20 20 L13 24" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/><circle cx="20" cy="20" r="2.6" fill="#FFD21F"/></svg>'''
html=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:{297+2*B}mm {420+2*B}mm;margin:0}}
.sheet{{width:{297+2*B}mm;height:{420+2*B}mm;position:relative;overflow:hidden;background:#fff}}
.bb{{position:absolute;left:0;right:0;top:0;height:{B+38*Z}mm;background:#0B4A2A}}
.pg{{position:absolute;left:{B}mm;top:{B}mm;zoom:{Z}}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:"Inter",sans-serif;color:#0B4A2A}}
.pg{{width:210mm;height:297mm;position:relative;background:#FFFFFF;overflow:hidden}}
.hero{{background:#0B4A2A;color:#fff;padding:8.5mm 13mm 0;height:38mm;position:relative;overflow:hidden}}
.yr{{position:absolute;right:-3mm;top:3mm;font-size:62pt;font-weight:900;color:#14593A;letter-spacing:-.04em}}
.kick{{font-size:8.5pt;letter-spacing:.18em;font-weight:800;color:#FFD21F;position:relative}}
h1{{margin:1.5mm 0 0;font-size:40pt;font-weight:900;letter-spacing:-.03em;line-height:1;position:relative;display:flex;align-items:center;gap:4mm}}
h1 mark{{background:#FFD21F;color:#0B4A2A;padding:0 2.5mm;border-radius:1.5mm}}
.lk{{width:13mm;height:auto}}
.sub{{margin-top:2.5mm;font-size:10pt;color:#DCE8E0;position:relative}}
.fields{{display:grid;grid-template-columns:1.25fr 1.25fr 1fr;gap:4mm;padding:4.5mm 13mm 0}}
.f{{border-bottom:1.6px solid #0B4A2A;padding-bottom:3.5mm;font-size:7.6pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase}}
.f span{{display:block;font-weight:500;letter-spacing:0;text-transform:none;color:#8a8a7a;font-size:7pt;margin-top:.6mm}}
.f.y{{border-bottom-color:#E0B400}}
.wm{{position:absolute;left:50%;top:57%;transform:translate(-50%,-50%) rotate(-32deg);font-size:58pt;font-weight:900;color:#E6EEE8;white-space:nowrap;letter-spacing:-.01em;z-index:0}}
.grid{{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,1fr);gap:2.6mm 5mm;padding:3mm 13mm 0}}
.mo{{--px:7.05mm;--py:5.85mm;--d:5.15mm}}
.mh{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2.5px solid #FFD21F;margin-bottom:1.2mm;padding-bottom:.6mm}}
.mh h3{{margin:0;font-size:11pt;font-weight:900;letter-spacing:-.01em}}
.qt{{margin:0 0 1mm;font-size:5.5pt;line-height:1.3;height:4.6mm;overflow:hidden;color:#3c5a48;font-style:italic;font-weight:500}} .qt b{{font-style:normal;font-weight:800;color:#B38900;white-space:nowrap}}
.mh small{{font-size:6.6pt;color:#9a9a88;font-weight:600}}
.wh,.wk{{display:grid;grid-template-columns:repeat(7,var(--px)) 1fr;justify-items:center;position:relative}}
.tt{{justify-self:end;width:7.5mm}} .tt u{{display:block;border-bottom:1.3px solid #0B4A2A;height:4mm}}
.wh .th{{justify-self:end;width:7.5mm;color:#0B4A2A;font-size:5.4pt;text-align:center}}
.wh span{{font-size:5.6pt;font-weight:700;color:#9a9a88;text-align:center;width:var(--d)}}
.wk{{height:var(--py);align-items:center}}
.ln{{position:absolute;top:50%;height:1.3px;background:#C9D6CD;transform:translateY(-50%)}}
.c{{width:var(--d);height:var(--d);border-radius:50%;border:1.3px solid #0B4A2A;background:transparent;position:relative;display:flex;align-items:center;justify-content:center}}
.c.we{{border-color:#D9A900}}
.c.e{{border:0;background:none}}
.c em{{font-style:normal;font-size:5.1pt;color:#A9AFA6;font-weight:600}}
.bot{{position:absolute;left:13mm;right:13mm;bottom:10mm;display:grid;grid-template-columns:1fr 34mm 34mm;gap:3mm}}
.rule{{background:#0B4A2A;color:#fff;border-radius:3mm;padding:2.6mm 4mm;font-size:8.1pt;line-height:1.45}}
.rule b{{color:#FFD21F}}
.lg{{display:flex;gap:4mm;margin-bottom:1.2mm;font-weight:700}} .lg span{{display:flex;align-items:center;gap:1.4mm}}
.r{{width:3.6mm;height:3.6mm;border-radius:50%;border:1.3px solid #FFD21F;display:inline-block}} .r.full{{background:#FFD21F}} .r.half{{background:linear-gradient(90deg,#FFD21F 50%,#0B4A2A 50%)}}
.st{{border:1.6px solid #0B4A2A;border-radius:3mm;padding:2.2mm 3mm;font-size:6.8pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;display:flex;flex-direction:column;justify-content:space-between}}
.st i{{font-style:normal;font-size:8pt;letter-spacing:0;text-transform:none;font-weight:600;color:#555}}
.st.y{{background:#FFD21F;border-color:#FFD21F}}
.foot{{position:absolute;left:0;right:0;bottom:4.5mm;text-align:center;font-size:7.2pt;color:#8a8a7a}}
</style></head><body><div class="sheet"><div class="bb"></div><div class="pg">
<div class="hero"><div class="yr">{Y}</div><div class="kick">@ferhat.cerrahligil · {Y}</div>
<h1>Kendi <mark>Saatim</mark>{link}</h1>
<div class="sub">Her gün kendime ayırdığım saatler.</div></div>
<div class="fields"><div class="f">Kendi saatimde<span>tek iş · örn. kitap okumak, yan işime çalışmak</span></div><div class="f">Saat · yer · süre<span>örn. 20:00, mutfak masası, 45 dk</span></div><div class="f y">Yorgun gün hali<span>en küçük adım · örn. 5 dakika</span></div></div>
<div class="wm">Ferhat Cerrahlıgil</div><div class="grid">{"".join(month(m) for m in range(1,13))}</div>
<div class="bot"><div class="rule"><div class="lg"><span><i class="r full"></i>Tam süre</span><span><i class="r half"></i>Yorgun gün hali</span><span><i class="r"></i>Boş</span></div>Her haftanın saatini sağa yaz. <b>İki halkayı üst üste boş bırakma.</b></div>
<div class="st">En uzun seri<i>______ gün</i></div><div class="st y">Yıl toplamı<i>______ saat</i></div></div>
<div class="foot">@ferhat.cerrahligil · Bağımsız Herbalife Distribütörü</div>
</div></div></body></html>'''
open(f"duvar_{MODE}.html","w").write(html)
