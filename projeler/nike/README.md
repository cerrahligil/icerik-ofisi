# Nike Hikâyesi (Gün 1) · kurgu projesi

Ham video, ses ve kareler repoda yok. Buradakiler yeniden üretmek için gereken ayarlar.

1. `edl.py`: tekrar çekilen cümlelerden en iyileri seçer, 0,40 sn üstü sessizlikleri kısaltır → `edl.json`.
2. `cut.py`: parçaları keser; gren temizliği (hqdn3d), canlı renk notu ve TV'deki oynatıcı çubuğuna yama uygular → `cut.mp4`, `cut.wav`.
3. `araclar/transkript.py cut.wav` + `words_fix.py`: yazım düzeltmeleri ve zaman ayarı → `words.json`.
4. `gfx.html` + `gshot.js all` → slayt kareleri. Fotoğraflar: University of Oregon (kamu malı), Neon Tommy (CC BY-SA 2.0).
5. `sfx_nike.py` → `sfx.wav`; ses + efekt -14,7 LUFS.
6. `comp_nike.py` (TOT=82.2 IG, TOT=78.7 FADE=1 YT).

Renk notu (kaynakta bir kez uygulanır):
`hqdn3d=2.5:2:5:5,unsharp=5:5:0.35:5:5:0,eq=contrast=1.07:saturation=1.12,vibrance=intensity=0.25,curves=all='0/0 0.06/0.035 0.5/0.5 0.94/0.97 1/1'`
