import calendar
Y=2027
AY=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
WD=["Pzt","Sal","Çar","Per","Cum","Cmt","Paz"]
SOZ=["Damlaya damlaya göl olur.","Sabır acıdır, meyvesi tatlıdır.","Bugünün işini yarına bırakma.","İşleyen demir ışıldar.",
"Az olsun, öz olsun.","Sakla samanı, gelir zamanı.","Emek olmadan yemek olmaz.","Bir elin nesi var, iki elin sesi var.",
"Taşıma su ile değirmen dönmez.","Bin bilsen de bir bilene danış.","Gün doğmadan neler doğar.","Ne ekersen onu biçersin."]
clock=lambda c1,c2:f'''<svg viewBox="0 0 40 40" class="lk"><circle cx="20" cy="20" r="16.5" fill="none" stroke="{c1}" stroke-width="4.5"/><path d="M20 20 L20 9.5" stroke="{c2}" stroke-width="3.6" stroke-linecap="round"/><path d="M20 20 L13 24" stroke="{c2}" stroke-width="3.6" stroke-linecap="round"/><circle cx="20" cy="20" r="2.6" fill="{c1}"/></svg>'''
FOOT='<div class="foot">@ferhat.cerrahligil · Bağımsız Herbalife Distribütörü</div>'
WM='<div class="wm">Ferhat Cerrahlıgil</div>'
def month(m):
    weeks=calendar.Calendar(0).monthdayscalendar(Y,m)
    rows=""
    for w in weeks:
        line=''.join(f'<b class="ln" style="left:calc({i} * var(--px) + var(--px)/2 + var(--d)/2);width:calc(var(--px) - var(--d))"></b>' for i in range(6) if w[i] and w[i+1])
        cells="".join('<span class="c e"></span>' if not d else f'<span class="c{" we" if i>=5 else ""}"><em>{d}</em></span>' for i,d in enumerate(w))
        rows+=f'<div class="wk" style="--py:{ {4:"23mm",5:"19.2mm",6:"16mm"}[len(weeks)] }">{line}{cells}<span class="tt"><u></u>sa</span></div>'
    hd="".join(f"<span>{x}</span>" for x in WD)+'<span class="th">Hafta</span>'
    return f'''<div class="pg mp">
<div class="hd"><div class="mn">{AY[m-1]}<i>{Y}</i></div><div class="br">Kendi <mark>Vardiyam</mark>{clock("#0B4A2A","#0B4A2A")}</div></div>
<div class="body"><div class="left">
 <div class="q"><span class="qm">“</span><p>{SOZ[m-1]}</p><small>Atasözü</small></div>
 <div class="kv"><b>Bu ay toplam</b><span>______ saat</span></div>
 <div class="kv"><b>En uzun seri</b><span>______ gün</span></div>
 <div class="nt"><b>Not</b><div></div><div></div><div></div><div></div><div></div><div></div><div></div><div></div></div>
</div>
<div class="right">{WM}<div class="cal"><div class="wh">{hd}</div>{rows}</div></div></div>{FOOT}</div>'''
cover=f'''<div class="pg cv"><div class="cvb"><div class="kick">@ferhat.cerrahligil · {Y}</div>
<h1>Kendi <mark>Vardiyam</mark>{clock("#FFD21F","#FFFFFF")}</h1><div class="sub">Vardiya bitince başlayan, kendime ayırdığım saatler.</div><div class="yr">{Y}</div></div>
<div class="cvf"><div class="f">Kendi vardiyamda<span>tek iş · örn. yan işime çalışmak</span></div><div class="f">Saat · yer · süre<span>örn. 20:00, mutfak masası, 45 dk</span></div><div class="f y">Yorgun gün hali<span>en küçük adım · örn. 5 dakika</span></div></div>
<div class="lg"><span><i class="r full"></i>Tam süre</span><span><i class="r half"></i>Yorgun gün hali</span><span><i class="r"></i>Boş</span><b>İki halkayı üst üste boş bırakma.</b></div><div class="how"><div><b>1</b>Kendi vardiyanı ve saatini yukarıya yaz.</div><div><b>2</b>Her akşam o günün halkasını doldur.</div><div><b>3</b>Hafta sonunda saatini sağdaki çizgiye yaz.</div></div>{FOOT}</div>'''
srows="".join(f'<tr><th>{a}</th><td></td><td></td></tr>' for a in AY)
summary=f'''<div class="pg sm"><div class="hd"><div class="mn">Yıl özeti<i>{Y}</i></div><div class="br">Kendi <mark>Vardiyam</mark>{clock("#0B4A2A","#0B4A2A")}</div></div>
<div class="body"><table class="st"><thead><tr><th>Ay</th><th>Saat</th><th>En uzun seri</th></tr></thead><tbody>{srows}</tbody></table>
<div class="end"><p>{Y} yılında kendime</p><div class="big">______ saat</div><p>ayırdım.</p><div class="nt"><b>Bu yıl öğrendiğim</b><div></div><div></div><div></div></div></div></div>{FOOT}</div>'''
css=open("style.css").read()
html=f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>{css}</style></head><body>{cover}{"".join(month(m) for m in range(1,13))}{summary}</body></html>'
open("yaprak.html","w").write(html)
