---
name: ugultu-temizle
description: Videodaki uğultu/oda gürültüsünü temizler ve sesi -15 LUFS'a getirir. Her "OFİS" + video işinin ilk adımı; "ses", "uğultu", "cızırtı" şikâyetlerinde de kullan.
---
# Uğultu temizleme
1. `python3 araclar/hum_temizle.py <ham_video> <proje>/ses_temiz.wav`
   - Gürültü profili videonun en sessiz parçalarından çıkarılır (çekime 5 sn sessizlikle başlamak bu yüzden önemli).
   - noisereduce (prop_decrease 0.92) + highpass 80 Hz + hafif parlaklık + loudnorm -15 LUFS.
2. Kontrol: sessiz bölümlerde taban ≈ -55 dB. Ses robotikleşirse prop_decrease 0.85.
3. Kısa not ver: önce/sonra taban seviyesi.
