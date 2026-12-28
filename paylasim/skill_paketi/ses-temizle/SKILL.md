---
name: ses-temizle
description: Videodaki uğultuyu ve oda gürültüsünü temizler, konuşmayı yaklaşık -15 LUFS'a getirir. "Ses kötü", "uğultu", "cızırtı" şikâyetinde ve video kurgusunun ilk adımında kullan.
---
# Ses temizleme

Gerekli: Python 3, ffmpeg, `pip install numpy noisereduce`. Komutlar skill klasöründeki `araclar/` içindedir.

1. `python3 araclar/hum_temizle.py ham.mp4 ses_temiz.wav`
   - Gürültü örneğini videonun en sessiz anlarından alır. En iyi sonuç için çekime 5 sn sessizlikle başlanır.
2. Ölç: `ffmpeg -i ses_temiz.wav -af ebur128=peak=true -f null -`
   - Yaklaşık -15 LUFS olmalı, sessiz yerler belirgin biçimde düşmeli.
3. Ses metalik ya da "su altında" gibiyse dosyadaki `prop_decrease` değerini 0.92'den 0.85'e indir.

Sesi duyamazsın, yalnız ölçersin. Bunu söyle ve kullanıcıdan kulaklıkla bir kez dinlemesini iste.
