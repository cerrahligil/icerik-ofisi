# Gün 3 · Motivasyonu bekleme · kurgu projesi (2026-12-25)

Ham video (98 sn, 1080p30) ve büyük çıktılar repoda yok.

- Çekim CapCut teleprompter ile: göz teması çok iyi. Yalnız 23-30. sn (ham) yana bakış var, tam ekran slaytla örtüldü.
- Kesilenler (`edl.py`): "Önümüzdeki" ilk deneme (45,1 sn), "O yüzden haftanın başında…" takılan çekim (56-76 sn).
- Renk: kırmızı fon + turuncu kıyafet → G notu kullanılmadı (cilt yeşile kaçıyor, kırmızı patlıyor).
  `renk.sh` tek bir haldclut üretir (cilt sıcaklığı + gamma + kırmızı kısma). Gren: hqdn3d=4:3.5:6:6, unsharp 0.55.
- Kanca: ilk kareden itibaren göğüs hizasında "MOTİVASYONU BEKLEME" (yüzü kapatmaz), zoom 1.0 → 1.12.
- PLAN yok; kapanış "arkadaşına gönder". IG 67,8 sn · YT 63,5 sn ("…bir saatti"de biter).

## Sıra
renk.sh → edl.py → cut.py → transkript → words.json → scenes.json/tasks.json → `node gshot3.js all` (4 sayfa paralel) →
sfx_gun3.py + mix → `comp_gun3.py` parça parça (I0/I1, 4 paralel) → concat + mix.wav.

## Düzeltme (v2, Ferhat'ın geri bildirimi)
İlk sürümde [SES] blokları 2, 4 ve 5'in bir kısmında Ferhat görünüyordu (split ve yüz). Artık üçü de tamamen `full`
(11,66-26,46 · 29,8-48,74). Bitmiş videoda yüz taraması: [SES] 0 kare, [KAMERA] tüm kareler.
