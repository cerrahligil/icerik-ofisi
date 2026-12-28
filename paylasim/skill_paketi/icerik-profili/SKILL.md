---
name: icerik-profili
description: İçerik üreten kişinin profilini çıkarır (hesap, konu, hedef kitle, ton, yasaklar, çağrı cümlesi). İlk kurulumda, "profilimi kur", "profilimi güncelle" denince ya da diğer içerik skill'leri profil bulamadığında kullan.
---
# İçerik profili

Diğer içerik skill'leri bu profile göre çalışır. Profil yoksa önce bunu kur.

## Sorular
Hepsini tek mesajda, numaralı sor. Kısa cevap yeter. Bilinmeyeni boş bırak, uydurma.
1. Adın ve hesapların (Instagram, YouTube, TikTok)?
2. Ne iş yapıyorsun, sayfan ne hakkında? (tek cümle)
3. Kime sesleniyorsun? O kişinin en büyük derdi ne?
4. Tonun nasıl olsun? (sakin, enerjik, öğretici, esprili...)
5. Hangi konular ve kelimeler hiç geçmesin?
6. Yazılması zorunlu bir ibare var mı? (ör. "Bağımsız distribütör", "reklam / iş birliği", meslek unvanı)
7. Videonun sonunda izleyenden ne istiyorsun? (takip, yorum, kaydetme, DM anahtar kelimesi)
8. Nerede ve neyle çekiyorsun? (telefon, ışık, mikrofon)

## Çıktı
Cevapları aşağıdaki kalıba dök ve kullanıcıya onaylat:

```
# İÇERİK PROFİLİM
- Ad ve hesaplar:
- Konu:
- Hedef kitle ve derdi:
- Ton:
- Geçmeyecek konular ve kelimeler:
- Zorunlu ibare:
- Çağrı (CTA):
- Çekim düzeni:
- Seri / slogan (varsa):
- Konuşma hızı (kelime/sn): ölçülünce yazılır, varsayılan 2,2
```

## Nereye kaydedilir
- **Claude Code:** proje klasöründeki `CLAUDE.md` dosyasına ekle.
- **Claude uygulaması / web:** kullanıcıya metni ver, bir Proje açıp proje talimatlarına yapıştırmasını söyle.

Şifre, telefon, adres, ödeme bilgisi profile yazılmaz.
