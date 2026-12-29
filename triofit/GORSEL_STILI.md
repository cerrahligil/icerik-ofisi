# TrioFit24 görsel stili (Ferhat'ın kararı, 2026-12-29)
Spor, beslenme ve zihin videolarının hepsinde geçerli. Kaliteyi yükseltmek gerekirse Ferhat söyler.

- Detaylı 2D çizgi roman tarzı: temiz koyu kontur, gölgeli boyama. Basit çubuk çizim karakter kullanılmaz.
- Karakter her videoda aynı kalır. Önce ana kare üretilir, diğer pozlar o kare referans verilerek çıkarılır.
- Hareket: başlangıç ve bitiş pozu ayrı kare, kurguda aralarında geçilir. Doğru duruş işaretleri, süre sayacı, büyük altyazı eklenir.
- Ferhat bir kişinin fotoğrafını atarsa o kişinin karakteri de aynı tarzda, giyinik ve logosuz çizilir. Kişinin onayı gerekir.
- Çalışan kas grubu gösterilir (Ferhat, 2026-12-29): kıyafetin üzerine yumuşak turuncu ışık + kasın adını yazan etiket. Kas dokusu, et, ten ya da vücut hattı gösterilmez, o bölgeye yakın çekim yapılmaz. Renk yalnızca baldır, ön bacak, kol, omuz, sırt gibi bölgelerde kullanılır; kalça ve göğüs renklendirilmez, gerekiyorsa yalnızca yazıyla geçer. Vurgu kurguda eklenir, yapay zekâya çizdirilmez.
- Görselde logo, marka, yazı olmaz. Yazılar kurguda eklenir. Üst %30 ve alt %25 boş kalır.
- Hareketin doğruluğunu paylaşmadan önce Esra onaylar.
- Başka sayfaların karakteri, adı ve çizimi kopyalanmaz.

## Karakter: spor eğitmeni (Ferhat 2026-12-29'da onayladı)
Ana kare: Canva `MAHfIRhDyqc` (mutfak, ayakta). Esra Gökçen'e benzeyen çizim: ortadan ayrık, iki küçük topuz, belirgin kaş, altın halka küpe, düz beyaz sweatshirt, uzun siyah tayt, turuncu-yeşil ayakkabı.
Diğer pozlar: her istekte bu kare `imageReferences` olarak verilir.

| Poz | Canva kimliği |
|---|---|
| Koridor, lunge (alt pozisyon) | `MAHfISrDSqQ` |
| Banyo, diş fırçalarken yarım çömelme | `MAHfIWvDCug` |
| Banyo, lavabodan tutunup dik duruş, pembe sweatshirt (topuk kaldırma) | `MAHfInM33ZY` |
| Banyo, lavabodan tutunup tek ayak, pembe sweatshirt | `MAHfIl2Yvhc` |

## Üretim yolu
- Canva `generate-image`, PORTRAIT_9_16, kareler tek tek. Art arda istekte hata verir ("jobId" eksik), birkaç dakika sonra çalışır. Bu, aylık kredinin bittiği anlamına gelmez.
- Tam boy alma: `DAHfII3FvyA` tasarımında 1080x1920 sayfaya `add_image`, sonra PNG dışa aktarma.

## Az onayla çalışma (Ferhat, 2026-12-29: sürekli onay işi durduruyor)
- Her Canva işlemi Ferhat'a onay sorabiliyor. Önce eldeki pozlar kullanılır, yeni kare yalnızca yeni hareket için istenir (hareket başına tek kare yeter).
- Tek kareden hareket: `esra_01_evde_hareket/canlandir.py` (rembg isnet-anime ile ayırma, bölgesel esnetme, kas ışığı, dans için kol döndürme). Canva gerekmez.
- Kareler toplu indirilir, bekleme dolmadan istek gönderilmez.

## Kapaklar (Ferhat, 2026-12-29)
- Kapaklar gerçek fotoğrafla, Ferhat'ın istediği düzende hazırlanır: kişi arka plandan ayrılır, çizgili renkli zemin, üstte küçük etiket, sarı kutuda büyük kelime, iki yanda konuşma balonu. Kişisel markanın yeşili ve sloganı kullanılmaz (turuncu, pembe vb.). Şablon: `kapak/kapak.js`. Marka logosu isim etiketi ve alt karartmayla kapatılır.
