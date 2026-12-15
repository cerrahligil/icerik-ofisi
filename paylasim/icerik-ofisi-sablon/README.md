# İçerik Ofisi Şablonu 🎬

Claude Code ile dikey video (Instagram Reels + YouTube Shorts) üretmek için hazır bir "ofis".
Sen videoyu çekip yüklüyorsun; Claude senaryoyu yazıyor, sesi temizliyor, kesiyor, altyazı + grafik + efekt
ekliyor, Instagram ve YouTube sürümlerini, kapağı ve paylaşım metinlerini hazırlıyor.

## Neler var
| Klasör | İçerik |
|---|---|
| `CLAUDE.md` | Claude'un seni tanıdığı dosya. **İlk iş: köşeli parantezleri doldur.** |
| `.claude/skills/` | İş adımları: senaryo-yaz, ugultu-temizle, kurgu, paylasim-metinleri, icerik-denetim, gorsel-bul |
| `araclar/` | Ses temizleme, transkript, grafik şablonu, birleştirme, efekt, göz kontrolü araçları |
| `belgeler/` | Kurgu stili + çekim notları, **örnek aldığımız üreticiler** (Kallaway, Alex Hormozi, Barış Özcan), müzik geçmişi |
| `senaryolar/`, `projeler/`, `takvim.md` | Senaryoların, video ayarların ve takvimin |

## Kurulum (bir kere)
1. **GitHub** hesabı aç (ücretsiz) ve yeni bir **özel (private)** depo oluştur, örn. `icerik-ofisi`.
2. Bu klasördeki her şeyi o depoya yükle (GitHub sitesinde "Add file → Upload files" ile sürükle-bırak).
   Gizli `.claude` klasörünün de yüklendiğinden emin ol.
3. **Claude** hesabında Claude Code'u kullanabildiğin bir plan olsun (güncel planlar: claude.com/pricing).
4. **claude.ai/code** adresinden (ya da Claude mobil uygulamasındaki Code bölümünden) GitHub hesabını bağla ve
   bu depoyu seçerek yeni oturum başlat.
5. İlk mesajın: `./kurulum.sh dosyasını çalıştır, sonra CLAUDE.md'yi benimle birlikte doldur.`

## Kullanım
| Yaz | Ne olur |
|---|---|
| `OFİS: <konu>` | O konuda 60-70 sn'lik senaryo (3 kanca seçeneği, kameraya bakacağın ve kâğıttan okuyacağın yerler işaretli) |
| `OFİS` + videoyu yükle | Videonun tamamı hazırlanır: IG + YT sürümleri, kapak, açıklama, sabit yorum, müzik önerisi |
| `OFİS: hafta` | Haftanın 5 senaryosu |

## Çekim için 5 altın kural
1. Kayda başlayınca **5 saniye sus** (ses temizliği için).
2. Işık **önünden** gelsin, pencere arkanda olmasın.
3. **[KAMERA]** satırlarında lense bak; **[SES]** satırlarını kâğıttan okuyabilirsin (üstüne grafik gelir).
4. Takılırsan cümleyi **baştan** söyle; kesmeyi Claude yapar.
5. Düz renk, logosuz kıyafet.

## Bilmen gerekenler
- İlk 2-3 video Claude'a tarzını öğretmekle geçer; ne beğenip ne beğenmediğini açıkça söyle, kurallara ekletir.
- Hata olabilir: **paylaşmadan önce videoyu baştan sona izle** (ses sonuna kadar var mı, altyazı yerinde mi).
- Ham videolar depoya girmez; yalnızca metin ve ayar dosyaları saklanır.
- Gerçek fotoğraflar yalnızca lisanslı kaynaklardan (Wikimedia Commons) kullanılır, müzik paylaşırken uygulamadan eklenir.

Kolay gelsin! 🎥
