---
name: kallaway-kurgu
description: Konuşma videosunu Kallaway tarzında kurgular. Yakın çekim ve bölünmüş ekran dönüşümlü kullanılır, kelime kelime altyazı, slayt veya gerçek fotoğraf kartları, SFX ve renk notu eklenir, Instagram güvenli alanlarına uyulur. Instagram (CTA'lı) ve YouTube Shorts (CTA'sız) sürümlerini üretir.
---
# Kallaway kurgu hattı

Referans: `ornek_proje/` (Kaplumbağa ve Tavşan), `belgeler/Kurgu_Stili_ve_Cekim_Notlari.txt`.

## Adımlar
1. **Proje klasörü** aç: `proje/<video_adi>/`. Ham video repoya girmez.
2. **Ses:** `ugultu-temizle` skill'i ile `ses_temiz.wav` üret.
3. **Transkript:** `python3 araclar/transkript.py ses_temiz.wav words.json`.
   - Kelimeleri senaryo metniyle karşılaştır, yanlış yazılanları düzelt.
   - Vurgulanacak anahtar kelimeleri seç. Bunlar kırmızı kutuda gösterilir.
3b. **Kesim ve duraksama (Ferhat'ın tercihi):**
   - Tekrar çekilen cümlelerde en iyi çekimi seç. 0,26 sn üstü sessizlikleri 0,18 sn'ye indir (örnek: `projeler/nike/edl2.py`).
   - **Takılma ve tekrar denetimi (zorunlu):** Tam transkript tekrarları gizler (tek cümle gibi yazar). Ses, duraklamalardan parçalara bölünür ve her parça ayrı dinletilir (`projeler/gun4/parca.py`). Yarım kalan ilk deneme atılır, son tam söyleyiş kalır. Kesimden sonra `cut.wav` aynı yolla bir kez daha dinletilir.
   - Cümle aralarındaki masa gıcırtısı ve bardak sesi bırakılmaz: aralar sessizlikle doldurulur (`projeler/gun4/edl2.py`). Gıcırtıya benzeyen `disli` ve `kalem` efektleri konuşma videolarında kullanılmaz.
   - Bilerek bırakılan tek bekleme: "üçüncüsü…" gibi merak anlarında ~0,45 sn, CTA öncesi ~0,6 sn.
3c. **Metne bakma kontrolü (zorunlu):** Ferhat bazen metni okumak için yana bakıyor, bu görünmemeli.
   - `projeler/nike/gaze.py` (MediaPipe yüz yönü + göz bakışı) ile her 0,1 sn'yi puanla, `away2.py` ile kurguda kalanları listele.
   - Sessizlikteyse kes. Konuşma sırasındaysa o anı tam ekran slaytla (`full` modu) ört.
4. **Sahne planı** `scenes.json`:
   - Her satır `[başla, bitir, "split"|"face", "slayt_adi"]` biçiminde olur.
   - Konu değişince split'e geç, vurgulu cümlede face'e dön.
   - **KAMERA/SES kuralı (zorunlu, Ferhat ile anlaşma):** Senaryodaki [SES] blokları baştan sona `full` olur: sadece grafik + ses, Ferhat hiç görünmez (split kart da olmaz). Ferhat yalnızca [KAMERA] bloklarında görünür (face ya da split). Kendi kararınla [SES] bloğuna yüz ekleme.
   - Sahne planından önce senaryonun bloklarını kurgu zamanına çevir (`projeler/gun3/bloklar.json`), teslimden önce bitmiş videoda yüz taramasıyla doğrula: [SES] bloklarında yüz görünen kare 0 olmalı.
5. **Slaytlar:**
   - `araclar/gfx_sablon.html` dosyasını projeye `gfx.html` olarak kopyala. `InstrumentSerif-Italic.ttf` dosyasını da yanına koy.
   - Her slayt için `render(sahne, t)` fonksiyonunu yaz.
   - Stil: açık zemin veya koyu zemin; kalın başlık ile italik el yazısı karışık; kırmızı vurgu kutusu.
   - Hikâye videolarında gerçek fotoğraf kartları kullan (`gorsel-bul`). Fotoğraflar kareli kâğıt zemin üzerinde durur, yıl etiketleri ve not kartları eklenir.
   - Test: `node gshot.js sahne@saniye`.
   - Tüm kareler: `node gshot.js all [sahne...]`. HTML her değiştiğinde yeniden çalıştır.
6. **SFX:** `sfx.py` dosyasını projeye kopyala ve zamanları güncelle: kesme→whoosh, etiket→pop, kart→klik, hedef/CTA→ding, punch-in→boom.
   - Vurgu "boom"ları baskın olsun ama sesi bastırmasın: doygun alt ton (telefon hoparlöründe duyulur), 150 Hz üstünde sesin ~4-5 dB altında (`projeler/nike/sfx_nike2.py`). Sonra `ses_temiz.wav` ve `sfx.wav` dosyalarını `amix normalize=0` ve `alimiter` ile `mix.wav` olarak birleştir.
7. **Birleştir:** `PROJE=. KAYNAK=<ham_video> SES=mix.wav python3 araclar/comp.py cikti.mp4`.
   - Önizleme: `... comp.py x 5.0 12.3` komutu `pv_*.jpg` üretir.
   - `python3 araclar/safe.py pv_*.jpg` ile güvenli alanları kontrol et.

## Sabitler
- **Güvenli alan (1080x1920):**
  - Üst 0–200 boş kalır.
  - Alt y≥1590 boş kalır.
  - Sağ x≥960, y 1170–1590 boş kalır.
- **Split düzeni:**
  - Slayt y 200–930 arasında (`.inner` sarmalayıcı: `translateY(100px) scale(.72)`).
  - Kart x80, y960, 920x935, köşe yarıçapı 40. Altyazı y1525'te.
- **Face düzeni:** zoom 1.30 (punch-in 1.48), fy .36, altyazı y1330'da.
- **Renk notu G:**
  ```
  eq=contrast=1.06:saturation=1.25:gamma=1.02,selectivecolor=greens=0.3 -0.18 0.22 0:cyans=0.18 -0.12 0.06 0,vibrance=intensity=0.15
  ```
- **Temiz 1080p (2026-12-25):** renk notundan ÖNCE hafif gren temizleme `hqdn3d=2.5:2:4:4`, SONRA hafif keskinleştirme `unsharp=5:5:0.45:5:5:0` (comp.py'de varsayılan; `DN=`/`SH=` ile ayarlanır). Az ışıklı çekimde gren için. Her videoda önce/sonra karesini Ferhat'a göster; yüz plastikleşirse DN'yi düşür. 4K'ya büyütme yapılmaz.
- **Işık, izleyicinin izlediği anla aynı olur (Ferhat, 2026-12-27; Barış Özcan'ı örnek gösterdi):** amaç, videonun izlendiği saatteki ortam ile Ferhat'ın arka planının uyuşması ve izleyicinin videoda kalması. Önce PAYLAŞIM saatini öğren, ışık ve arka plan tarifini çekimden ÖNCE ona göre ver, kurguda aynı yönde tamamla. Paylaşım saati değişirse tarifi de değiştir. Cilt doğal kalır; yazı stili ve altyazı aynı kalır (hesap tanınsın).
  - *Pazar sabahı (11:00-12:00 paylaşım):* perde açık, gerçek gün ışığı ana ışık, VL49 5600K düşük dolgu, renkli ışık kapalı, kadrajda çay/kahve (logosuz). Kurguda aydınlık, hafif sıcak, yumuşak kontrast, krem slayt, az SFX.
  - *Akşam paylaşımı:* perde kapalı, sıcak lamba havası (VL49 ~4000K, çubuk ışık kehribar %30-40).
  - Ferhat'a onaylatmak için aynı kareden önce/sonra gönder.
- **Ek efektler (`araclar/sfx_paket.py`, 2026-12-27, Ferhat'ın gönderdiği 4 örnek videoya göre üretildi):** sayac, klavye, kalem, disli, onay, yukselis, derin, parilti, yumusak_vurus. Hepsi hesapla üretilir. İnternetteki "yorum yaz, DM'den göndereyim" efektleri izin belgesi olmadan kullanılmaz.
  - Az ve yerinde: 60 sn'de aynı efekt en fazla 2-3 kez, konuşmanın altında kalacak seviyede. Kullanılmaz: kasa sesi (para çağrışımı), savaş davulu, sert bas patlaması.
- **Kırmızı dolap önü çekimi:** G notunu kullanma (cilt yeşile kaçar). `projeler/gun3/renk.sh` + gren `hqdn3d=4:3.5:6:6` kullan. Slayt ve birleştirme için paralel sürümler: `projeler/gun3/gshot3.js`, `comp_gun3.py`.
- **Çıktı:** libx264 crf18 yuv420p, AAC 256k, `+faststart`, 30 fps.

## İki sürüm
- **Instagram:** tam video, "Yoruma PLAN yaz" CTA'sı ile.
- **YouTube Shorts:** CTA cümlesinden önceki 1 sn'lik durakta kes, son 0.24 sn'de `afade` uygula, CTA slaytını çıkar.
  - Kapanış ibaresi "@ferhat.cerrahligil · Bağımsız Herbalife Distribütörü" iki sürümde de kalır.

## Teslim
- `<Konu>_Instagram.mp4` ve `<Konu>_YouTube_Shorts.mp4`.
- Güvenli alan önizleme karesini Ferhat'a gönder.
