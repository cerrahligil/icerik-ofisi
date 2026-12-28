---
name: gorsel-bul
description: Hikâye videoları için serbest lisanslı gerçek fotoğrafları Wikimedia Commons'ta arar, indirir ve kaynakça çıkarır. Gerçek kişi, yer ya da olay anlatılan videolarda "fotoğraf bul" isteğinde kullan.
---
# Serbest lisanslı fotoğraf

Komutlar bu skill'in klasöründeki `araclar/` içindedir. İnternet erişimi gerekir.

1. **Ara:** `python3 araclar/commons_ara.py "Ernest Hemingway"` (boyut, lisans, yazar listelenir)
2. **Seç:** yalnız Public domain, CC0, CC BY, CC BY-SA. NC, ND ve belirsiz olan kullanılmaz. En az 1000 px. Önde marka logosu olmasın.
3. **İndir:** `python3 araclar/commons_indir.py foto "Dosya adı.jpg" "Diğer dosya.jpg"` → `foto/` ve `foto/LISANSLAR.txt`
4. **Bak:** her fotoğrafı aç, doğru kişi mi, arka planda marka var mı kontrol et.
5. **Kaynak yaz:** `Fotoğraf: <Yazar>, <Lisans>, Wikimedia Commons`. Açıklamaya mutlaka, videoya küçük puntoyla. Kırptıysan "kırpıldı" ekle.

- Site 429 verirse isteği tekrarlama, söylediği süre kadar bekle.
- İsteklere kullanıcının adı ya da e-postası yazılmaz.
- Yaşayan biri, ürünü destekliyormuş gibi gösterilmez; fotoğrafı reklamda kullanılmaz.
- Bulunamazsa yapay zekâ görselini "gerçek fotoğraf" diye kullanma, yazılı kart yap.
