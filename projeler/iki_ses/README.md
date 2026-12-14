# İki Ses · kurgu projesi (2026-12-14)

Ham video (plan.mp4, 88,7 sn) ve büyük çıktılar repoda yok.

## Kurgu kararları
- Ses: DJI mikrofon, taban -64,8 dB (çok temiz). hum_temizle + -15 LUFS.
- Kesimler (`edl.py`): "Birinci yöntem" ilk denemesi (takılma) çıkarıldı, ikinci çekim kullanıldı.
  "hangi sesin kazanacağı" iki kez söylenmiş; ikincisi alındı.
  Ferhat "kapıdan **girmeden** belli olmuyor" demiş (metin: "girdiğim an"); çelişki yaratmasın diye
  "kapıdan girmeden belli olmuyor. Ondan" kısmı kesildi → "Hangi sesin kazanacağı çok önce belli oluyor."
  Kesim noktası split sahneye geçişle örtüldü.
- 0,26 sn üstü duraksamalar 0,18 sn'ye indi → 67,0 sn (IG), 61,6 sn (YT, CTA'sız).
- [SES] blokları (iki ses, 3 yöntem) tam ekran slayt (`full`), [KAMERA] blokları yüz/split.
- Renk: kırmızı kıyafet + kırmızı dolap ışığı → doygunluk 0,97 (G notu kullanılmadı, kırmızı patlıyordu).
- Kapak: seri şablonu (yeşil çizgili, ferhat_cut.png), "İKİ SES KONUŞUR".

## Sıra
`edl.py` → `cut.py` → transkript (cut.wav) → words.json düzeltmeleri → `gshot2.js tasks.json` →
`sfx_iki.py` + mix (-15 LUFS) → `comp_iki.py` (IG: TOT=67.0 · YT: TOT=61.62 FADE=1).
