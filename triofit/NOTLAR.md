# TrioFit (Ferhat'ın kişisel markasından ayrı iş)

## Durum
- 2026-12-29: Ekip sistem videosunu gönderdi (3 dk 39 sn, dikey, çizimli, seslendirme yok). İncelendi.
- 2026-12-29: Esra Gökçen'in ilk kaydından video yapıldı (`esra_01_evde_hareket/`). v4 (yeni çizim tarzı, tanıtım cümlesi yeni kayıtla) teslim edildi (`GORSEL_STILI.md`), Ferhat'ın onayı bekleniyor. Hareket ve kas adlarını Esra onaylayacak. Kayda göre ertesi günün konusu banyo ve diş fırçası.
- Sırada: sonraki ses kayıtları.
- Ses kaydında topluluğun adı **TrioFit24**; videolarda böyle yazılır.
- Ekip: Esra Gökçen, spor eğitmeni ve beslenme koçu. ("Kurucu üye" ifadesi kullanılmaz, Ferhat 2026-12-29.)

## Sistem (videodan)
- Meryem Soylu liderliğinde beslenme, spor ve zihin koçları topluluğu. Bütün süpervizörlere açık. Dil: "ben" değil "biz".
- Ortak reklam bütçesi: ilk ay kişi başı 3.000 TL (5 kişi = 15.000 TL).
- Akış: reklam → "bilgi" mesajı → tanıtım videosu → "evet" → randevu → Trello kartı → sırayla dağıtım → birebir görüşme.
- Kaç kişi geleceğine söz verilmez. Herbalife birebir görüşmede açıkça anlatılır.
- Maraton: hafta içi her sabah Zoom'da canlı spor, her gün zihin videosu, beslenme desteği, onurlandırmalar.
- Yolculuk: danışan → distribütör → süpervizör → topluluğa ve sıraya katılım.

## Videonun görsel dili
- Çizimli karakterler, krem/mavi/açık yeşil defter zemini, koyu yeşil ve lacivert vurgu sahneleri.
- Daktilo gibi yazılan başlık, sarı veya turuncu işaretli anahtar kelime, sayfa çevirme geçişi.

## Açık sorular (Ferhat'a soruldu)
- İzleyici ekip mi, herkes mi? Ferhat kamerada mı, ses üstüne çizim mi?
- Bütçeyi kim topluyor, sonraki aylar ne kadar, ayrılan ya da randevu alamayan ne oluyor?
- Maraton kaç gün, ücretli mi? Gelinmeyen randevu sırayı yakıyor mu?

## 2. bölüm: banyo, diş fırçalarken (2026-12-29)
- `esra_02_banyo/`: topuk kaldırma ve tek ayak denge. İlk sürüm ve kapak teslim edildi, Ferhat'ın ve Esra'nın onayı bekleniyor. 1. bölümün ertesi günü yayınlanır ("Yarın banyodayız").

## Bölüm 3: Kahve (gerçek video)
- Esra'nın kendi videosu + ayrı ses kaydı. Videonun kendi sesi kapalı, hareketler sese göre eşleştirildi.
- Ferhat: "Yalnız video olacak, karakter hareket etmesin" ve "Logo silmeyelim". Gerçek video gelince çizim karakter eklenmez, kıyafet logosu silinmez.
- Ayarlar: `esra_03_kahve/` (`ses.py`, `kurgu.py`, `paylasim.txt`).
- Giriş (v2): Esra'dan önce gerçek kahve görüntüsü (makineden fincana dökülen, sonra dumanı tüten fincan). Kaynak: Mixkit 41865 ve 43935, Stock Video Free License (ticari kullanım serbest, atıf şart değil). Dosyalar `<calisma>/kahve/` içine indirilir.
- v3: "Kollarını yukarı uzat, güzelce esne" cümlesinde Esra'nın çekimi olmadığı için yalnız o bölümde çizim karakter kullanıldı (Ferhat istedi). Görsel: Canva `MAHfI8AOoq0`, "TrioFit24 cizimler" sayfa 6. Çalışma klasöründe `esne.png` adıyla durur.

## Kapak arka planı (tüm TrioFit24 kapakları)
- Ferhat: çizgili arka plan kişisel markanın kapaklarını çağrıştırıyor, TrioFit24'e özgü olsun; beslenme, spor ve zihni hatırlatsın. Yazı düzeni aynı kalabilir.
- Yeni düzen (`kapak/kapak.js`): üç renk dilimi. Beslenme yeşil, spor turuncu, zihin mor; her dilimde kendi ikonları. Üstteki büyük dilim videonun konusudur (`konu`). Çizgili arka plan TrioFit'te kullanılmaz.
- Ferhat daha kaliteli, Kallaway tarzı bir kapak istedi. İki örnek hazırlandı (`kapak/kapak_studyo.js`): A aydınlık, B koyu. Seçimi bekleniyor; seçilene göre üç bölümün kapağı yenilenir.
- Ferhat son olarak "McFit'in Instagram kapaklarındaki kalite" istedi. McFIT sitesindeki kampanya görselleri incelendi (Instagram açılmadı): tek canlı renk, stüdyo netliği, zeminle aynı renkte aletler, az yazı. Buna göre `kapak/kapak_tekrenk.js` (+ `nesne3b.js`, `kisi_hazirla.py`) ile üç kapak v4 hazırlandı, onay bekleniyor. Logo, sarı renk ve damla rozet alınmadı.
- Renk = konu: spor turuncu, beslenme yeşil, zihin mor (tek renk zemin).
- Ferhat: kahve videosunda yalnız GİRİŞ 3B olsun; mutfakta ev tipi kahve makinesi kahve yapsın (`blender/mutfak.py`). Egzersiz bölümünde Esra'nın evdeki gerçek görüntüsü olduğu gibi kalır (turuncu stüdyo denendi, kullanılmadı). 3B Esra karakteri ilk iki videoda denenecek (araç: Blender MPFB, CC0).
- Ferhat, 3B kalite için YouTube Shorts NbRF62DNNMw karelerini gönderdi (3D model, procedural texture, normal map, PBR, gece ışığı, reflection, particle system, volumetric fog, 9 görülmedi, Blender). Buna göre `blender/kahve.py` (Blender: `pip install bpy==5.3.1`, Python 3.13, Cycles) ve `kapak/kapak_blender.js` hazırlandı. Kahve kapağı v5 teslim edildi, onay bekleniyor; onaylanırsa banyo ve mutfak kapağı da böyle yapılır.

