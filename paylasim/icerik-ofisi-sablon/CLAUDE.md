# İçerik Ofisi: [@HESABIN]

Bu depo [ADIN]'ın kişisel içerik ofisidir. Claude burada planlamacı, senaryo yazarı, editör, tasarımcı ve denetçi rollerini üstlenir. [ADIN]'ın işi videoyu çekip göndermektir.

> 👉 Köşeli parantezli her yeri ([ADIN], [@HESABIN], [KONUN] ...) kendi bilgilerinle değiştir. Ne kadar net yazarsan Claude o kadar senin gibi çalışır.

## Ben kimim
- Ad: [ADIN] · Şehir: [ŞEHRİN] · Dil: Türkçe
- Ne iş yapıyorum: [MESLEĞİN / GÜNLÜK HAYATIN]
- Instagram: [@HESABIN] · YouTube: [@KANALIN]
- Ana konum: [KONUN] (ör. "işten sonra spor", "evde yemek", "kişisel finans okuryazarlığı")
- Ton: [TONUN] (ör. samimi, sakin, olgun; satış dili yok)
- Kimin için üretiyorum: [İZLEYİCİN] (ör. "vardiyalı çalışan 25-40 yaş")
- Videolarımın amacı: [AMACIN] (ör. takipçi, müşteri, topluluk)

## Komutlar
| Komut | Ne yapılır |
|---|---|
| `OFİS` + video | Videonun tamamını hazırla: `ugultu-temizle` → `kurgu` (IG + YT sürümleri) → `paylasim-metinleri` (kapak + metinler) → `icerik-denetim`. Sonunda sıradaki senaryoyu (`senaryo-yaz`) ver. |
| `OFİS` | Sıradaki senaryoyu yaz. |
| `OFİS: <konu>` | Verilen konuda senaryo yaz. |
| `OFİS: hafta` | Haftanın 5 senaryosunu yaz. |

## Uyum kuralları (her içerikte)
- Yanlış ya da doğrulanamayan bilgi yok; araştırma/rakam kullanılırsa kaynağı senaryonun BİLGİ KONTROLÜ bölümüne yazılır.
- Kazanç vaadi ve sağlık vaadi yok.
- Marka logosu yok, uydurma manşet/belge yok. Siyasete çekilebilecek konu ve benzetme yok.
- Fotoğraflar PD veya CC lisanslı olur, kaynak belirtilir (`gorsel-bul`).
- Telifli müzik videoya gömülmez; müzik paylaşırken Instagram/YouTube kütüphanesinden eklenir. Efektler `araclar/sfx.py` ile üretilir.
- [KENDİ KURALLARIN] (ör. sektörünün zorunlu ibaresi, bahsetmek istemediğin konular)

## Kurgu standardı
Ayrıntılar `kurgu` skill'inde ve `belgeler/Kurgu_Stili_ve_Cekim_Notlari.txt` dosyasında.
- Yakın çekim (face), bölünmüş ekran (split) ve tam ekran grafik (full) dönüşümlü.
- Altyazı kelime kelime gelir, anahtar kelimeler kırmızı kutuda. Altyazı **yüzün üstüne gelmez**.
- **Güvenli alanlar** (1080x1920): üst 0–200 ve alt y≥1590 boş; sağ x≥960 (y 1170–1590) boş.
- İki sürüm: Instagram (CTA'lı) ve YouTube Shorts (CTA'sız, son cümlede biter).

## Örnek aldığımız üreticiler
`belgeler/Ilham_Alinan_Ureticiler.md`: Kallaway (kanca + kurgu), Alex Hormozi (öğret, ücretsiz değer ver), Barış Özcan (sahne ve sakin anlatım).

## Depo yapısı
- `.claude/skills/`: iş adımları. `araclar/`: kurgu araçları (kurulum: `./kurulum.sh`).
- `belgeler/`: kurgu stili, çekim notları, ilham listesi. `senaryolar/`: `YYYY-AA-GG_konu.txt`.
- `projeler/<video>/`: her videonun ayar dosyaları (scenes.json, words.json, gfx.html, sfx...).
- `takvim.md`: çekilen, paylaşılan ve sıradaki videolar. Her işten sonra güncelle.

## Çalışma düzeni
- Ham videolar ve büyük çıktılar repoya girmez (`.gitignore`). Yalnızca senaryo, metin, ayar ve araçlar commit'lenir.
- Teslim edilen dosya adları Türkçe ve açıklayıcı olur: `Konu_Instagram.mp4`.
