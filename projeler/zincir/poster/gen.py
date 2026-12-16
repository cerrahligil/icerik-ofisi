import calendar, datetime
Y=2027
AY=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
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
        line=f'<b class="ln" style="left:calc({first} * var(--px) + var(--px)/2);width:calc({last-first} * var(--px))"></b>' if first is not None and last>first else ''
        rows+=f'<div class="wk">{line}{cells}</div>'
    hd="".join(f"<span>{x}</span>" for x in WD)
    return f'<div class="mo"><div class="mh"><h3>{AY[m-1]}</h3><small>____ gün</small></div><div class="wh">{hd}</div>{rows}</div>'
link='''<svg viewBox="0 0 96 40" class="lk"><rect x="3" y="7" width="50" height="26" rx="13" fill="none" stroke="#FFD21F" stroke-width="6"/><rect x="43" y="7" width="50" height="26" rx="13" fill="none" stroke="#FFFFFF" stroke-width="6"/><path d="M53 20 a13 13 0 0 0 -10 -13" fill="none" stroke="#FFD21F" stroke-width="6"/></svg>'''
html=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:"Inter",sans-serif;color:#0B4A2A}}
.pg{{width:210mm;height:297mm;position:relative;background:#FBF8EF;overflow:hidden}}
.hero{{background:radial-gradient(120% 140% at 15% 0%,#137A45 0%,#0B4A2A 55%,#04170D 100%);color:#fff;padding:9mm 13mm 7mm;position:relative;overflow:hidden}}
.hero:before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(135deg,rgba(255,255,255,.035) 0 2px,transparent 2px 14px)}}
.yr{{position:absolute;right:11mm;top:4mm;font-size:68pt;font-weight:900;color:rgba(255,255,255,.08);letter-spacing:-.04em}}
.kick{{font-size:8.5pt;letter-spacing:.32em;font-weight:800;color:#FFD21F;position:relative}}
h1{{margin:1.5mm 0 0;font-size:40pt;font-weight:900;letter-spacing:-.03em;line-height:1;position:relative;display:flex;align-items:center;gap:4mm}}
h1 mark{{background:#FFD21F;color:#0B4A2A;padding:0 2.5mm;border-radius:1.5mm}}
.lk{{width:22mm;height:auto}}
.sub{{margin-top:2.5mm;font-size:10pt;color:rgba(255,255,255,.85);position:relative}}
.fields{{display:grid;grid-template-columns:1.25fr 1.25fr 1fr;gap:4mm;padding:4.5mm 13mm 0}}
.f{{border-bottom:1.6px solid #0B4A2A;padding-bottom:4.5mm;font-size:7.6pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase}}
.f span{{display:block;font-weight:500;letter-spacing:0;text-transform:none;color:#8a8a7a;font-size:7pt;margin-top:.6mm}}
.f.y{{border-bottom-color:#E0B400}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:3.2mm 5mm;padding:4mm 13mm 0}}
.mo{{--px:8.1mm;--py:6.85mm;--d:5.85mm}}
.mh{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2.5px solid #FFD21F;margin-bottom:1.2mm;padding-bottom:.6mm}}
.mh h3{{margin:0;font-size:11pt;font-weight:900;letter-spacing:-.01em}}
.mh small{{font-size:6.6pt;color:#9a9a88;font-weight:600}}
.wh,.wk{{display:grid;grid-template-columns:repeat(7,var(--px));justify-items:center;position:relative}}
.wh span{{font-size:5.6pt;font-weight:700;color:#9a9a88;text-align:center;width:var(--d)}}
.wk{{height:var(--py);align-items:center}}
.ln{{position:absolute;top:50%;height:1.3px;background:#C9D6CD;transform:translateY(-50%)}}
.c{{width:var(--d);height:var(--d);border-radius:50%;border:1.3px solid #0B4A2A;background:#fff;position:relative;display:flex;align-items:center;justify-content:center}}
.c.we{{border-color:#D9A900;background:#FFFBEA}}
.c.e{{border:0;background:none}}
.c em{{font-style:normal;font-size:5.4pt;color:#A9AFA6;font-weight:600}}
.bot{{position:absolute;left:13mm;right:13mm;bottom:10mm;display:grid;grid-template-columns:1fr 34mm 34mm;gap:3mm}}
.rule{{background:#0B4A2A;color:#fff;border-radius:3mm;padding:2.6mm 4mm;font-size:8.1pt;line-height:1.45}}
.rule b{{color:#FFD21F}}
.st{{border:1.6px solid #0B4A2A;border-radius:3mm;padding:2.2mm 3mm;font-size:6.8pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase;display:flex;flex-direction:column;justify-content:space-between}}
.st i{{font-style:normal;font-size:8pt;letter-spacing:0;text-transform:none;font-weight:600;color:#555}}
.st.y{{background:#FFD21F;border-color:#FFD21F}}
.foot{{position:absolute;left:0;right:0;bottom:4.5mm;text-align:center;font-size:7.2pt;color:#8a8a7a}}
</style></head><body><div class="pg">
<div class="hero"><div class="yr">{Y}</div><div class="kick">HAFTADA 168 SAAT · {Y}</div>
<h1>Zinciri <mark>Kırma</mark>{link}</h1>
<div class="sub">Her gün tek iş. Her gün bir halka. Yaptığın günün halkasını doldur, zinciri büyüt.</div></div>
<div class="fields"><div class="f">Zincirim<span>tek iş · örn. 45 dk yan işime çalışmak</span></div><div class="f">Ne zaman · nerede<span>örn. vardiya dönüşü 20:00, mutfak masası</span></div><div class="f y">Yorgun gün hali<span>en küçük adım · örn. 5 dakika</span></div></div>
<div class="grid">{"".join(month(m) for m in range(1,13))}</div>
<div class="bot"><div class="rule"><b>Kural:</b> Bir gün kaçırırsan olur. <b>İki gün üst üste kaçırma.</b><br>Yorgun günlerde en küçük adım da halkayı doldurur.</div>
<div class="st">En uzun zincir<i>______ gün</i></div><div class="st y">Yıl toplamı<i>______ gün</i></div></div>
<div class="foot">@ferhat.cerrahligil · Bağımsız Herbalife Distribütörü</div>
</div></body></html>'''
open("zincir2.html","w").write(html)