## Kahve videosu v4 (3D giriş ve esneme)
- Giriş (0–4,57 sn): mutfakta ev tipi kahve makinesi. Esneme (3,5 sn): aynı mutfakta arkadan görünen 3D karakter. Kalan kısımlar Esra'nın gerçek görüntüsü.
- Sıra: `blender/insan_kur.py` → `insan_poz.py` → `insan_sac.py` (karakter), `blender/kahve.py` SAHNE=4/5/6 (kareler), `esra_03_kahve/kurgu.py` (birleştirme).
- Hız: `HIZLI=1 ADIM=2` ile karelerin yarısı çizilir, `birlestir.py doldur` ara kareleri tamamlar. Yalnız yavaş kamera hareketinde kullan. Kol gibi hızlı hareketlerde hale yapıyor, orada bütün kareler çizilir.
- Önce 480p kısa demo gönder, Ferhat onaylayınca yüksek kaliteye geç.
- **v5 (kısa, 29 sn):** `KISA=1 python3 ses.py ...`. Hareket olmayan konuşmalar kesildi ("Peki o sırada…" ve "İşte kahven hazır…" sonrası). Video esnemeyle biter.
- Ferhat bir bölümün çıkmasını isterse doğrudan kes, yerine yeni sahne çizme. Esra'nın isteği: videoların kendi sesi hep kapalı, ses kaydı akar, video yalnız hareketi gösterir.
- **v6 (36 sn):** `KISA=2`. "İşte kahven hazır… Videoyu kaydet…" sesi geri geldi, üstüne hazır kahve kareleri kondu (yeni çizim yok). "kaydet" denince basılan Kaydet düğmesi var.
- **v7:** Sol altta video boyunca "TrioFit24" etiketi var (Ferhat istedi). Bundan sonraki TrioFit videolarında da olsun.

