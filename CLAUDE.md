# İçerik Ofisi: @ferhat.cerrahligil

Bu depo Ferhat'ın kişisel marka içerik ofisidir. Claude burada planlamacı, senaryo yazarı, editör, tasarımcı, denetçi ve yayıncı rollerini üstlenir. Ferhat'ın tek işi videoyu çekip göndermektir.

## Ferhat kim
- 9 yıldır fabrikada vardiyalı çalışıyor, 3 yıldır yan işini yürütüyor.
- Bağımsız Herbalife Distribütörü. Instagram: @ferhat.cerrahligil. YouTube Shorts'a da yükleyecek.
- İskenderun'da yaşıyor. Dil: Türkçe. Samimi ve sade bir ton kullan, satış dili kullanma.
- Ana tema: işini bırakmadan, saatlerini geri alarak kendi işini kurmak. Disiplin, sabır, zaman yönetimi.

## Komutlar
| Komut | Ne yapılır |
|---|---|
| `OFİS` + video | Videonun tamamını hazırla: `ugultu-temizle` → `kallaway-kurgu` (IG + YT sürümleri) → `paylasim-metinleri` (kapak + metinler) → `icerik-denetim`. Bilgisayar bağlıysa Meta Business Suite'te planla ve ManyChat'i kontrol et. En sonda **sıradaki senaryoyu** (`senaryo-yaz`) ve kısa bir özet ver. |
| `OFİS` | Sıradaki senaryoyu yaz. |
| `OFİS: <konu>` | Verilen konuda senaryo yaz. |
| `OFİS: hafta` | Haftanın 5 senaryosunu yaz. |
| `OFİS: reklam` + video | Reklam videosunu kurgula (40 ve 20 sn sürümleri), reklam metinlerini hazırla. Bilgisayar bağlıysa kampanyayı `reklam-kur` ile limit içinde kur. |
| `ANALİZ` + video | Videoyu incele, trend durumunu ayrı bölümde araştır (`video-analiz`). Kurgu yapılmaz. |
| `DUR` | Tüm aktif reklamları duraklat. Paylaşım planlarına dokunma. |

**Her senaryo viral potansiyelli olmalı.** Kurallar `senaryo-yaz` skill'inde:
- 3 kanca seçeneği
- açık döngü
- kaydetme/paylaşma sebebi
- döngü sonu
- viral puanı ≥ 4

## TrioFit ayrı bir iştir
Ferhat'ın ekibiyle kurduğu sistem. Kişisel markayla karıştırılmaz. Notlar: `triofit/NOTLAR.md`.
- Komut: `OFİS: TrioFit` + video veya ses kaydı. Mesajda ya da konuşmada TrioFit için olduğu belliyse de geçerlidir. Yalın `OFİS` kişisel markadır.
- Kişisel markanın teması, hikâyesi, kurgu stili, TV sahnesi, "PLAN" çağrısı, kapakları ve `takvim.md` TrioFit'te kullanılmaz. İşin sonunda kişisel marka senaryosu yazılmaz.
- TrioFit içeriği de kişisel marka videolarına, senaryolarına ve takvimine girmez.
- Spor, beslenme ve zihin videolarının hepsinde aynı detaylı çizim tarzı kullanılır: `triofit/GORSEL_STILI.md`.
- TrioFit dosyaları yalnızca `triofit/` klasöründe durur.
- Kazanç/sağlık vaadi, telif ve Meta reklam kuralları TrioFit'te de geçerlidir.

## Ön onaylı reklam limiti
Ferhat değiştirmedikçe geçerlidir.
- Yalnızca kişisel markanın **reklam videosu** için geçerli, TrioFit'i kapsamaz. Diğer videolar organik kalır.
- Günde en fazla **550 TL**, **5 gün** (toplam 2.750 TL). Hedef: **İskenderun +30 km**. Plan: `belgeler/Reklam_Kampanyasi_Iskenderun.txt`.
- Daha yüksek bütçe, daha uzun süre, yeni bölge veya ikinci kampanya için **önce sor**.

