---
name: kurgu
description: Konuşma videosunu Kallaway tarzında kurgular (face/split/full sahneler, kelime kelime altyazı, HTML grafikler, SFX, renk), Instagram (CTA'lı) ve YouTube Shorts (CTA'sız) sürümlerini üretir.
---
# Kurgu hattı

Ayrıntılar: `belgeler/Kurgu_Stili_ve_Cekim_Notlari.txt`. Her video için `proje/<video>/` (repoya girmez) ve
ayar dosyaları için `projeler/<video>/` klasörü aç.

1. **Ses**: `ugultu-temizle` → `ses_temiz.wav`.
2. **Transkript**: `python3 araclar/transkript.py ses_temiz.wav words_raw.json` (faster-whisper; kelime zamanları).
3. **Kesim listesi (EDL)**: takılmalar, tekrar çekilen cümleler (en iyi çekim kalır), 0,26 sn üstü duraksamalar → 0,18 sn.
   Kesilmiş videoyu ve sesi üret, kesilmiş ses üzerinde transkripti tekrar al → `words.json`, senaryoyla karşılaştırıp düzelt.
4. **Sahne planı** `scenes.json`: `[başla, bitir, "face"|"split"|"full", "slayt_adi"]`. [SES] blokları full, [KAMERA] face/split.
5. **Göz kontrolü**: `python3 araclar/gaze.py cut.mp4` → `gaze.json`; `python3 araclar/away.py` → kameraya bakılmayan anlar.
   Kareleri gözle de kontrol et. Kayan anları full grafikle ört.
6. **Grafikler**: `araclar/gfx_sablon.html` → projeye `gfx.html`; her slayt için `render(sahne, t)`. Kareler: `node araclar/gshot.js`.
7. **SFX**: `araclar/sfx.py` (whoosh/pop/klik/ding/boom) → `sfx.wav`.
8. **Mix**: önce `loudnorm=I=-15` AYRI dosyaya, sonra `amix=normalize=0:duration=longest,atrim=0:<süre>` + `alimiter`.
   **Mix süresini kontrol et** (videoyla aynı olmalı).
9. **Birleştir**: `PROJE=. KAYNAK=cut.mp4 SES=mix.wav python3 araclar/comp.py Konu_Instagram.mp4`
   (önizleme: `... comp.py x 5.0 12.3` → `pv_*.jpg`; `python3 araclar/safe.py pv_*.jpg`).
   comp.py içindeki TOT, KEY (anahtar kelimeler), altyazı y konumları ve sahne stilleri projeye göre ayarlanır.

## Sabitler
- Güvenli alan: üst 0–200, alt y≥1590 boş; sağ x≥960 (y 1170–1590) boş.
- Altyazı: face y≈1505 (göğüs), split y≈938 (grafik ile yüz kartı arası), full y≈1450. Yüzün üstünde ASLA.
- Çıktı: 1080x1920, 30 fps, libx264 crf18 yuv420p, AAC 256k, +faststart.

## İki sürüm
- Instagram: tam video, çağrı (CTA) ile.
- YouTube Shorts: CTA'dan önceki durakta kes, son 0,3 sn afade.
