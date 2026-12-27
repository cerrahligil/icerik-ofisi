# Gün 4 · Fikrini hemen anlatma · kurgu projesi (2026-12-27)

- Ferhat'ın isteği: yalnız giriş kamerada, "Çevrem ne der?"den sonrası tamamen grafik + ses; kameraya bakmadığı an da grafik (2,84-4,8).
- "Fikrini hemen herkese anlatma" cümlesi kayıtta yok; ilk karede başlık yazısı olarak verildi.
- İlk 0,3 sn kadraja giriyor: `comp_gun4.py` 0,4. sn'den yarı hızda başlatır, 0,8. sn'de sesle eşitlenir.
- PLAN cümlesi videodan çıkarıldı (açıklama + sabit yorum). Bu yüzden IG ve YT aynı dosya: 77,8 sn, -15,6 LUFS.
- Yüz taraması: yalnız 0-2,8 ve 4,8-9,7 sn. Sonrası 0 kare.
- Sıra: renk.sh → edl.py → cut.py → transkript → words.json → scenes/tasks → gun3/gshot3.js → sfx_gun4.py + mix → comp_gun4.py (4 parça) → concat.

## v2 (aynı gün, Ferhat'ın düzeltmesi)
- v1'de kalan 7 tekrar/takılma çıkarıldı: "Çoğ-", "Sara Bl-", "ve bir yıl boyun-", "bin yıl", "onları di-di", "Çevrem ne der" (çift), "Tanıdığın biri hâlâ onay ar-". Kesim artık elle: `edl2.py`.
- Araya giren masa gıcırtıları: aralar tamamen sessizlik; "hikâye" altındaki tiz ses çentik filtreyle bastırıldı. Gıcırtıya benzeyen kalem ve dişli efektleri de çıkarıldı.
- Slayt ve efekt zamanları v1 zamanında durur, `harita.py` yeni kesime çevirir (`words_v1.json`, `scenes_v1.json` → `zaman2.py`). Ses karışımı: `mix.sh`.
- Fotoğraf videoda yok (Ferhat vakit için fotoğrafsız istedi). Hazır yerleşim: `gfx_fotolu.html`; aday: Wikimedia Commons "Sara Blakely 2012 Shankbone.JPG", David Shankbone, CC BY 3.0 (indirilmedi, arka planı marka için kontrol edilmedi).
- Teslim: `Gun4_Instagram_v2.mp4`, -16,4 LUFS; yüz yalnız 0-2,8 ve 4,4-8,8 sn.
- Süre 72,1 sn.
