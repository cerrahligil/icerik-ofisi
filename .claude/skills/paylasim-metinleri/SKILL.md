---
name: paylasim-metinleri
description: Kurgulanan video için Reels kapağı, profil ızgarası önizlemesi, Instagram açıklaması + sabit yorum ve YouTube Shorts başlık/açıklaması hazırlar. OFİS + video işinde kurgudan sonra kullan.
---
# Kapak ve metinler

## Kapak
- 1080x1920, ana öğeler ortadaki 1080x1440 alanda. Profil ızgarasında 3:4 kırpılır, önizlemeyle kontrol et.
- **Standart stil (Ferhat, 2026-12-27), iki sayfada da:** `projeler/gun4/kapak.html`. Yeşil çizgili fon, sarı çerçeveli seri etiketi, beyaz üst satır, eğik sarı kutuda siyah ana kelime, emojili soru satırı, Ferhat'ın portresi ve iki yanında birer balon. Sıfırdan yeni stil deneme.
- Müşteri sayfası için hazır üretici: `projeler/musteri_kapak/kapak.js`.
- Teslim:
  - `<Konu>_Reels_Kapak.png`
  - `<Konu>_Kapak_profil_onizleme.jpg` (3 sütunlu ızgara taklidi)

## Instagram açıklaması
- İlk satır kanca olur. "...devamı" kesilmeden önce merak uyandırmalı.
- 3-6 kısa paragraf: hikâyenin özü ve ders.
- CTA: "Ücretsiz başlangıç rehberi için yoruma PLAN yaz 👇"
- Son satır: "Bağımsız Herbalife Distribütörü"
- 3-5 hashtag kullan, Türkçe ve konuyla ilgili olsun. Örnek: #kendiişinikur #zamanyönetimi #disiplin #vardiya
- **Sabit yorum:** CTA'yı tekrarlayan kısa bir cümle.

## YouTube Shorts
- **Başlık:** 60 karakteri geçmez, merak uyandırır, #shorts eklenir.
- **Açıklama:** 2-3 cümle.
  - "PLAN" CTA'sı olmaz.
  - "Bağımsız Herbalife Distribütörü" ibaresi olur.
  - Fotoğraf kaynakları burada belirtilir.

## Kaynakça
Gerçek fotoğraf kullanıldıysa lisans ve yazar bilgisi açıklamaya da eklenir. Bilgiler `gorsel-bul` skill'inin çıktısından alınır.

Hepsini tek bir `<Konu>_Metinler.txt` dosyasında teslim et.
