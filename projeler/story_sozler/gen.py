import json
AYU=["OCAK","ŞUBAT","MART","NİSAN","MAYIS","HAZİRAN","TEMMUZ","AĞUSTOS","EYLÜL","EKİM","KASIM","ARALIK"]
SOZ=[("Hiçbir şeyi hedeflemezsen, her seferinde onu vurursun.","Zig Ziglar"),
("Başarı, her gün uygulanan birkaç basit disiplinden ibarettir.","Jim Rohn"),
("“Vaktim yok” demek, çoğu zaman “bu benim önceliğim değil” demektir.","Laura Vanderkam"),
("Hedeflerinin seviyesine yükselmezsin; sistemlerinin seviyesine düşersin.","James Clear"),
("Motivasyon kalıcı değil derler. Banyo da kalıcı değil; o yüzden her gün öneriyoruz.","Zig Ziglar"),
("Küçük, akıllı seçimler + istikrar + zaman = büyük fark.","Darren Hardy"),
("Her değişim başta zor, ortada dağınık, sonunda muhteşemdir.","Robin Sharma"),
("Yeterince çok tekrar, şansı devreden çıkarır.","Alex Hormozi"),
("İki kurbağa yemen gerekiyorsa, önce daha çirkin olanı ye.","Brian Tracy"),
("Disiplin, hedeflerle başarı arasındaki köprüdür.","Jim Rohn"),
("Asla iki kez üst üste kaçırma.","James Clear"),
("Yolda olmak, varmış olmaktan iyidir.","Carol Dweck")]
fs=lambda t: 96 if len(t)<36 else 84 if len(t)<52 else 74 if len(t)<66 else 64
rings="".join(f'<i class="rg {c}"></i>' for c in ["f","f","f","f","h","f",""])
pages=""
for i,(q,a) in enumerate(SOZ):
    pages+=f'''<div class="pg" id="s{i+1}"><div class="badge">KENDİ SAATİM · {AYU[i]}</div>
<div class="mid"><div class="qm">“</div><p style="font-size:{fs(q)}px">{q}</p><div class="au"><span>{a}</span></div></div>
<div class="ask">Bugünkü halkanı doldurdun mu?</div><div class="chain">{rings}</div>
<div class="foot">@ferhat.cerrahligil · Bağımsız Herbalife Distribütörü</div></div>'''
html=f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:"Inter",sans-serif;background:#04170D;position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(120% 60% at 50% 40%,#137A45 0%,#08311D 60%,#04170D 100%)}}
.curt{{position:absolute;inset:0;background:repeating-linear-gradient(90deg,rgba(255,255,255,.04) 0 36px,rgba(0,0,0,.06) 36px 72px)}}
.pg{{display:none;position:absolute;inset:0}}
.badge{{position:absolute;left:50%;top:280px;transform:translateX(-50%);border:3px solid #FFD21F;color:#FFD21F;font-weight:900;font-size:32px;letter-spacing:.14em;padding:10px 28px;border-radius:999px;white-space:nowrap}}
.mid{{position:absolute;left:90px;right:90px;top:430px;height:960px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}}
.qm{{font-size:260px;line-height:.75;height:150px;font-weight:900;color:#FFD21F;text-shadow:0 8px 0 rgba(0,0,0,.25)}}
.mid p{{color:#fff;font-weight:900;line-height:1.14;letter-spacing:-.01em;text-shadow:0 4px 14px rgba(0,0,0,.45);margin-top:30px}}
.au{{margin-top:56px}}
.au span{{display:inline-block;background:#FFD21F;color:#0B2A18;font-weight:900;font-size:44px;padding:8px 28px 12px;border-radius:14px;transform:rotate(-1.5deg);box-shadow:0 8px 0 rgba(0,0,0,.3)}}
.chain{{position:absolute;left:0;right:0;top:1440px;display:flex;justify-content:center;align-items:center}}
.rg{{width:58px;height:58px;border-radius:50%;border:5px solid #FFD21F;display:block;position:relative}}
.rg+.rg{{margin-left:34px}}
.rg+.rg:before{{content:"";position:absolute;left:-41px;top:50%;width:34px;height:4px;background:#FFD21F;opacity:.55;transform:translateY(-50%)}}
.rg.f{{background:#FFD21F}} .rg.h{{background:linear-gradient(90deg,#FFD21F 50%,transparent 50%)}}
.ask{{position:absolute;left:0;right:0;top:1360px;text-align:center;color:#fff;font-weight:800;font-size:38px}}
.foot{{position:absolute;left:0;right:0;bottom:250px;text-align:center;color:#CFE3D6;font-weight:600;font-size:28px}}
</style></head><body><div class="bg"></div><div class="curt"></div>{pages}
<script>const k=location.search.slice(1)||"s1";document.getElementById(k).style.display="block"</script></body></html>'''
open("story.html","w").write(html)
