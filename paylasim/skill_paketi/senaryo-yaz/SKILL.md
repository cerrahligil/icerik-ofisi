---
name: senaryo-yaz
description: 30-70 saniyelik dikey video (Reels, Shorts, TikTok) senaryosu yazar - 3 kanca seçeneği, hikâye, ders, kapanış, çağrı, çekim notu, görsel plan ve teleprompter metni. "Senaryo yaz", "kanca bul", "haftalık senaryo", "teleprompter metni" isteklerinde kullan.
---
# Senaryo yazımı

## Önce
- Kullanıcının içerik profiline bak (`CLAUDE.md` ya da proje talimatı). Yoksa `icerik-profili` skill'ini kullan; o da yoksa hesabın konusunu, hedef kitleyi, tonu ve yasak konuları sor.
- Varsa eski senaryolara bak. Konu tekrar etmesin.

## Yapı
1. **Kanca (0-3 sn):** şaşırtıcı bir gerçek ya da çelişki.
2. **Gerilim / hikâye:** somut rakam, yıl, sahne.
3. **Ders:** 2-3 maddelik, akılda kalan kural.
4. **Kapanış:** kancaya bağlanan güçlü son cümle (döngü etkisi).
5. **Çağrı:** 1 sn duraktan sonra tek cümle. Bir videoda tek çağrı olur.

## 1. Kanca
- Her senaryoya **3 farklı kanca** yaz, en güçlüsünü öner.
- Türler: çelişki · şaşırtıcı rakam · doğrudan "sen" · yanlış inanç · merak açığı.
- **3 adım kalıbı (varsayılan, en az iki seçenek böyle):**
  1. **Bağlam:** izleyenin "evet, ben de" diyeceği ortak durum.
  2. **"Ama" kırılması:** tek cümlelik dönüş.
  3. **Ters köşe:** beklenmeyen sonuç, cevabı sona saklanan merak.
  - Örnek: "Başlamak için hepimiz motivasyonu bekleriz. Ama 248 kişilik bir araştırma, motivasyonun neredeyse hiçbir şey değiştirmediğini gösterdi. Farkı yaratan tek bir cümleydi."
- **İlk 2 saniye kontrolü:** ilk cümleyi tek başına oku. "Devamını merak ettim" dedirtmiyorsa yeniden yaz.
- İlk cümle kendini tanıtma olmaz. Selam, giriş, "bugün size..." yok.
- İlk karede büyük yazı ya da rakam olur, sessiz izleyen de anlar.

## 2. İzletme
- Süre 25-70 sn. Uzun konuyu böl, seri yap.
- Her 3-5 sn'de yeni bilgi ya da görsel değişim.
- **Açık döngü:** başta soru aç, cevabı sona sakla.
- **Hikâyenin olayı çıkarılmaz.** Metni kısaltırken "ne oldu, neden, sonuç" kalsın. Olay gidince geriye öğüt kalır, izleyen "hikâye nerede?" der.

## 3. Kaydetme ve paylaşma
Her videoda en az biri: bugün uygulanacak bir şey · alıntılanacak kısa cümle · "bunu X'e göndermeliyim" hissi.

## 4. Puan
Kanca, merak, özdeşleşme, kaydetme/paylaşma, döngü sonu: her birine 1-5. Ortalama 4'ün altındaysa yeniden yaz. Bu bir iç kontroldür, "viral olur" sözü verilmez.

## Dil
- Kameraya doğrudan okunacak **tam ve doğal cümleler**. Not gibi kopuk parçalar yok.
- Kısa cümle, konuşma dili. 60 sn için yaklaşık 125-140 kelime.
- Klişe kişisel gelişim sözü yerine somut yöntem, adı ve kaynağıyla.

## Sınırlar
- Kullanıcı adına kişisel anı ya da cümle **uydurma**. Gerekirse sor ya da genel anlat.
- Abartı, yalan bilgi, kazanç vaadi, sağlık vaadi, tık tuzağı yok.
- Gerçek kişi ve araştırmalar doğrulanır, kaynak dosyanın sonuna yazılır. Doğrulanamayan kullanılmaz.
- Profildeki yasak konu ve kelimeler geçmez.

## KAMERA / SES işaretleri
- `[KAMERA]`: kişi kameraya bakarak konuşur. `[SES]`: yalnız ses duyulur, ekranda grafik ya da görüntü olur.
- Hızlı çekim için: yalnız ilk 3-4 cümle KAMERA, gerisi SES.

## Çıktı (bu sırayla)
1. 3 kanca (önerilen işaretli)
2. **KAMERAYA OKUNACAK METİN** (temiz blok, içinde not yok)
3. Puan tablosu
4. Görsel plan: her cümlede ekranda ne var
5. Bilgi kontrolü: kaynaklar
6. Çekim notu: başta 5 sn sessizlik · mikrofon 15-20 cm · dikey 1080p 30 fps · dirsek masada değil, bardak uzakta · takılınca 2 sn sus, cümleyi baştan söyle · ışık, videonun **izleneceği saate** uysun (sabah paylaşımı gün ışığı, akşam paylaşımı sıcak lamba)

**Teleprompter istenirse** ayrı `.txt` ver: `(KAMERA)`, `(SES)`, `(2 SANİYE SUS)` işaretleri, her cümle ayrı satırda, sayılar yazıyla, yabancı adlar okunduğu gibi.

**Haftalık istek:** 5 senaryo, türler dengeli: hikâye, ders, kişisel, pratik, soru-cevap.
