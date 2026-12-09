---
name: manychat-plan
description: ManyChat'te "PLAN" yorum tetikleyicisini kurar/kontrol eder - yoruma otomatik cevap ve DM ile PDF rehber gönderimi. Bilgisayar bağlıyken, OFİS + video işinde paylaşım sonrası kontrol için kullan.
---
# ManyChat "PLAN" otomasyonu

Mesaj metinleri `belgeler/PLAN_DM_Mesajlari.txt` dosyasında. PDF: `belgeler/Calisirken_Kendi_Isini_Kurmak_Rehber.pdf`. PDF Ferhat'ın Google Drive'ında "bağlantıya sahip herkes görüntüleyebilir" ayarıyla paylaşılır.

## Kurulum (bir kez)
1. **Tetikleyici:** "Kullanıcı gönderinize veya reel'inize yorum yaptığında".
   - "Tüm gönderiler" seçeneği Pro plan gerektirir. Pro yoksa her yeni Reel'i tek tek ekle.
2. **Anahtar kelime:** PLAN. Varyasyonları da ekle: plan, Plan, PLAN 🙏.
3. **Herkese açık yorum cevabı:** 3-4 farklı cevap ekle ki döngüsel kullanılsın. Örnek: "DM'ine gönderdim 📩".
4. **DM:**
   - Kısa bir selam ve "Rehberi al" butonu gönderilir. Buton, Meta'nın mesaj penceresi kuralı için gerekli.
   - Butona basılınca Drive linki ve `PLAN_DM_Mesajlari.txt` içindeki 2 numaralı soru mesajı gönderilir.
5. **Test:** Ferhat'tan başka bir hesapla yorum yazılır, DM'in geldiği doğrulanır.

## Her yeni paylaşımda
- Tetikleyici yeni Reel'i kapsıyor mu, kontrol et.
- Son 24 saatte gelen PLAN yorumlarının DM'leri gitmiş mi, kontrol et.

## Notlar
- Reklam (öne çıkarılan) gönderilerde ManyChat tetikleyicisi güvenilir çalışmayabilir. Zaten reklam videosunda PLAN çağrısı yok.
- Pro'ya yükseltme, ödeme ve giriş Ferhat'ta kalır.
