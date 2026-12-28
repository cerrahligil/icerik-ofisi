---
name: ofis
description: İçerik ofisinin kısa komutlarını çalıştırır. Kullanıcı "OFİS", "OFİS" ile birlikte video, "OFİS - konu", "OFİS hafta", "OFİS reklam", "SENARYO", "ANALİZ" ya da "DUR" yazdığında kullan ve ilgili skill'leri sırayla uygula.
---
# İçerik ofisi komutları

Kullanıcı tek kelime yazar, işi sen baştan sona yürütürsün. İçerik profili yoksa önce `icerik-profili` ile kur.

| Komut | Yapılacak iş (skill sırası) |
|---|---|
| `OFİS` + video | `ses-temizle` → `video-kurgu` → `paylasim-metinleri` → `icerik-denetim`. Video, kapak ve metinleri teslim et. |
| `OFİS` ya da `SENARYO` | `senaryo-yaz` ile sıradaki senaryo |
| `OFİS: konu` | `senaryo-yaz` ile o konuda senaryo |
| `OFİS: hafta` | `senaryo-yaz` ile 5 senaryo |
| `OFİS: reklam` (+ video) | video varsa kurgula, sonra `reklam-kur` ile plan. Harcama için ayrıca onay al. |
| `ANALİZ` + video | `video-analiz`. Kurgu yapılmaz. |
| `DUR` | Reklam hesabına erişimin varsa etkin reklamları duraklat, silme. Yoksa nasıl duraklatılacağını anlat. |

- Gereksiz soru sorma. Makul varsayımla ilerle ve sonunda söyle.
- Bu ortamda yapılamayan adımı (ör. video işleme) baştan söyle, yapabildiğini teslim et.
- Şifre, 2FA ve ödeme her zaman kullanıcıdadır. Paylaşımı kullanıcı yapar.
- Teslim mesajı kısa olsun: dosyalar, kopyalanacak metinler, bilmesi gereken 1-3 not.
