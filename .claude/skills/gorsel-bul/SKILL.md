---
name: gorsel-bul
description: Hikâye videoları için telifsiz/CC lisanslı gerçek fotoğrafları Wikimedia Commons'tan bulur, indirir ve kaynakça çıkarır. Nike gibi gerçek kişi/şirket hikâyelerinde çizgi grafik yerine kullan.
---
# Gerçek fotoğraf bulma

1. **Ara:** `python3 araclar/commons_ara.py "Phil Knight" "Bill Bowerman 1960s"`.
   - Her sonucun boyutu, lisansı ve yazarı listelenir.
2. **Seç:**
   - Sadece **Public domain, CC0, CC BY, CC BY-SA** lisanslı fotoğraflar kullanılır. NC ya da ND lisanslı ve lisansı belirsiz olanlar kullanılmaz.
   - Marka logosu ön planda olan fotoğraf seçilmez.
   - En az 1000 px genişlik olmalı.
3. **İndir:** `araclar/commons_indir_ornek.py` dosyasındaki FILES listesini güncelleyip çalıştır. Bu, 1280 px'lik bir thumb ile kaynakça üretir.
   - User-Agent generic kalır. Ferhat'ın adı veya e-postası isteklere yazılmaz.
4. **Kaynakça:** Her fotoğraf için şu satırı yaz:
   - `Foto: <Yazar>, <Lisans>, Wikimedia Commons`
   - Bu satırlar YouTube açıklamasına girer. Gerekirse videoda küçük puntoyla da gösterilir.
5. **Slayta yerleştir:**
   - Foto kartı stili kullan: kareli kâğıt zemin, hafif eğim, gölge.
   - Yıl etiketi ve not kartı ekle.

Fotoğraf bulunamazsa uydurma veya AI üretimi "gerçek fotoğraf" kullanma. Bunun yerine tipografik bir not kartı kullan.
