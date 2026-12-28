---
name: video-kurgu
description: Konuşma videosunu dikey formatta kurgular - ses temizliği, takılma ve tekrarların kesilmesi, kelime kelime altyazı, yüz ile grafik geçişleri, ses efekti, güvenli alan kontrolü. "Videoyu kurgula", "altyazı ekle", "Reels hazırla" isteklerinde kullan.
---
# Dikey video kurgusu

Gerekli: Python 3, ffmpeg, Node + Playwright, `pip install numpy pillow noisereduce faster-whisper`. En rahatı Claude Code. Komutlar skill klasöründeki `araclar/` içindedir. Bir araç kurulamıyorsa bunu söyle, yapılmamış işi yapılmış gösterme.

## Adımlar
1. **Klasör:** her videoya ayrı çalışma klasörü. Ham dosyanın üstüne yazma.
2. **Ses:** `python3 araclar/hum_temizle.py ham.mp4 ses_temiz.wav`
3. **Transkript:** `python3 araclar/transkript.py ses_temiz.wav words.json` (kelime zamanlı). Senaryoyla karşılaştır, yanlış yazılanı düzelt.
4. **Takılma ve tekrarlar (zorunlu):** `python3 araclar/tekrar_bul.py ses_temiz.wav`
   - Tam transkript tekrarları gizler, bu araç sesi duraklamalardan bölüp her parçayı ayrı yazar.
   - Yarım kalan ilk denemeyi at, son tam söyleyişi bırak.
   - Kelime sonlarını kırpma. Şüpheliyse o parçayı ayrıca dinlet.
5. **Kesim:** cümle aralarını 0,1-0,35 sn'ye indir ve sessizlikle doldur (masa gıcırtısı, bardak sesi kalmasın). Kesilen sesi 4. adımdaki araçla **bir kez daha** kontrol et.
6. **Sahne planı:** `[başla, bitir, "yuz" | "bolunmus" | "grafik", ad]`
   - Senaryoda `[SES]` olan bölüm baştan sona grafik olur, yüz hiç görünmez.
   - Kişinin metne baktığı ya da kadrajdan çıktığı anı kes veya grafikle ört.
   - İlk karede yüz tam görünsün ve büyük başlık yazısı olsun.
7. **Grafikler:** 1080x1920 HTML sayfası, `render(sahne, saniye)` fonksiyonuyla çizilir, Playwright ile kare kare alınır. Bir ekranda tek fikir, kalın başlık, tek vurgu rengi. Görsel, söylenen sözle aynı anda gelir.
8. **Altyazı:** aynı anda bir kelime (ya da 2-3 kelimelik grup), anahtar kelimeler renkli kutuda, yüzün üstüne gelmez.
9. **Efektler:** `python3 araclar/sfx_paket.py efektler` telifsiz efekt üretir. Az kullan, konuşmanın altında kalsın. Gıcırtıya benzeyen `disli` ve `kalem`i konuşma videosunda kullanma.
10. **Birleştir:** H.264 crf 18, yuv420p, 30 fps, AAC 256k, `+faststart`, yaklaşık -15 LUFS.

## Sabitler (1080x1920)
- Güvenli alan: üst 0-200, alt 1590 sonrası, sağ 960 sonrası (y 1170-1590) boş. Kontrol: önizleme karelerini `pv_*.jpg` adıyla kaydet, `python3 araclar/safe.py pv_*.jpg`.
- Görüntü: hafif gren temizleme `hqdn3d=2:1.5:3:3`, hafif keskinleştirme `unsharp=5:5:0.4:5:5:0`. Cilt doğal kalır, yüz değiştirilmez, 4K'ya büyütülmez.
- Işık ve renk, videonun izleneceği saate uyar.

## Sürümler
- **Instagram:** çağrılı. **YouTube Shorts:** Instagram'a özel çağrı olmadan.

## Teslimden önce
- Bitmiş videodan 20-25 kare çıkarıp hepsine bak, ilk 1 saniyeyi ayrıca incele.
- `icerik-denetim` listesini uygula.
- Sesi duyamazsın, yalnız ölçersin. Kullanıcıdan kulaklıkla bir kez dinlemesini iste.