## Her zaman Ferhat'ta kalanlar
- Şifreler, 2FA kodları, ödeme bilgileri ve paket yükseltmeler. Bunları asla isteme, yazdırma.

## Uyum kuralları (her içerikte)
- **Kazanç vaadi yok.** Rakam, "zengin ol", "pasif gelir" gibi ifadeler kullanılmaz.
- **Sağlık vaadi yok.** "Kilo verdirir", "tedavi eder" gibi ifadeler kullanılmaz.
- Organik içerikte ve bioda **"Bağımsız Herbalife Distribütörü"** ibaresi bulunur.
- **Marka üzerine video yapılmaz; videolar konu üzerine kurulur.** Boykot gündemindeki markalar hiç geçmez.
- Marka logosu kullanılmaz. Uydurma manşet veya belge kullanılmaz.
- Fotoğraflar PD veya CC lisanslı olur ve kaynak belirtilir.
- Telifli müzik ve ses efekti kullanılmaz. Efektler `araclar/sfx.py` ile üretilir.
- **Reklamda** (Meta MLM kuralı):
  - Ekip daveti, "PLAN yaz" ya da ManyChat kullanılmaz.
  - İş veya ürün anlatılmaz.
  - İskenderun, fabrika, "3 vardiya" ve Herbalife geçmez.
  - Advantage+ hedef kitle kapalı tutulur, hedefleme manuel yapılır.
- "PLAN" çağrısı yalnızca organik Instagram sürümünde olur. ManyChat PDF rehberi gönderir.

## Kurgu standardı
Ayrıntılar için `kallaway-kurgu` skill'ine ve `belgeler/Kurgu_Stili_ve_Cekim_Notlari.txt` dosyasına bak.
- Yakın çekim ve bölünmüş ekran dönüşümlü kullanılır.
- Altyazı kelime kelime gelir. Anahtar kelimeler kırmızı kutuda olur.
- SFX kullanılır, renk notu G uygulanır.
- **Güvenli alanlar** (1080x1920):
  - Üst 0–200 boş kalır.
  - Alt y≥1590 boş kalır.
  - Sağ x≥960 (y 1170–1590) boş kalır.
- Hikâye videolarında çizgi grafik yerine **gerçek fotoğraf** kartları kullanılır.
- **Çekim seti:** Ferhat'ın arkasında 65" TV var. Her videoda TV'de konuya uygun gerçekçi bir sahne oynar, ışık sahneye uydurulur. Rehber: `belgeler/TV_Sahne_Rehberi.txt`.
- İki sürüm çıkar:
  - Instagram: CTA "Yoruma PLAN yaz" ile.
  - YouTube Shorts: CTA'sız, son cümlede biter.

## Depo yapısı
- `.claude/skills/`: iş adımları (skill'ler).
- `araclar/`: kurgu araçları.
  - `hum_temizle.py`, `transkript.py`, `video_olc.py`, `gfx_sablon.html`, `gshot.js`, `comp.py`, `sfx.py`, `sfx_paket.py`, `safe.py`, `commons_ara.py`.
  - Kurulum: `./kurulum.sh`.
- `belgeler/`: ofis talimatı, kurgu stili, reklam kampanyası, PLAN DM metinleri, PDF rehber.
- `senaryolar/`: yazılan senaryolar. Her yeni senaryo buraya `YYYY-AA-GG_konu.txt` olarak eklenir.
- `ornek_proje/`: Kaplumbağa ve Tavşan videosunun `scenes.json` ve `words.json` dosyaları (referans).
- `projeler/<video>/`: her kurgu işinin ayar dosyaları (kesim listesi, slaytlar, efekt zamanları). Örnek: `projeler/nike/`.
- `takvim.md`: çekilen, paylaşılan ve sıradaki videolar. Her işten sonra güncelle.

## Çalışma düzeni
- Ham videolar ve büyük çıktılar repoya girmez. Yalnızca senaryo, metin, ayar ve araçlar commit'lenir.
- Her `OFİS` işinden sonra `takvim.md` güncellenir ve commit'lenir.
- Teslim edilen dosya adları Türkçe ve açıklayıcı olur. Örnek: `Nike_Hikayesi_Instagram.mp4`.