## 4. gün: telefonla konuşurken yürü (`esra_04_telefon/`)
- Ses kaydı akar, videonun kendi sesi kapalı. Sadece Esra'nın yürüdüğü kısımlar kullanıldı; kameraya yaklaştığı başlangıç ve son atıldı.
- Hızlı 3D yöntemi: telefon tek kare çizilir (`blender/telefon.py`, SAHNE=7, ~2 dk), ekran kurguda canlandırılır. Uzun kare kare çizim yok; bundan sonra bunu tercih et.
- 4. gün kapağı: `kapak/kapak_telefon.js` (kahve kapağı tarzı). Sıra: `kisi_hazirla.py` (Esra'nın fotoğrafı), `KAPAK=1 SAHNE=7 kahve.py` (telefon), `ekran_yerlestir.py`, `kapak_telefon.js`.
- **KURAL (Ferhat): Esra'nın bütün kapaklarında hep aynı fotoğraf kullanılır:** beyaz sweatshirt, iki topuz, turuncu koltukta gülümsüyor (kahve kapağındaki fotoğraf). Kapak için video karesi kullanma. Fotoğraf depoda değil; oturumda yoksa Ferhat'tan iste.
- **KURAL (Ferhat): kapaklarda "Spor eğitmeni" yazılmaz**, yalnızca "ESRA GÖKÇEN" ve "TrioFit24".

## 5. gün: alarm çalınca ayak bilekleri (`esra_05_alarm/`)
- Video çekilmedi (Ferhat: "ses kaydı üzerinden ilerleyeceğiz"); tamamı 3D sahne + Esra'nın sesi. Sahneler `blender/yatak.py` (CEK=saat/ayak/ayak2/otur). Karakter yalnız arkadan görünür, kalkarken kamera belden yukarıda kalır.
- Hız: 600 px, 14 örnek, kare başı ~15 sn (3 iş birlikte). Dönen hareket tek tur çizilir (15 kare), kurguda döngü yapılır. `MASKE=1` karakter maskesini verir, ara kareler halesiz birleşir. Kamera dönen çekimde ara kare üretme, hepsini çiz.
- Kapak: `kapak/kapak_alarm.js` + `KAPAK=1 SAHNE=8 kahve.py`.

## 6. gün: Çamaşır asarken hareket (v1)
- Video çekilmedi; Esra'nın ses kaydı üzerine tamamen 3D (29,5 sn). Sahneler: `blender/balkon.py` (makine, ip, topuk, as, egil, yanlis). Kurgu: `esra_06_camasir/`. Kapak: `kapak/kapak_camasir.js` + `kahve.py` SAHNE=9.
- Yanlış hareket anlatılırken ("belinden alma") yanlış duruş gerçekten gösterilir, kırmızı ✕ ile. Doğru duruşun üstüne ✕ konmaz.
- Makine tamburu gibi hızlı dönen şeylerde ara kare üretilmez, her kare çizilir (yoksa görüntü iç içe geçiyor).
- Karakter bol eşofman ve uzun kazakla gösterilir. Kapanış: telefonda "Gönder → Gönderildi" (4. bölümden).

## 7. gün: Çocuğunla oyuna gir (v1)
- Ses kaydı üzerine tamamen 3D (30 sn). Sahneler: `blender/salon.py` (cocuk, saklan, parkur, balon, egil). Kurgu: `esra_07_oyun/`. Kapak: `kapak/kapak_oyun.js` + `kahve.py` SAHNE=10.
- **Ferhat: "Çocuk olsa daha iyi olur."** Çocuk, kendi modelimiz olan çizgi film karakteridir (`cocuk()`): sarı sweatshirt "5", bant, düdük. Gerçek bir çocuğa benzetilmez, gerçek çocuk fotoğrafı kullanılmaz.
- Kapanış: telefonda yorum yazılıyor → "Paylaşıldı". Uydurma kullanıcı yorumu gösterilmez.
- İç mekân hızı: 576 px, 8 örnek, 3 sekme (kare başı ~8 sn, 3 iş birlikte). 600/14 ayarı iki kat yavaştı, fark görünmüyor.

## 8. gün: Sporu bıraktıran 3 hata (v1)
- Ses kaydı üzerine 3D (35 sn). Sahneler: `blender/hata.py` (takvim, sayi, fidan, koltuk, yuru, tabak). Kurgu: `esra_08_hata/`. Kapak: `kapak/kapak_hata.js` + `kahve.py` SAHNE=11.
- **Ferhat: "Dengeli beslenmede tabak görseli gerçek olabilir mi."** Beslenme anlatılırken 3D yemek yerine gerçek yemek fotoğrafı kullanılır. Buradaki: Pixel.la, CC0, Wikimedia Commons ("Food-salad-healthy-lunch (24029103260)"). Kurgu, fotoğrafı çalışma klasöründe `salata.jpg` olarak bekler.
- Wikimedia aynı anda çok isteği engelliyor: tek tek, aralıklı ara; büyük boy için `3840px-` küçük resmi indir.
- Takvim tikleri ve boş günler kurguda çizilir (`takvim_ui`), 3D'de yalnızca boş çerçeve var. Kapanış: takvim doluyor + "Kaydedildi" düğmesi.
- **v2:** Koltukta arkadan görünen "kendini zorlamak" sahnesi değişti (Ferhat: "ne yaptığı belli olmuyor"). Yerine `halter` sahnesi: karakter yandan görünür, ağır halteri kaldırmaya çalışır, ter damlar. **Kural: her sahnede ne yapıldığı ilk bakışta anlaşılmalı; arkadan ve hareketsiz karakter kullanma.** Çömelme/eğilme hep yandan gösterilir.
- Ferhat, Esra'nın neden hep sırttan göründüğünü sordu. Yüzlü karakter şimdilik yapılmıyor ("zaman alabilir"); Esra'nın onayı da gerekir.

## 9. gün: Asansörü bekleme, merdiveni seç (v1)
- Ses kaydı üzerine 3D (27 sn). Sahneler: `blender/merdiven.py` (asansor, cik, ayak, trabzan, yuruyen, bina). Kurgu: `esra_09_merdiven/`. Kapak: `kapak/kapak_merdiven.js` + `kahve.py` SAHNE=12.
- Merdiven çıkma, bacak ve kol için IK ile hesaplanır: ayak basamakta kaymaz, el trabzanda durur. 32 karede döngü (2 basamak). Kurguda aynalanır, etiketler solda kalır.
- Adım atan bacaklarda ara kare üretilmez (bulanıklaşıyor), her kare çizilir. En hızlısı aynı anda 3 iş; 4 iş yavaşlatıyor.
- Yanan katların ışığı kurguda boyanır (`isik`). Apartman (`bina`) kat anlatımı için tekrar kullanılabilir.

## 10. gün: Öğle molasında 10 dakika (v1)
- Ses kaydı üzerine 3D (26 sn). Sahneler: `blender/mola.py` (saat, harita, masa, yemek, sandalye, yan, iki). Kurgu: `esra_10_mola/`. Kapak: `kapak/kapak_mola.js` + `kahve.py` SAHNE=13.
- Tekrar kullanılabilir: `yan` = yandan yürüyüş (aynalanınca dönüş), `iki` = iki arkadaş yan yana, `otur()` = oturma/kalkma, `saat()` = ibre ve boyalı dakika dilimi (kurguda çizilir).
- Kapakta "İ" veya "Ö" gibi noktalı harf varsa üst yazı 296 px'e alınır, yoksa nokta üst yazıya değer.

## 11. gün: Bilerek yanlış durak (v1)
- Ses kaydı üzerine 3D (26 sn). Sahneler: `blender/durak.py` (durak, araba, otobus, otopark, gece) + 10. günden `yan`. Kurgu: `esra_11_durak/`. Kapak: `kapak/kapak_durak.js` + `kahve.py` SAHNE=14.
- Tekrar kullanılabilir: `otobus(renk,serit)` ve `araba(renk)` kendi modellerimiz (marka/logo yok), `gece` = ışıklı kalabalık akşam yolu, `gunluk()` = telefonda tikli liste (kurguda çizilir).
- Kayıttaki belirsiz kelimeler yavaşlatılıp ayrıca dinlendi: baştaki ses "Hımm", son kelime "Yaz".

## KURAL: her videonun sonunda Esra'nın fotoğrafı (Ferhat istedi, 11. günden itibaren)
- Animasyon videolarında konuşanın Esra olduğu anlaşılsın diye son ~2,3 sn kapanış kartı: kapaktaki aynı fotoğraf + "ESRA GÖKÇEN" + "TrioFit24" ("Spor eğitmeni" yazılmaz).
- Ortak parça: `ortak/kapanis.py`. Örnek kullanım: `esra_11_durak/ses.py` (KAP, TAIL) ve `kurgu.py` (KP, TK0). Çalışma klasöründe `kapak` bağlantısı gerekir (kisi_hd.png + fontlar). Fotoğraf depoya konmaz.
- 11. gün v2 bu kartla çıktı.

## ZİHİN BÖLÜMÜ: Zeynep Gökçen Düzova
- Adı bu sırayla yazılır: **Zeynep Gökçen Düzova**. Ses ve fotoğraf ondan; fotoğraf kapakta ve kapanışta kullanılır, yüzüne ve örtüsüne dokunulmaz (yalnız arka plan ayrılır).
- Ferhat: Zeynep için animasyon karakteri YAPILMAZ, yalnızca konuyla ilgili sahneler hazırlanır.
- Bölüm rengi mor (kapak zemini ve etiketler), Esra'nınki turuncu. TrioFit24 etiketi yeşil kalır.
- Zihin 1 (tanışma, "Acıktın mı?", 43 sn, v1): sahneler `blender/zihin.py`, kurgu `zeynep_01_tanisma/`, kapak `kapak/kapak_zihin_01.js` + `kahve.py` SAHNE=15, kapanış `ortak/kapanis.py` ('zeynep').
- Tekrar kullanılabilir: `el()` (çimdik tutan el), `kurabiye()`, `kase()`, `dolap`, `buyutec` (gerçek mercek), `filiz`, `duygu` (4 yüzlü top).
- Unvan ses kaydından "Theta Healing eğitmeni" diye duyuldu; yazımı Ferhat'a soruldu, cevap bekleniyor. Paylaşım metnine konmadı.
- Sıradaki konu (videoda söylendi): "Yarın tabağındaki duygularınla tanışıyoruz."

## KURAL: "Takip et" ekranı her zaman TrioFit24 sayfasıdır (Ferhat istedi)
- Telefonda kişinin fotoğrafı/adı değil, TrioFit24 yuvarlağı ve adı çıkar. Örnek: `zeynep_01_tanisma/kurgu.py` `takip_ui()`. Zihin 1 v2 böyle çıktı.

## Zihin bölümü için gerçekçi görünüm (örnek hazırlandı, Ferhat'ın onayı bekleniyor)
- Ferhat: çizgi film görünümü Zeynep Hanım'ın sakin anlatımında "biraz komik" durdu. Öneri: gerçekçi nesne sahneleri, akşam ışığı, sade yazı (kutusuz, vurgular açık sarı), zıplayan etiket ve yüzlü toplar yok.
- Sahneler: `blender/gercek.py` (kurabiye, dolap). Modeller ve dokular Poly Haven'dan, CC0 (telifsiz, atıf gerekmez): strawberry_chocolate_cake, carrot_cake, croissant, tea_set_01, food_apple_01, lemon, food_pomegranate_01, metal_jug; wood_table_001, plastered_wall, dark_wooden_planks. Dosyalar depoya konmaz, api.polyhaven.com'dan indirilir.
- Güncel durum: Ferhat animasyonu durdurdu, stok video istiyor (Canva sordu; Canva stok araması buradan yapılamıyor, Mixkit'e ulaşılıyor). Kararı bekleniyor. `gercek.py` içindeki yakin/kase/kirinti/cay/tabak/sabah sahneleri yarım kaldı, denenmedi.

## ZİHİN: STOK VİDEO DÜZENİ (Ferhat animasyon yerine stok istedi)
- `zihin_02_buzdolabi/` ("Buzdolabı seninle konuşabilseydi", erkek ses, seslendirenin adı bilinmiyor; o yüzden son kart yalnızca TrioFit24). Animasyon yok, sade yazı.
- Kaynaklar: Mixkit "Stock Video Free License" (40525 adam, 40518 kadın, 41235 düşünen kadın) ve Coverr (salad-bowl-1709, tea-at-home-1182, cafe-4397, mother-daughter-7302). Ticari kullanım serbest, atıf gerekmez.
- Mixkit'te her videonun lisansına bakılır, "Restricted" olan kullanılmaz. Site çok istekte engelliyor (429), yavaş git. Coverr'da arama `sitemap_videos.xml` üzerinden, dosya `cdn.coverr.co/videos/coverr-<ad>/1080p.mp4`; "premium" ve sponsorlu olan kullanılmaz.
- Ferhat stok video tarzını beğendi: Zihin bölümü böyle devam eder. Ortak araçlar: `ortak/stok.py` (kırpma, yazı, etiket), `ortak/fon.py` (özgün, telifsiz fon müziği; konuşmanın yaklaşık 13 dB altında, konuşurken kısılır). Yeni videolara fon müziği konur; Buzdolabı videosu müziksiz kalır (Ferhat istedi).
- Zihin 1 v3 = `zeynep_01_tanisma/ses_stok.py` + `kurgu_stok.py`. Ek Coverr klipleri: eating-sweets-at-a-cafe-5445, chocolate-truffles-7889, chocolate-selection-7969, picking-up-chocolate-candy-3074, a-woman-watching-tv-3282, woman-sitting-on-a-couch-3060, a-girl-working-at-her-office-desk-feeling-tired-2989, meditating-in-the-living-room-6445.
- Stokta kaçınılacaklar: ağza aşırı yakın çekim, domuz eti olabilecek yiyecek (jambonlu pizza), alkol, açık kıyafet, marka/logo.

## KURAL: Zeynep Hanım'ın fotoğrafı kullanılmaz (Ferhat istedi)
- Videoda, son kartta ve kapakta fotoğraf yok. Son kart: `stok.kart('Zeynep Gökçen Düzova')`. "Ben Zeynep" derken stok bir kadın gösterilmez (o sanılmasın), kişisiz görüntü konur. Esra Hanım'ın kapanış fotoğrafı kuralı aynen sürer.
- Geçerli teslim: Zihin 1 v4 + Kapak v2 (`kapak/kapak_zihin_01_stok.py`). Ek klip: Coverr empty-room-with-a-window-8154.
- Zeynep 2 = `zeynep_02_nefes/` (nefes molası: "Omuzların şu an kulaklarına mı yapışık?"). Nefes halkası `kurgu.py` `halka()`. Kapak aynı dosyadan (.png çıktı). Zihin 1 sonunda "yarın tabağındaki duygularınla tanışıyoruz" deniyor ama bu kayıt o konu değil; Ferhat'a söylendi. Klipler (Coverr): a-busy-worker-2893 (laptop logosu kadraj dışında), meditating-on-the-couch-3122, girl-doing-a-breathing-7361, a-lake-near-mountains-9570, a-day-by-the-ocean-3770, jogging-down-the-street-4308, man-sitting-by-the-lake-8580, a-casual-man-typing-9754.
- Meryem 1 = `meryem_01_tanitim/` (gerçek çekim, 13 sn). Ferhat 3 örnek videonun (Kallaway, beratlabs, arkada büyük yazı) tarzını istedi; TrioFit24 yeşil/sarısıyla uyarlandı: kişinin arkasında büyük kelime, baş karttan taşan bölünmüş ekran, kutulu altyazı, "ama"da siyah beyaz, imleçle kart seçimi ve "Takip et". Sıra: maske (rembg u2net_human_seg, `<maske>/0000.png`, üst 1080 satır) → `gfx.js` → `ses.py` → `kurgu.py`. "olduk" ve "Hangimizden" sözleri kayıtta net değil, Ferhat'a soruldu.
- Meryem 1 v2: Ferhat "gözün başka tarafa kaydığı yerleri düzenle" dedi. Göz yapay değiştirilmez; bakışın kaydığı ya da göz kapağının düştüğü anlar (ham sn 2,6-3,0 / 4,1-5,0 / 5,5-6,5 / 7,6-8,4 / 10,4-11,0) tam ekran grafikle örtülür, kart yalnız `KP` aralıklarında görünür (`gfx.html` ve `kurgu.py` `pr()` aynı olmalı). Gerçek çekimlerde teslimden önce göz kareleri baştan kontrol edilir.
- Meryem 2 = `meryem_02_tanitim_ayakta/`: aynı tanıtım metninin ayakta, mikrofonlu yeni çekimi (Ferhat açıklamasız gönderdi, Meryem 1 v2 tarzında kurgulandı). Doğru söz: "olduk", "Hangimizle başlarsan başla". Kaynakta hazır kesimler var (kare 44, 132, 246, 307); sahne geçişleri bunlara denk getirildi. Maske üst 1200 satır.
- Meryem 3 = `meryem_03_liste/` (24 sn, "Bu listeyi sana vermeyeceğim"). Ferhat: kâğıda baktığı yerlerde sesi sürsün, **kendisi görünmesin**; önceki videolardaki gibi efekt, yazı ve grafik olsun. Yüz yalnız ham 0-7,4 sn; kalanı grafik + Coverr görüntüsü. Tekrar okunan 19-29 sn çıkarıldı. Kesim listesi `zaman.py` SEG = `gfx.html` SEG (aynı olmalı). Ham 720p yatay kayıtlı: önce 1080x1920 dik `up.mp4` yapılır.

## Esra gerçek çekim: "Spora vaktim yok" (`esra_12_vaktim_yok/`)
- 12 sn, Ferhat açıklamasız gönderdi; Meryem videolarının tarzında kurgulandı (arkada büyük kelime, kart, kutulu altyazı, grafikler). "12" sıra numarasıdır; 12. gün ses kaydı gelmedi.
- Bazı karelerde saç üst kenardan taşıyor (ham 4,1-5,4 / 6,6-7,6 / 8,4-9,8 / 10,6-11,0): bu anlarda düz kart ya da tam ekran grafik kullanılır. Diğerlerinde duvar yukarı uzatılıp kelime başın arkasına konur. Gözün kapandığı anlar grafikle örtülü.
- Sonda sabit fotoğraflı `ortak/kapanis.py` kartı + "Takip et". Kapak: `kapak/kapak_vakit.js` (aynı fotoğraf). Söz "spor hocanım" ve "Beslenmede" diye yazıldı (kayıtta son ekler net değil).
- Kapak v2: Ferhat "kapağı da videonun tarzıyla yap" dedi. `kapak/kapak_video_tarzi.js` (koyu yeşil, arkada büyük sarı kelime); A = sabit fotoğraf, B = videodan kare (`kapak/kare_kisi.py`, kare 106). Seçim Ferhat'ta.
- Son kart v2: Ferhat "videonun sonunu da düzelt" dedi. Turuncu kart yerine videonun tarzı: koyu yeşil zemin, TrioFit24, aynı sabit fotoğraf, isim ve "Takip et". Gerçek çekim Esra videolarında bu son kullanılır.

## Zeynep 1 v5: yeni tarz (`zeynep_01_yeni_tarz/`)
- Ferhat aynı "Acıktın mı?" kaydını yeni bir fotoğrafla yeniden gönderdi: "bu temaya göre video hazırla". Meryem/Esra tarzı (koyu yeşil, sarı büyük kelime, kartlar, kutulu altyazı) + Coverr görüntüleri. 40 sn. Kapak v3: `kapak/kapak_video_tarzi.js` (metin ve foto JSON ile verilir).
- **Fotoğraf kuralı güncellendi:** fotoğrafı bu iş için kendisi gönderdi (pembe ceketli); "Ben Zeynep" bölümünde ve kapakta kullanıldı. Takip ekranında yine fotoğraf yok, yalnız TrioFit24 + isim. Fotoğraf depoya konmaz, yüzüne dokunulmaz (`foto.py` yalnız zemini ayırır).
- Sıra: `zaman.py` (zaman.js üretir) → `gfx.js` → `ses.py` → `foto.py` → `kurgu.py ... parca` (4 parça aynı anda, sonra birleştir; ~1,5 dk).
- Açık soru: son cümle "yarın tabağındaki duygularınla tanışıyoruz"; o konunun kaydı henüz gelmedi.
- v6 + Kapak v4: Ferhat "Zeynep hocanın resmi yuvarlak daire içinde olsun" dedi. **Kural:** Zeynep Hanım'ın fotoğrafı hep sarı halkalı daire içinde, kendi zeminiyle gösterilir (videoda `kurgu.py`, kapakta `daire:{cy,r}`). `foto.py` artık gerekmiyor.

## Esra 13: "Telefonu bırakma" (2027-01-01)
- Klasör: `esra_13_telefonu_birakma/`. 37,0 sn, -15 LUFS. Kaynak 720p: önce 1080x1920 dik `up.mp4` yapılır, `kurgu.py` onu alır.
- Hareket (ham 2-13,4 sn) bütün bedenle gösterilir, bacaklara bakması hareketin parçasıdır. Telefondan okuduğu yer (13,65-29 sn) yalnız ses + grafik. 29 sn sonrası kameraya bakıyor, görünür.
- Kapanış "Takip et" değil "Mesaj gönder: BİLGİ" (konuşmadaki çağrı bu).
- Reklam olarak kullanılacaksa önce Meta kurallarına göre bakılır.
- Kapak: A sabit fotoğraf, B videodan kare. `kapak_video_tarzi.js` yeni ayar: `ky` (baş üstünün yeri).

## Zeynep 3: "Üzgünken ne yersin?" (`zeynep_03_tabak_duygu/`, 2027-01-01)
- 31 sn. Zeynep 1'in sonunda söz verilen konu ("yarın tabağındaki duygularınla tanışıyoruz"); Zeynep 1'den hemen sonra paylaşılır. Zeynep 1'in son cümlesi kalabilir.
- Zeynep 1 yeni tarzı. Üzgün = gri, kutlama = renkli. Fotoğraf yalnız "Bu bir kusur değil" anında, sarı halkalı daire içinde; takip ekranında fotoğraf yok.
- Defterdeki kelimeler (Yorgun, Neşeli, Özlem) ve çikolata/pasta örnektir, kayıtta geçmez.
- Ek Coverr klipleri: putting-sprinkles-on-a-cake-4710, boiling-vegetable-soup-6177, handwriting-a-note-8044.

## Zeynep 2 v2: nefes molası, yeni tarz (`zeynep_02_yeni_tarz/`, 2027-01-01)
- Ferhat aynı kaydı (WA0041) yeniden gönderdi; Zeynep 1 gibi yeni temada yapıldı. Eski sürüm `zeynep_02_nefes/`. Paylaşım metni aynı.
- Nefes halkası `gfx.html` `halka()`: 4'e kadar büyür, 5'e kadar küçülür. Omuz çizimi sade, yüz ifadesi yok (çizgi film görünümü Zeynep'te istenmiyor).
- Fotoğraf yalnız "O fikir DURUNCA gelir" anında, daire içinde. Büyük yazı stoktaki kişinin yüzüne denk getirilmez.
- Kapak v2: `kapak_video_tarzi.js`, punto 164.

## Zeynep 4: "Tek molan yemek miydi?" (`zeynep_04_tek_mola/`, 2027-01-01)
- 36,5 sn, Zeynep yeni tarzı. Fotoğraf yalnız "Bugün kendine sor / Aslında neye ihtiyacın vardı?" bölümünde, daire içinde.
- Kayıtta "koşturdun/koşturdum" ve "yorgunsan/yoğunsan" net ayrılmıyor; anlama göre "koşturdun" ve "yorgunsan" yazıldı.
- Mesajlaşma ("Yanındayım"), uyku/yürüyüş/çay/sessizlik kartları ve "+1 iş" etiketleri eklemedir, kayıtta geçmez.
- Coverr: going-up-the-stairs-3911, eating-gnocchi-pasta-7594, chilling-on-a-hammock-3211, salata, tea-at-home-1182.

## Esra 6 yeni tarz: Bir makine çamaşır (v2)
- Klasör: `esra_06_yeni_tarz/`. Aynı ses kaydı, 31 sn. Teslim: `TrioFit24_Esra_06_Camasir_v2.mp4` + `Kapak_v2.png`.
- Ferhat'ın kararı: çizgi film gibi animasyon **olmasın**. Hareketler yüzsüz, tek renk **grafik figürle** (piktogram) gösterilir; çizim kodu `gfx.html` içinde (`yan`, `on_`, `ayak`).
- Stok çamaşır makinesinde marka kadraj dışında tutulur (Coverr preparing-a-washing-machine, yalnız 15.9. sn sonrası, sağ taraf).
- Kapanış: Esra 12/13 ile aynı (koyu yeşil, TrioFit24, sabit fotoğraf, Takip et).
- v3: açılıştaki "ÇAMAŞIR" yazısında Ç/Ş çengelleri kesikti, düzeltildi. `.ark` ve kapak `.k` sınıfında `padding-bottom:.18em` şart (Ç, Ş, Ğ olan büyük kelimeler).

## Esra 7 yeni tarz: Çocuğunla oyuna gir (v2)
- Klasör: `esra_07_yeni_tarz/`. Aynı ses kaydı, 31,5 sn. Teslim: `TrioFit24_Esra_07_Oyun_v2.mp4` + `Kapak_v2.png`.
- 3D çocuk karakteri çıktı. Yetişkin ve çocuk yüzsüz grafik figür (`grup`, `coc`, `kos`, `koltuk`, `balon` gfx.html içinde). Çocuk daha kısa ve açık yeşil.
- Gerçek görüntü: oyuncak hayvanlar (çocuk kadrajda değil) ve balonla oynayan anne-kız (Coverr). Küçük çocuk yüzü kullanılmaz.
- Kapanış: yorum yazılıyor → Paylaşıldı, sonra Esra'nın sabit fotoğraflı takip ekranı.
- **Ferhat: "TrioFit24 Takip et olsun sonda."** Esra videolarının kapanış butonu "TrioFit24 Takip et" → "✓ TrioFit24 takip ediliyor". Yalın "Takip et" yazma. Güncel teslimler: `Esra_06_Camasir_v4`, `Esra_07_Oyun_v3`.
- Zeynep 1 Kapak v5: Ferhat'ın isteğiyle kapak yazısı "O elindeki NE?" oldu (önceki: "Dur, bir saniye. ACIKTIN MI?"). Daire ayarı v4 ile aynı.

## Esra 1 (evde spor salonu): yeni tarz kapak (v5)
- Ferhat bu videoda yalnızca **kapak** istedi, video değişmedi (`Evde_Hareket_v4` geçerli). Kapak: "En yakın spor salonu NEREDE?" (z 1.27, ky 590, punto 206).
- Ders: Ferhat bir videoyu hatırlatıp ne istediğini yazmazsa kurguya başlamadan önce sor.
- `esra_01_yeni_tarz/`: videonun yarım kalan yeni tarz denemesi. Ferhat istemedi, **teslim edilmedi**; istemeden devam etme.

## Esra 2 (banyo): yeni tarz kapak (v5)
- Yalnızca kapak yenilendi, video aynı (`Esra_02_Banyo.mp4`). "Dişini fırçalarken AYAKLARIN NE YAPIYOR?" (z 1.16, ky 765, punto 160, ikinci satır 34 px yukarıda).

## Meryem 4: Besin ögesi, avatarlı (v1)
- Ferhat bitmiş, grafikli bir video (478x850, 21,6 sn) ve başörtülü 3D avatar resmi gönderdi: "bu videoya avatarı ekle". İçerik biraz küçültülüp yukarı alındı, altta sarı halkalı dairede avatar konuşuyor (`meryem_04_besin_ogesi/avatar.py`: ağız sese göre açılır, göz kırpar). Sahne ve ses aynı.
- **Kapakta Meryem Hanım = kırmızı eşarplı, mikrofonlu kare** (ayakta çekim videosu, kare 243). Desenli eşarplı eski fotoğraf Zeynep Hanım'ındır, karıştırma.
- `kapak_video_tarzi.js` yeni ayar: `golge` (alttaki karartmanın yüksekliği).

## "Kendine ne yazdın?" kapağı (Meryem)
- Ferhat avatarlı kapağı gönderdi, aynı düzen avatar yerine Meryem Hanım'ın kırmızı eşarplı fotoğrafıyla yapıldı. Araç: `kapak/kapak_halka.js` (sarı halka, altta büyük TrioFit24 + "Beslenme · Spor · Zihin").
- v2: Ferhat "el görünmesin" dedi. **Meryem'in kapak fotoğrafında el olmaz.** Kaynak: oturarak çekilen video, kare 349 (gülümsüyor), yandaki el kesim dışında.

## Zeynep 5: "Bugün nasıl geçti?" (`zeynep_05_nasil_gecti/`)
- 37,4 sn, Zeynep yeni tarzı, program daveti. Fotoğraf yalnız "Bugün nasıl geçti?" anında, daire içinde.
- Kapanış "Takip et" değil "Mesaj gönder: BİLGİ" (konuşmadaki çağrı bu, Esra 13 ile aynı). Reklam olacaksa önce Meta kurallarına bakılır.
- Plan kartındaki saatler, "Kahvaltıda/Akşam ne yedin?" balonları ve arama ekranı eklemedir, kayıtta geçmez.
- Coverr: conference-meeting-9389 (silüet), rush-hour-traffic-5496, salata, makarna. Trafik koyu olduğu için `tara.py` onu siyah sayar; gözle bakıldı.
- Kapak v2: Ferhat'ın isteğiyle kapak yazısı "Kimse bunu SORMUYOR" (önceki: "Bugün NASIL GEÇTİ?").

## Logo (`logo/logo.js`)
- Ferhat'ın gönderdiği logo (T = halter, yaprak = beslenme, beyin = zihin) aynı fikirle yenilendi: halter sarı, yeşil videolardaki yeşil, beyin dolu çizim, isim "TrioFit24".
- `TrioFit24_Logo_Profil` (yazısız, profil resmi), `_Tam` (yazılı), `_Seffaf` (zeminsiz, yalnız koyu zemin üstüne). Videolara henüz eklenmedi; Ferhat onaylarsa eklenir.
- Ferhat "aynısı oldu sanki" dedi: 3 yeni fikir + şimdiki logo tek sayfada (`logo/secenekler.js`, `teslim/TrioFit24_Logo_Secenekler_v1.png`). Seçim bekleniyor. "T24" kısaltması kullanılmaz (haber sitesi).
- **Metal logo (`logo/metal3d.py`, Blender):** Ferhat 3D, üç konuyu çağrıştıran, zamansız, yapay durmayan bir logo istedi; Zone-Up örneğini (altın/gümüş metal, arkadan ışık) gösterdi. Yalnız malzeme tarzı alındı, işaret özgün: sol yarı yaprak (beslenme), sağ yarı kıvrılan yol (zihin), altta ağırlık plakaları (fit), hepsi birlikte T. Teslim: `TrioFit24_Logo_Metal_Tam_v1`, `_Profil_v1`. Onay bekleniyor; marka benzerlik araştırması yapılmadı.
- Denenip bırakılanlar: kabartmalı taş küre (ekmeğe benzedi), kesikli küre (yüze benzedi), yuvarlak filiz.
- **İlk logonun metal hâli:** Ferhat "ilk logoyu böyle yapabilir miyiz" dedi. `metal3d.py <çıktı> <boy> <örnek> tam|isaret ilk`. Şekil ekibin logosuyla aynı; T gümüş, halter ve beyin altın, yaprak yeşil metal. Teslim: `TrioFit24_Logo_Ilk_Metal_Tam_v1`, `_Profil_v1`.
- Ferhat arka fonu canlı yeşil istedi: `... tam|isaret ilk 00a84f 0a6b38` (duvar, yaprak). Canlı zeminde ışık kısık, metal daha parlak. Teslim: `TrioFit24_Logo_Yesil_Tam_v1`, `_Profil_v1`.
- **Sade taslaklar (`logo/sade.js`):** Ferhat healf, bhq, FIBO, HYROX örneklerini gönderdi; düz, resimsiz 3 taslak: A üç biçimden T (yaprak köşesi, daire, blok), B birleşik "tf", C isim içinde üç işaret. `teslim/TrioFit24_Logo_Sade_Taslaklar_v1.png`. Seçim bekleniyor.
- **Vektör logo (`logo/vektor.py`, SVG):** Sade taslak "çok sade" geldi; A zenginleşti: damarlı yaprak (beslenme, yeşil), labirent (zihin, mor), girya + küçük halter (spor, sarı), birlikte T dizilişi. Ferhat koyu yeşil zemin, vektör ve konuya uygun renk istedi. Teslim: `TrioFit24_Logo_Vektor_Tam/Profil/TekRenk_v1` (.svg + .png). Aynı şeklin metal hâli: `metal3d.py ... uc`. Onay bekleniyor; marka benzerlik araştırması yapılmadı.
- **Logo intro (`logo/intro/`):** yaprak açılır, labirent çizilir, girya oturur, isim gelir. Üç konu = üç nota (sol, si, re), sonra birlikte: TrioFit24 ses imzası. `sahne.py` → `kare.js` → `ses.py`. Teslim: `TrioFit24_Intro_Uzun_v1` (3,6 sn), `_Kisa_v1` (1,9 sn). Öneri: reels başına konmaz, sona konur.
- Zeynep kapak "Canın neden ONU İSTEDİ?" (Zeynep 5 kapağıyla aynı ayar, punto 150). Ferhat hangi video için olduğunu söylemedi.
- Esra 2 Kapak v6: Ferhat'ın verdiği yazı "Aynanın karşısında 2 DAKİKA" (v5: "Dişini fırçalarken AYAKLARIN NE YAPIYOR?"). Diş fırçalama videosu için varsayıldı.
