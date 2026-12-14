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

## Düzeltme turu (v2, Ferhat'ın geri bildirimi)
1. **Sonda ses yoktu**: loudnorm + amix zinciri sesi 64,17 sn'de kesmişti ("yoruma PLAN yaz" duyulmuyordu).
   Artık önce `vo_norm.wav` (loudnorm, 48k) ayrı üretiliyor, sonra
   `amix=duration=longest,atrim=0:67.07` → mix.wav 67,07 sn. **Teslimden önce mix süresi kontrol edilir.**
2. **Kameraya bakmama anları**: `gaze.py` (MediaPipe, 10 fps) + `away.py` + göz kareleri tek tek incelendi.
   Örtülenler (tam ekran slayt): 6,45 "konuşur" · 17,55 "oluyor" · 49,85–53,05 "biliyorum ama yorgunken
   karar vermeyi bıraktım, kararı" (özet slaytı tam ekran) · 60,9–61,65 "girmeden mi?" (soru slaytı tam ekran).
3. **Altyazı yüzün üstündeydi**: yüz modunda cy 1330 → 1505 (göğüs hizası, 1590 güvenli alanın üstünde);
   split modunda altyazı kartın üstüne, slayt ile kart arasına (cy 938, koyu yazı); kart CY 1010, CH 885.
   Soru slaytındaki "Bağımsız Herbalife Distribütörü" başlığın altına alındı.
