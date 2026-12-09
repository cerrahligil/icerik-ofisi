---
name: icerik-denetim
description: Yayından önce videoyu, kapağı ve metinleri uyum ve kalite açısından denetler (kazanç/sağlık vaadi, Herbalife ibaresi, logo, telif, güvenli alan, Meta reklam/MLM kuralları). Her teslimden önce son adım olarak kullan.
---
# Denetim kontrol listesi

Her maddeyi ✅ ya da ❌ olarak işaretle. ❌ olanları düzelt, düzeltilemiyorsa Ferhat'a bildir.

## Uyum
- [ ] Kazanç vaadi yok: rakamlı gelir, "zengin", "pasif gelir", "patronun ol", "finansal özgürlük" geçmiyor.
- [ ] Sağlık vaadi yok: kilo, tedavi, önce-sonra kullanılmamış.
- [ ] Organik içerikte "Bağımsız Herbalife Distribütörü" ibaresi var: kapanış kartında ve açıklamada.
- [ ] Marka logosu yok. Uydurma manşet veya belge yok.
- [ ] Fotoğraflar PD veya CC lisanslı, kaynakları açıklamada belirtilmiş.
- [ ] Müzik ve efektler telifsiz: SFX `sfx.py` ile üretilmiş, müzik Instagram kütüphanesinden.
- [ ] Gerçek kişi hakkındaki iddialar doğrulanabilir ve kaynaklı.

## Reklam videosu ise (ek)
- [ ] İş veya ürün anlatılmıyor. Ekip daveti ve PLAN çağrısı yok.
- [ ] İskenderun, fabrika, vardiya ve Herbalife geçmiyor.
- [ ] Reklam metni `belgeler/Reklam_Kampanyasi_Iskenderun.txt` içindeki KULLANMA listesine uyuyor.

## Teknik
- [ ] Güvenli alanlar korunmuş. `araclar/safe.py` ile en az 5 kare kontrol edildi.
- [ ] Ses temiz: taban seviyesi ≤ -50 dB, -15 LUFS, patlama yok.
- [ ] Altyazı senaryoyla eşleşiyor, yazım hatası yok, Türkçe karakterler doğru.
- [ ] YouTube sürümünde CTA yok ve son kesik değil.
- [ ] 1080x1920, 30 fps, H.264 + AAC, faststart.

Sonucu Ferhat'a verilecek özete tek satırla ekle: "Denetim: N/N ✅".
