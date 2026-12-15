---
name: gorsel-bul
description: Hikâye videoları için Wikimedia Commons'tan PD/CC lisanslı gerçek fotoğraf bulur, indirir ve kaynak bilgisini kaydeder.
---
# Görsel bulma
1. `python3 araclar/commons_ara.py "<arama>"` ile aday listele (lisans, yazar, boyut).
2. Yalnızca PD / CC0 / CC BY / CC BY-SA kullan. Logo ve marka görseli kullanma.
3. Seçilenleri `projeler/<video>/foto/` altına indir; `kaynaklar.txt` dosyasına başlık, yazar, lisans, link yaz.
4. Kaynaklar açıklamaya da eklenir (`paylasim-metinleri`).
