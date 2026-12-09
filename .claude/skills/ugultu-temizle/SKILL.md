---
name: ugultu-temizle
description: Ferhat'ın gönderdiği videodaki uğultu/oda gürültüsünü temizler ve sesi -15 LUFS'a getirir. Her "OFİS" + video işinin ilk adımı; ayrıca "ses", "uğultu", "cızırtı" şikâyetlerinde kullan.
---
# Uğultu temizleme

1. `python3 araclar/hum_temizle.py <ham_video> <proje>/ses_temiz.wav`
   - Gürültü profili, videonun en sessiz 50 ms parçalarından otomatik çıkarılır. En iyi sonuç için Ferhat çekime 5 sn sessizlikle başlar.
   - Ayarlar: `noisereduce` stationary, `prop_decrease=0.92`, `n_fft=4096`. Ardından highpass 80 Hz, 4.5k/9k kHz'de hafif parlaklık, loudnorm -15 LUFS.
2. Kontrol et:
   - Sessiz bölümlerde taban -55 dB civarına inmeli.
   - Ses "robotik" ya da "su altında" gibi çıkıyorsa `prop_decrease` değerini 0.85'e düşür.
3. Ferhat'a kısa bir not ver: önce ve sonra taban seviyesi. Uğultu çok fazlaysa `belgeler/Kurgu_Stili_ve_Cekim_Notlari.txt` içindeki çekim kontrol listesini hatırlat.

Eski yöntem (sadece `afftdn`) yetersiz kaldı. Kullanma.
