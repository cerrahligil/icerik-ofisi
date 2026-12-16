import calendar
Y=2027
AY=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
WD=["Pt","Sa","Ça","Pe","Cu","Ct","Pz"]
def month(m):
    weeks=calendar.Calendar(0).monthdayscalendar(Y,m)
    while len(weeks)<6: weeks.append([0]*7)
    rows=""
    for w in weeks:
        line=''.join(f'<b class="ln" style="left:calc({i} * var(--px) + var(--px)/2 + var(--d)/2);width:calc(var(--px) - var(--d))"></b>' for i in range(6) if w[i] and w[i+1])
        cells="".join('<span class="c e"></span>' if not d else f'<span class="c{" we" if i>=5 else ""}"><em>{d}</em></span>' for i,d in enumerate(w))
        rows+=f'<div class="wk">{line}{cells}<span class="tt">{"<u></u>" if any(w) else ""}</span></div>'
    hd="".join(f"<span>{x}</span>" for x in WD)+'<span class="th">saat</span>'
    return f'<div class="mo"><div class="mh"><h3>{AY[m-1]}</h3><small>____ saat</small></div><div class="wh">{hd}</div>{rows}</div>'
clock='''<svg viewBox="0 0 40 40" class="lk"><circle cx="20" cy="20" r="16.5" fill="none" stroke="#FFD21F" stroke-width="4.5"/><path d="M20 20 L20 9.5" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/><path d="M20 20 L13 24" stroke="#fff" stroke-width="3.6" stroke-linecap="round"/><circle cx="20" cy="20" r="2.6" fill="#FFD21F"/></svg>'''
def panel(ms,label,strip,flip):
    return f'''<div class="pn{' flip' if flip else ''}">
<div class="band"><h1>Kendi <mark>Vardiyam</mark>{clock}</h1><div class="rt"><b>{Y}</b><span>{label}</span></div></div>
{strip}
<div class="wm">Ferhat Cerrahlıgil</div>
<div class="grid">{"".join(month(m) for m in ms)}</div>
<div class="foot">@ferhat.cerrahligil · Bağımsız Herbalife Distribütörü</div></div>'''
fields='<div class="strip"><div class="f">Kendi vardiyamda<span>tek iş · örn. yan işime çalışmak</span></div><div class="f">Saat · yer · süre<span>örn. 20:00, mutfak masası, 45 dk</span></div><div class="f y">Yorgun gün hali<span>en küçük adım · örn. 5 dakika</span></div></div>'
rules='<div class="strip"><div class="rule"><span><i class="r full"></i>Tam süre</span><span><i class="r half"></i>Yorgun gün hali</span><span><i class="r"></i>Boş</span><b>İki halkayı üst üste boş bırakma.</b></div><div class="st">En uzun seri <i>____ gün</i></div><div class="st y">Yıl toplamı <i>____ saat</i></div></div>'
html=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:"Inter",sans-serif;color:#0B4A2A}}
.sheet{{width:210mm;height:297mm;position:relative;background:#fff}}
.pn{{position:absolute;left:0;width:210mm;height:148.5mm;padding:7mm 9mm 5mm;overflow:hidden;background:#fff}}
.pn:not(.flip){{top:148.5mm}} .pn.flip{{top:0;transform:rotate(180deg)}}
.band{{background:#0B4A2A;border-radius:3mm;padding:3mm 5mm;display:flex;justify-content:space-between;align-items:center;color:#fff}}
h1{{margin:0;font-size:21pt;font-weight:900;letter-spacing:-.02em;display:flex;align-items:center;gap:2.5mm}}
h1 mark{{background:#FFD21F;color:#0B4A2A;padding:0 1.8mm;border-radius:1.2mm}}
.lk{{width:8mm}}
.rt{{text-align:right;line-height:1.1}} .rt b{{display:block;font-size:17pt;font-weight:900;color:#FFD21F}} .rt span{{font-size:8pt;color:#DCE8E0;font-weight:600;letter-spacing:.06em}}
.strip{{display:grid;grid-template-columns:1.2fr 1.2fr 1fr;gap:4mm;margin:3mm 0 0;height:10mm}}
.f{{border-bottom:1.5px solid #0B4A2A;font-size:6.8pt;font-weight:800;letter-spacing:.08em;text-transform:uppercase}}
.f span{{display:block;font-weight:500;letter-spacing:0;text-transform:none;color:#8a8a7a;font-size:6.4pt;margin-top:.4mm}}
.f.y{{border-bottom-color:#E0B400}}
.strip:has(.rule){{grid-template-columns:2.4fr .8fr .8fr;gap:2.5mm}}
.rule{{background:#0B4A2A;color:#fff;border-radius:2.5mm;padding:0 3.5mm;display:flex;align-items:center;gap:3mm;font-size:7pt;font-weight:700}}
.rule span{{display:flex;align-items:center;gap:1.2mm}} .rule b{{color:#FFD21F;margin-left:auto}}
.r{{width:3.2mm;height:3.2mm;border-radius:50%;border:1.2px solid #FFD21F;display:inline-block}} .r.full{{background:#FFD21F}} .r.half{{background:linear-gradient(90deg,#FFD21F 50%,#0B4A2A 50%)}}
.st{{border:1.5px solid #0B4A2A;border-radius:2.5mm;font-size:6.2pt;font-weight:800;letter-spacing:.06em;text-transform:uppercase;display:flex;flex-direction:column;justify-content:center;padding:0 2.5mm}}
.st i{{font-style:normal;font-size:7.2pt;letter-spacing:0;text-transform:none;font-weight:600;color:#555;margin-top:.6mm}}
.st.y{{background:#FFD21F;border-color:#FFD21F}}
.wm{{position:absolute;left:50%;top:60%;transform:translate(-50%,-50%) rotate(-14deg);font-size:42pt;font-weight:900;color:#E6EEE8;white-space:nowrap;z-index:0}}
.grid{{position:relative;z-index:1;display:grid;grid-template-columns:repeat(3,1fr);gap:3mm 6mm;margin-top:3mm}}
.mo{{--px:7.1mm;--py:6.45mm;--d:5.5mm}}
.mh{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:2.2px solid #FFD21F;margin-bottom:.8mm;padding-bottom:.4mm}}
.mh h3{{margin:0;font-size:10pt;font-weight:900}} .mh small{{font-size:6.2pt;color:#9a9a88;font-weight:600}}
.wh,.wk{{display:grid;grid-template-columns:repeat(7,var(--px)) 1fr;justify-items:center;position:relative}}
.wh span{{font-size:5.3pt;font-weight:700;color:#9a9a88}} .wh .th{{justify-self:end;width:7mm;color:#0B4A2A;text-align:center}}
.wk{{height:var(--py);align-items:center}}
.ln{{position:absolute;top:50%;height:1.2px;background:#C9D6CD;transform:translateY(-50%)}}
.c{{width:var(--d);height:var(--d);border-radius:50%;border:1.2px solid #0B4A2A;display:flex;align-items:center;justify-content:center}}
.c.we{{border-color:#D9A900}} .c.e{{border:0}}
.c em{{font-style:normal;font-size:5pt;color:#A9AFA6;font-weight:600}}
.tt{{justify-self:end;width:7mm}} .tt u{{display:block;border-bottom:1.2px solid #0B4A2A;height:3.6mm}}
.foot{{position:absolute;left:0;right:0;bottom:6mm;text-align:center;font-size:6.4pt;color:#8a8a7a}}
.fold{{position:absolute;left:0;right:0;top:148.5mm;border-top:1px dashed #B8C4BC;z-index:5}}
.fold span{{position:absolute;right:4mm;top:-2.4mm;background:#fff;padding:0 1.5mm;font-size:6pt;color:#9aa59d;letter-spacing:.1em}}
</style></head><body><div class="sheet">
{panel(range(7,13),"TEMMUZ – ARALIK",rules,True)}
{panel(range(1,7),"OCAK – HAZİRAN",fields,False)}
<div class="fold"><span>✂ BURADAN KATLA</span></div>
</div></body></html>'''
open("masa.html","w").write(html)
