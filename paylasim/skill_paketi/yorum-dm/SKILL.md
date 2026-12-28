---
name: yorum-dm
description: Yoruma anahtar kelime yazana otomatik DM gönderme akışını (ManyChat vb.) planlar - tetikleyici kelime, herkese açık cevaplar, DM metinleri, takip sorusu, test listesi. "Yorum yazana mesaj gitsin", "ManyChat kur" isteklerinde kullan.
---
# Yorumdan DM'e akış

Giriş, şifre, 2FA, ödeme ve plan yükseltme her zaman kullanıcıdadır.

## Kurulum
1. **Tetikleyici:** gönderi ya da reel'e yorum. Her yeni gönderinin kapsandığını kontrol et (bazı planlarda tek tek eklenir).
2. **Anahtar kelime:** kısa, tek kelime. Büyük/küçük harf ve emojili yazımları da ekle.
3. **Herkese açık cevap:** 3-4 farklı cümle, dönüşümlü ("DM'ine gönderdim 📩").
4. **İlk DM:** kısa selam + buton. Butona basınca asıl içerik gider (mesaj penceresi kuralı).
5. **İkinci DM:** söz verilen dosya ya da link + tek, kolay bir soru.
6. **Test:** başka bir hesaptan yorum yaz, DM geldi mi bak.

## Metin kuralları
- Söz verilen neyse o gönderilir. Baskı, sahte aciliyet, kazanç ya da sağlık vaadi yok.
- Dosya linki "bağlantıya sahip herkes görüntüleyebilir" olmalı ve gizli sekmede denenmeli.
- "İstemiyorum" diyene tekrar yazılmaz.
- YouTube sürümünde bu çağrı kullanılmaz.

Çıktı: tetikleyici, cevaplar, DM 1, DM 2 ve test listesi tek dosyada.
