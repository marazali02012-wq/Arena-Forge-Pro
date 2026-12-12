# Arena Forge Pro · Faz 28 ajan commit takibi

## Entegrasyon kuyruğu

| Yama | Doğrulanmış commit | Kalan koşul |
|---|---|---|
| M01 V3: yalnız ayak basışı | [fea829e](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/fea829ee0c32be5ada62b46368e1251e7a59c828) | Gövde örtüşmesi ve tam M01 görsel kabulü ayrı açık; M02 yetkisi yok |

**Kuyruktan çıkanlar:** Sezon, Kupa Yolu ve Gökyüzü, Sefer ve Yankı üzerine [1284311](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/128431165b4946c68e73b76165e1d6d3981fda77) bağımsız Dot adayında 7/7 birleşik testten geçti.  Sefer ve Yankı, [614c344](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/614c344bb0937d5ad77a66c4d878a809a9b5d7c6) izole ortak adayında birleşti ve tarayıcı testi geçti. Bu, `integration/phase28-cloud-verified` işaretçisinin güncellendiği, Play yayını veya cihaz kabulü anlamına gelmez. Adı verilen ortak dalın kontrol edilen ucu [0a96060](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/0a96060e5b0e71154d6b59b8fd9bb3dffce12a8b). Üretim ve canlı sistem ayrı.

## Yeni P0 yayın sırası

- **QA · A07/A08 + WebGL + Solo Kolosus birleşik `c871` · 12 Aralık TRT.** Exact yerel `c871a5d7acb3e2e3a0698e13716176516093557fc453af56f57da0bc376c4c63`; 2+6 kaynak değişikliği bağımsız iki sırada tersine çevrilince `f5036aa4…` birebir. Yeni 740/800 kontrollü yazılımsal WebGL kayıp/geri geliş; üç minyon aynı kayıp karesinde Canvas, A06 görünür. Yeni 800 doğal solo zaferde 0–7 dekoratif kare, Detay→aynı sonuçta tekrar animasyon/ödül yok; 740 azaltılmış hareket emülasyonunda dekor çizilmedi. İki zaferde tek +200 kredi/+100 TP/+1 Titan, aşama 2 ve iki soğuk kayıt. Aynı anda Kolosus terminali + WebGL kopması test edilmedi. Private ZIP SHA `1fcb4b904b9a0c61d86a9300783e632bf9788ddc226f0ddf67e4555540319751`, sahip, boyut ve CRC doğrulandı. Fiziksel, 2v2, A09 ve ortak oyun/yayın ayrı.

- **QA · A09 Kırık Kuklacı ayrı aday · 12 Aralık 04:23 TRT · üst dal QA.** `qa/phase28-independent-integration`, [75e941d29005e5e926444f520d32378205331283](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/75e941d29005e5e926444f520d32378205331283). Rapor: eski A08 `038e12d08c865cf2885186336f5c85e32bc3d85b421dab33f82f9004beaba1e9` girdi, A09 `3a0e1b150a166fd39b2d395ad2244480c2a2ff431bc8a94b723c862875e5ed6c` çıktı; 270/270 kontrollü adım, çekişte 16/16 tanımlı el noktası, hazırlanmış elle 66,6 sn BOT zaferi. Gerçek raster el konumu, tam cihaz ve ortak oyun kabulü değil. Özel arşiv raporlandı, bağımsız doğrulama açık. **TEST BEKLİYOR** · birleşik A07 düzeltmesi/WebGL/Solo değişikliklerini taşıdığı kabul edilmez.

- **QA · A05 Koçbaşı, 740×360 Sefer223 oyuncu ölüm/mezar · 12 Aralık TRT.** Exact `c928c230/ece3ef4…` geri alınabilir gözlemci. Taze çevrimdışı test profiline yalnız 255 mühür atandı; 17 yerel gerçek mağaza onayı ve +3 parçalarla A05 açıldı, doğal deste sürüklemesi. Gerçek 65,118 sn mağlubiyette aynı A05: 190 HP doğuş, −50 normal isabet, özel ileri sıçrama ve −28, aynı birim 21→0 (rakip Kehribar normal −21) ve ona bağlı mezar aynı oyun anında çizildi. Maçta zaman/hasar/sonuç zorlanmadı, 0 JS/çizim hatası. Tek taraf/koridor/740; tüm görsel ve fiziksel kabul değil. Sonuç SHA `c4e535bad7156adc38bc41d2c714281c9c56b77c607402b5ad0d99f4f9d00528`; ZIP `4db435556b294ddde9c78b638391851a8102c539149a281bbe970368dc39a962`, boyut, CRC ve sahip erişimi doğrulandı. Oyun/yayın değiştirilmedi.

- **QA · Birleşik A07/A08, A08 tam kontrollü BOT maçı · 740×360 · 12 Aralık TRT.** Exact ayrı `f5036aa4f3d1ac245fe66306c07e199f255c3dbccf00c0037a18116a2ca2b4ac`, hazırlanmış deste/el, sabit RNG ve geçerli komutlarla 100 ms motor adımları; doğal kullanıcı sürüklemesi değil. 64,2 sn portal zaferi, 11 komut, 334 A08 çizimi/5 durum, iki gerçek A08 kanca teması −27 ve −23 HP, kare 10 aynı an PNG, 0 hata. Zincir el–hedef piksel sürekliliği ve ödül kalıcılığı doğrulanmadı. ZIP SHA `1bc7f2d384b9e26cfc628f278099124b4e6764d3765b2f86401cfaecd3f5da2c` boyut/CRC/özel sahip erişimi doğrulandı. Ortak sürüm, fiziksel cihaz ve Play ayrı.

- **QA · Solo Kolosus son ekran animasyonu · 740/800×360 · 12 Aralık TRT.** `ece3ef4…` geri alınabilir ayrı `9981c544dd791ebc27ebe6412d56340d538b1fc90d9d3ebd12b51bb9f5cb2149`. 740 gerçek solo zaferinde sonuç ekranı bağımsız dekoratif animasyonda kare 0–7 sırasıyla çizildi; savaş durumu/düğme akışı değişmedi. 800 ayrı maçta animasyon kare 0–4 sürerken gerçek DEVAM tıklandı, Kademe 2’ye döndü; tam 800 dizisi bu testte ölçülmedi. İki maçta +200 kredi/+100 TP/+1 Titan tek kez, kupa değişmedi ve iki soğuk açılışta mühür aynı. Özel ZIP SHA `8b225b82b2ac8672b057efb26057e17f2600ec0af03f0bfb9eb30e12cc391ed8`, boyut, CRC, sahip erişimi doğrulandı. 2v2/fiziksel/ortak entegrasyon açık; oyun/yayın değiştirilmedi.

- **QA · A06 WebGL bağlamı kesilince Canvas geçişi · 740/800×360 · 12 Aralık TRT.** `ece3ef4…` yazılımsal Chromium tanılamasında gerçek bağlam kaybolduğu karede üç WebGL minyonu çizilmedi; ayrı A06 Canvas aktörü görünür kaldı. Geri alınabilir ayrı `0d84b9607c8aecc4e76653f8d6d1ff48b0206ac382853cdcf45566cf2df9d543` 20/20 geçiş kontrolünde aynı karede her üç minyon Canvas'a birer kez çizildi, A06 kaybolmadı ve bağlam geri geldiğinde WebGL tekrar çizdi. Kontrollü sabit yerel sahne ve yazılımsal WebGL açma kancası; doğal cihaz başlangıcı, donanım FPS'i, fiziksel Android ve ortak entegrasyon açık. Özel ZIP SHA `f5c752fbd5ed1bf49d4f4b5a713ffd7ace0011b686cdf5136170064101834653`, CRC, boyut ve sahip erişimi doğrulandı. Oyun/yayın değişmedi.

- **QA · A07 dalga + A08 kanca birleşik yerel aday · 12 Aralık TRT · görsel & entegrasyon QA.** [684d5f7](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/684d5f7fbb293ceb459f4217d0d398f74192610c) özel arşivi bu kez sahip erişimi, SHA/CRC ve iç dosyalarla doğrulandı; upstream `038e12d08c865cf2885186336f5c85e32bc3d85b421dab33f82f9004beaba1e9` birebir yeniden üretildi. Yalnız A07 dalga satırı eklenmiş geri alınabilir yerel `f5036aa4f3d1ac245fe66306c07e199f255c3dbccf00c0037a18116a2ca2b4ac`. Yeni kontrollü Canvas 740/dost ve 800/rakip A08, toplam 68 motor adımı, aynı hedef/temas, 27 HP ve çekiş, kare 10; doğal tam A08 maçı veya piksel soketi kabulü değil. Yeni yerel doğal A07 Sefer1 740 mağlubiyet 49,056 sn ve 800 zafer 46,815 sn, gerçek dalga çizimi 62+62, piksel farkı ve sıfır hata. Başlangıç test kupası yerel; iki eşleşme eski adaydan devralma değil. ZIP özeti `c8bf7c644495485f1c4f5ce0297c5262e0f5176f4c9fa3a413215481b3a9eaf2`, CRC, boyut ve sahip erişimi doğrulandı. **TEST BEKLİYOR** · A08 tam maç/piksel, fiziksel, WebGL ve ortak oyuna aktarım açık.

- **QA · A06 Sefer rehber sandığı etiketi · 740×360 · 12 Aralık TRT.** `ece3ef4…` tabanında geri alınabilir sadece etiket adayı `5f088deff9967be9e9775166e78b4776778b272e18eb14708225291f0ba5696d`. Yalnız ilk rehber kimliği doğrulanan sandık «Rehber sandığı»; zaferdeki `af40-` sandığı «Sandık». Yerel native Sefer 1 kayıp → TEKRAR DENE → zafer, 37/32 sn, +40/+282 kredi, +1 sayfa, iki yeniden açılışta 572 kredi/1 sayfa ve hata yok. 7 görünür etiket taşma/örtüşme kontrolünü geçti; 800, cihaz ve ortak entegrasyon ayrı. ZIP SHA `3edd52fd92cae2ef07386909d9f058fc23a86a3169d5d4276b5075e5cec0df01`, CRC, sahip erişimi ve boyut doğrulandı. Ödül/oyun/yayın değişmedi.

- **QA · A06 Solo Taş Kolosus 740×360, ölüm animasyonu kusuru · 12 Aralık TRT · mod/görsel QA.** Exact `c928c230/ece3ef4…`. Yerel 14,22 sn zafer; 42 doğrudan pozitif boss hasar olayı toplam 336 HP, 0 kule hasarı. +200 kredi/+100 TP/+1 Titan, aşama 1→2, kupa değişmedi, tek ödül kaydı ve iki aynı mühürlü yeniden açılış. Canvas ölüm çiziminde yalnızca kare 0 üç kez çizildi; aynı oyun anında sahne temizlendi ve 1–7 hiç çizilmedi. Katman koşulu oluşmadı; 2v2/telefon değil. ZIP `4e7fd889c9398e4c8f0a3a1e87c130f4b5679ce2e1a45a18c73877a260cc0ccd` CRC, boyut ve sahip erişimi doğrulandı. Görsel düzeltme açık; oyun/yayın değişmedi.

- **QA · A08 Zincir Kıran ayrı aday · 12 Aralık 03:49 TRT · üst dal QA.** `qa/phase28-independent-integration`, [684d5f7fbb293ceb459f4217d0d398f74192610c](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/684d5f7fbb293ceb459f4217d0d398f74192610c), `a08/QA-ACCEPTANCE.md`, `build.py`, `draw.js`. Rapora göre girdi orijinal A07 `7e56c43e68cd26dbf6b3a924a22e7594099a706eff7a0eb56e4e50da44f803dd`, çıktı `038e12d08c865cf2885186336f5c85e32bc3d85b421dab33f82f9004beaba1e9`; 293/293 kontrollü eş motor adımı, hazırlanmış elle 59,4 sn yerel BOT zaferi, öznel 8,5/10. Özel paket raporlandı; bu kayıtta bağımsız yeniden oynatma/Drive doğrulaması yok. Girdi düzeltilmiş A07 dalga adayı `8aee93f7…` değil; birleşik aday veya önceki A07 düzeltmesinin taşındığı sayılmaz. **TEST BEKLİYOR** · ortak entegrasyon, fiziksel Android, WebGL ve canlı test açık.

- **QA · A07 oyuncu tarafı buz dalgası, 740×360 Sefer 1 · 12 Aralık TRT · görsel QA.** İzole tam dokulu `8aee93f7f74cdebcb56fc5b3bebe1ac3c4ab6c2e108d09590b8c001e41fe9dd8`; taze yerel misafir için yalnız 2.300 kupa eşiği, kart alımı/deste normal arayüz. 61,988 sn yerel zafer, iki A07 yerleşimi, 3 doğal yetenek, 93 ileri/0 ters çizim, 435/1.259 değişen piksel, 5 poz/20 kare ve hata yok. 740×360 ve 800×360 iki taraf için **dalga** geçişi maçta kanıtlandı; bu bütün minyon, WebGL/Android/online veya ortak entegrasyon kabulü değil. Özel ZIP SHA `acab77829852ac853bcfc125dd8c6c731a11e06af646186cdd19faee61e74085`, CRC, boyut ve sahip erişimi doğrulandı. Ortak oyun/yayın değiştirilmedi.

- **QA · A06 Kupa Savaşı BOT, 740×360 sıfır kupa mağlubiyet · 12 Aralık TRT · mod QA.** `c928c230/ece3ef4…` tam HTML, yerel misafir ve rehber-atlama test profili. 14,882 sn normal kuyruk/BOT hazırlığı, 1 kabul edilen kart, 35,10 sn kendi portalı 197→0 iken kale 100; motor ham −10 kupa hesapladı ancak bakiye 0→0. +40 kredi/+35 TP, 0 arma, tek mağlubiyet ve iki soğuk açılışta aynı mühürlü kayıt, sıfır JS. Sonuçta görünen sandığın kaynağı bu koşuda kimlikten doğrulanmadı; maç ödülü diye sayılmadı. Özel ZIP SHA `8abf62f734b46f63de4fb16973bcc5e2dc742b0ed5e2ca5d6e6e72be8e2d7991`, CRC, boyut ve sahip erişimi doğrulandı. Çevrimdışı BOT; canlı ve fiziksel kabul değil. Oyun/yayın değişmedi.

- **QA · A06 Hikâye Seferi 1 tekrar deneme, 800×360 · 12 Aralık TRT · sistem QA.** Tam `c928c230/ece3ef4…` ve yerel BOT rehber-atlama test profili. 44 sn tek kartla mağlubiyet, +40 kredi/+35 TP ve 0 sayfa. `TEKRAR DENE` normal tıklama → 32 sn 8 kabul edilen kartla zafer, +282/+100 TP/+1 sayfa ve bir gerçek zafer sandığı, Aşama 2. Her iki sonuç görseli ve iki tam yeniden açılışta 572 kredi, 1 sayfa ve birer maç kaydı doğrulandı; önceki ödül tekrar gösterilmedi. Mağlubiyet ekranındaki sandık `afguide` başlangıç hediyesi, Sefer ödemesi değil; ekranda etiket ayrımı açık. Sonuç SHA `e6184d05c2df79bd3f6ca0ba3ed305fd57c78dae992be6f589be95fd22058c71`, ZIP `704ec14f8cd24b7f060c175745f898e67a96bc37e08a9aacf25c05f29b5e53f0` sahip erişimi ve boyut doğrulandı. Yerel test; ortak sürüm/Play değişmedi.

- **QA · A06 çevrimdışı Realme C55 APK · 12 Aralık TRT · Android ajanı.** `c928c230` / tam `ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604` dosyası APK içinden bayt düzeyinde doğrulandı. Ağ erişimi olmayan derlemede Gradle 35/35, CRC, ApkSigner V2 ve manifest doğrulandı. Ayrı `.v316offline` QA paketi, V316, min24/target36, INTERNET yok; önceki çevrimdışı testle aynı tek debug imzası. APK 79.655.006 B, SHA `a6d4dd4706a53046616a2fa4ddd07137c6760325004f100b4e97a467cbb9ab15`, özel Drive boyutu/hash/sahip erişimi doğrulandı. Fiziksel kurulum, test kayıt geçişi ve FPS/RAM açık. Üretim AAB değildir, Play/ortak oyun değişmedi.

- **QA · A07 oyuncu tarafı buz dalgası, 800×360 Sefer 1 · 12 Aralık TRT · görsel QA.** İzole tam dokulu `8aee93f7f74cdebcb56fc5b3bebe1ac3c4ab6c2e108d09590b8c001e41fe9dd8`; taze yerel misafir profiline sadece 2.300 kupa eşiği kondu, kart Kupa Yolu düğmesinden alınıp 12'li desteye normal sürüklemeyle yerleştirildi. Rakip destesinde A07 yok. 42,124 sn doğal yerel zafer, 2 gerçek yetenek, 49 ileri/0 ters dalga çizimi, 872/1.804 piksel farkı, sıfır hata. Oyuncu 800 ve rakip 740/800 dalga doğrulandı; oyuncu 740, bu maçta hasar alma pozu, WebGL/fiziksel ve ortak entegrasyon açık. ZIP SHA `20a4000afbfb47572ceff323f2c5b8841f399d5df54b343cbd047a3d7ac37391`, sahip erişimi, boyut ve bütünlük doğrulandı. **TEST BEKLİYOR** · ortak oyun/canlı/Play değişmedi.

- **QA · A06 10 maçlık bellek takibi, Sancak 800×360 · 12 Aralık TRT · performans ajanı.** `c928c230/ece3ef4…`, izole geri alınır gözlemci ve Linux Chromium Canvas 2D. 10/10 yerel BOT maçında doğal zafer, tek sonuç, misafir ana üs dönüşü ve sıfır kayıtlı JS/çizim/tick hatası. 34.034 çizim kancası örneği, p95 aralık 23,5–26,0 ms (telefon FPS’i değil). Eşit 10 sn bekleme: başlangıç 677,7 MiB, 5. maç 941,2, 10. maç 891,2; 5 ardışık düşüş, başlangıcın +213,5 MiB üstünde. Sürekli büyüme gözlenmedi; ayrı maçsız kontrol, fiziksel Android, WebGL ve 740 açık, sızıntı dışlanmadı. Sonuç SHA `f7164c81e8f7d6608af2527bdacc0ee5ea6f9a1522cdb74e0f64ddf9b0bd0fb8`; özel ZIP SHA `cbc6e37234c6bcb81f091a3444acc6adf67d8d2e6d56e9a52822130d7d8c606d`, sahip erişimi, boyut ve bütünlük doğrulandı. Oyun/yayın değişmedi.

- **QA · A07 Buz Elementali dalgası, 740×360 Sefer 33 · 12 Aralık TRT · görsel QA.** Ayrı tam dokulu `7e56c43e…` → `8aee93f7…`; orijinal 75,582 sn mağlubiyet, 3 doğal yetenek ve 0 dalga çizimi; aday 100,014 sn zafer, 1 doğal yetenek ve 31 dalga çizimi, piksel kanıtı 447 / 1.261. İki yerel BOT maçında hata kaydı yok. 740×360 ve 800×360 rakip tarafı kanıtlandı; ayrı RNG/sonuçlar mekanik parite kanıtı değil. ZIP SHA `4811d2a8fa77404ddf3bcb891d7006bf2ed497db00918cf067f9fe5e33cfddee` ve sahip erişimi doğrulandı. **TEST BEKLİYOR** · oyuncu tarafı, fiziksel cihaz ve ortak aday entegrasyonu açık.

- **QA · A07 Buz Elementali dalgası, 800×360 Sefer 33 · 12 Aralık TRT · görsel QA.** Ayrı tam dokulu `7e56c43e68cd26dbf6b3a924a22e7594099a706eff7a0eb56e4e50da44f803dd` → izole `8aee93f7f74cdebcb56fc5b3bebe1ac3c4ab6c2e108d09590b8c001e41fe9dd8`. Orijinal maç 98,685 sn: 3 doğal yetenek, 0 dalga çizimi. Aday maç 60,558 sn: 1 doğal yetenek, 29 dalga çizimi, iki öncesi/sonrası örnekte 487 ve 1.570 değişen piksel. İki ayrı yerel BOT mağlubiyeti ve sıfır kayıtlı hata; RNG ve maç süresi eşit değil, mekanik denkliğin kanıtı değil. Tek rakip yönü; 740 ve fiziksel/webGL açık. ZIP SHA `956dc69cef3c961b602079955d504025e6999f22a4c269469a1bb08f62d018a1` ve sahip erişimi doğrulandı. **TEST BEKLİYOR** · ortak sürüme, canlıya veya Play’e aktarılmadı.

- **QA · A06 dört Sancak BOT maçı, 800×360 · 12 Aralık TRT · performans ajanı.** `c928c230/ece3ef4…`, Linux Chromium yazılımsal Canvas 2D; sonuca giden 4/4 maç, her maçta tek sonuç ve misafir ana üs dönüşü, sıfır JS/çizim/tick hatası. Geri alınabilir gözlemcili HTML `2d957e5075a6be1c31de125a9f1f3036623399979f0d4a30cd64839b58072fc0`; 12.852 örnek, p95 çizim kancası aralığı 24,8–30,7 ms (cihaz FPS’i değil). Tarayıcı toplam PSS 729.250→1.034.120 KiB (+~298 MiB); sızıntı kanıtı değil, uzun ve eşit boşta bekleme deneyi açık. Sonuç SHA `cab85f7c45220964b2c5018e31c702e0b6894d12de29dd34b67a2c39f379499d`; özel ZIP SHA `2a53a0f96e4509931068667ed11c1543476a02dc23d72e1abf1ffc12771c6e2c`, boyut ve sahip erişimi doğrulandı. Fiziksel Android, WebGL, 740 ve 10 maç açık; oyun/yayın değiştirilmedi.

- **QA · A07 Buz Elementali, ayrı tam dokulu aday · 12 Aralık 03:27 TRT · A07/görsel QA.** `qa/phase28-independent-integration`, [5bf545c662c38883864ef6ac1c351a062a5001a0](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/5bf545c662c38883864ef6ac1c351a062a5001a0): `QA-ACCEPTANCE.md`, `build.py`, `draw.js`. `ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604` → `7e56c43e68cd26dbf6b3a924a22e7594099a706eff7a0eb56e4e50da44f803dd` yeniden üretildi ve bayt düzeyinde geri dönüş doğrulandı. Ayrı raporda 273/273 kontrollü mekanik adım, hazırlanmış elde 57,9 sn BOT zaferi ve 8,5/10 görsel puan kayıtlı; bağımsız yeniden oynatma değil. Raporun Drive ZIP’i bu erişimle doğrulanamadı. Buz dalgası çiziminin kapalı olduğu kaynak düzeyinde ayrıca doğrulandı; izole düzeltmenin gerçek maç görsel kabulü bekleniyor. **TEST BEKLİYOR** · ortak entegrasyon, fiziksel Android, WebGL ve canlı PvP kabulü yok.

- **QA · A05 Koçbaşı V7, A06 tabanında doğal Sefer 161 (12 Aralık TRT).** `c928c230/ece3ef4…`, 740×360 Chromium, mevcut rakip destesi, 73,26 sn tek mağlubiyet, 0 JS. Gerçek çizimde yürüyüş, pozitif normal vuruş ve aynı aktör/aynı özel hamlede hazırlık→sıçrama→isabet→toparlanma kaydedildi. Bu Koçbaşı ölmedi; ölüm/mezar ve tam görsel kabul açık. Özel kanıt ZIP SHA `e0fe8038257c7ecf8785c50dd04712a6ad428ab3d8e4be9548fc6991ef1832a8`, boyut ve yalnız sahip erişimi doğrulandı. Oyun/yayın değişmedi.

- **QA · A06 Doruk 1 mağlubiyet, 800×360 ve rehber sandığı ayrımı (12 Aralık TRT).** Exact `c928c230/ece3ef4…`, tek doğal giriş/kart, 43,35 sn mağlubiyet, 250→290 kredi, 0 Kule Mührü, Kat 1, tek sonuç ve iki tam soğuk açılışta aynı mühürlü kayıt. Sonuç ekranında +1 Sandık, normal zafer sandığı değil: kayıt `afguide-…`, ilk maç sonrası rehberin 297 ms sonra oluşturduğu hediyedir. İlk QA beklentisi bu iki kaynağı ayırmıyordu; sonradan exact kaynak, ekran ve zaman/kimlik kaydı ile iki kanal doğrulandı. Kontrollü tarayıcı; fiziksel, diğer kat ve doğal sandık süresi açık. Özel kanıt ZIP SHA `3135fb20333390a3c4a2fad3b7f6bf645c158db600096315983a96e548e752d3`, boyut ve yalnız sahip erişimi doğrulandı. A07 tam doku ayrı kurulumda maç başlamadı; yeni görsel kabul/ortak değişiklik yok.

- **QA · A06 Doruk 1 ve doğal Ateş Elementali (12 Aralık TRT).** Exact `c928c230` / `ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604`, 740×360 Chromium. Doruk 38,47 sn tek doğal portal zaferi, 9 kabul edilen kart, 0 JS, 250→494 kredi, +1 Kule Mührü, +1 açılmamış sandık, Kat 2. İki tam açılışta aynı sealed kayıt. Sandık ilk rehber tarafından açılmaya hazırlanmış; kaynak ve ekrandaki SANDIK AÇ ile doğrulandı. Olağan sandık süresi/son portal vuruşu/fiziksel cihaz kapsamı dışında.
- **QA · Ateş Elementali aynı oyuncu nesnesi, Sefer 23.** Aynı rakip A06 nesnesinde doğuş/yürüyüş, pozitif normal vuruş ve temas karesi 10, dalga/pozitif isabet ve kare 14, süreli yanma, ölüm pasifi hasarı ve doğru mezar çizimi eşleştirildi (39 olay). 46,57 sn tek doğal mağlubiyet, 0 JS; 740/tek rakip/tek yaşam, bütün takım-koridorlar veya piksel estetiği tam onayı değil. Kontrollü seçilen meşru aşama, kart/enerji/seed değişmedi. Her iki testin özel kanıt ZIP SHA `88dce7e553dcda1d5738cfb18db41a3eb28754974f20b3c4b4977b8f8af9df9d`, boyut ve yalnız sahip izinleri doğrulandı. Ürün/canlı/Play değişmedi.

- **Bağımsız yukarı akış · A07 Buz Elementali hafif QA raporu (12 Aralık 02:45 TRT).** [f354117](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/f354117ca12c049e68bac12fabd0d702a4b8180a), dal `qa/phase28-independent-integration`; yalnız `qa/v317-full-audit/integration-phase28/a07/QA-REDUCED-ASSET.md` eklendi. `ece3ef4…` A06 tabanı korunuyor; rapor edilen ayrı aday `7e56c43e68cd26dbf6b3a924a22e7594099a706eff7a0eb56e4e50da44f803dd`. Tam doku denemesi kaynak/bellek sınırında tamamlanmadı. Her iki hafif varyantta 713 görsel nötr PNG, 273/273 kontrollü mekanik adım ve hazırlanmış elle 60,1 sn BOT zaferi rapor edildi. Tam doku/Android/canlı açık. Özel ZIP raporda var; bu kontrolde baytları okunmadı. Entegrasyon, APK ve yayın değişmedi.

- **QA · A06 Hikâye Seferi 1, 740×360 zafer ve kalıcı tek ödül (12 Aralık TRT).** `c928c230` / `ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604` exact browser. Taze misafir, eğitim QA atlandı; gerçek Hikâye menüsü, doğal kart sürüklemeleri, terminal 37,76 sn / 9 kabul edilen hamle / tek portal zaferi, 0 hata. 250→532 kredi, +1 Hikâye Sayfası, kupa 0→0, Sefer 2 açıldı; tek global/Sefer/sayfa kaydı, kazanım ve yerel sağlaması iki tam Chromium yeniden açılışında aynı. Portal durum özeti var, isabetin aynı kare yasal temas kanıtı değil. Özel ZIP SHA `05c2f95d199b3aee8edcabd437b8989952d2d93e5328318b90b51a6d38c9e8e3`, boyut ve yalnız sahip erişimi doğrulandı. Fiziksel Android/canlı/tüm Sefer değil; ürün ve Play değişmedi.

- **QA · A06 gerçek Sancak BOT, 740×360 mağlubiyet ve iki açılış (12 Aralık TRT).** `c928c230` / `ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604`. Gerçek sol koridor sürüklemeleriyle 55 sn, 13 kabul edilen hamle, 50,03–90,03 doğal mağlubiyet, 0 hata. 250→290 kredi, kupa/madalya artışı yok; tek sonuç ve yerel kayıt sağlaması iki tam tarayıcı yeniden açılışında korundu. Sandık sonuç ekranında göründü; kalıcılığı bu araçla ayrı ölçülmedi. Diğer 800 zaferine ek ayrı kontrollü QA; 740 zafer/800 mağlubiyet ve tüm normal girişler açık. Özel kanıt ZIP SHA `9334524e99e66aec5686160629bcbc0e7962514421e1d24647eb75863f6cf76b`, boyut ve yalnız sahip erişimi doğrulandı. Ürün/canlı/Play değişmedi.

- **QA · A06 gerçek Sancak BOT ve kayıt kalıcılığı, 800×360 (12 Aralık TRT).** `c928c230` / `ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604`, tarayıcıya aynı dosya servis edildi. Misafir, eğitim/sıra atlama QA; `AFP36.start('flag')`, 90,03–45,31 doğal bayrak zaferi, 52 sn, 13 kabul edilen kart, 0 JS, tek sonuç. Kredi 250→510, +2 Sancak madalyası, kupa 0→0. Aynı tek maç/madalya kaydı ve özetler iki tam Chromium yeniden açılışında değişmedi; oyunun yerel kayıt sağlaması başlangıç, maç sonrası ve iki açılışta eşleşti. 1 kontrollü mod kanıtı; sıradan kullanıcı akışı, tüm sonuç/genişlikler, fiziksel Android, ağ veya tam yayın kabulü değil. Özel kanıt ZIP'i SHA `f9466925bc972ef7cd58dc870f10bdbe9b3b219ab36f68d7505ec37b90921ab8`, boyut ve yalnız sahip erişimi doğrulandı. Ürün/canlı/Play değişmedi.

- **QA · A06 imzasız AAB ve önceki pin gerçek Sancak sonucu (12 Aralık TRT).** Güncel bağımsız QA `c928c230` / `ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604`. Özel imzasız AAB 77.599.732 B / SHA-256 `73c8d2d20c7903c328891e005711684d91464ac15f1a3830e768f23c3ef8929e`, 105.330.887 B gömülü HTML birebir eş; gerçek Gradle lint+bundleRelease, bundletool, manifest, CRC ve imzasızlık doğrulandı. V316 / code 316, min24/target36; üretim sürüm kodu veya fiziksel kabul değil. Özel Drive SHA/boyut/sadece sahip erişimi doğrulandı. Önceki f320 AAB, ayrı test `c0805fe…`; değişmedi. Play'e hiçbir şey yüklenmedi.
- **QA · Önceki A05/f320 pininde gerçek Sancak.** Doğru `AFP36.start('flag')` yerel giriş, 800×360, 58 sn, 90,01–52,30 doğal zafer, tek maç/ödül kaydı, 250→510 kredi. Ölçülen kayıt özetleri iki gerçek Chromium kapanıp açılışında aynı. Gözlemci kayıt mührünü testten önce ve sonra doğrulayamadı; tam kalıcılık kabulü açık, bozuk/çift kayıt kanıtı değil. A06 kabulüne taşınmadı.

- **Bağımsız yukarı akış · A06 Ateş Elementali QA (12 Aralık 02:26 TRT).** [c928c23](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/c928c230d8da36520c1cd50c7677c6c2b7c1e8c7), `qa/phase28-independent-integration`. `qa/v317-full-audit/integration-phase28/a06/{QA-ACCEPTANCE.md,build.py,draw.js}`. Raporlanan kaynak `f32027e3647bfcc5d1e1d6d51dc80047743053ac542cc3c12a7b2820908850f9` → aday `ece3ef4fa0db99acdabedaf658628ec53b1607a53584c741fb023d27687ea604`. Teslim raporu 305/305 kontrollü mekanik adım, kontrollü başlangıç eliyle 58,5 sn gerçek BOT portal zaferi (9 hamle, tek A06), normal/özel/yanma/ölüm ve 0 JS/motor hatası bildiriyor. Özel Drive rezervi raporda metadata eşleşmiş; bu kontrolde ZIP baytları bağımsız doğrulanmadı. Verilen Realme QA APK’sı önceki f320 tabanında; yeni A06’yı içermez. Ortak dal, Android üretim, canlı ve Play değişmedi.

- **QA DÜZELTME · `99649a6` Sancak olarak sayılmaz.** `f32027e…` için bildirilen iki doğal yerel zafer gerçekten bitti, ancak QA `__AFP171Bridge.startGame('flag')` ile yalnız mod etiketini verdi; `flagScore:null` ve terminal `enemy_portals_destroyed`. Normal Sancak yerel yedeği `AFP36.start('flag')` üzerinden çalışır ve `af36Run.flags` başlatır. Önceki iki sonuç portal savaşı gözlemi; 90 puan Sancak, ödül veya yeniden açılış kabulü değil. QA açılışı gerçek yerel girişe düzeltildi; 103 MB kaynak için tarayıcı yanıt gövdesi yerine döngübaşı servis digest + tarayıcıda SHA başlığı doğrulanıyor. APK SHA/teslim ve yayın engelleri değişmedi; ürün kodu düzeltilmiş sayılmaz.

- **QA · Realme için ayrı çevrim dışı test APK’sı (12 Aralık TRT).** `ac2ac95` exact `f32027e3647bfcc5d1e1d6d51dc80047743053ac542cc3c12a7b2820908850f9` HTML 103.833.754 B; APK `cd94b08440c53a383e2570b0854b5c81504ba9c7cb3f35d8b06b878a92bd2c0a`, 78.504.594 B. `com.arenaforgepro.game.v316offline`, code 316, min24/target36, yeni çevrim dışı başlatıcı etiketi, tek debug imzası, `allowBackup=false`. APK CRC ve gömülü HTML hash eşleşti; AAPT izin çıktısında INTERNET yok. Özel Drive SHA/boyut/yalnız sahip doğrulandı, kullanıcıya teslim edildi. Gerçek cihaz kurulum, giriş/çökme/FPS hâlâ açık; internetsiz misafir testi, Google girişi/2v2/üretim AAB/Play değil. İlk test APK’sı ve oyun kaynakları değiştirilmedi.

- **QA · Yeni `ac2ac95` HTML’si, ilk iki Sancak maçı ve test APK’sı (12 Aralık TRT).** Özel arşiv/CRC ve geri dönüş kontrolüyle yeniden kurulan exact HTML `f32027e3647bfcc5d1e1d6d51dc80047743053ac542cc3c12a7b2820908850f9`, 103.833.754 B. Ayrı 740/800 yerel BOT maçları, orijinal rastgele deste ve gerçek sürükleme (QA eğitim/sıra atlama), tek zafer 35,03/34,32 sn, 0 JS, bot 5/4, oyuncu 9/8 kart. Her sonuç ekranında +200 kredi ve +100 TP; 90 puan hedefi ve kayıt yeniden açılışı bu koşuda doğrulanmadı. Yeni pinin eşleşen özel debug APK’sı (SDK 24–36, ayrı `com.arenaforgepro.game.v316test`, code 316, debug imza) `bbfdeb322f79e3f737867cfece577eacd9c75cacb0e95d0ceaf752c1c2e32736`, 78.504.630 B. APK ZIP CRC ve iç HTML byte/SHA doğrulandı; henüz kurulmadı. Başlatıcıda eski V311 yazısı kaldığından ve bu paket internet yetkisiyle çıkmış olabileceğinden kullanıcıya fiziksel çevrim dışı test için ayrı sürüm hazırlanıyor. Unsigned AAB, fiziksel kabul, gerçek 2v2 ve Play yayını yok.

- **QA · 800×360 donuk sahnede yazılım WebGL gerçek piksel kanıtı (12 Aralık TRT).** Önceki kesin `423eeed` / `5cd2aed5…` tabanı, gözlemci `781ba8b7ea6cac49b35ea31c818db389541be80c9f96ec5325f47dfff8d757cf`. Test yazılım GPU engelini sadece kontrollü modda kaldırdı. 10/10 koşul, 0 JS/GL hatası: WebGL yüzeyi 9.486 dolu alfa pikseli, ana Canvas 9.541 piksel farkı. Aynı geometriyle birleştirme kapalıyken WebGL yüzeyi 9.474 dolu piksel ama ana Canvas değişimi 0. Canvas rig, özel atlas ve eski sprite kontrolleri de görünür. PNG'ler gözle denetlendi. Canlı maç, kare hızı, donanım WebGL, Android ve yeni `ac2ac95/f32027e…` kabulü değil. M37 ayrı 740 efekt aday maçında iki doğal doğuş/hareket ve tek mağlubiyet, fakat hedef özel vuruş görülmedi; yama onayı yok. Ürün ve yayın değişmedi.

- **Bağımsız yukarı akış · A05 V7 + A04 (12 Aralık 02:02 TRT).** [ac2ac95](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/ac2ac95d0b7304560f4f467579c2e00749986d9f), dal `qa/phase28-independent-integration`. `qa/v317-full-audit/integration-phase28/a05/{QA-V7-A04.md,apply.py,build.py}` A04 girdi `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548` → raporlanan yeni QA `f32027e3647bfcc5d1e1d6d51dc80047743053ac542cc3c12a7b2820908850f9`. Teslim raporunda 465/465 mekanik adım eş ve kontrollü ilk elle doğal ayrık 40,2 sn BOT mağlubiyeti; A04 kalkanı bu tur yeniden test edilmedi. Özel Drive ZIP raporda kayıtlı, bu kontrolde ayrıca erişim/byte doğrulanmadı. Mevcut Dot maç kanıtı eski 5cd2 pinindedir; yeni pinin bağımsız doğrulaması açık. Ortak entegrasyon/canlı/Play değişmedi.
- **Bağımsız yukarı akış · A04 kaynak aktarımı (12 Aralık 01:54 TRT).** [5ec4131](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/5ec4131835beab95e60600d5ef70ddf3b71350e0), aynı dal, `.github/workflows/a05-a04-source-transfer.yml`; Actions 48893221070 success doğrulandı. Aktarım iş akışı, oyun yaması değil.
- **Bağımsız yukarı akış · A05 V7 seçim raporu (12 Aralık 01:50 TRT).** [6dbf7a2](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/6dbf7a2b2d4a6e67b3bbe8ab58f9ed28629636e5), aynı dal, `qa/v317-full-audit/integration-phase28/a05/QA-V7-SELECTION.md`; rapor, ayrı aday kabul koşulu, yayın değil.

- **QA · M37 · Arena 740×360 (12 Aralık TRT).** `423eeed` / `5cd2aed5…`, Chromium, hazırlanmış iki M37 kartlı misafir destesi, gerçek yerel BOT. İlk maç: 39,53 sn mağlubiyet, M37 çıkmadı. İkinci maç: 66,09 sn tek zafer, 0 JS, 2 kabul edilen M37 kartı, 2 aktör, hareket/mermi uçuşu/normal iniş görüldü; 8 normal mermi kaydının 7’sinde portal −833. Üç özel gerçek hedefe 9/29/11 HP hasar verdi. Özel bolt ve burst görevleri dağıtılsa da eski çizicileri 0 çağrı; ilk özel isabet karesinde hasar/mezar görüldü, ayrı zemin patlaması görünmüyor. Bu, tam görsel kabul, fiziksel Android, PvP veya stok 39/59 sayısına dahil değil. Özel QA ZIP'i Drive'da boyut/SHA/erişim doğrulandı. WebGL ilk çalışma test gözlemcisinin tanımsız değişkeninde durdu, ürün hatası/başarı değil. Oyuna değişiklik yapılmadı.

- **QA · M01 temas karesi önbelleği ve M55 bot karar kaydı (12 Aralık TRT).** Taban `423eeed`, HTML `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548`. İzole Canvas adayı `055b4c16df0cee299026caa522194b0a1974dd34d0532ec395b17fdfa96d6179`; pozitif yakın portal vuruşunda yalnız vuran Kılıçlı Asker'in önbelleği yenilenir. 1.281 çevrimdışı kontrol, kaynak tersine çevrilebilir. Birbirinden bağımsız 800×360 Sancak BOT maçlarında (aynı girdili A/B değil) stok 33 aynı-kare temasın 11’inde kılıç motor çizgisi gerisinde; adayda 5/5 taze temas, 0/5 geride, 1 pozitif temas aynı-kare çizimsiz. 11 menzilli aday kaydında 0 yanlış yenileme. Her iki maçta tek zafer, 0 JS. Gövde örtüşmesi aday karede sürüyor; kare süresi, rakip/diğer koridor, 740, WebGL ve gerçek kabul açık. Ayrı 740×360 ayarlı M55 destesindeki seçilebilir kart 37,79 sn’de 4/5, 39,14 sn’de 2/5 sıralandı; BOT diğer kartı seçti, M55 sahaya inmedi, özel yetenek kanıtı yok. QA kanıt ZIP'i özel Drive'da boyut/SHA/erişim doğrulandı. Ürün/canlı/Play değişmedi.

- **QA · Sefer221 ve 241; 18 tam stok BOT maçı (12 Aralık TRT).** `423eeed` / `5cd2aed5…`: 221 (800×360) 48,33 sn, 15 sürükleme, tek mağlubiyet; 241 (740×360) 61,13 sn, 19 sürükleme, tek zafer. İkisinde 0 JS. Kümülatif 39/59 minyon sahada, 37 normal hasar, 21 pozitif özel hasar, 38 çizim, 20 aynı tür/takım ve maçta dört kayıt, 0 tam görsel kabul. 241'de Orman Ruhu ilk kez sahaya çıktı. 221'de Kehribar Şövalye'nin (A04) özel hasarı ilk kez kaydedildi; özel kalkan pozu bu kayıttan doğrulanamaz. Ürün/canlı/Play değişmedi.

- **QA · Sefer161, portal isabeti ve M55 hedef testi (01:26 TRT).** Stok `423eeed` / `5cd2aed5…`, Sefer161 (740×360) 59,80 sn, 19 sürükleme, tek doğal mağlubiyet, 0 JS. 16 tam stok maçta 38/59 sahada, 36 normal hasar, 20 özel hasar, 37 çizim ve 20 aynı tür/takımda dört aynı maç kaydı; 0 tam görsel kabul. Yeni: Altın Muhafız ve Kırağı Dokuyucusu sahada; Gölge Avcısı özel isabet. Ayrı 800×360 yerel Sancak maçı: tek zafer, 0 JS, müttefik orta koridorda Kılıçlı Asker'in portal canını düşürdüğü 33 aynı-kare Canvas kaydı ve 12 menzilli karşı-örnek. Kılıç ucu 11/33 karede motor çizgisinin gerisinde (en çok 6,25 CSS px); bu çizgi portal dokusu sınırı değildir. Yakın aktör örtüşmesi karede görünüyor; çifte slot7 olayına rastlanmadı, V3.1 ve WebGL kabulü açık. M55 ayrı QA açılış destesindeydi ancak BOT kartı oynamadı; maç tek zaferle bitti, özel etki gözlenmedi. Ürün/canlı/Play değişmedi.

- **QA · Sefer201 / stok BOT kapsamı 36/59.** `423eeed` / `5cd2aed5…` 800×360, tek doğal zafer, 0 JS. Kırık Kuklacı sahaya çıktı; ölçülen gerçek çekiş/yeni zamanlayıcı yok; M53/M54/M58 aynı-nesne kabulü yok. 15 stok maçta 36 tür sahada, 34 normal hasar, 19 pozitif özel hasar, 35 çizim; 19 aynı maçta dört kayıt, 0 tam görsel kabul. Ürün değişmedi.

- **QA · Stok BOT kapsamı 34/59; ilk gerçek doğuş izlemesi.** Aynı `423eeed` / `5cd2aed5…` üzerinde 14 tam stok BOT sonucu (sekiz önceki, üç portal hizası, 800 orta doğuş, 740 M55 Sancak, 740 Sefer21); 14 doğal zafer, 0 JS. Kümülatif 34 sahada, 32 normal hasar, 19 pozitif özel hasar, 33 çizim, 19 aynı maçta dört kayıt; 0 tam görsel kabul. Modern Sancak doğuş 800 orta 42,07 sn: 30 fiziksel doğuşun 30'unda istenen koridor uydu, 0 portal arkası, 29 aktörde 12 ayrı çizim çağrısı, 2 rakip orta portal ağzı. Bu çağrı sayımı açılış animasyonu/ekran görünürlüğü kabulü değil. M55 stok Sancak 47,35 sn ve Sefer21 34,90 sn bitti; hedef M55/M53/M58 sahaya çıkmadı, özel etki onayı yok. Oyun/canlı/Play değişmedi.

- **QA · Portal V3.1 kontrollü Canvas A/B: görsel kabul yok.** `fca8c16d18c7f00415ea2fc219837cb11a7a1d851582aa931d4672ce3b4fcfe8`: 740/800 × iki takım × üç koridor, aynı slot7 tanığı ile 12 sabit dünya konumu ve HP; yerel Canvas çiziminde fark 6,95–7,00 px dikey, 0 yatay, 0 JS. A/B aynı sabit giriş: 800 dost alt ve 740 rakip üst örneklerinde siluetler hâlâ birbirini ve efektleri örtüyor; sayısal açılma görsel kabul değil. Gerçek saldırı/ayak/legacy-WebGL bağımsız açık; aday birleştirilmedi. Ana/canlı/Play yok.

- **QA · Portal V2/V3.1: ortak 7. yuva ayrı kabul kapısı.** V2 `2b50ca4d13db0ce22b1168fef132d67f346f10919016ea98044a5deb69191df3`: doğal 740/800 iki zafer, 0 JS; dost aynı-kare <3 px çift ölçümleri 5629→327 ve 7436→285. 800 alt doğal 9 aktörde Dövüş Ustası id15 ile Alize id19, ikisi slot7, aynı gerçek X .9354 ve çizimde aynı noktada. Slot dağıtıcı dolu 7'yi tekrar verebiliyor; V2 buna engel değil. V3.1 `fca8c16d18c7f00415ea2fc219837cb11a7a1d851582aa931d4672ce3b4fcfe8`: yalnız çizimde ikinci sıra 7 px kadar kademeli dikey ayrım; 192 kontrollü doğrulama ajan ve root. Doğal 740/800 iki zafer, 0 JS, fakat aynı slot 7 örtüşme tanığı 0/0: gerçek düzeltme kabulü verilmedi. 77 px yürüyüş şüphesi sürükleme önizleme gölgesiydi; dışlanınca bu iki koşuda gözlenen en büyük yürüyüş çizim farkı 7,84 px. Ayak/portal temas, WebGL/eski çizici ve M01 tam onay açık; yayına alınmadı.

- **QA · Portal önü çizim sıkışması / görsel aday V1 kısmi.** Stok `423eeed`/`5cd2aed5…` doğal 740: farklı Alize/Kılıçlı, slot 5/7, ham dikey −32,4/−43,2 → sınırlayıcı sonrası −7,983/−7,986 px, özel poz ofseti 0. Aday `a404e9d982b81626fd7d4e0b939c0ac630525528f4c3333cda5bc1d8c38daef1`, slot 3–7 yalnız çizimde geriye açılıyor, Y ve dünya konumu değişmiyor. İki doğal tek zafer, 0 JS. Aynı çizim karelerinde dost ayak-merkezi <3 px çift örnekleri: 740 üst 6.597→57; 800 alt 1.705→531. Tekil minyon çifti değil, kare-çift sayımı. 800 rakip üst slot 0/1: 1.697→1.697, 0,051 px ölçülen çift; V1 bunu kapsamıyor. Görsel örneklerde kalabalık tamamen ayrışmadı. Birebir stok maç veya yayın onayı değil, ana/ortak/canlı/Play değişmedi.

- **QA · M01 Yan Yana doğal Sancak dış koridorlar.** Özel atlas `1609f93a11ede7b0c352ddc7aacc094b191def1282ab775ecc346af9a9ceb78d`. 740 üst: 38,70 sn zafer, 7 pozitif özel isabet, 42 öncü temas çizimi. 800 alt: 39,79 sn zafer, 9 pozitif özel isabet, 48 öncü ve 5 ikinci asker temas çizimi. Gerçek stok BOT, tek sonuç/maç, 0 JS; oyuncu kartları hedef koridora sürüklendi, rakip doğal. İki gerçek savaş karesi görüldü fakat yaklaşık poz; rakip M01 dış koridorlarda sahaya çıkmadı, tam görsel onay yok. Ana/canlı/Play değişmedi.

- **QA · M01 Yan Yana doğal Sancak 740: iki takımda tetiklendi.** Özel atlas adayı `1609f93a11ede7b0c352ddc7aacc094b191def1282ab775ecc346af9a9ceb78d`, 58,00 sn tek zafer, 0 JS. Orta koridorda dost 7, rakip 4 pozitif özel hasar kaydı; özel atlas temas pozu 42 dost ve 24 rakip çizim çağrısı. 740 iki takım ve 800 dost taraf için gerçek maçtan dokuz örnek karelik GIF (kesintisiz video veya birebir hasar karesi değil), özel Drive sahip erişimi ve SHA-256 `3d44806f3f25fd44a1eb1f35f91a5c65004eea93d9e0e0cb476317dce439c07e` doğrulandı. Kalabalık örneklerde siluet ayrışması kesin kabul değil. Dış koridorlar, 800 diğer takım ve görsel onay açık; yayın yok.

- **QA · M01 Yan Yana doğal Sancak 800: gerçek isabet ve yeni atlas çalıştı.** Yerel stok BOT, aynı orta koridora gerçek kart sürükleme. Yeni çizim QA adayı `1609f93a11ede7b0c352ddc7aacc094b191def1282ab775ecc346af9a9ceb78d`: 43,78 sn tek zafer, 0 JS, dost M01 bir pozitif özel hasar; atlas `drawImage` hazırlık/ilerleme/temas/toparlanma 15/12/6/11. Stok `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548`: 36,93 sn tek zafer, 0 JS, dost M01 altı pozitif özel hasar. Aynı rastgele maç değil: hasar sayısı A/B mekanik farkının kanıtı değil. Gerçek ekranlar incelendi; kalabalık ve çizim-örnekleme farkı nedeniyle kılıç/gövde örtüşmesi, kesin kare eşzamanlılığı ve iki takım/üç koridor kabulü açık. Oyun kodu, canlı ve Play değişmedi.

- **QA · M01 Kılıçlı Asker / Sancak 740 ilk doğal aday.** `1609f93a11ede7b0c352ddc7aacc094b191def1282ab775ecc346af9a9ceb78d`, yeni çizim yerel bayrakla, doğal stok rakip, 37,78 sn tek zafer, 0 JS. Rakip asker üstte, dost iki asker altta; rakip 3 normal pozitif isabet, dost normal isabet kaydı yok. Yan Yana özel hasarı ve özel atlas çizimi 0; özel poz örneği yok. Kaynakta yakın, müsait ve aynı hedefe erişen dost gereklidir; bu maç koşulu sınamadı. Üç koridor ve görsel kabul açık; ürün kodu, ana dal, Play veya canlıya alınmadı.

- **QA · Sefer 71/41/231 stok BOT sonuçları, 27/59 saha kapsamı.** Aynı `423eeed` / `5cd2aed5…`; yerel misafir profili QA için hedef aşamaya alındı, başlangıçta etkin aşama doğrulandı. Sefer 71/800: 43,36 sn (+422 kredi); Sefer 41/740: 48,45 sn (+362); Sefer 231/800: 50,01 sn (+742). Üç stok deste, üç tek zafer, 0 JS; gerçek sonuç kareleri incelendi. Sekiz stok maç toplamı 27 sahada, 25 pozitif normal hasar, 16 pozitif özel hasar, 25 çizim kaydı, 16 aynı maçta dört kayıt. Önceki beş maça göre ilk kez: Buz Elementali, Buz Şövalyesi, Elit Kadın Savaşçı ve Kapı Ustası. Kontrollü seçilmiş BOT sayılmadı. Minyon bazında tam görsel kabul 0/59; yayın yok.

- **QA · Sefer 11 / stok BOT saha kapsamı 23/59.** Aynı `423eeed` ve exact `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548`, 740×360. Yerel yeni misafir profili QA için aşama 11'i açtı, aktif 11 başlangıçta okundu; rakip destesi stok, 15 sürükleme denemesi, 42,96 sn tek gerçek zafer, 0 sayfa hatası, ödül ekranı +302 kredi/+1 Hikâye Sayfası/+1 sandık/+2 kahraman parçası. Beş stok maç toplamı: 23 farklı minyon sahada, 21 normal ve 13 özel pozitif hasar, 19 çizim kaydı, 11 aynı maçta dört kayıt. Mantar Davulcusu, Ork Savaşçı, Alev Bekçisi ve Buz Zurnacısı stok kapsamındaki dört yeni tür. Tam görsel kabul 0/59; maç özeti yama, fiziksel test veya yayın onayı değildir.

- **QA · Seçilmiş BOT kadrosu / iki ek Sancak maçı.** [423eeed](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/423eeed66374bd4ae21890f775f8c70ae01b3979) tabanında yalnız yalıtılmış test rakip destesi seçildi; iki maç gerçek oyun motorunda tek sonuca ulaştı, 0 JS hatası. 740×360: 41,57 sn mağlubiyet, aday `80eac6c8156e83777f66468dab9bd7741d8ceabb3404c64a44953cf949cb0090`, Gölge Suikastçı ve Arbaletçi sahaya çıktı. 800×360: 38,12 sn zafer, aday `75d9653d1d2552f87a1156fe726c68b974d47b1f2107c86bb6e7ca1938680866`, altı hedef nadir karttan Ruh Çağırıcı sahaya çıktı. Bu üç hedefte pozitif özel saldırı hasarı kaydı yok; destek/çağırma ayrı doğrulanmadı. Stok kapsam sayacına ve görsel kabule yazılmadı; oyun kodu, ortak dal, canlı ve Play değişmedi.

- **QA · 59 BOT kapsamı, stok 4 maç + seçilmiş kadro 1 maç.** Exact [423eeed](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/423eeed66374bd4ae21890f775f8c70ae01b3979) HTML `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548`: Arena 800=61,4 sn; Sefer 740/800=42,8/35,7 sn; Sancak 800=49,0 sn; dört tek doğal zafer, 0 sayfa hatası. Eğitim/kuşak başlangıç UI atlama test kapsamı; stok deste/enerji/hasar/sonuç değişmedi. 59 kanonik kimlikle birleştirilmiş: 19 sahada, 17 pozitif normal hasar, 12 pozitif özel hasar, 17 çizim yolu kaydı, 10 aynı maçta dört kayıt, 0 tam görsel kabul. Çizim sayımı eski koşularda atlas dönüşlerini eksik sayabilir. Ayrı seçilmiş 12'li BOT kadrosu `35bcacf995de3370c57624d3c31564bcb0246568ec2a31950c4b5cefc9f51eec`: yalıtılmış Sancak 800, 44,5 sn, tek gerçek zafer; 7 seçilmiş rakip tür sahada, 4 pozitif özel hasar, beş hedef efsanevi sahaya çıkmadı; stok 19'a eklenmedi. Tam minyon veya yayın onayı değil. Sefer kaynak erişimi 43/59, başlangıçla birleşince 46/59, yalnız erişim; kalan 13 için stok adil BOT veya kazanılmış deste. Özel kanıt ZIP 4.205.521 B, SHA-256 `7ca8c19ad7daaf38b709997c09683fd14a3b6e1cf0328859aecea8e3d4c5743a`, sahip erişimi doğrulandı. Oyun kodu, ortak dal, canlı ve Play değişmedi.

- **QA · 59 minyon BOT maç takibi / ilk 800×360 Arena.** Kaynak [423eeed](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/423eeed66374bd4ae21890f775f8c70ae01b3979), exact `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548`. 61,4 saniye, 14 kart sürükleme denemesi, yerel stock BOT, doğal tek zafer; ekran ve sonuç eşleşti, 0 JS hatası. Yalnız eğitim/online kuyruk QA'da atlandı; deste, enerji, can, hasar ve sonuç zorlanmadı. 10 dost tür sahada kaydedildi, 6 tipte pozitif normal hasar, 5 tipte pozitif özel hasar. Normal + özel hasar ve iskelet çizim yolu birlikte kaydedilen dört: Kılıçlı Asker, Orman Okçusu, Dövüş Ustası, İskelet Savaşçı. Donuk Mızrakçı iki hasarı verdi ama mevcut gözlemci özel atlas çizim yolunu saymadı. Düşman tip kapsaması ve ayrı destek etkileri bu ölçümden çıkarılamaz. Ekranlar toplu; minyon bazında tam görsel kabul yok. Özel Drive kanıtı 870.369 B, SHA-256 `72599622e42c5a5e1838ef646248fee43ef8176497e5030e8f4879c7e04d22df`, sahip erişimi doğrulandı. Ürün kodu, ortak dal, canlı ve Play değişmedi.

- **QA · Sefer 800×360 doğal mağlubiyet sonrası Tekrar Dene.** `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` → hızlı sunum `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`. Doğal Aşama 1 mağlubiyeti 44 sn, tek gerçek kart, 0 büyü; kredi 300→340, kupa ve jeton değişmedi, tek geçmiş ve ödül kaydı. Tek gerçek **Tekrar Dene** +203,1 ms: eski pencere kapandı, aynı aşama başladı; 3 sn gözlemde önceki +40 ya da kayıp kaydı tekrarlanmadı, 0 hata. İkinci maç bitirilmedi; cihaz ve soğuk açılış bu senaryoda kapsam dışı. 578.384 B özel ve sahibiyle sınırlı kanıt ZIP’i doğrulandı, SHA-256 `3c43343da47d0ff50a9e52cf9e70e3f0facb490fa4b450597f7fc9458cf1c6fd`. Kaynak değişmedi.

- **QA · Sancak 800×360 doğal yerel BOT mağlubiyeti.** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`; 56 sn, 2 normal kart. 1014→1054 kredi, 4→5 maç, kupa/madalya değişmedi; tek kayıp kaydı ve 0 jeton. Normal çıkış ve değişmeden taşınan yerel kayıtla iki ayrı Chromium sürecinde aynı değerler, 0 hata. Terminal görseli sayaç +39 iken çekildi, yerleşmiş +40 görseli değil. Özel Drive kanıtı 251.806 B, SHA-256 `93195d959a26af1d5f68e0bc7a9c58c3a912c09d4008a0776e1fcf1b4d80520a` sahip erişiminde doğrulandı.
- **QA · Yankı 740×360 aşama 2 / iki soğuk açılış.** Aynı exact `80796…`; gerçek eski yerel zafer kaydıyla ilk kurulum, aynı ayrık disk profiline iki ayrı Chromium açılışı. Aşama 2, 2 öz, 764 kredi, 1 zafer ve aynı ödül kaydı korunuyor; kendiliğinden maç başlamadı. Elle Savaşa Başla ile aşama 2, dalga 1/4, tek başlangıç, yinelenen ödül yok, 0 hata. Eski sonuç ekranındaki Devam tıklaması bu test kapsamında değil. Özel Drive kanıtı 1.248.048 B, SHA-256 `f5da42f42835786890523280ad143cce23b1cc46fdfab5d2cd46da85ba7f8130` sahip erişiminde doğrulandı. İki iş yalnız tarayıcı QA; Android ya da çevrim içi kabul değil, oyun kaynağı değişmedi.

- **QA · Kupa Yolu 800×360 doğal Arena BOT** (2026-12-11, ödül doğrulaması): `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` → hızlı sunum adayı `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`. 43 saniye ve 10 kabul edilen kart; kupa 90→115, tek +25. Sayaç 0 iken tek gerçek Devam (+124,4 ms) Kupa Yolu’nu açtı, yeni maç başlamadı. [25,100] ödül kayıtları iki ayrı soğuk açılışta değişmedi, ikinci ödeme yok. Gerçek 800×360 ekran: 100 kupa, Gölge Avcı +3 Parça, ALINDI; 0 ekran kodu hatası. Kanıt PNG SHA-256 `11913b4e4d3ea11f059335dc9c5fa26962c1bc1074add54208b477e6e9a27515`; özel doğrulama, fiziksel Android veya yayın kabulü değil. Oyun kaynağı bu kayıtta değişmedi; kamuya paket veya profil eklenmedi.

### M-listesi yeniden açıldı · 11 Aralık 2026

- **QA · M01 Yan Yana yeni görsel geçişi.** A04 korundu: [423eeed](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/423eeed66374bd4ae21890f775f8c70ae01b3979), exact `5cd2aed5e2f61e9581e0a466f4a46b8a5c05980f63bc1a6802dd7b57adade548`. Sekiz pozun terslenebilir portu `1a88495a27d3fcaea1438fa69f25b6269c2c1f2419707033e1dffcece3ce4b27`; ayrı Canvas özel poz adayı `1609f93a11ede7b0c352ddc7aacc094b191def1282ab775ecc346af9a9ceb78d` varsayılan kapalı. Aynı yeni karakterle hazırlık, yaklaşma, gerçek isabet ve toparlanma; şüpheli/kanıtsız Canvas hücumunda güvenli nötr poz. Gerçek hasar geri dönüşü yalnız görsel kayıt olarak tutulur; ilk ve gecikmeli vuruşu, mevcut çağrı sayısı, zamanlaması, hasarı, efekt ve mezar taşını değiştirmez. 6×100 kontrollü motor adımı, iki boyut üç koridor, iki takımın dört stok askeri: konum, can, hedef, özel durum ve isabet izi eşit, 0 JS hatası; pozitif lead/mate temas ve temassız toparlanma görüldü. İki GIF 19’ar gerçek Canvas karesi ve iki örnek görsel. Aktif kare başına tüm modellerin sürekli yeni çizilmesi doğrulanmadı, doğal karşılıklı maç ve gerçek çakışma kabul kapısı açık. Sahip erişimli özel ZIP SHA-256 `097319daba40f5750ee13e2308b77fb8219064a5862ead10d58b1510fe1f6c9c`. Kamuya varlık yok, ortak/ana dal/canlı/Play’e alınmadı.

- **QA · M01 Kılıçlı Asker yeni çizim; entegrasyon kapısı açık.** `af37_kilicli_asker`, A01 Gece Yırtıcısı değil. A04 içeren [297981a](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/297981a808c16c7ad21f376ff3c2fb40c37956d9) doğrulanmış HTML `d4251dfbb2488ad49eb23b9c1b732b0e199542634de0db76101edb3459063cca` → yalnız özel, varsayılan kapalı M01 Canvas denemesi `0a2773eeb060fb22bec3233a707dcfecb2d148f2a4b04568620c8c6dc2a7b194`. Sekiz özgün poz: duruş, üç yürüyüş, hazırlık/isabet/toparlanma, hasar. 740/800×360 iki takım orta koridorda 4×115 motor adımı, hasar/can/konum/süre/isabet izi eşit, her koşulda yeni hareket kareleri 1–7 çizildi. Duruş 12/12: iki takım, üç koridor, iki ölçü. R1: atlas asenkron yüklenmeden ilk tarafın koşusuna girildi; yalnız QA beklemesi düzeltildi, oyun adayı değişmedi. İki gerçek Canvas savaş karesi gözle incelendi; tam maç, karşılıklı M01 örtüşmesi, WebGL/cihaz ve özel poz görsel sürekliliği açık. Eski özel/ölüm/efekt ve diğer minyonlar korunuyor. Özel sahip ZIP'i 7.098.489 B, SHA-256 `03d4d5bde1cd3d63d4ffb0bc7972f0e675a8aa6fb510840c35f3e91314990627`. Kamuya kaynak/görsel yok, ortak dala/Play'e eklenmedi.

- **QA · M01 800×360 otorite kontrolü, karşılaştırma koşulları eşleşmedi.** `80796…`, iki yalıtılmış yerel istemci, 116 karşılıklı alt koridor karesi, 323/323 ortak anlık görüntü, 0 hata. En ağır örtüşmede iki çizilmiş poz yaklaşık 244 ms eskiydi; bir askerin dünya konumu da değişti. Bu nedenle 740’taki aynı-konum/taze-poz ölçümünün 800 eşleniği değil. Doğrudan ölçüm: özel pozdayken normal temasın dizi mesafesi çıkarılmadı, normal poza dönünce .185182 işlendi; bu kareye eski özel poz çizilmişti. 48 ms yenileme denemesi eşiği, üst yaş sınırı değil; 7 ms/4 başarılı çizim bütçesi veya başarısız üretim eski kareyi tutabilir. Bu koşuda hangisinin olduğu ve taze çizimin silueti iyileştirip iyileştirmediği bilinmiyor. 740’ta taze pozla da örtüşme vardı; önbellek tek açıklama değil. Oyun kodu değişmedi.
- **QA · G03 solo Kolosus 740×360.** `80796…` ile 24 sn doğal zafer, 6 yerleştirme, merkez koridorda gerçek M01, 353 hasar ve 0 hata. 988 gerçek saldırı atlası çizim grubu kaydedildi; ancak aynı karede canlı hedef kilidiyle boss ve M01’in görünür piksellerinin örtüştüğü uygun örnek yok. Çizim sırası kabulü **gözlenmedi**; bu solo aşama testi, 2v2 veya cihaz doğrulaması değil.

- **QA · M01 yatay poz geçişi** (2026-12-11): `80796…` ile iki yerel istemci, 740×360 otorite Canvas / 800×360 takipçi. Gerçek alt koridor yerleştirmeleri; 135 çiftli kare, 69/69 ortak ağ görüntüsü, 0 hata. Aynı iki asker, hedef, çizim sırası, dünya konumu, ayak dayanağı ve çizim dönüşümü; kullanılan poz güncel. Baş aralığı 12,95→5,07 px (geometrik sınır 10,78). Yatay ayrım −12,16 px; pozun yatay kök ötelenmesinden −11,16 px, bunun yalnız −0,52 px’i normal saldırı anahtarından. Esas gevşeme, ikinci asker normal temas pozundan çıkıp özel poza geçtiğinde. Yalnız yatay kök farkını varsayımsal çıkarmak 9,03 px verir, sınır altında. Pasif ölçüm; kesin görsel kabul, tam maç veya rakip 800 görüntü eşitliği değil. Aday oyun kodu değişmedi. Temizlenmiş ölçüm SHA-256 `024844f084b856f6e7578ed88cdb250b8f072da7921041069bf6d9d460f3c63d`.

- **M01 iki yerel istemcide baş örtüşmesi yeniden oluştu — QA:** Exact `80796b2f…`, 740/800, aynı kazanılmış soyun iki kayıt kopyası, ayrı yerel misafir kimlikleri, normal kart sürükleme, bot yok. 740 otorite Canvas alt koridor: iki taraftan M01 ikilileri aynı karede 97 kez çizildi. En yakın rakip baş merkezleri 5,047 px, yarıçap toplamı 10,775 px. Rakip dizisi hem ayrık hem örtüşen karede aynı 2→3 çizim sırasında; ayak konumları ayrı. Dost örtüşme 5,253 px. Tüm ortak anlık görüntüler 178/178 eşleşti (yalnız çakışma anları için ayrı sayı değil), 0 hata. 800 takipçide yerel grup bilgisi ayrı sınır; tam maç veya görsel kabul değil. İlk karşılaşma ekranları ve ölçüm özel ZIP `f44ef2f0d131f7d3bccf5ec34e20e04bf8fbc4f2dc7101edcd6b6c66ec527e18`, 1.110.247 B; ekranlar azami örtüşme anı değil.

- **Minyon numarası düzeltmesi:** Önceki “M19 Sefer taşması” notu bu testteki çalışma etiketiydi. Kaydedilen gerçek saldıran kart `af37_muhendis_nisanci`, 40,95 ham/41 görünen Zırh Delen Mermi, [kanonik listede M34](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/experiment/v310-m01-kilicli/replica/59-MINYON-ANIMASYON-LISTESI.md). Kanonik M19 Buz Muhafızı/Buz Siperi bu testten etkilenmez. Donuk Mızrakçı A11 alınan hasar tepkisi ayrı; kanonik M38 Delen Buz Mızrağı özel yeteneği bu kabul kapsamına girmez. Eski kayıtlar korundu.

- **ARENA-740-KUPA-YOLU-100 — doğal yerel QA:** Hızlı ödül `297901b…`, 740×360, 49 sn, 12 gerçek kart ve zafer; 90→115 kupa. 100 kupa ödülü doğal maç sonuç çağrısında bellekte ve diskte bir kez: iki makbuz listesi [25]→[25,100]. Tek güvenilir DEVAM tıklaması +399,9 ms, sayaç +25; Kupa Yolu açıldı, yeni maç başlamadı. İki soğuk Chromium açılışında aynı 115 kupa/2955 kredi ve her listede tek 100; 0 hata. Blok anı/erken sayaç kesme vakası değil. Özel Drive ekran+özet ZIP `55deff5344c5a03865c6469d09df3905c12ec1f5a24634104653891387ffdfb1`, 292.494 B, CRC/uzak hash/erişim doğrulandı.

- **M19 gerçek Sefer taşması — aday kabul edilmedi:** Exact stock `80796b2f…`, 800×360 Sefer 1; rakip M19 meşru ilk özel atışta 47,56→6,56 (41 hasar), hedef konumu değişmedi, özgün çizim komşu koridor merkezini 4 kez aştı. Pilot `a4a1ea5b…` aynı kazanılmış konuk profili ve yasal rakip destesiyle açıldı, fakat M19 başka sırada ve ilk özel atış gerçekleşmedi. 216 kontrollü senaryodaki 636→0 çizim taşması gerçek maç kabulü sayılamaz. Oyuna yama alınmadı.

- **A11-740-DOGAL-TEMAS-PIKSEL — QA:** `80796b2f…`, 740×360 doğal yerel Yankı zaferi (173 sn, 44 kart, 5 A11 sürükleme); 38 ölümcül olmayan can kaybı içinde altı isabette F0–F7 tam sırayla; 0 hata. Alt koridorda iki ayrı 22 hasarda 73→51 ve 48→26, her darbenin kendi F0/F7 karesi canlı Canvas'tan aynı ölçekle alındı. Dört PNG isabet/kare sırası ve SHA ile bağlandı. Gözle dört karede A11 tam görünür, −22 okunaklı; poz farkı hafif. Genel çizim/fiziksel Android onayı değil; oyun değişmedi. Özel Drive 461.024 B, CRC ve SHA-256 `a51a91e0dc5f6d75f140ca28ed44f7c1f803249311057043a63285d51960766c` doğrulandı.

- **A11 DONUK MIZRAKÇI — gerçek yerel 800×360 kare kapsamı, QA:** Stock `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, doğal Yankı 83 sn mağlubiyet, 21 kart, iki meşru A11 kart sürükleme, 16 can kaybı örneği, hata yok. Aynı üst koridor dost minyon 73→51 ve 48→26 iki ayrı gerçek 22 hasarında özgün Canvas çizici F0→F7 sırasının tamamını döndürdü. Poz/hasar/oyun saati zorlanmadı. Ayrı örnekte saldırı önceliği korunuyor. Vuruş anı yakın plan estetiği, 740 ve fiziksel Android henüz kabul değil. Özel Drive paketi 228.428 B ve SHA-256 `96a9a60e33510a85cc9987a4108881df88e9871e877c21613c57487505a19489`, özet ve maç sonucu ekranı; Drive boyut/hash/yalnız sahip doğrulandı.

- **HIZLI ÖDÜL ÖZEL GELİŞTİRME YEDEĞİ:** Bağımsız taban `b8e7c150ffca374e587d1fd81efe9ab33014998b`, kaynak `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Yalnız sonuç ekranı zamanlamasıyla oynanabilir HTML `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`, bayt eşit geri alma doğrulandı. Tek index.html ZIP 63.472.576 bayt, CRC/iç SHA-256 eşleşti; ZIP SHA-256 `611ca1dfe38f1c2121d59f2c96faa4f0383efb298da7102174947577509091b6`. Drive'daki üç parça <30 MB, her birinin boyut/hash ve sahibi dışında erişim olmadığı ayrı doğrulandı; bağlantılar sadece özel indekste. APK/AAB, ortak dal değişikliği veya Play yayını değil.

- **ORTA KORİDOR KONTROLLÜ REGRESYON:** Exact `80796b2f…`, `e815784` yedi hunk ters alınarak sentetik RED: 36 eşli denemede animasyon fazına bağlı fark; değişmemiş exact GREEN: 72/72 faz durumunda uygun karşı yan ve saldırı izni, menzil ve diğer koridor kontrolleri korundu. Gerçek hasar/maç testi değil. `63f44aa` istikrarlı M01 tercihi güncel kaynakta bir etkin çağrı üzerinden var (eski tarifte iki); eski tarif yeniden uygulanmayacak. Alt koridor 88/89 can farkı ve görsel kabul açık.

- **KARANLIK-800-MODA-DON-HIZLI — QA, oyun yaması değil:** Yalnız yerel Chromium, 800×360, hızlı ödül adayı `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`. Doğal Karanlık Geçit yenilgisi (47 sn / 11 kart). Düğme merkezi +111,9 ms'de tıklanabilir, tek güvenilir kullanıcı-tipi MODA DÖN tıklaması +228,7 ms, sayaç −10. Aynı moda döndü, yeni maç başlamadı. −10 kupa/+50 kredi/0 mühür, bir kayıp makbuzu; normal yeniden girişte değerler aynı, 0 çalışma zamanı hatası. Özel Drive ZIP SHA-256 `36f0f5f5efb2bc0f4dc23dd07d25f364536922cff9f0a7a35ee5b7ac9c54c5d9` (248.640 B), uzaktan hash ve sahibi dışında erişim olmadığı doğrulandı. Telefon, canlı, üretim ve ortak adayda entegrasyon değil.

- **ORTA KORİDOR / A11 KAYNAK DOĞRULAMASI:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`: [e815784](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/e815784246e2691dadc0520e9e996b8ac2658f03) dost engel ve uygun saldırı konumu için yedi değişikliğin tümü; [b401669](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b4016690dae33b37fd74a1bfefff44542469c349) Donuk Mızrakçı sekiz hasar karesi etkin, saldırı önceliği korunuyor. Yeniden uygulanmayacak; bu iki kaynak denetimi görsel kabul veya yeni doğal maç kanıtı değil.

- **M04 / M16 KAYNAK DOĞRULAMASI — tekrar uygulanmayacak:** `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` içinde [M04 `b1f8931`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b1f89310b7af1faf5c9c6c7f0c473c5936b97797) rüzgâr hazırlığından çıkışta önde, aynı koridorda ve engelsiz hedefi yeniden kontrol ediyor; gerekirse öne yeniden hedefliyor veya sıçramayı iptal ediyor. [M16 `7f1b879`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/7f1b8794eb39e22d7b9c104b39245d800b9fe152) Son Kemik temas çizimini yalnız aynı efekt nesnesine bağlı pozitif hasar makbuzuyla açıyor; mezar taşı davranışı değişmiyor. İki yama birleştirme kuyruğundan çıkarıldı; doğal tam maç, görsel kabul ve fiziksel Android bu denetimde yapılmadı.

- **ODUL-ERKEN-DEVAM-800-GERCEK — QA, oyun yaması değil:** Hızlı aday `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`, 800×360 Chromium. Doğal yerel Gizli Bölge aşama 1 zaferi (46 sn / 12 kart). Düğmenin merkezi +106,1 ms'de tıklanabilir; tek gerçek DEVAM tıklaması +189,8 ms, ekranda +30 görünüyordu. Aynı Gizli Bölge paneline döndü; yeni maç açılmadı. Bir kez +32 kupa/+125 kredi/+1 mühür; normal yeniden girişte aynı, sıfır hata. Sahibe özel rota PNG + özet JSON ZIP 280.030 B SHA-256 `f7eae6eeed49fe8a5c3fbd42719179a972147687ffc047a6a8cdba2d1876fc6c`. Telefon, canlı veya bütün oyun kabulü değil.

- **ENTEGRASYON-KAYNAK-KONTROLÜ — 11 Aralık:** Doğrulanmış `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` içinde M03, M06 (yerel Canvas), M07, M10, M18 ve M20 yama davranışlarının kaynak karşılığı mevcut; yeniden uygulanmayacak. Yeni görsel kabul sayılmaz. M01 yürüyüş denemesi `178bf0b5` farklı tabana bağlı ve gövde örtüşmesini çözmüyor; aday dışında kaldı.
Önceki M adayları ve testler saklanıyor. Yukarıdaki eski **ENTEGRASYONA HAZIR** satırları eski test durumudur; bu yeni kök neden turunun onayı değildir. M adayları yeni kontrol bitmeden ortak oyuna alınmaz. M21 önceki tur izole arşivde; yeni sıra M01–M06.

- **ODUL-ERKEN-DEVAM-740-GERCEK — QA, oyun yaması değil:** Hızlı aday `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`, 740×360, 51 sn / 13 kart doğal yerel Gizli Bölge aşama1 zaferi. İlk merkez hedefi +107,8ms, tek gerçek DEVAM tıklaması +223,9ms ve sayaç +31 gösteriyordu; Gizli Bölge paneline normal döndü, yeni maç yok. Yerel kayıt +32 kupa/+125 kredi/+1 mühür sadece bir kez, tıklama ve normal yeniden giriş sonrası aynı; hata yok. Sahibe özel rota PNG + sade JSON ZIP 264.686 B SHA-256 `52069eaadcf3ee69a54951ed47df7a1040253b0d9b615559fd1d8070ba35e2ac`. Tek masaüstü zafer örneği; yayın/fiziksel kabul değil.

- **YANKI-PORTAL-YAZISI-GORSEL-RED — QA, oyun yaması değil:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740 doğal Yankı’da gerçek 185 portal hasarı/üç solma anı ve ayrı gerçek 5 normal minyon hasarı için çizim öncesi/sonrası piksel örnekleri. Doğal A/B olay geometrisi/negatifi eşleşmedi; bağımsız aynı arka planlı kontrollü deneme de stok piksellerini birebir üretemedi. Varsayılan DOM Canvas ile tek fark denemesi 5.280 pikselden 1.056 farklı, azami kanal farkı 5; eşik gevşetilmedi, adayın kontrastı puanlanmadı. `8bea89b5959916f418370e6236594723fc6ad2b0e7ffeb4ee1ce1307c6fefa52` uygulanmadı; entegrasyon kuyruğuna girmedi. Ham kanıt özel, kaynak/görsel yayımlanmadı.

- **ODUL-SAYACI-ALTI-KUTU-KONTROLLU — QA, yalnız kontrollü arayüz:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` ve `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667` CSS kesitleri, 740×360/800×360, iki varyant ve normal/azaltılmış hareket, 8/8. Son kutunun kontrollü CSS bitişi 1200→280ms; 300ms'de eski altı kutu opaklık 0, aday altısı 1. Azaltılmış harekette kutu animasyonu yok, altısı hemen görünür. Yerleşim/düğme/etiket sınırları eşit ve taşma yok. Gerçek maç veya ödül verilmesi bu testte yok. Sahibe özel JSON 33.519 B SHA-256 `fa4bb2b3e4c8ef3bc80384a60477bfb520c4a3ca4a4dca83ae605f6e955bc17e`.

- **ODUL-SAYACI-740-MAGLUBIYET — QA:** `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`, 740×360, gerçek kazanılmış 420 kupalık girişten doğal yerel Karanlık Geçit mağlubiyeti 59 sn / 14 kart. Ekranda tam Unicode −10 kupa 209,1 ms; +50 maç kredisi 223,6 ms, 0 mühür ve tek mağlubiyet kaydı. Doğal bitiş bildirimi geldiğinde 410 kupa kaydedilmişti; normal yeniden giriş aynı. Eski doğal mağlubiyet aynı sonucu verir ama kıyaslanabilir zaman ölçümü yoktur. Sahibe özel PNG + sade JSON ZIP 243.043 B SHA-256 `ae3a64c010d2dafd9b4c25e5a1a6d6795bf7cb1c649d736bc01cdfdf9b6ebcb3`; canlı/oyun entegrasyonu değil.

- **ODUL-SAYACI-740-800-HIZ — gerçek sunum kodu, ortak adayda değil:** `dot/phase28-reward-ui-fast`, [`34155235443309de1dd85b7655e03f7ea16407a8`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/34155235443309de1dd85b7655e03f7ea16407a8), dosyalar `qa/phase28-reward-ui-fast/apply.py` ve `README.md`. Exact kaynak `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` → aday `297901b04ff8da60549244c0542f12adfd65c60228bea4c90384750a3f252667`; bayt eşit geri alma ve hatalı kaynak reddi geçti. Yalnız sonuç sayacı ve kart giriş animasyonu; 740×360 539,0→209,4ms, 800×360 534,5→221,5ms (aynı hak edilmiş konuk girdisinin ayrı kopyalarında her kolda tek doğal Gizli Bölge aşama1 zaferi). +125 kredi/+32 kupa/+1 mühür, tek makbuz ve normal yeniden giriş birebir. Devam merkezi tıklanabilirlik gözlemi 740 132,7→113,3ms, 800 96,5→121,7ms; tıklama çalıştırma süresi ölçülmedi. Sahibe özel profil içermeyen kanıt ZIP'leri 623.702 B SHA-256 `633061526037bcd2a2fcb8a81dd056f5c4b3a4263dc16a02086b055891d35ea2` ve 673.882 B SHA-256 `f423a7f923412174fe1e550f7b6f400acc361b53dd9119d9ffd5ff009be23e12`. Telefon/diğer ödül türleri/azaltılmış hareket görseli/Play doğrulanmadı; ana oyun dosyası gönderilmedi, yeniden üretim tarifi izole.

- **GIZLI-740-HAFTALIK-AYNI-HAFTA-TEKRAR — QA, oyun yaması değil:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, gerçek aynı-hafta aşama-1 kaydından 2 ve 3 doğal zaferle ikinci tur tamamlandı. Aşama2 (37 sn / 10 kart) +625 = +125 maç +500 yeni hesap seviyesi10; seviye9 868 XP→10/93, yalnız yeni 10. seviye makbuzu, haftalık +0. Aşama3 (48 sn / 11 kart) +125 yalnız maç, +6 Gölge Mührü; haftalık kredi/toz +0, toz 15, hafta 2026-H50 değişmedi, tam tur 1→2, aşama sıfırlandı. İki sonuç normal yeniden açılışta aynı. Yeni haftaya geçiş veya sunucu/cihaz testi değil. Sahibe özel iki PNG + sade JSON ZIP 555.110 B SHA-256 `d1985d3e313380c780feadbb99c4abd91956499882b8fd268f0e29a411462de5`.

- **GIZLI-740-HAFTALIK-ILK — QA, oyun yaması değil:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, aynı doğal 740 aşama-1 kaydı. Beş yerel maç: aşama2 zafer, aşama3 mağlubiyet (ilerleme 0, haftalık ödeme yok), ardından aşama1/2/3 zafer. Son 36 sn / 9 kart, haftalık 2026-H50, bir tam tur, aşama 0; +375 toplam kredi (+125 maç, +250 haftalık), +15 Yadigâr Tozu, +6 Gölge Mührü, +32 kupa. Beş sonuç normal yeniden girişte aynı, tekrar tur bu kayda dahil değil. Sahibe özel 5 PNG + sade JSON ZIP 1.429.161 B SHA-256 `3543466c4780fff2bdcecb8fbe24d59f6c98aac4cea4f111886738effca25f65`.

- **GIZLI-800-DOGAL-ILK-ZAFER — QA, oyun yaması değil:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 800×360, Doruk 10 ve üç gerçek Karanlık zaferini içeren açılış öncesi aynı konuk kaydının bağımsız kopyası. Normal açılış ve yeniden giriş; ilk aşama doğal yerel zaferi 43 sn / 10 kart; +125 kredi, +32 kupa (506→538), +1 Gölge Mührü, aşama 0→1, tek makbuz. Sonuç yeniden girişte korundu. 740 örneği ayrı, **9/9 mod iki genişlikte en az bir doğal maç sonucu**; haftalık üç aşama ödülü, fiziksel cihaz ve canlı kabulü değil. Sahibe özel 3 PNG + sade JSON ZIP 889.467 B SHA-256 `1f806c46559b0111469bfb9aa9e97c32670298e239860b46613c5822a9fbb192`.

- **GIZLI-740-DOGAL-ILK-ZAFER — QA, oyun yaması değil:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, Doruk 10 ve üç gerçek Karanlık zaferiyle aynı konuk. Normal arayüzde kilit açıldı, doğru açılış kaydı yeniden girişte korundu. Yerel `duel/secret` ilk aşama doğal zaferi 44 sn / 11 kart; +32 kupa (506→538), +125 kredi, +1 Gölge Mührü, tek aşama-1 makbuzu, ilerleme 0→1 ve sonuç yeniden girişte aynı. Haftalık ödül/temizleme/toz değişmedi; üç aşamalı tamamlamayı veya 800 boyutu kanıtlamaz. 9/9 en az bir genişlik, 8/9 her iki genişlik. Sahibe özel 3 PNG + sade JSON ZIP 792.703 B SHA-256 `79fe815cd42abab3353fabfaa6c971324166258f0b5d5b5bd1658e1176be132a`.

- **KARANLIK-740-3-DOGAL-GALIBIYET — QA, oyun yaması değil:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, aynı gerçek Doruk 10 ve eski Karanlık mağlubiyeti kaydı. Üç doğal yerel zafer (53/57/44 sn, 14/14/11 kart), her maç tek +32 kupa; 410→442→474→506. Mühür +2/+2/+5, üçüncü serinin +3 bonusu dahil; üçü de normal yeniden açılışta aynen korundu. En iyi Doruk 10, 35 zafer/39 maç; Gizli Bölge sayısal şartları tamamlandı, gerçek kilit ve maç bu koşuda yok. Sahibe özel profil içermeyen 3 PNG ve sade JSON ZIP 871.411 B SHA-256 `8fa5e659338aacac5584627ac80875bdcefc41831dde7c2615babd6b90af7cb4`.

- **DORUK-740-KAT6-10 — QA, oyun yaması değil:** `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, gerçek 740 Karanlık mağlubiyetinden gelen 410 kupalı aynı konuk. 6–10 normal sırayla beş doğal zafer: 40/47/44/41/50 sn ve 10/12/11/9/12 kart. Her katta tek yerel sonuç ve ödül, +1/+1/+1/+1/+4 mühür, 410 kupa değişmedi. Kat 10 sonucu +180 kredi, +6 kahraman parçası, +1 kahraman eşyası da gösterdi. Dışa aktarılmış gerçek ilerleme: en iyi 10, sıradaki 11, 32 zafer/36 maç; 0 Karanlık zaferiyle Gizli Bölge kapalı. Sahibe özel 5 PNG + sade JSON ZIP 1.414.101 B SHA-256 `35fbe8cb4ad0e02ccfa7b7074ee3126f3718684f885ca807a2cfb0a6b963395f`.

- **KARANLIK-800-DOGAL-KILIT — QA, oyun yaması değil:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 800×360, gerçekten kazanılmış 420 kupalı kilit öncesi konuk kaydının bağımsız kopyası. Normal arayüzde kilit açıldı ve yeniden girişte korundu. 55 sn / 14 kart doğal yerel `duel/dark` mağlubiyet, tek −10 (420→410), tek yerel mağlubiyet kaydı, 0 Karanlık zaferi ve 0 mühür; sonuç ve kilit normal yeniden açılışta aynı. 740 kanıtı ayrı, iki boyutta doğal sonucu görülen modlar 8/9. Gizli Bölge ve Karanlık zafer ödülü henüz doğrulanmadı. Sahibe özel 3 PNG + sade JSON ZIP 723.407 B SHA-256 `dd4464144bb28aa4f50fde1d7e28f801c98443762b424ccd291c0b20c968acdd`.

- **KARANLIK-740-DOGAL-KILIT — QA, oyun yaması değil:** `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, Arena’da gerçek kazanılmış 420 kupa, Doruk 5 temiz, 27 zafer. Normal düğmeyle Karanlık Geçit açıldı ve yeniden girişte açık kaldı. 46 sn / 11 kart doğal yerel `duel/dark` mağlubiyet, tek yerel makbuz −10 kupa (420→410), tam bir mağlubiyet kaydı, sıfır Karanlık zaferi/mühür. Sonuç ve kilit ikinci normal yeniden açılışta korundu. 8/9 en az bir genişlik, 7/9 her iki genişlik; 800 bu kayda dahil değil. Sahibe özel 3 PNG + sade JSON ZIP 705.338 B SHA-256 `aa689a403f7b7e9c689a1d517902baa70587d9c191ac14276311b2dd89576ecb`. Canlı/çevrim içi/cihaz kabulü değil.

- **ARENA-BOT-740-320-420 — QA, oyun yaması değil:** `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, dört doğal yerel BOT zaferi, 47/51/51/51 sn ve 12/12/12/13 kart. 320→345→370→395→420 kupa, her maç tek +25, ilk üçü normal yeniden açılışta aynı, son kalıcı özel kayıt 420 kupa/27 zafer/30 savaş/Doruk 6-en iyi 5. 400 eşiğinde duruldu; bu kanıt Karanlık Geçit’in gerçekten açıldığını göstermez. Dört PNG + sade sonuç, sahibe özel profil içermeyen Drive ZIP 1.208.938 B SHA-256 `cc0451193db4e5af9aabcf500f9fd3adb9e6a10590cf20224e362d02ebd39341`.

- **ARENA-BOT-740-220-320 — QA, oyun yaması değil:** `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, dört doğal yerel BOT zaferi (57/45/53/38 sn, 14/11/12/9 kart). 220→245→270→295→320 kupa; her maç tek +25. İlk üçü yeniden açılışla aynı; son özel kayıt 320 kupa/23 zafer/26 savaş/Doruk 6-en iyi 5. Dört PNG + sade kayıt, sahibe özel profil içermeyen Drive ZIP 1.144.529 B SHA-256 `abb676d992c9c9ed12943886f5c0a30c3c8c1267a0e13dfa6f1c11aee3271f34`; canlı/Karanlık Geçit kabulü değil.

- **ARENA-BOT-740-190-220 — QA, oyun yaması değil:** `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, doğal yerel BOT dört maç (46/37/69/62 sn ve 11/9/17/14 kart). İki zafer, iki mağlubiyet, 190→215→240→230→220 kupa; her maç tek doğal sonuç, ilk üçü yeniden açılışla aynı, dördüncü özel kalıcı kayıt 220 kupa/19 zafer/22 savaş/Doruk 6-en iyi 5. Dört PNG + sade kayıt, sahibe özel profil içermeyen Drive ZIP 1.022.451 B SHA-256 `98a48c4300e92ec60c1e7b08f5e886b9a5f9ccb64fd4fc287dafba4f2f93db10`; canlı veya Karanlık Geçit kabulü değil.

- **ARENA-BOT-740-90-190 — QA, oyun yaması değil:** `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, dört doğal yerel BOT zaferi: 43/41/41/40 sn, 10/10/11/11 kart. 90→115→140→165→190 kupa, her maç tek +25 kayıt. İlk üç sonuç normal yeniden açılışta aynı, dördüncü özel kalıcı kayıt 190 kupa/17 zafer/18 savaş/Doruk 6-en iyi 5, son yeniden açılış bu koşuda yapılmadı. Dört PNG + sade kayıt, sahibe özel Drive ZIP 1.094.368 B SHA-256 `31bfad07374d737972bfa39bb289cd0aa83e84eec9fe41f8c49ba9232c2b5228`; canlı veya Karanlık Geçit kabulü değil.

- **ARENA-BOT-740-25-90 — QA, oyun yaması değil:** HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, aynı Doruk 6 konuk kaydı. Dört doğal yerel BOT maçı, üç zafer ve bir mağlubiyet; 25→50→75→65→90 kupa, her maç tek yerel makbuz, 49/42/74/50 sn ve 11/11/18/14 kart. İlk üç sonuç normal yeniden açılışla aynı; son 90 kupa kalıcı özel teste dışa aktarıldı, bu koşuda yeniden açılmadı. Sıfırdaki kayıp alt sınırı, canlı oyun ve Karanlık Geçit kabulü değil. Sahibe özel profil içermeyen 4 sonuç PNG'li ZIP 1.056.949 B, SHA-256 `4b0cd3026cd8c63dfc5a77e9194ba2e96fea32dd6b49ec265e9e51513208debe`; animasyon kareleri sayım bitişi olmayabilir, değerlerin kanıtı makbuz ve cüzdan.

- **ARENA-BOT-740-SIFIR-25 — QA, oyun yaması değil:** Exact `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, 740×360, Doruk 5'i doğal kazanmış aynı konuk kayıt zinciri. Yerel BOT, canlı rakip/oda yok. Bir doğal zafer 41 sn / 9 kart, tek yerel sonuç; 0→25 kupa, maç ve zafer 9→10, Doruk 6/en iyi 5 değişmedi. Sonuç fotoğrafı +18 sayım animasyonu anından; gerçek +25 yerel ödül ve cüzdan kaydıyla doğrulandı. İkinci maç, sonuç sonrası Arena düğmesi bulunamadığından başlamadı; mağlubiyet alt sınırı doğrulanmadı. Sahibe özel ZIP 285.855 B SHA-256 `e0a362fb83ceda3aefe74b9bfc5394114f42be543dae06ffcb09697be71ed7f7`, profil içermez.

- **DORUK-740-KAT5-R2 — QA tamamlayıcı kanıt, oyun yaması değil:** Aynı `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` üzerinde önceden kazanılmış kat 5 konuk kaydından sadece 5. kat tekrarlandı. Doğal zafer 45 sn / 11 kart, tek yerel kayıt, +160 kredi / +4 Kule Mührü / +4 kahraman parçası. Çıkış 0, gerçek sonuç PNG'si ve özel devam kaydı doğrulandı: sıradaki kat 6, en iyi 5, kupa 0. İlk 42 sn'lik sonuç ayrı tutuldu. Sahibe özel kanıt arşivi 1.654.497 B, SHA-256 `b54c6e2fd39758ec2c10c5d2ef8b7c8ecd746c0bac8e67dd14a62606d75b7bc1`; konuk kaydı arşive konmadı. Karanlık Geçit’in 400 kupa şartı açık.

- **DORUK-740-KAT2-5 — QA kanıtı, oyun yaması değil:** `80397c54679c0c487678689a9f95035db647ae16` / HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. 740×360, normal konuk, 2–5. katlar dört doğal zafer (39/50/37/42 sn; 10/12/8/11 kart). Her katta tek yerel sonuç ve ödül; ilk üçünde +1, 5. katta arayüzde +4 Kule Mührü ve +4 kahraman parçası, kat 6/en iyi 5, 0 kupa. 5. katın beklenen mührünü +1 sanan doğrulama koşulu nedeniyle koşu çıkışı 1; 5. kat fotoğrafı ve yeniden kullanılabilir konuk dışa aktarımı yok. Karanlık ve Gizli başlangıçta kilitli, 400 kupa hâlâ eksik, kapsam 7/9. Sahibe özel Drive arşivi 1.381.245 B, SHA-256 `9d82570fc1ce3a3e969aa54e53ecb74d74131e2623e084f47b54fe683b21a03b`; yalnız kanıt. Üretim, fiziksel cihaz ve çevrim içi kabul değil.

- **80796 doğal Sancak Hâkimiyeti · 800 | yerel BOT doğal zafer ve ödül yeniden açılışta korundu** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Gerçek solo sonrası/Sancak öncesi misafir ayrı kopya, normal UI, 62s, 15 gerçek kart, 117 eş skor örneği, 90–46, tek görünür zafer ve 0 JS. +160 kredi/+2 Sancak Madalyası bir kez, kupa aynı ve tekrar açılışta aynı. Özel QA ZIP 1.550.880 B SHA `b5a744b595e6fdd505f44a4b13ac3d6f24575063a5c4985f61cbca3fb2d9f315`, doğrulandı, kanıt özel. 740/800 yerel BOT ayrı iki doğal maç, 740 yeniden açılış yok. En az bir ve iki çözünürlükte doğal terminal 7/9. Karanlık Geçit/Gizli Bölge normal ilerleme kilidinde; gerçek rakip/Android/Play ve tam minyon görsel kabulü değil. Yeni oyun yaması yok.

- **80796 doğal Sancak Hâkimiyeti · 740 | yerel BOT doğal zafer** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Normal Sancak kuyruğu→yerel BOT, gerçek bağlantı yok. R3 modern görünen ve gerçek skor okuma; önceki R1/R2 gizli eski HUD/yanlış alan nedeniyle test durdu, oyun yarası değil. 54s, 14 kart, 103 gerçek eşleşen skor örneği, 90–28, tek görünür BAYRAK ZAFERİ, +160 kredi/+2 madalya görünür ve 0 JS; madalya yeniden açılışta doğrulanmadı. Özel QA ZIP 1.092.068 B SHA `75fe27d20b2c8427c0c7a62041b269a5bb41c0bdf3368a7edb363c6e199d40c0`. En az bir doğal terminal 7/9; iki çözünürlük 6/9 (800 Sancak sürüyor). Yeni oyun yaması yok, canlı/gerçek karşı oyuncu/cihaz kapsam dışı.

- **80796 doğal Yankı İstilası · 800 | doğal mağlubiyet; 800 zafer değil** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Gerçek yerel Kule sonrası/Yankı öncesi misafir kopyası, normal UI. İlk dalga DEVAM: 33.159 dost portal HP ve 4 minyon korundu, terminal değil. 25 gerçek kart, 95s, tek görünür `YANKI İSTİLASI · SAVUNMA DÜŞTÜ`, 0 JS; mağlubiyet 0→1, aşama1/ödül/kupa/kredi aynı. 740 üç geçiş sonrası doğal zafer ayrı; 800 sonraki dalgalar, boss ve yeniden açılış açık. Özel iki genişlik QA ZIP 2.406.480 B SHA `cdef2e81cb909aa2fa5cefb9c6555a81e0bdbd75dacef225965b88c402c351f9`, gerçek görüntüler. Altı modun altısı iki genişlikte doğal terminal; Sancak sonuca ulaşmadı (R2 eski HUD'u yanlış gözledi), iki locked mod ve canlı/fiziksel ayrı. Yeni oyun yaması yok.

- **80796 doğal tek oyunculu Kolosus Kademe 1 · 800 | doğal zafer ve yeniden açılış** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Gerçek post-Yankı/pre-Solo misafiri ayrı değişmemiş yerel kopya; 15s, 4 yerleştirilen kart (5 sürükleme), 336 boss hasarı, dost portal39.819/düşman0, tek yerel boss/colossus zaferi, 0 JS/online. +250 kredi/+1 Titan Çekirdeği/+1 sandık, Kademe2 ve tek makbuz yeniden açılışta aynı. Özel QA ZIP 1.241.022 B SHA `f79ba9e675010adce94ee878445aceca4228429f966a42d7135cc236c514fcb6`. En az bir doğal terminal 6/9, iki çözünürlük 5/9. 2v2/turnuva/canlı/Android kapsam dışı; yeni oyun yaması yok.

- **80796 doğal Doruk Kulesi Kat 1 · 800 | doğal zafer ve yeniden açılış** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Gerçek Sefer sonrası/Kule öncesi misafir snapshot ayrı değiştirilmemiş bağlam; 41s, 9 gerçek kart, bir doğal zafer, 0 JS. Oturmuş sonuç ekranında görünür +144 kredi/+1 Kule Mührü/+1 sandık, Kat1→2 ve tek kayıt; kupa değişmedi, bir yeniden açılışta aynı. 740 ilk kareden görünür mühür eksikliği çıkarılmamalı. Özel QA ZIP 1.448.918 B SHA `563b7b643bd820c6754c8080fba37ab2ac2bfe3db2f6b681dd8c32e0af37b91e`. En az bir doğal terminal 6/9; iki çözünürlük 4/9. Başka kat/boss/Android/canlı iddiası yok, yeni oyun yaması yok.

- **80796 doğal tek oyunculu Kolosus Kademe 1 · 740 | doğal yerel zafer** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Kazanılmış post-Yankı misafiri, gerçek PvE menüsü; 35s, 9 gerçek kart, orta koridor Taş Kolosus canlı 336→2→yok ve portal 0, tek gerçek boss/colossus sonucu. +250 kredi/+1 Titan Çekirdeği/+1 sandık, tek Kademe1 zafer kaydı, kademe2, 0 JS. Özel QA ZIP 1.116.108 B SHA `4ff75b1be3a82913909bffe843f8d70b9650eae92b5cbbff9ffb9118131abf4b`. 800/yeni açılış/fiziksel/2v2-turnuva kapsam dışı. En az bir doğal terminal 6/9; iki genişlik 3/9 bu kayıtta. Yeni oyun yaması değil.

- **80796 doğal Sefer 1 · 800 | doğal zafer ve yeniden açılış** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Önceki gerçek FTUE sonrası Sefer öncesi test misafiri, aynı yerel kökenin ayrı/alanları değişmemiş kopyası, gerçek Misafir tıklaması; 36,91s, 8 kart, portal 18.531/0, tek görünür zafer, 0 JS. Bir maç/ödül, +282 kredi/+1 Hikâye Sayfası, aşama2, kupa değişmedi, tekrar açılış aynı. 740 ve 800 gerçek kare+iz özel QA ZIP 2.074.334 B SHA `e33c3332e32b9dbd1a53e8e2cfefa3b52d30d36378aeb945a49ea3f7e5a32802`; profiller yok. Doğal terminal 5/9, iki çözünürlük 3/9. Canlı, fiziksel ve tüm kampanya kapsam dışı, gerçek oyun yaması yok.

- **80796 doğal Yankı İstilası · 740 | doğal zafer** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Doruk sonrasının normal kazanılmış yerel misafir oturumu kullanıldı, eğitim tekrar edilmedi. Üç görünen dalga geçişi, gerçek DEVAM ve ünite/portal sürekliliği; 153s, 39 gerçek kart, tek yerel zafer, 0 JS. +38 kredi (726→764), +2 Yankı Özü, aşama 1→2, kupa aynı; yeniden açılış ve 800 doğrulanmadı. Doruk+Yankı özel QA ZIP 2.730.284 B SHA `8d6ff38e279442f7fe0ca28a959722166a5a1a3e5108b917afc09b1b93c81e0b`, gerçek lobi/savaş/sonuç/dalga kareleri, özel oturum dosyası yok. En az bir doğal terminal 5/9; iki piksel genişliğinde 2/9. Yeni oyun yaması değil.

- **80796 doğal Sefer 1 ve Doruk Kat 1 · 740** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Sefer 1 normal misafir/FTUE/Harita/Hikâye; 41,92s, 10 gerçek kart, zafer/düşman 0; +282 kredi/+1 Hikâye Sayfası, aşama 2, kupa aynı, tek maç+ödül ve bir açılışta aynen. Özel Sefer ZIP 991.484 B SHA `22b7beb73ce6dc173617e340cf2f0f65c47c6cf7581c71a44c4e30df3090ea5b` (oturum verisi yok). Doruk, Sefer sonrasından gerçekten kazanılmış aynı misafir oturumu (düzenlenmedi): Kat1, 50s, 12 gerçek kart, görünür zafer +144 kredi/+1 Kule Mührü/+1 sandık, tek Kat1 ödülü, Kat2. Yankı aynı sekmede ilk denemede açık Kule penceresi nedeniyle başlamadı; mod hatası veya terminal değil. 800 Sefer/Doruk bekliyor. En az bir doğal terminal 4/9; iki çözünürlükte 2/9. Eski ayrı adaylar/cihaz/canlı kapsam dışı.

- **80796 doğal Gökyüzü Adaları Ada 1 · 800 | doğal zafer, tek tekrar açılışı doğrulandı** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Normal temiz misafir/FTUE/Road/Geri/Harita/Ada 1; 37,2s, 10 gerçek kart, dost 19.083/düşman 0, görünür sonuç ekranı, 0 JS. Bir Ada1 maç geçmişi + bir ödül; +265 kredi, +2 Gök Kristali, Ada2, kupa aynı. Bir gerçek yeniden açılışta aynı tek kayıt ve bakiyeler. Özel QA ZIP (740 ayrı DOM+anlık kayıt; 800 gerçek terminal ve tekrar açılışı) 1.267.850 B SHA `df14d7d9a3bc7fbef0dca20dcfad766086c0e2ad10642c98f1e872fd5700547f` doğrulandı; bağlantı özel. İki genişlikte doğal terminal: 2/9 (Arena BOT, Gökyüzü Ada1). 740 yeniden açılış/fiziksel cihaz/tüm seviye kabulü değil.

- **80796 doğal Gökyüzü Adaları Ada 1 · 740 | doğal zafer, yeniden açılış bekliyor** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Temiz misafir eğitim zaferi→DEVAM→Kupa Yolu→Geri→Ada 1; 13 gerçek kart, düşman portal 0/dost 39.819, saat 02:14, görünür AFQV ZAFER, 0 JS. Bir maç geçmişi + bir Ada 1 ödül kaydı, 300→565 kredi, 0→2 Gök Kristali, Ada 2, kupa aynı. Kabul betiği erişilebilir başlığın ödül bilgisi de taşıdığını hesaba katmadığından zafer ekran görüntüsü/yeniden açılış çalışmadı; sonuç ekrana gerçekten çıktı, kayıt 0/1 yanlış varsayımı düzeltilmeli. 800, fiziksel/online ve sonraki aşamalar açık. Doğal terminal 2/9 mod, iki genişlikte 1/9.

- **80796 doğal M01 özel gözlem · 800 | KISMİ, görsel RED açık** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Yerel normal BOT, 14 gerçek kart, 65,797s oyun, 1 sonuç, 0 JS/tick/draw. M01 gerçek kart t6,8498 alt koridor; iki ayrı asker aynı yerel grup. Lider t9,783 –7 (73→66), eş t9,9163 –5 (66→61), aynı gerçek hedef, 0,1333s fark. Bir kimlikte ölüm+mezar; eş maç sonuna kadar yaşadı. Aynı ikili saldırıda doğal görüntüde özellikle arkadaki baş/omuz ve alt gövde örtüşüyor; normal minyon HP teması ve tam ayak tabanı döngüsü gösterilmedi. Özel QA ZIP 1.576.337 B SHA `0a4f44c9e2f99ed0c9dc68ff0703c372c30159b032ac33b36abce4591be7a9c4`; görsel tam kabul yok, M02 tamamlanmış sayılmaz. Kod/canlı/ortak dal değişmedi.

- **80796 doğal M01 özel gözlem · 740 | KISMİ, tam kabul değil** | HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`, normal yerel BOT, 42s zafer, 11 gerçek kart, tek sonuç ve 0 JS/tick/draw hatası. M01 `af37_kilicli_asker` iki gerçek gövde/tek grup, 25/28 yürüyüş pozları, iki kimliğe bağlı ölüm ve mezar çizimi. Yan Yana önderi -7 gerçek HP; partner önceden öldüğünden çift temas, normali ve ayak basış döngüsü kanıtlanmadı. Özel QA ZIP 1.378.827 B SHA `80fc5b6bccc67c9fb47abaa8379590584579035337a5af006fe963a8c80a8a03` doğrulandı. M01 AÇIK, M02 tam kabulü yok. Oyun kodu/ortak dal değişmedi.

- **80796 doğal Arena BOT tam maç · 800** | `80397c54679c0c487678689a9f95035db647ae16` / HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Yerel normal UI, 14 gerçek kart, 56,364s oyun / 56,295s duvar, tek görünür `PORTALLARIN DÜŞTÜ` sonucu, 0 JS/tick/draw hatası. Sonuç ve üç düğme kesilmedi. M33 çift canlı itme tanığı bu kolda oluşmadı, tam minyon kabulü sayılmaz. Kısa tarayıcı rAF p95 16,8/16,8/33,4ms, en uzun 183,3ms; toplam Chromium süreç RSS örneği ~1061 MiB (ortak sayfalar tekrar sayılabilir), FPS/Android/WebView/sızıntı kanıtı değil. Özel QA ZIP 837.219 B SHA `ca8bb8fbe854f134f77905486a8a1ffb7eed37142eb3be2f2a3760b99e50fbb3`. 740 ve 800 yerel Arena BOT doğal terminal doğrulandı; kalan 8 mod ve fiziksel/online ayrı açık.

- **80796 doğal Arena BOT tam maç · 740** | `80397c54679c0c487678689a9f95035db647ae16` / HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d`. Normal arayüz, 17 gerçek kart, 68,164s oyun / 68,221s duvar, tek görünür `PORTALLARIN DÜŞTÜ` sonucu, 0 JS/tick/draw hatası. M33 aynı hedef 51→25→3, gerçek ikinci itme +.014; iki Canvas halkası gerçek CSS x232.51190128 ve #14 görüntü kaydı. M01 kartı t12,8495 ve t39,3484’te orta koridora iki kez oynandı; iki askerin ayrı vuruş ve mezar/animasyon kanıtı yok, tam M01 kabulü verilemez. 800 mobil performans/Android, tam minyon kabulü ve canlı mod iddiası yok. Özel QA ZIP 958.167 B SHA `d60508b127c3f1ee10da179b7854bc6ccf95273378c01e82b02c2d52baafc29c`, görseller ve kayıt doğrulandı. Sağ portal önünde okunurluk sorunu gözlendi, nedeni açık.

- **Ortak çalışma pimi · 80397c5** | `qa/phase28-independent-integration`, Git HEAD `80397c54679c0c487678689a9f95035db647ae16`; HTML SHA-256 `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` (87.530.445 bayt), kurucu [83df1d3](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/83df1d3ce7a9d042e759a0a0d181d4edb199f144). Dot: doğrulanmış birleşim, gerçek tam maç, görsel/animasyon kabulü ve tarayıcı. Kullanıcı tarafı: çakışmalar, Kolosus turnuvası, online sonuç/ödül güvenliği, veritabanı/senkron ve mekanik regresyon. Ayrı aday kanıtı taşınmaz. İlk kabul normal arayüzle yerel Arena BOT tam maç ve ayrı doğal minyon tanıkları. Yeni minyon yamaları beklemede; tam maç henüz tamamlanmadı. Ortak yayın dalı, canlı ve Play değişmez.

- **M44 + M52 birleşik Canvas kanıtı | 24/24**: `6cbb5a3d985cce315ac7b84064fda8ba1afcdb1068e881520f74158791787244` → `2ccd6ba8281f7e2c517902fe0f55a60fb1c8e7786e25e994dc03891f44a90570`. Her genişlikte M44 ruh/iyileşme olumlu ve kap/süre negatif; M52 etkisiz kalkan, kırılma, yeni güç ve süre kontrolleri; M10 ve M28 regresyonları. 12/12 740 + 12/12 800 ayrı taze süreçlerde, önceki 800 tarayıcı çökmeleri korunmuş, nedeni kesin değil. Özel QA ZIP 2.413.986 B SHA `d278450edab7998c5ebac2477ae74a7d51f79a3b6b793952c62806622ac3c7ef`. Bu sonuç yalnız Exact22 yerel kontrollü; ikinci bağımsız aday, fiziksel cihaz/tam maç ve ortak dal kabulü yok.

- **M32 + M33 + M47 birleşik Canvas kanıtı | 22/22**: Exact22+sekiz `6cbb5a3d985cce315ac7b84064fda8ba1afcdb1068e881520f74158791787244` → `69048706d624e643afbcc6ed9799fbff556e97621056ad51485145ad020c98fe`. 740/800 çözünürlükte 11+11 yerel kontrollü; yeni işaret/şifa/temas aynı adayda, eski #14 korundu. Özel ham kayıt ZIP 27.017 B SHA `600279c25cc66f4fd00057adb48b79307d87f892cdbda57283ffc493d7b62d4a`. Bağımsız dal [80397c5](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/80397c54679c0c487678689a9f95035db647ae16) aynı üç yamayı farklı oyun tabanında içeriyor; `80796b2f…` adayıyla bu Canvas sonuçları eşdeğer sayılmaz, yamalar yeniden uygulanmaz. Ortak dal, fiziksel cihaz ve tam maç açık.

- **M33 Arbaletçi | ENTEGRASYONA HAZIR (yalnız kontrollü aday)** | `dot/phase28-m33-hit-origin` | [8560822bf8f8aeddcec9c026238cc1a4b86c5e4f](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8560822bf8f8aeddcec9c026238cc1a4b86c5e4f) | `qa/v317-full-audit/integration-phase28/agent-m33/patch-m33.py`. HTML SHA-256 `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73` → `7f756561e887abefeeab6d60c1f82293ef02114c59a114ca3d968e30462fc11c`, tersine birebir. İkinci halka gerçek temas noktasına alındı; R1 740 pikselde +8,7024 px RED, R2 740/800 8/8 kontrollü, sapma ≤0,01 px; hasar, itme, gecikme, #14 aynı. Özel QA ZIP 1.570.122 B SHA `977ef77ec7bebb3257cc34be9ac4f77ade7d74db57fc63f932eb0d73a485b29f` doğrulandı, bağlantı özel. Doğal maç/Android/ortak dal açık.

- **M47 Taze Filiz | ENTEGRASYONA HAZIR (yalnız kontrollü aday)** | `dot/phase28-m47-vine-heal` | [4be868a3c466c3520b9882ced2aa53f785b4dc1c](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/4be868a3c466c3520b9882ced2aa53f785b4dc1c) | `qa/v317-full-audit/integration-phase28/agent-m47/patch-m47.py`. HTML SHA-256 `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73` → `0fa93df7c5fd73be39e5ef17fcca694b53c9ecd0663610b24c449d8d0a7232f5`, tersine birebir. 740/800 yerel Canvas 8/8, üç kollu (stock, cue-only, attribution); sahte şifa parlaması 54→0 her genişlikte, şifa değerleri eş, diğer 11 susturulmuş cue korundu. Özel Drive kanıt ZIP 2.855.706 B SHA `2613e18887cbc74e79d2fcc7916d6702ca63075a722b4fc5a2268b8d84f1a727`; bağlantı özel kanalda. Follower/tam maç/fiziksel/ortak yok.

- **M32 Keşifçi | ENTEGRASYONA HAZIR (yalnız kontrollü aday)** | `dot/phase28-m32-scout-marker` | [466aa02f356335aa368a13b7c01f206180832905](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/466aa02f356335aa368a13b7c01f206180832905) | Keşifçi’nin gerçek İz Oku hedef işaretini eski ortak susturma filtresinden ayırır; uçuş oku aynı. Dosya: `qa/v317-full-audit/integration-phase28/agent-m32/patch-m32.py`. HTML SHA-256: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73` → `06e503aa239c065b666ea0489b42c35b75bb58be71471d360a9c4ea9b612de62`, tersine birebir. 36/36 yerel kontrollü Canvas, 740/800, iki takım, üç koridor; 12 gerçek yaşayan isabette 0→372 çizim, 24 emilme/ölümde 0→0. Özel Drive QA ZIP 2.501.663 B, SHA `7c8c7bfe2082abf9ab8479573b9abed10897034ab3d55d328f0b8deaa6cec1a4` doğrulandı; bağlantı özel kanalda. Doğal maç/Android/ortak dal açık.

- **Exact22 + sekiz onarım | kontrollü gerçek Canvas doğrulaması**: `0f1c40e0ea5d2792554a18266a26d2dafb9b5838802feb0ba747ba85751f2484` → `6cbb5a3d985cce315ac7b84064fda8ba1afcdb1068e881520f74158791787244`. 740/800 çözünürlükte 12/12; mevcut M20 değişmedi, M22/M24/M28/M31 hedefli kontroller geçti. M11/M36/M59, tam maçlar ve Android bu koşuyla yeniden doğrulanmadı; ortak dal değiştirilmedi. M44+M52 eklenmiş `2ccd6ba8281f7e2c517902fe0f55a60fb1c8e7786e25e994dc03891f44a90570` şimdilik yalnız kaynak/sözdizimi/ters dönüş adayıdır.

- **M52 Kapı Ustası | ENTEGRASYONA HAZIR (yalnız kontrollü aday) | 2026-12-11 02:13 UTC** | `dot/phase28-m52-shield-dome` | [b80d637b8501c70f41b6dc5b5a5e7402d38fab66](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b80d637b8501c70f41b6dc5b5a5e7402d38fab66) | Kapı Tamiri güç/süre artırmıyorsa mevcut altın kubbeyi korur. Dosya: `qa/v317-full-audit/integration-phase28/agent-m52/patch-m52.py`. HTML SHA-256: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73` → `bfd0b7881e5c43b12229a2544acae8771ea4b6bceae5ed53895ee3c43e27fba1`; ters hash aynı. 740/800 Canvas, iki yön, 16/16 eşleşik, 1.568 adım; hatalı mavi kubbe 144→0, gerçek kalkan/can aynı. Özel Drive ZIP doğrulandı (1.885.889 B, SHA-256 `78deeec114101284448b8257a1dc9682b077cf2ea73dca7b1fdfc40059e249f6`); bağlantı özel kanalda. Ortak dal/doğal maç/Android kabulü yok.

- **M44 / Ajan 2 + DOT, yerel kontrollü Canvas geçti.** Oyun yaması [054c451](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/054c4518da96f028a50566b40fd4b5cf142f4b12), `dot/phase28-m44-soul-receipt`, `qa/v317-full-audit/phase28-m44/soul-receipt.py`. 79f029f… → 604f4e8e687d6f2b5c6ecd7eda97157ca44371fc162e9aa8c08ce5e6ae4995e1 → exact stok. 740/800×iki takım 16 M44 +4 M28 çift, 2.028 motor satırı aynı. Sahte ruh halkası 200→0, geçerli 200 ve M28 244 kare aynı. Özel ZIP SHA/CRC doğrulandı; ağ, Android ve ortak aday ayrı.
- **Güncel 22-yamalı bağımsız taban geri üretildi:** 0f1c40e0ea5d2792554a18266a26d2dafb9b5838802feb0ba747ba85751f2484. Sekiz eski kapsam bu tabana bağlanırken mevcut M20 tekrar uygulanmadı (7 net yeni); 12 bağlamlı hunk ile izole kaynak adayı 6cbb5a3d985cce315ac7b84064fda8ba1afcdb1068e881520f74158791787244, exact22 geri dönüşü ve tek değişen JS bloğu sözdizimi geçti. Bu yalnız kaynak; yeni ortak/dal aktarımı ve savaş testi yok.

- **Sekiz düzeltmeli izole aday / Ajan 2 + DOT, kontrollü Canvas geçti.** [9635e50](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/9635e50d521ba8a1882954d6554a810b56ef8620), `dot/phase28-eight-fix-smoke`, `qa/v317-full-audit/phase28-eight-fix-smoke/compose-eight.py`. 79f029f… → fb829b080e9890a0f80ca47aad75a26b7c1fb155200e5c90ad2102178d72af39 (87.518.183 B; 12 ayrık hunk, altı sıra aynı sonucu ve ters geri dönüşü verdi). 740/800 iki takımda seçilen 24 kontrollü vaka: önceki 18, M31 gerçek bitişik hedef 25 kare/yön, M28 gerçek havuz 61 çizim ve beş hasar olayı/yön, dolu havuzda sıfır sahte çizim. Sahip-özel ZIP SHA/CRC doğrulandı. Doğal M31 aracı iki HUD açıldıktan sonra el/karttan önce tarayıcı çöktü; ürün hatası veya doğal onay değil. Kesin fiziksel/WebGL/ortak entegrasyon açık.

- **M28 / Ajan 2 + DOT.** Oyun yaması [77ec7c3](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/77ec7c32da89f8afbfa06543b68fa6f4ac4cdded), `dot/phase28-m28-pool-receipt`, `qa/v317-full-audit/phase28-m28/pool-receipt.py`. Exact 79f029f… → 6a78d5983868400b686ccb87f0274da6eb2b9ed11f9bc468870e1c4e5857ec49 → byte identical 79f; 740/800 iki yön 12 çift / 996 aynı mekanik adım. Kapasite ve hedef ayrılmasında sahte lav 488 → 0. 244 geçerli çizim ve hasar aynı. Görsel varlık değiştirilmedi. Özel ZIP SHA/CRC OK; ortak, çevrimiçi ve Android açık.
- **M59 altı düzeltmeli aday doğal yerel kontrolü / Ajan 5 + DOT, yalnız QA.** [8283f74](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8283f7400115f5f83daad9784477fb7d4fe668f5), `dot/phase28-six-fix-smoke`, `qa/v317-full-audit/phase28-six-fix-smoke/M59-DOGAL.md`. Kaynak/çıktı aynı 5f2ccbf1b7932b82801551bd65bcd93db050b159d13a72fe13b226279ffe8d81. İki gerçek kart bırakışı; 740 otoritede gerçek 27 hasar, .32 s çekiş, el başlangıcında 0 px sıçrama; 800 eş oyuncunun yalnız kart hamlesi. Özel iki savaş karesi ve özet SHA doğrulandı. Canlı/fiziksel, tam maç ve 800 çizim kabulü açık.

- **M31 / Ajan 2 + DOT → yerel kontrollü Canvas geçti.** Oyun yaması [65e3da7](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/65e3da799cfb48875b96c2a50c44bc63b5759b2b), `dot/phase28-m31-confirmed-ice`, `qa/v317-full-audit/phase28-m31/confirmed-ice.py`. Kaynak 79f029f… → e077510a93da96fda67a2137d820a98136deae6bfb904f5ddd7fbc65c2701395, ters bayt birebir. 24 çift ve 1.248 motor adımı; 100 çizim bağışık oyuncu yerine gerçek alıcıya, 100 çift bağışık sahte çizim → 0; 400 hasar/emilim/kaçış/kök kontrolü aynı (sadece ardışık efekt numarası kıyas dışı, kare ve sonuçlar birebir). Özel ZIP SHA/CRC doğrulandı. Gerçek çevrim içi/fiziksel ve altı düzeltmeyle birleştirme açık.

- **Altı düzeltmeli izole aday / Ajan 2 + Ajan 5 + DOT.** [9ad4ec9](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/9ad4ec91032ba7a34f789f722563b39b917914b3), `dot/phase28-six-fix-smoke`, `qa/v317-full-audit/phase28-six-fix-smoke/compose-six.py`. Kaynak 79f029f… → 5f2ccbf1b7932b82801551bd65bcd93db050b159d13a72fe13b226279ffe8d81 (87.517.460 B; 8 ayrı hunk, ileri/geri ve iki grup sırası birebir). 18/18 kontrollü Canvas satırı aynı adayda (740 müttefik/800 rakip) M11/M20/M22/M24/M36/M59: yanlış okçu/rear hasar yok, gerçek ön hasarlar, sabit efekt veya gerçek kalkan sahibi ve zincirin geçişi doğrulandı. Sahip-özel ZIP SHA/CRC doğrulandı. Doğal tam maç, Android, WebGL ve ortak dala aktarım açık; yalnız ayrı dal. Tekil görsel yamaları bu aday üzerine yeniden uygulama.

- **M59 / Ajan 1 + Ajan 5 + DOT → yerel kontrollü Canvas geçti.** Oyun yaması [f3db42e](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/f3db42eb61f1551be43b3f8f945240958c343694), `dot/phase28-m59-chain-handoff`, `qa/v317-full-audit/phase28-m59/chain-handoff.py`. Kaynak 79f029f… → 2a68bbd7de9afeeecabd1a6c5ed22c084a91574e41b003d57e65596c7dd19536, tam byte geri dönüş. 740/800 iki takım, 4 gerçek temasta el geçişi 13,0885→0 CSS px ve sonraki adım en çok 1,051 CSS px; 4 ayrı-koridor olumsuz kontrol aynı. .625 temas/.950 darbe, 27 HP, çekiş ve hedef ucu birebir. 16 özel önce/sonra karesi doğrulandı; fiziksel/WebGL/ortak aday yok.

- **M22 / Ajan 2 + DOT, 01:38:06 UTC → yerel kontrollü Canvas geçti.** Oyun yaması [05f1b23](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/05f1b23f11771e9147029e10adcccab2d1a89ca3), `dot/phase28-m22-owner-anchor`, `qa/v317-full-audit/phase28-m22/ayaz-owner.py`. Kaynak 79f029f… → 143437c77e929d2c7b05215c9080d1f334e669be1b05df17f173fd0c68fa80ef. 740/800, iki takım, 16 çift ve 1.056 eşli mekanik adımı; sekiz yanlış çizim 0 oldu; gerçek kırılma, kısmi emilim, doğal bitiş aynı. Özel Drive SHA/CRC doğrulandı. İkinci istemci yolu değişmedi ve test edilmedi, fiziksel cihaz ve ortak sürüm yok. M20+M24 aynı çizim satırı olduğundan kontrollü uyarlama gerekir.

- **M20+M24 / Ajan 5 + DOT → birleşik izole Canvas geçti.** [0d43c5a](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/0d43c5a6c03cc1b287642ae0bd12093347f372f0), `dot/phase28-m20-m24-ground`, `qa/v317-full-audit/phase28-m20-m24/ground-anchors.py`. Kaynak 79f029f…; izole 6c522e08b04c939e244c00723d99dbad5e4ad4b811bb7f6f945fc2f9a197775a. 8/8 gerçek kontrollü Canvas kıyası (740/800, iki takım), ayrı adaylara 144/144 atlas ve 16 hasar kaydı eş; 36.288 kaynak kontrolü, M04 korunuyor. Özel 8 ekranlık Drive ZIP SHA/CRC doğrulandı; doğal maç, fiziksel Android ve tüm ortak aday açık, ortak dala yazılmadı. M20/M24 tek birleşik hunk; ikisini ayrı ayrı üst üste uygulama.

- **M36 / Ajan 5 + DOT → kontrollü savaş geçti.** Oyun yaması [edfa37d](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/edfa37d36071d392478307a8d77b5a2f89621da0), `dot/phase28-m36-forward-target`, `qa/v317-full-audit/phase28-m36/forward-target.py`; exact 79f029f… → 6ff7692e5e1607384c0ff8fcb0f2a6687e10c7cbda70bbb02f86df23aaae3c0a. 740/800, iki takım 16 kontrollü eşli savaş. Gerçek Alize sıçramasındaki arkaya hasar/yanma 12 → 0. Geçerli yedek zırhlı 11, doğrudan öndeki Alize 13 (aynı ham 12,6 hasar); görsel korundu. Özel ZIP SHA/CRC doğrulandı. Ortak aday, doğal tam maç ve fiziksel cihaz açık.


### M54–M59 ilk kaynak denetimi
- Resmî **M19 Buz Muhafızı**: iki kalkan görseli üst üste; sağlam şerit kırık animasyonda kalabiliyor. Yedek görüntüyü tümden kaldırma. Eski M19 iş etiketiyle geçen Mühendis Nişancı resmî M34.
- **M54:** Yutulan hedefe ip bir kare kalıyor, motor sonraki adımda çekişi kesiyor. **M55:** Bağışık hedef kaynak sıralamasında altı yerden birini tüketti; gerçek maç/tasarım kararı açık. **M56:** İlk dost ölünce alan güçlendirmesi iptal olabiliyor; başka dost varken istenen davranış doğal maçta açık.
- **M57:** Geçerli saptırmada gelen mermiye dönük özgün temas çizimi eksik, genel işaret ve mekanik korunuyor. **M58:** Alıcının mekanik tutma kaydı var, çene çizimi yerel makbuz bekliyor, 6/6 geçerli alıcı örneğinde çizilmedi. **M59:** Temastan sonra zincir başlangıcı elden gövdeye atlıyor; hesaplanan 8–10 CSS px; izole kaynak adayı var, gerçek savaş testi açık.
- M01–M59 ilk inceleme turu tamamlandı. Tam görsel/FBX/cihaz kabulü değildir; M01 RED ve ortak aday kapıları açık. M20+M24 birleştirme kuralı 36.288 kaynak kontrolünü geçti, birleşik aday tarayıcıda denenmedi ve ortak dala yazılmadı.


- **M24 / DOT → kontrollü Canvas geçti, doğal maç ve birleştirme açık.** İzole gerçek görsel yama [30be73a](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/30be73a28b483d77f7b8817563fe3ae0352c934d), dal `dot/phase28-m24-fissure-anchor`, dosya `qa/v317-full-audit/phase28-m24/fissure-anchor.py`. Kaynak 79f029f… → aday cb361b9399740c7006af01be0c76fd2b929707074d0eaef5d22e6124cde3d595; 72 eşli Canvas vaka, 740/800, iki takım/üç koridor, 408 yanlış konumlu çizim → 0, 1.080 gerçek atlas çizimi her kolda. Hasar, kalkan, zayıflık ve olaylar birebir. Özel Drive ZIP SHA ve CRC doğrulandı. M20'nin aynı çizim satırındaki adayı ayrı çakışma kontrolü ister.


### M35–M53 ilk kaynak denetimi (2026-12-11 UTC)
- **M35/M53:** Caster koridoru değişirse mermi inişi/ip çizimi asıl hasar veya kök koridorundan ayrılabiliyor; bu koşulun doğal erişimi kanıtlanmadı. **M36:** Kaynak testinde 18 arka hedefe hasar/yanma vakası, 24 normal kontrol. **M37:** Gerçek mermi inişinin çizicisi kapalı; boş zemin inişi meşru. **M38:** Buz teması, geçersiz ilk ya da hiç isabet etmeyen hedefin eski yerinde kalabiliyor.
- **M39–M42:** Büyü Mührü ikinci temas çizimi, İkiz Kıvılcım ikinci mermi sunumu, Kor Çemberi sınır/gecikmeli iniş çizimi ve Kesilen Soluk saldırı-temposu işareti mevcut çizici rotasında ayrı görünmüyor; ilk efektler ve mevcut hasar/yetenekler korunacak. Gözle savaş kabulü yapılmadı.
- **M43:** 42 kaynak vakasının 12'sinde gerçek dost şifası değişmedi ama ışık yakındaki rakibe kaydı. **M44:** 54 kaynak vakasında 36 başarısız Ruh Payı'nda tamamlanma halkası; 18 geçerli kontrol. **M45:** Arka yarıya eski sınırda çizilen çağırma ışığı, Ruh Çağırıcı'nın ileri doğan kendi ruhuna yetişmiyor. **M46:** Zehir gerçekten düşmana uygulanıyor, çizimi yakındaki dosta bağlanabiliyor.
- **M47:** Başka şifacı tetiklediğinde parlayan Taze Filiz ve görünmeyen ilk geçerli kendi şifası. **M48:** Gerçek hasar yokken yüzde 40 eşiği pembe temas çiziyor, geçerli atılım ayrı. **M49:** Kaynak alıcı testinde 12 sahte yıldırım atlası; 12 gerçek etki kontrolü. **M50:** Tempo/yavaşlama alıcı pakette, özel marker yerel; genel mermi çizimi var. **M51:** Ana hedef tam canlıyken ikinci hedefin iyileştirme önceliği doğal tasarım teyidi bekliyor. **M52:** Gerçek kalkan değeri ve süre değişmezken kubbe geçici olarak altından maviye dönüyor.
- Yukarıdaki satırlar kaynak düzeyi. M06 iki yerel istemci gerçek aynı maça girdi; 353 eşleşen kayıt gözlendi, fakat M06 hazır ele gelmedi. Yerel gerçek iniş/ikinci koltuk ve yeniden bağlanma kabulü açık. M14'te açılış elinde Samuray yoktu; maç görseli kusur kanıtı değil.



### M22–M34 ilk kaynak denetimi (2026-12-11 UTC)
- **M22:** Kalkan gerçekten kırıldıktan sonra ortak çizici etkiyi yakındaki gövdeye kaydırıyor; 36 kaynak vakasında 6/6 kalabalık konum hatası. M23: Kehribar Şövalye'nin arşivden gelen iki darbe/karşı vuruş klibi, gerçek yönlendirme veya karşı isabete bağlanmamış.
- **M24:** Kutup çatlağı gerçek sabit konum yerine başka gövdeye bağlanıyor. İzole kaynak karşılaştırmasında 60 vakada boyut, 48'inde ayrıca x değişiyordu; 300 kontrol aynı. Tarayıcı A/B düzeneği hazır; gerçek görüntü onayı bekliyor.
- **M25:** 25→29 özel poz geçişi yeni regresyon değil, eski arşivde de var; görsel sıçrama doğal savaşta doğrulanmadı. M26: Taş Devi teması elin en aşağı pozundan önce; eski yeniden eşleme yere teması kanıtlamadı.
- **M27:** Zararsız süre dolumu ve gerçek kırılmanın kubbe kapanış kareleri 24/24 aynı, hasar ve ek patlama ayrı. M28: Hedef kaçtığında veya havuz sınırı dolduğunda havuz oluşmuyor ama 24 numaralı görsel koşulsuz üretiliyor.
- **M29:** Kaynak aktarım testinde hedef ölünce ana istemci kökü çizmezken ikinci istemci eski zeminde çizdi. M30: İlerleyen alev çizimi kapalı; mevcut sabit atlasın en parlak karesi gerçek hasardan yaklaşık .625 s sonra. Gerçek savaş estetiği açık.
- **M31:** Altı karma vakada buz bağışık hedefe çizilirken başka hedef hasar aldı; altı tam bağışıklık vakasında hasarsız temas çıktı. M32: Geçerli ok/işaret çağrıları ortak kapatma sonrası çizilmedi ve yalnız M03 için geri açılmış. M33: İki arbalet oku ve isabetin eski çizicileri no-op, ayrı atlas çalışıyor. M34: Mühendis Nişancı (eski M19 iş etiketi değil), en belirgin çizgi isabet kontrolünden sonra eski konumu gösteriyor; hareketli hedefte gerçek maç RED henüz yok.
- Bu satırların tamamı ilk kaynak/varlık denetimi; görsel onay, yeni ortak oyun yaması veya fiziksel cihaz kabulü değildir.


- **M11 / DOT → kontrollü Canvas onayı, doğal maç açık.** İzole gerçek oyun düzeltme tarifi: [86d64b2](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/86d64b217fdff364ca814645cce218b97a0ec7f9), `dot/phase28-m11-counter-target`, `qa/v317-full-audit/phase28-m11/counter-target.py`. Kaynak 79f029f…; birebir aday 3edde102865496dbba48c1020dde1a7c77314cc50cff4a44b003fc0330aa7402. 48/48 kontrollü stok/aday Canvas çifti, 740/800, iki takım, üç koridor. 12 yanlış okçu hasarı iptal, 12 geçerli yakın dövüş yedeğine aynı anda −16, 24 geçerli kontrol aynı. Güvenli Drive kanıtı doğrulandı. Ortak dala alınmadı; doğal maç teyidi ve iki elli animasyon ayrı.
- **M05 görsel kanıt paketi doğrulandı.** Çift hedef gerçek yerel maç kanıtı özel Drive yedeğinde. İptal denemesinde iki gerçek bırakış oldu ve Alize isabet etti ama hiçbir sersemletme oluşmadı: tetiklenmeyen düzenek, oyun hatası veya iptal onayı değil.

- **M11, yeni hedef seçimi adayı — TEST BEKLİYOR:** Dövüş Ustası karşı vuruşu, önceki yakın hedef darbe öncesi ölürse menzilli rakibe dönüyordu. En yakın hedef yedeği artık hazırlıktaki mevcut menzilli filtresini kullanıyor. Stok 18/48, `3edde102865496dbba48c1020dde1a7c77314cc50cff4a44b003fc0330aa7402` izole aday 48/48 kaynak vakası (iki takım/üç koridor). Doğal maç/görsel ve ortak sürüm açık; özel kanıt SHA doğrulandı. Arşivdeki iki elli poz ayrı iş.
- **M05, gerçek iki hedef yerel maç:** 740×360 otorite / 800×360 ikinci istemci. İki gerçek kart bırakışı ile Alize bir özel hamlede iki Okçuya 18 ve 11 hasar verdi; aynı anda tek atılma. İptal ayrı senaryo. Canlı sunucu/fiziksel cihaz kabulü değil.

- **M07, rakip tünel izi kök nedeni:** Önceki yerel Canvas kaydında her rakip vakasındaki 16 hareketli toz çizimi 0 olur; sabit giriş ve gerçek çıkış değişmez. 96 kaynak/ablasyon kontrolü yerel ve aynalanan takım kuralını doğruladı. Ağ görüntüsünde tünel sahibi taşınmadığı için dost izinin iptal sonrası kalması ayrı ve görsel olarak açık. Eski aday saklanır, yeni ortak kabul yok.

- **M02, darbe geometrisi:** Aynı stok 79f029f… üzerinde 48 kontrollü Canvas vakası/2.592 adım, iki boyut, iki takım, üç koridor. 24 gerçek darbe karesinde kalkan ayak hizasından 13,09–14,11 CSS px yukarıda. Mevcut kalkan bilekte; tam kol uzanması ve en iyimser kalkan açısıyla bile sabit omuzla 4,95–5,56 CSS px açık kalıyor. Gövdeyle eşleşen poz gerekiyor; ürün yaması yok. Özel ZIP bütünlüğü doğrulandı.
- **M05, yeni 740 doğal kontrol:** 62,96 oyun saniyesi, iki gerçek kart bırakışı, üç özel isabet (her biri −18), 3 karşılık gelen hareket efekti, hata yok. İkinci hedefe uygun rakip oluşmadı; ikinci isabet ve iptal doğal senaryo olarak açık. Özel ZIP bütünlüğü doğrulandı. Ürün yaması yok.

- **M01, eşli poz denemesi RED:** Gerçek iki hazır çizim dizisinin dönüşümlerinde, taban ve silah sabitken tek karede örtüşme yaklaşık %45 → %13’e inebiliyor; aynı iki poz sonraki karelerde %58’e çıkarıyor. İncelenen açı ailesinde %25 sınırında kalmak 40 ms’de en az 3,25–4,60 CSS px ek baş konumu değişimi gerektiriyor. Karşılaştırma animasyonu değiştirmedi; başka poz aileleri test edilmedi.
- **M06, çevrim içi takipçi kök nedeni:** Ana istemci birim/animasyon evresini gönderiyor ancak pozitif isabet ile saldıran birim/hamle seri numarasının bağını göndermiyor. Kontrollü kaynak testinde isabet iki Bulut Dalgıcı arasında değiştirildiğinde takipçinin gördüğü veri aynı kaldı. Kalkanın tamamen emmesi gerçek darbeyle aynı patlamayı üretir; kısa ömürlü efekt yeni bağlantıda geri gelmeyebilir. Yerel aday korunuyor, takipçi ve yeniden giriş kabulü açık.
- **M05, 20/20 kontrollü kaynak kontrolü:** İkinci hedef seçimi, menzil dışı vuruşun kesilmesi, ölen hedefin yerine geçerli hedef ve yedeksiz iptal geçti. Önceden kaydedilen gerçek ilk temas konumları kullanıldı; ikinci hedef ve iptal sahneleri sentetik kontrol, tarayıcı görsel onayı sayılmaz.
- **M01:** 800 alt koridor stock izinde yakın askerin takım içi derinliği +5,80756 CSS karşısında aynı anda gelen −6,48 yan konum ofsetiyle çakışıyor. Gerçek t45–47 adımları yan ofset karışımıyla birebir eşleşiyor; t70’te aynı düşman durma çizgisi, t90/97’de pozun başları üst üste getiriyor. Doğru çizim sırası ve güncel poz önbelleğinde de oluyor. Çıkarılmış tek-terim karşılaştırması nedeni ayırdı. Ayrı 202 adımlık gerçek Canvas ölçümünde flank yönü −1, katkı −6,480 ve crowd 0 doğrudan gözlendi; t89 baş mesafesi 14,10, t90/t97 — aynı X ve doğru katman — 4,89/4,83 CSS px, yeni çizim serileri. Ürün çözümü ve ayak/kılıç görsel kabulü yok.
- **M02:** Genel `tau` darbe anında gerçekten .35→0 değişiyor, fakat özel FBX kalkan anahtarı `bulkGrip` ağırlık 1 ile kol matrisini üstüne yazıyor. 16 gerçek darbe karesinde kalkan farkı <.000009 CSS px, normal 432 satır aynı; zamanlama adayı RED. Darbe anahtarı görseli açık.
- **M03:** İskelet atlası hazır değilken bağımsız özgün sprite çiziliyor; eski ok çizeri kemik matrisi olmadan çıkıyor. Kontrollü gerçek Canvas 232 stock yedek/gövdeli ve 232 hazır kontrolle ayrıldı; adayın etkisi bu koşulla sınırlı. Eski Android’de doğal atlas arızası kanıtlanmadı.
- **M04:** Canlı ve aynı koridordaki eski hedef kalkışta önde mi diye tekrar kontrol edilmiyordu; sıçrama bu nedenle arkayı seçiyordu. 48 kayıtlı gerçek başlangıcın bağımsız motor tekrarı: `b1f8931` adayından yalnız ön-yön şartı çıkarılınca 24 arka isabet geri geldi; 24 geçerli ön/sonradan kaçış kontrolü aynı. Yeni tarayıcı koşusu değil; özel kanıt arşivde. Birleşik aday açık.
- **M05:** İlk doğal isabet geçişi eski kanıt. İki istemcili yeni kontrol aynı odaya girdi, fakat Alize sahaya hiç çıkmadı; ikinci hedef/iptal tetiklenmedi. Test düzeneği eksikliği, ürün hatası veya kabul değil. Sıradaki koşulda gerçek el/kart bırakışı kontrolü eklendi, fakat Chromium ilk sayfada çöktü; oyun tetiklenmeden durdu. Kaynakta arıza kanıtı yok.
- **M06:** Eski atlas REC aralığı boşken gerçek hasar sonrası motor REC’e geçiyor. Yalnız aralığı açan karşı-olgu 24 emme/boşa hamlede yanlış kare üretir; gerçek hasara bağlı per-cast aday 12 isabette çalışıyor, 36 kontrolde yeni kare yok. Yerel Canvas; çevrim içi ikinci koltuk açık.

Ayrı entegrasyon dalında 20 yamalı `3dec8bf7846d4bc12e13eeffdadb88d64d12eb437898920fb58e78b61dcb64a0` hazırlanmış ama kabul edilmemiştir; 79f kök neden matrisiyle karıştırılmaz.

**Zorunlu kök neden kapısı:** Önce gerçek RED, tetikleyici, kaynak kod/varlık ve ayrı kontrol. Sonra en küçük güvenli yama, aynı koşul GREEN, regresyon ve görsel işlerde 740×360/800×360 önce/sonra. Kök neden kanıtlanmadıysa açık bırak; belirtiyi örten aday birleştirilmez.

- M02 Ağır Zırhlı zamanlama adayı **REDDEDİLDİ**: 740/800 masaüstü Canvas, 32 eş senaryo/1.728 adım. Hasar, siper ve kesilme korunuyor; gerçek darbe karesinde kalkan inişi iyileşmedi. Özel görsel kanıt saklandı. Oyun değişmedi.

- M01 görsel kalkan V3 `944464f7050a1311589e86e17babd619c6e942d1f72daad2adfb8ed675b52b2c` **REDDEDİLDİ**: 740/800 gerçek Canvas 202 eş motor adımı ve 18 aktif kalkan çizimi; hasar, sayı, mezar, ayak ve kılıç korundu. 800 kritik kare yeni duruşu çizmedi; 740 omuz/kalkan örtüşmesi sürdü. Özel Drive görsel kanıtı doğrulandı; SHA-256 `e950f5c49d5f8e3f3d9f104cfe55d7e8ce26f1468ae1f8932e050e4a6fce0457`. Ürün commit’i, ortak değişiklik veya M02 başlangıcı yok.

- Küçük görsel/metin ve rapor işleri duraklatıldı. Çalışma referansı `qa/phase28-independent-integration` [`6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28). Bu Git ucunun son adımı sosyal profil/kupa oturumu kontrolüdür; dokuz yamalı HTML SHA-256 `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73` (87.515.930 bayt) birebir yeniden üretildi; tam oyun ve cihaz kabulü açık. Sekiz yamalı öncül `a0ebe7da927b7ad358116b6f4578a3f4b0cf4da50bdd8539b38d85d53eca352d`; M01 denemesi ana adaya alınmış sayılmaz.
- Ajan 1 M01 tam hareket/görsel kabulü; 2 savaşta okunur minyon/atlas; 3 savaş motoru/çizim; 4 dokuz mod ve exact aday; 5 yerel gerçek istemci eşleşme/rejoin/sonuç; 6 Android özel derleme/cihaz performansı.
- Bağımsız dalın yeni ucu [67d3f29](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/67d3f299a6e58abcf82c81deb5da3774e0efd288): G08 kaynak QA (180+18 kontrollü vaka); HTML kimliği aynı, yeni oyun yaması veya görsel onay değil.
- Ajan 5 iş dalı: `dot/phase28-p0-online`, bağımsız Git tabanından açıldı. Yeni yama commit’i henüz yok.
- Dokuz modun her birinde en az bir doğal terminal sonuç var: 9/9 sınırlı kapsam. Bir kısmı tek genişlik ve tek sonuç, Kupa/Sancak yerel iki istemci ve benzetimli kupa, Kolosus solo. Android, 2v2, canlı, tüm sonuçlar ve yayına kabul ayrı.
- Ajan 1 M01: `b36dba9a159cec5c60876cb0dd617f61eb36bff77d3cfedce65f3a5942173dbe` Canvas dar aday, tam kabul **TEST BEKLİYOR**. 740/800 eşli 202+146 = 348 oyun adımı aynı; eş kaybında poz yaklaşık 1 saniyede geri döndü. 800'de başa baş örtüşmesi kısmen azaldı, 740 farkı sınırlı, omuz/kalkan örtüşmesi açık. V1 kapsam hatası RED. V2 oyun commit'i/birleştirme yok; özel kanıt CRC/SHA doğrulandı (`e79e09d9f57d910dcc9dd13e3b1e6450690cddd3c754d533b17e6b173659d361`). M02’ye geçilmedi.
- Gerçek 2v2 **TEKNİK ENGEL**: exact adayın kuyruğu `partySize:2`; mevcut yerel test sunucusu iki koltuklu. Eski dört koltuk düzeneği farklı HTML ve insan eşleşmesi kanıtı değil.
- Ortak/ana dal, canlı ve Play korunuyor. Fiziksel Android, gerçek GPU ve canlı test yerel sonuçtan ayrı.

### Dokuz yamalı P0 özel HTML yedeği

`79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`, 87.515.930 bayt: üç ZIP ve birleştirme aracı. Dört uzak Drive SHA ve boyutu yerelle eş, izin yalnız sahip, yerel ZIP CRC ve birleşen HTML hash doğrulandı. Bağlantılar özel dizinde; APK/AAB veya fiziksel cihaz kabulü değil. Ayrı A11 ve orta koridor adayları bu yedekte yok.

- `Arena_Faz28_Dokuz_P0_Birlestirme.zip` · 7.396 bayt · `56b0fcfbde20692fdf989de23c7caf78f2ceaa1d1007d2fc059505f7b0f6dac7`
- `Arena_Faz28_Dokuz_P0_Part_01.zip` · 21.316.008 bayt · `29e0ccbfd87784bf2f7b9803eab20ac4d0832d332e7d1fe86f97653113169f08`
- `Arena_Faz28_Dokuz_P0_Part_02.zip` · 21.805.098 bayt · `802653d35d492e43bc227618ede5deddcfa824658ae38ee18228c2e4ab25f946`
- `Arena_Faz28_Dokuz_P0_Part_03.zip` · 20.348.094 bayt · `de0dab8fef0caf1b389ea88716211009d0e29cc0c743659b4d1524289a30c8c4`

## Önceki Faz 28 iş takibi

**Taban HTML SHA-256:** `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`. Sefer + Yankı bileşimi: `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`.
**Güncelleme protokolü (R1.2):** Ajan kendi dalına yazar; merkezi dosyanın tek yazarı koordinatördür. Her push bildiriminde GitHub'dan SHA, zaman ve dosyalar geri okunur; görev değişiklikleri iş tablosuna yazılır. Geçmiş kayıtlar tam SHA ile tekilleştirilir; çakışmada son blob tekrar okunup yalnız eksik satır eklenir. Açık test veya reddedilen aday kuyruğa alınmaz. “ENTEGRE EDİLDİ” satırı hangi izole adayın kabul gördüğünü ayrıca belirtir. Çıktının fiziksel cihazda alınmadığı her durumda tarayıcı/kaynak ile sınırlı kabul edilir.

**Drive:** Depo herkese açık. Sahip erişimli yedeklerin özel bağlantıları bu dosyaya kopyalanmaz; satırda yedeğin varlığı belirtilir ve bağlantı özel teslim kaydında tutulur. Erişim izinleri değiştirilmez.

| Ajan / iş | Dal | Durum ve sonraki adım |
|---|---|---|
| 1 / M01, sahne geçişi | `dot/phase28-m01-motion`; `dot/phase28-scene-lifecycle` planlı | TEST BEKLİYOR: M01 gövde kabulü ve sahne geçişi 800×360 |
| 2 / A03–A14, Deste | `dot/phase28-art` | TEST BEKLİYOR: yalnız seçili grup kartı dar adayı; A14 düşük okunurluk RED |
| 3 / savaş | `dot/phase28-combat` | TEST BEKLİYOR: G03 refakatçi sırası gerçek çizim; G09 adayları RED |
| 4 / ödüller, UI birleşimi | `dot/phase28-systems`; `dot/phase28-ui-followup-merge` planlı | GELİŞTİRİLİYOR: birleşik UI smoke; aday `a3fb7defeb4084006684f3438ce3f964bbcb7a198d4ac1b878b8c68de7b5c2e0` |
| 5 / modlar | `dot/phase28-online-modes` | GELİŞTİRİLİYOR: Karanlık Geçit QA teslim edildi; sonraki mod hazırlanıyor |
| 6 / Android, birleşim | `dot/phase28-android-performance`; `dot/phase28-verified-merge`; `dot/phase28-android-package-gate` | TEKNİK ENGEL: onaylı sürüm ve özel yerel cihaz paketi yok |

**Görev devri:** 1, 2, 3 ve 6 numaralı işlerin eski ajan oturumu yeni oturumda görünmedi; yeni ajanlar önceki dalı ve aynı kanıtı devraldı. 4 ve 5 mevcut görevde kaldı. Kayıt dalı dışında birleştirme yapılmadı.

## Oyun yamaları ve birleşik adaylar

### dedb76b · M21 Altın Muhafız: hedef yoksa sahte kalkan kubbesi
- **TEST BEKLİYOR** · Önceki turda yerel test edildi, M01’den başlayan yeni kök neden sırasına kadar tutuluyor · Ajan 3 · 2026-12-11T00:21:18Z · `dot/phase28-combat`.
- [`dedb76b4d6e097f44e61a7605c6f955ad4e5c954`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/dedb76b4d6e097f44e61a7605c6f955ad4e5c954) · `qa/v317-full-audit/phase28-combat/m21-shield-grant-fx.py` · kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`, aday `a666d972f48b4a4466e5f6d9dd10a1a28ce50a942847c2e607924e8a06f10b30`.
- 740/800 Canvas 16 çift/32 koşu/1440 adım. Cast sırasında hedef ölünce stokta asıl kalkan oluşmuyor, genel atlas 26 yine çiziyordu: 100→0 sahte çizim. Geçerli ve tam HP’de gerçek kalkan 200→200; hedef/HP/mezar aynı. Kendi hedefi kaynak kontrolü, cihaz/ortak yok. Özel kanıt SHA-256 `cbd2cc7edc7251d075f2e284de9e377b1d1e53de038cc68bfdffb6e467573afd`.

### d64c7b5 · M20 Alev Bekçisi patlama merkezini koru
- **ENTEGRE EDİLDİ (bağımsız aday, kaynak doğrulaması)** · `80796b2…`. Zemine sabitleme koşulu, genişletilmiş ortak blokta mevcut. Yeni maç veya fiziksel kabul değil.
- Önceki kayıt: · İzole çizim yaması · Ajan 3 · 2026-12-11T00:13:40Z · `dot/phase28-combat`.
- [`d64c7b5e5389efc6ebf1a2282b73f9eca847ee40`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/d64c7b5e5389efc6ebf1a2282b73f9eca847ee40) · `qa/v317-full-audit/phase28-combat/m20-ember-fixed-world.py`.
- Kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `329acc7d9a16d6ae092bc137f042072ac7272ad810b26758e4dcd08897fc9771`.
- 740/800 kontrollü Canvas 16 çift/32 koşu/1.344 adım. Kök neden: sabit patlama çizerken ortak çizici yakındaki ilk birime bağlanıyordu. Yanlış bağlanan 64 kare→0; 288 çizim sayısı, gerçek hasar/koruma, aura ve görsel varlık aynı. Kalabalık yaklaşımı isabet sonrası kontrollü. Özel ZIP SHA-256 `7f4152af9a60902674f8a88f4c481f997c03bf44821f30ded9af171e016710ce`. Doğal tam maç, Android ve ortak aday ayrı.

### 30458af · M18 Buz Şövalyesi: sahte buz teması
- **ENTEGRE EDİLDİ (bağımsız aday, kaynak doğrulaması)** · `30458af` yamadaki Buz Şövalyesi: doğrulanmamış temasta sahte buz. `80796b2…` byte doğrulaması; yeni doğal maç/Android kabulü değil.
- Önceki kayıt: · İzole çizim yaması · Ajan 2 · 2026-12-11T00:02:29Z · `dot/phase28-art`.
- [`30458af59da6045217ab91ed69ca8b7985ca3990`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/30458af59da6045217ab91ed69ca8b7985ca3990) · `qa/v317-full-audit/phase28-m18-contact/m18_contact_receipt.py`.
- Kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `fab461a9bc0f9208149aa5dc30c992d52663f19c9d1b95690c39be9a034ab35a`.
- 740/800 kontrollü gerçek Canvas 60 eşli senaryo, 5760 eş motor adımı. 12 etkisiz bağışıklık senaryosunda 492 sahte çizim→0; 48 geçerli temas/emme/yeni tempo/iptal kontrolü, hasar ve 27 orijinal FBX anahtarı aynı. 740 dost/800 rakip kareleri gözle. Özel ZIP SHA-256 `5469704cba5874e127e9cc40ece2ab8f64b346376c5490a8c7a911f2d4e2c2b9`. Birleşik aday, Android ve mevcut bağışıklık-tempo kuralı ayrı.

### 7f1b879 · M16 İskelet Savaşçı: Son Kemik temas işareti
- **ENTEGRASYONA HAZIR** · İzole görsel yama · Ajan 3 · 2026-12-11T00:01:42Z · `dot/phase28-combat`.
- [`7f1b8794eb39e22d7b9c104b39245d800b9fe152`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/7f1b8794eb39e22d7b9c104b39245d800b9fe152) · `qa/v317-full-audit/phase28-combat/m16-son-kemik-cue.py`.
- Kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `9ef78f98de8386d32d78c002f6749ad827f83897ab30c5352925147c6d12c986`.
- 740/800 gerçek kontrollü Canvas 20 eş çift/40 koşu/2280 adım. Sekiz gerçek −2 isabette eski yönlü işaret, 72 çizim; 12 koruma/hedef yok çiftinde çizim yok. Mezar, asıl hasar, yön ve kayıt değişmedi. Özel kanıt ZIP SHA-256 `fedc8b8024261e57a93ec33ff964541ed39ca6bc8add9269e221c24146347fe9`. Birleşik aday, doğal maç ve fiziksel test ayrı.

### c83d155 · M10 Kızıl Düellocu: doğrulanmış temas efekti
- **ENTEGRE EDİLDİ (bağımsız aday, kaynak doğrulaması)** · `80796b2…`. Aynı isabet işareti: bildirim, ekleme ve görsel süzgeç mevcut; komşu satırlar değişmiş. Yeni maç veya fiziksel kabul değil.
- Önceki kayıt: · İzole çizim yaması · Ajan 4 · 2026-12-11T00:00:02Z · `dot/phase28-systems`.
- [`c83d15551407ba21dbe2e71b6feed1c15160e813`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/c83d15551407ba21dbe2e71b6feed1c15160e813) · `qa/v317-full-audit/phase28-systems/m10-duel-mark-render-receipt.py`.
- Kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `6fbb88223ef935449510874c20ae255ba85be37c19b65d478e73ece4e06c58cc`.
- 740/800 kontrollü gerçek Canvas, iki takım/üç koridor, 36 eş vaka/1692 eş adım. Boşa çıkan 228 çizim→0; geçerli ve kalkan emilimli 456→456. Hasar, işaret, konum, evre ve HUD korunuyor. Özel kanıt ZIP SHA-256 `01cb26932417e002db0fdaef9ffb93d0bd18cbfdff74f616b8426456d0d095a4`. Birleşik aday/tam doğal maç/fiziksel cihaz ayrı.

### 1aacbe5 · M03 Orman Okçusu: yedek yay çiziminde doğru ok çıkışı
- **ENTEGRE EDİLDİ (bağımsız aday, kaynak doğrulaması)** · `1aacbe5` yamadaki Orman Okçusu: yedek yay tutuşu ve ok çıkışı. `80796b2…` byte doğrulaması; yeni doğal maç/Android kabulü değil.
- Önceki kayıt: · İzole çizim yaması · Ajan 2 · 2026-12-10T23:53:07Z · `dot/phase28-art`.
- [`1aacbe520b6a9fa374070d348f02ba9b3550e62d`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/1aacbe520b6a9fa374070d348f02ba9b3550e62d) · `qa/v317-full-audit/phase28-m03-legacy/m03_legacy_grip.py`.
- Kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `85f19b492866f36733e82e4ce6915664bf0f71a98e706100f84eea81bfce721b`.
- 740/800 kontrollü gerçek Canvas, iki takım, 8 eş senaryo/464 adım. Sağlam yay 36→36, atlas okuma hatasında yedek görünür okçu 0→36 gerçek ok çizimi. Ok gerçek görsel tutuş noktasından çıkıyor, hasar ve yavaşlama aynı. İlk yanlış başlangıç V1 reddedildi. Özel kanıt ZIP SHA-256 `b16d43ebe57d2ddb8ac47a822d7d866195d6a2d3c7e7c14ec241d83fd70558d0`. Fiziksel Android/WebGL/doğal yükleme kesintisi ve ortak aday ayrı.

### d1a2eb5 · M07 Toprak Yarıcı: rakibe yeraltı hareket izini gösterme
- **ENTEGRE EDİLDİ (bağımsız aday, kaynak doğrulaması)** · `80796b2…`. Rakip yeraltı izini çizmeyen koşul (tek eşleşme). Yeni maç veya fiziksel kabul değil.
- Önceki kayıt: · İzole çizim yaması · Ajan 4 · 2026-12-10T23:52:32Z · `dot/phase28-systems`.
- [`d1a2eb569d4b7f2098a7fe5b3550532861c43a91`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/d1a2eb569d4b7f2098a7fe5b3550532861c43a91) · `qa/v317-full-audit/phase28-systems/m07-tunnel-render-guard.py`.
- Kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `8bb4b6bd99c4f34d80fe8e444ffc765e33511a29234ff3bb7750bb4075d93ebd`.
- 740/800 gerçek kontrollü Canvas, iki takım/üç koridor, 12 eş senaryo/552 eş adım. Rakipte hareketli yeraltı izi 96→0; dostta 96→96. Sabit giriş uyarısı, çıkış ve hasar korunuyor; ekranlar incelendi. Özel kanıt ZIP SHA-256 `b7b0e158b83b225be88979b0a30df98d6c2a791ac9f0e9ee9fed28c6e07cbb93`. Tam doğal maç, fiziksel cihaz ve ortak entegrasyon ayrı.

### b1f8931 · M04 Koçbaşı: kalkışta ön hedefi doğrula
- **ENTEGRASYONA HAZIR** · İzole oyun yaması · Ajan 3 · 2026-12-10 23:49:41 UTC · `dot/phase28-combat`.
- [`b1f89310b7af1faf5c9c6c7f0c473c5936b97797`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b1f89310b7af1faf5c9c6c7f0c473c5936b97797) · `qa/v317-full-audit/phase28-combat/m04-launch-forward.cjs`.
- Kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `2d3680229e83244aff5e10f32802eb87a167f4339e35d4cfd4fb9c15c49b0b3e`.
- 740/800 gerçek yerel Canvas: 96 kontrollü koşu, 4.128 adım, iki yön/üç koridor. 12/12 arkaya kaçışta arka isabet ve sahte iniş yok; 12/12 geçerli ön hedefe aynı zamanda vuruldu. 24 geçerli ön hedef/kalkış sonrası yön değiştirme kontrolü korunuyor. Alize hareketi, mevcut hasar oranı ve iniş alanı değişmedi.
- Özel Drive kanıtı SHA-256 `16711cc2877af37ac3f75d9fa262dbbdba69cc4b5e7c262f9a04ed7281e398c2`. Tam doğal maç/Android/WebGL/ortak sürüm ayrı.

### 323e721 · M06 Bulut Dalgıcı gerçek isabet inişi
- **ENTEGRE EDİLDİ (bağımsız aday, kaynak doğrulaması)** · `323e721` yamadaki Bulut Dalgıcı: doğrulanmış isabette Canvas inişi. `80796b2…` byte doğrulaması; yeni doğal maç/Android kabulü değil.
- Önceki kayıt: · İzole oyun yaması · Ajan 6 kaynak teşhisi, Dot yama/test · 2026-12-10T23:48:44Z · `dot/phase28-m06-landing`.
- [`323e721afe7c6bc54213770d1c1d5953ca8c46e8`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/323e721afe7c6bc54213770d1c1d5953ca8c46e8) · `qa/v317-full-audit/phase28-m06/m06-confirmed-landing.py`.
- Kaynak/geri dönüş `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `ce02f6280bb76517dbbfcbba6e01b8cf24e2bc109ab77fee350fa19836690a8b`.
- 740/800 gerçek masaüstü Canvas kontrollü savaş, iki takım ve üç koridor: 48 eşli senaryo, 2.112 adım, 12 pozitif isabetin her birinde 41–47 kareleri, 36 olumsuz kontrolde yeni kare yok. Hasar, hedef, konum ve mevcut görseller korunuyor; ortak sürüm, tam maç, fiziksel Android/WebGL açık.
- Özel Drive yedeği doğrulandı; SHA-256 `8cf5e555989777d2a16a19c69f210ae57f5219d6513ec582508fa9db6cda641f`.

### 63f44aa · Orta koridor M01 konumunun tekrarlanabilirliği
- **ENTEGRASYONA HAZIR** · İzole oyun yaması tarifi, ortak adayda değil · Ajan 3 · 2026-12-10 23:32:14 UTC.
- Dal: `dot/phase28-combat`; [`63f44aaa55b5a5fa2be5197ff7bd85c568cf5601`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/63f44aaa55b5a5fa2be5197ff7bd85c568cf5601).
- HTML girdi `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday `ba9f4095c57beca223dd006654b6dfac1c5268458d0882411c20575e47ac78f5`. Yalnız orta koridor M01, görsel faz ve savaş RNG aynı, kaynak birebir geri alınabiliyor.
- Yerel Canvas: 740/800, 16 koşu, 4.800 adım, 64 gerçek kart hamlesi. Stok tekrarda aynı hedefte 0,0042 konum farkı; aday tekrarda yok. Orta koridor 44 isabet her koşuda aynı; üst/alt karşılaştırması aynı ve 600 M01 örneğinde yeni alan yok. Eski 88/89 HP farkı, fiziksel Android ve canlı kabul ayrı.
- Dosya: `qa/v317-full-audit/phase28-combat/g02-m01-stable-slot.py`. Drive özel kanıt ZIP’i SHA-256 `b5e08c30c7160eb2f12532ac1f811e56e1fc24d59efec3855dac3a53a256d453`.

### b401669 · P0 A11 Donuk Mızrakçı’nın gerçek hasar tepkisi
- **ENTEGRASYONA HAZIR** · Oyun yaması · Ajan 2 · 2026-12-10 22:22:58 UTC
- Dal: `dot/phase28-art`; commit: [`b4016690dae33b37fd74a1bfefff44542469c349`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b4016690dae33b37fd74a1bfefff44542469c349).
- Kaynak/geri dönüş: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday: `2c5a58652b047026c5d9843ee1088bf6fe448fd6cf80b58b5aee233fcd79705a`.
- Test: 740/800 72 eşli sahne, 3.600 aynı motor adımı, 3.168 diğer çizim değişmedi. 12 gerçek −22 isabet aynı anda; tek kare yerine mevcut sekiz kare, ölüm/mezar değişmedi. Görseller incelendi; doğal tam maç, fiziksel WebView ve WebGL kabulü değil. Ortak kaynağa alınmadı.
- Drive: doğrulanmış özel sahip yedeği SHA-256 `7937c17ebde3e6957fd807a545d27d7515c4d9e1aad5ca2e13225aaeba628f9d`.
- Dosya: `qa/v317-full-audit/phase28-a11-hurt/a11_hurt.py`.

### e815784 · P0 orta koridor yakın dövüş takılması
- **ENTEGRASYONA HAZIR** · Oyun yaması, izole test kapsamı · Ajan 3 · 2026-12-10 22:22:16 UTC
- Dal: `dot/phase28-combat`; commit: [`e815784246e2691dadc0520e9e996b8ac2658f03`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/e815784246e2691dadc0520e9e996b8ac2658f03).
- Kaynak: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday: `1f268288d76f7c73805b18806451941bdccc2b1b4d60d9ae9aafe55fd6407d98`.
- Test: 740/800 112 gerçek motor fixture, 2.688 adım; iki takımda takılan aynı menzilde artık vuruyor, −23 hasar. Menzil dışı/diğer koridor/hedef kontrolleri geçti. Dört doğal kalabalık savaş görüntüsü; biten doğal maç, fiziksel ve canlı test değil. Ortak kaynağa alınmadı.
- Drive: doğrulanmış sahip yedeği SHA-256 `c1810df69c934f3a3aaa269cda4372bd1fb7dcbc1ae9cfa5f32e5370d70a1792`.
- Dosya: `qa/v317-full-audit/phase28-combat/p0-middle-slot.cjs`.

### 1284311 · Sefer, Yankı, Sezon, Kupa Yolu ve Gökyüzü doğrulanmış izole birleşimi
- **ENTEGRE EDİLDİ** · Birleşik aday üreticisi ve regresyon · Ajan 4 · 2026-12-10 22:05:40 UTC
- Dal: `dot/phase28-ui-followup-merge`; commit: [`128431165b4946c68e73b76165e1d6d3981fda77`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/128431165b4946c68e73b76165e1d6d3981fda77).
- Girdi ve ters dönüş HTML: `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`; aday: `a3fb7defeb4084006684f3438ce3f964bbcb7a198d4ac1b878b8c68de7b5c2e0`.
- Test: 7/7 birleşik suite, iki ekran boyutu; doğal Sefer/Gökyüzü, Yankı 1→2, Sezon/Kupa kayıt regresyonu. Fiziksel, canlı ve Play yok. Yeni bağımsız P0 tabanına körlemesine aktarılmaz.
- Drive: Özel sahip yedeği doğrulandı, SHA-256 `cf84392b1df81b8c0d7a2779e50308137c85f263eeaadb7328afab185af8c359`.
- Dosyalar: `qa/v317-full-audit/phase28-ui-followup/README.md`, `qa/v317-full-audit/phase28-ui-followup/RUNTIME.json`, `qa/v317-full-audit/phase28-ui-followup/accept.py`, `qa/v317-full-audit/phase28-ui-followup/check-tween.cjs`, `qa/v317-full-audit/phase28-ui-followup/compose.py`, `qa/v317-full-audit/phase28-ui-followup/manifest.json`, `qa/v317-full-audit/phase28-ui-followup/prior_compose.py`, `qa/v317-full-audit/phase28-ui-followup/run-smoke.sh`, `qa/v317-full-audit/phase28-ui-followup/runtime_stream.py`, `qa/v317-full-audit/phase28-ui-followup/season_patch.py`, `qa/v317-full-audit/phase28-ui-followup/sky_patch.py`, `qa/v317-full-audit/phase28-ui-followup/smoke/echo.py`, `qa/v317-full-audit/phase28-ui-followup/smoke/season.py`, `qa/v317-full-audit/phase28-ui-followup/smoke/sefer-740-settled.py`, `qa/v317-full-audit/phase28-ui-followup/smoke/sefer-740.py`, `qa/v317-full-audit/phase28-ui-followup/smoke/sefer-800.py`, `qa/v317-full-audit/phase28-ui-followup/smoke/sky.py`, `qa/v317-full-audit/phase28-ui-followup/smoke/trophy.py`, `qa/v317-full-audit/phase28-ui-followup/test_compose.py`, `qa/v317-full-audit/phase28-ui-followup/trophy_patch.py`.

### c5be1eb · Kupa Yolu makbuzunda gerçek parça miktarı
- **ENTEGRE EDİLDİ** · Oyun yaması · 4 · Sistemler / ödüller · 2026-12-10 21:41:29 UTC
- Dal: `dot/phase28-systems`; commit: [`c5be1eb8868035b709441a442b60a0e0ac7682fe`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/c5be1eb8868035b709441a442b60a0e0ac7682fe).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `e36719358c941e88cff81fcc935f99c752b7fad71a3edf01f7f99858ea2edf90`.
- Test / entegrasyon: 740/800 8/8; 25/250, kayıt reddi, tekrar deneme, yeniden açılış, tek ödeme. Ödül hesabı değişmedi.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-systems/trophy-receipt/README.md`, `qa/v317-full-audit/phase28-systems/trophy-receipt/apply.py`, `qa/v317-full-audit/phase28-systems/trophy-receipt/pair.json`, `qa/v317-full-audit/phase28-systems/trophy-receipt/summary.json`, `qa/v317-full-audit/phase28-systems/trophy-receipt/verify-native.py`, `qa/v317-full-audit/phase28-systems/trophy-receipt/verify.cjs`, `qa/v317-full-audit/phase28-systems/trophy-receipt/verify.py`.

- Birleşik kabul: [1284311](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/128431165b4946c68e73b76165e1d6d3981fda77); ayrı aday, ortak işaretçi değişmedi.

### 343d9c0 · Ada bonusunu Gökyüzü rehberinde ayır
- **ENTEGRE EDİLDİ** · Oyun yaması · 5 · Çevrim içi / modlar · 2026-12-10 21:38:40 UTC
- Dal: `dot/phase28-online-modes`; commit: [`343d9c030aaee20f2fd156d8b4cdfac0284e1470`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/343d9c030aaee20f2fd156d8b4cdfac0284e1470).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `4e8cafa816ce7e49b669c9ebf019a65e85eb73ecfa8e1adee29e581ad2c6d5e7`.
- Test / entegrasyon: 740/800 doğal iki tam maç; +265 kredi/+2 kristal, Ada 2, iki yeniden açılış. Test kaydı 0c202f0.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-online-modes/sky-guide/sky_guide_patch.py`.

- Birleşik kabul: [1284311](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/128431165b4946c68e73b76165e1d6d3981fda77); ayrı aday, ortak işaretçi değişmedi.

### b2aa59d · Süresi dolan Sezon hedefindeki yanlış yönlendirme
- **ENTEGRE EDİLDİ** · Oyun yaması · 4 · Sistemler / ödüller · 2026-12-10 21:32:19 UTC
- Dal: `dot/phase28-systems`; commit: [`b2aa59ded716e4e3630dade4c5570e579fff3d75`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b2aa59ded716e4e3630dade4c5570e579fff3d75).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `2fe02908b84519709802d3782190ad81e70a32eb8eda096022f1a9ff448a6da2`.
- Test / entegrasyon: 740/800 eşli 4 test; eski hak edilmiş ödüller +350 kredi/+1 Usta sandık/+400 SEP, tekrar yok.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-systems/season-expired/README.md`, `qa/v317-full-audit/phase28-systems/season-expired/apply.py`, `qa/v317-full-audit/phase28-systems/season-expired/summary.json`, `qa/v317-full-audit/phase28-systems/season-expired/verify-native.py`, `qa/v317-full-audit/phase28-systems/season-expired/verify.py`.

- Birleşik kabul: [1284311](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/128431165b4946c68e73b76165e1d6d3981fda77); ayrı aday, ortak işaretçi değişmedi.

### fea829e · M01 V3 ayak basışı yaması
- **ENTEGRASYONA HAZIR** · Oyun yaması · 1 · M01 / hareket · 2026-12-10 21:30:22 UTC
- Dal: `dot/phase28-m01-motion`; commit: [`fea829ee0c32be5ada62b46368e1251e7a59c828`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/fea829ee0c32be5ada62b46368e1251e7a59c828).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `1347c016f28520b7bf8cb04e5c398020544728da2fbe8b6ef35d479ce1a9c436`.
- Test / entegrasyon: 740 ve 800’de 4 kontrollü savaş; 354 eş adım; 5,29 → 0,82 px. Yalnız ayak yaması; gövde örtüşmesi ve tam M01 görsel onayı açık.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/p28-m01-motion/V3-REPLAY.json`, `qa/v317-full-audit/p28-m01-motion/V3-RESULT.json`, `qa/v317-full-audit/p28-m01-motion/V3.md`, `qa/v317-full-audit/p28-m01-motion/apply-v3.py`, `qa/v317-full-audit/p28-m01-motion/assess-v3.py`, `qa/v317-full-audit/p28-m01-motion/source-v3-replay.cjs`.

### cdd321c · Sefer + Yankı bağımsız yamalarının birleşimi
- **ENTEGRE EDİLDİ** · Birleşik aday üreticisi · 6 · Entegrasyon görevi · 2026-12-10 21:19:49 UTC
- Dal: `dot/phase28-verified-merge`; commit: [`cdd321cede407d9857cd3a10ba66eb21ff81e527`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/cdd321cede407d9857cd3a10ba66eb21ff81e527).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`.
- Test / entegrasyon: 4 kaynak testi; iki sırada aynı hash, ters uygulamayla taban birebir. Sonraki birleşik koşu 614c344.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-verified-merge/README.md`, `qa/v317-full-audit/phase28-verified-merge/compose.py`, `qa/v317-full-audit/phase28-verified-merge/result.json`, `qa/v317-full-audit/phase28-verified-merge/test_compose.py`.

### 2bd52b5 · Yankı dalga paneli için `inset` geri dönüşü
- **ENTEGRE EDİLDİ** · Oyun yaması · 6 · Android / performans · 2026-12-10 21:14:18 UTC
- Dal: `dot/phase28-android-performance`; commit: [`2bd52b513982d4f7903c15ee4adc0a999e3de99e`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/2bd52b513982d4f7903c15ee4adc0a999e3de99e).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `a23149d8e822ea215cb417c1a367172c2a1a9997b4a986532c854b800307ad6c`.
- Test / entegrasyon: 740/800 modern görüntü aynı; simüle eski CSS’de 4/4 köşe, gerçek Devam ile dalga 2. 614c344 izole adayı; gerçek WebView açık.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-android-performance/echo-fallback/RAPOR.md`, `qa/v317-full-audit/phase28-android-performance/echo-fallback/SONUC.json`, `qa/v317-full-audit/phase28-android-performance/echo-fallback/apply.py`, `qa/v317-full-audit/phase28-android-performance/echo-fallback/test_apply.py`, `qa/v317-full-audit/phase28-android-performance/echo-fallback/verify.py`.

### 5bc36ac · Sefer tekrar zaferinde eski ödül toplamını kaldır
- **ENTEGRE EDİLDİ** · Oyun yaması · 4 · Sistemler / ödüller · 2026-12-10 21:07:53 UTC
- Dal: `dot/phase28-systems`; commit: [`5bc36ac96f27b3b929f555209b9fd034fe0b9022`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/5bc36ac96f27b3b929f555209b9fd034fe0b9022).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `c46a15b7dc1571164b363bd5fbb7a45de2f96ced59ca45d32f0965dac6d1d92b`.
- Test / entegrasyon: 740/800 gerçek maç; doğru +282 kredi/+100 TP/+120 Sezon XP, ödeme değişmedi. Yalnız 614c344 izole birleşik adayı.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-systems/README.md`, `qa/v317-full-audit/phase28-systems/apply.py`, `qa/v317-full-audit/phase28-systems/run-pair.sh`, `qa/v317-full-audit/phase28-systems/summarize.py`, `qa/v317-full-audit/phase28-systems/summary-740.json`, `qa/v317-full-audit/phase28-systems/summary-800.json`, `qa/v317-full-audit/phase28-systems/verify-native-800-observed.py`, `qa/v317-full-audit/phase28-systems/verify-native.py`, `qa/v317-full-audit/phase28-systems/verify-rollover.cjs`, `qa/v317-full-audit/phase28-systems/verify-source.py`, `qa/v317-full-audit/phase28-systems/verify-weekly-ach.cjs`.

## QA, test, paket aracı ve rapor kayıtları

### ebdddfa · M12 Mızrak Ustası ikinci vuruş görsel RED
- **TEST BEKLİYOR** · QA · Ajan 5 · 2026-12-11T00:05:16Z · `dot/phase28-m12-native-qa`.
- [`ebdddfa077d99e52191c44f1ef318d566580ce85`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/ebdddfa077d99e52191c44f1ef318d566580ce85) · `qa/v317-full-audit/phase28-m12/M12-MIZRAK-RED.md` · kaynak ve çıktı `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73` aynı.
- 740/800 doğal yerel savaş, ilk −18 ve ikinci −16 yaklaşık 0,167 sn aralıkla aynı hedefte. İkinci temas karelerinde mızrak geri toplamada. Özel Drive dosyası SHA-256 `407e843e92cc7ff76e093e3109f21e496005ed8535a1c5f3b234d02127a1eb2f`. Oyun yaması yok; ayrı görsel düzeltme gerekli.

### 948db79 · M05 Alize Bıçaklı doğal özel saldırı
- **TEST BEKLİYOR** · Yerel kapsam geçti; ikinci hedef ve fiziksel Android ayrı · Ajan 5 · 2026-12-10T23:44:54Z.
- `dot/phase28-m05-alize-qa`; [`948db799f0642951ba0c15a41cc9a7f0a5202944`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/948db799f0642951ba0c15a41cc9a7f0a5202944), `qa/v317-full-audit/phase28-m05/M05-ALIZE-DOGAL.md`.
- Girdi/çıktı HTML SHA-256 `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`. 740 ve 800 gerçek yerel kart sürükleme, iki −18 özel isabet, ilk hedefin 0,042 arkasına geçiş, turkuaz iz görülüyor. Altı kare denetlendi, oyun değişmedi.
- Özel Drive ZIP SHA-256 `65332b5618301c4925e1bb7a69865c951cb8764b3b4cdff37da253d90a9a392e`. Entegrasyon yok.

### 13e8ad6 · Gizli Bölge: aynı hafta ödül bir kez
- **TEST BEKLİYOR** · Yerel QA geçti; 800, hafta geçişi ve cihaz ayrı · Ajan 4 · 2026-12-10T23:42:41Z.
- `dot/phase28-p0-nine-mode-qa`; [`13e8ad627af6132ec3199097518ede26ce603ffd`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/13e8ad627af6132ec3199097518ede26ce603ffd), `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-12-GOLGE-WEEKLY.json`.
- Girdi/çıktı aynı HTML `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`. 740 Canvas, iki doğal üçüncü aşama zaferi; ilkinde +6 mühür ve haftalık +250 kredi/+15 toz, ikincide +6 mühür ve haftalık ödül yok. Dört yeniden açılışta kayıt korundu. İlk iki aşama uygunluğu kontrollü test kurulumu.
- Özel Drive ZIP SHA-256 `0e3850a2f44686aaac48568aab4bc6670056dbfa3321f6ad9aabdbfed13ec4a9`. Oyun yaması veya entegrasyon yok.

### fdf7d81 · Uzun bağlantı kopması: hükmen sonuç ve ödül kontrolü
- **TEST BEKLİYOR** · Yerel QA geçti; canlı/cihaz ayrı · Ajan 5 · Dal `dot/phase28-p0-online`.
- [`36dc4958a02685815352b7eef9c32bc4ebee138c`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/36dc4958a02685815352b7eef9c32bc4ebee138c) · 2026-12-10T23:38:24Z · `qa/v317-full-audit/phase28-p0-online/verify_grace_p0.py`.
- [`fdf7d81f4407144f3832fbeaf27ac044717c591e`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/fdf7d81f4407144f3832fbeaf27ac044717c591e) · 2026-12-10T23:39:03Z · `qa/v317-full-audit/phase28-p0-online/P0-BAGLANTI-SURE-SONU.md`.
- Kaynak/aday aynı HTML SHA-256: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`.
- Yerel 740×360 ev sahibi ve 800×360 misafir: 23,040 sn misafir geçersiz; 25,071 sn ödülsüz hükmen zafer; 48/48 eş veriler, 4/4 yeniden açılışta 100 kupa ve 425 kredi; sıralama çağrısı yok. İlk RED’deki +175, iki maçsız kontrolle Kupa Yolu’nun önceden kazanılmış 25/100 eşiklerine bağlandı.
- Özel Drive ZIP kanıtı SHA-256 `1374a66ed6d7e001863d0ec83b43d9f4ab7f1f6d8d7dcfe6db7f4f0b12148a51`. Ürün değişikliği ve entegrasyon yok.

### 204f004 · Kolosus sabit kademe ve boşta bellek denetimi
- **TEST BEKLİYOR** · QA, oyun kodu değişmedi · Ajan 4 / performans paralel kontrolü · 2026-12-10T23:20:46Z.
- Dal: `dot/phase28-p0-nine-mode-qa`; [`204f004d9c686720c0afed9876786143c3ee2ad0`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/204f004d9c686720c0afed9876786143c3ee2ad0).
- Girdi/çıktı aynı HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`.
- 740×360 masaüstü Canvas, aynı belgede beş doğal aktif yenilgi, kademe 1 sabit. Lobi toplam PSS 785,0/750,6/758,1/757,6/759,9 MiB. Son ölçüm 70 sn doğal beklemede 729,0’a, daha sonra yalnız tanı için zorlanan JS temizliğinde 687,1 MiB’a indi. Çizici ayrı ölçüldü. Bu test sürekli artış göstermedi; genel sızıntı, gerçek GPU ve fiziksel Android kararı değil.
- Dosya: `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-11-FIXED-STAGE-IDLE.json`. Özel Drive kanıtı doğrulandı; ZIP SHA-256 `28870c722255bed69c044233dc71de3673913ee2d265268094847ba28bcf0ce0`. Entegrasyon kuyruğuna alınmaz.

### 8db49d2 · Kolosus, art arda 10 maç bellek denetimi
- **TEST BEKLİYOR** · QA, oyun kodu değişmedi · Ajan 4 / performans paralel kontrolü · 2026-12-10 23:12:28 UTC.
- Dal: `dot/phase28-p0-nine-mode-qa`; [`8db49d291637e3bfcc651fa78474c87e16f7e067`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8db49d291637e3bfcc651fa78474c87e16f7e067).
- Girdi/çıktı HTML SHA-256 aynı: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`.
- 740×360 masaüstü Canvas, tek belge/bağlam: 10/10 doğal solo maç, 10 tek makbuz, 0 sayfa hatası. İlk isabet çevresindeki sınırlı örneklerde 9/10 p95 16,7–16,8 ms; bir maçta 33,3 ms. Lobi Chromium toplam PSS ilk maçtan son maça 782,2→900,6 MiB; JS yığını 69,1→69,1 MiB. Kademeler farklı; aynı kademe, uzun boşta bekleme ve fiziksel Android açık.
- Dosya: `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-10-CANVAS-RETENTION.json`. Özel Drive kanıtı doğrulandı; ZIP SHA-256 `5c481985548ce0ff72a1030b39553172c60a6743d1e1aeddd6f73ca857af62cb`. Entegrasyon kuyruğuna alınmaz.

### fb23a6e · P0 Yankı dört dalga 740×360 doğal zafer
- **TEST BEKLİYOR** · QA / rapor · Ajan 4 · 2026-12-10 22:58:39 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`fb23a6e4e7a9b7cbc9ac40b79afe3e3a6239c0ba`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/fb23a6e4e7a9b7cbc9ac40b79afe3e3a6239c0ba).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; oyun yaması yok.
- Test: 740×360 doğal dört dalga; üç Devam, geçişlerde portal canı aynı, 136 sn motor zaferi, +38 kredi/+2 Yankı Özü, aşama 1→2, tek sonuç ve iki açılış. 800 tam maç ayrı kayıtta; cihaz ve WebGL açık.
- Özel Drive kanıtı: `0e87ecbb999b6aa48c7abd1e5e7de00922ebc6212d0c315f693528ab23b79fe4`.
- Dosya: `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-09-ECHO-740.json`.

### 923ce73 · P0 yerel 1v1 doğal beraberlik sonuç kanıtı
- **TEST BEKLİYOR** · QA / rapor · Ajan 5 · 2026-12-10 22:56:03 UTC
- Dal: `dot/phase28-p0-online`; commit: [`923ce738ff27d76b6cbd2cab86012109cb9f6ee8`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/923ce738ff27d76b6cbd2cab86012109cb9f6ee8).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun yaması yok.
- Test: 740/800 iki yerel istemci, kartsız doğal 209,92 sn beraberlik, 32/32 uzatma ve 2.095/2.095 eş ağ durumu; kupa 100→100, kişi başına tek makbuz iki açılışta kalıcı, tek benzetimli RPC. Canlı kupa, gerçek 2v2 ve cihaz açık.
- Özel Drive SHA-256 `d38ee839fe77d42aa3af799900aa374912bc4b2b4645d566f82a8cbc62c369de`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/P0-BERABERLIK-SONUC.md`.

### babadea · P0 yerel 1v1 doğal beraberlik test sürücüsü
- **TEST BEKLİYOR** · QA / rapor · Ajan 5 · 2026-12-10 22:55:17 UTC
- Dal: `dot/phase28-p0-online`; commit: [`babadeaf67cee1457ae5542b34c547e74997c22b`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/babadeaf67cee1457ae5542b34c547e74997c22b).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun yaması yok.
- Test: 740/800 iki yerel istemci, kartsız doğal 209,92 sn beraberlik, 32/32 uzatma ve 2.095/2.095 eş ağ durumu; kupa 100→100, kişi başına tek makbuz iki açılışta kalıcı, tek benzetimli RPC. Canlı kupa, gerçek 2v2 ve cihaz açık.
- Özel Drive SHA-256 `d38ee839fe77d42aa3af799900aa374912bc4b2b4645d566f82a8cbc62c369de`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/verify_draw_p0.py`.

### a86b052 · P0 tek kişilik Kolosus 800×360 doğal zafer
- **TEST BEKLİYOR** · QA / rapor · Ajan 4 · 2026-12-10 22:50:59 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`a86b052a791eef6aca13c199abf5db34beed05db`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/a86b052a791eef6aca13c199abf5db34beed05db).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; oyun yaması yok.
- Test: 800×360 normal solo giriş, 26,4 sn doğal zafer, +1 Titan Çekirdeği ve +200 kredi sonuç ekranında; kayıt iki açılışta korundu. 740 solo önceki kayıtta; gerçek 2v2 değil.
- Özel Drive kanıtı: `6bd1bab12a5a065bc57a62488b347d186e2985af624d752f5f296b308eb09297`.
- Dosya: `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-08-SOLO-KOLOSUS.json`.

### b8391ab · P0 Sefer masaüstü Canvas ilk darbe ve bellek örneği
- **TEST BEKLİYOR** · QA / ölçüm · Ajan 4 · 2026-12-10 22:48:42 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`b8391ab6f142d4d59ea69c10327bc3ad33d87c60`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b8391ab6f142d4d59ea69c10327bc3ad33d87c60).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; oyun yaması yok.
- Test: 740×360 gerçek masaüstü Canvas, 720 kare aralığı medyan 16,7/p95 16,8/maks 50,1 ms; ilk portal isabeti örneği. JS heap 73,0→77,6→68,0 MiB; Chrome süreç ağacı toplam PSS 674,7→781,5→777,0 MiB. Tek doğal başlangıç örneği, tam maç veya sızıntı kanıtı değil; süreç rolleri, 800, 10 maç, GPU ve fiziksel C55 açık.
- Özel Drive kanıtı: `c388eb76b4de8f336c68231ec69411e0c0753bca1497832e4759b7ee29350bed`.
- Dosya: `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-07-DESKTOP-CANVAS.json`.

### 950ec7c · P0 gerçek Kolosus 2v2 uyumluluk engeli
- **TEKNİK ENGEL** · QA / rapor · Ajan 5 · 2026-12-10 22:48:29 UTC
- Dal: `dot/phase28-p0-online`; commit: [`950ec7cf66daa4bd750c17f781c45e6925b8559a`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/950ec7cf66daa4bd750c17f781c45e6925b8559a).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun HTML’i yok.
- Test: önceki kontrollü rozet/oda kaynağı dört koltuk atadı, dört kişi hazır olmadan başlatmadı ve 3A geri döndü. Exact aday ve hazır normal servis iki koltuklu; eski taşıma ve takım sonuç kuralı uyumlu/onaylı değil. Dört oyunculu gerçek maç yapılmadı, birleştirme yok.
- Özel Drive SHA-256 `a5983c0d2507affb4ebfa035d50652e8aacb1cfaefbee909b53e3e0b5d1149e5`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/P0-2V2-SINIR.md`.

### b17ea0d · P0 gerçek Kolosus 2v2 uyumluluk kaynak denetimi
- **TEKNİK ENGEL** · QA / rapor · Ajan 5 · 2026-12-10 22:48:26 UTC
- Dal: `dot/phase28-p0-online`; commit: [`b17ea0d29521fedff5b59e15fd24598cd80e6793`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b17ea0d29521fedff5b59e15fd24598cd80e6793).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun HTML’i yok.
- Test: önceki kontrollü rozet/oda kaynağı dört koltuk atadı, dört kişi hazır olmadan başlatmadı ve 3A geri döndü. Exact aday ve hazır normal servis iki koltuklu; eski taşıma ve takım sonuç kuralı uyumlu/onaylı değil. Dört oyunculu gerçek maç yapılmadı, birleştirme yok.
- Özel Drive SHA-256 `a5983c0d2507affb4ebfa035d50652e8aacb1cfaefbee909b53e3e0b5d1149e5`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/verify_colossus_compat.py`.

### b056169 · P0 Karanlık Geçit tamamlayıcı 800×360 zaferi
- **TEST BEKLİYOR** · QA / rapor · Ajan 4 · 2026-12-10 22:46:52 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`b056169fb68cdab8ba2dbc599aa7d2dc258a3045`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b056169fb68cdab8ba2dbc599aa7d2dc258a3045).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; oyun yaması yok.
- Test: 800×360 normal kilit/açma ve doğal 34,31 sn zafer, +2 mühür/+32 kupa/+550 toplam kredi, tek kayıt ve iki yeniden açılış. 740 mağlubiyet ayrı 8d55509; canlı ve fiziksel açık.
- Özel Drive kanıtı: `3c35cac1210dd878dcf25e3636a7df32761995a111eebb5ff53b5de19138b148`.
- Dosya: `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-06-DARK-WIN.json`.

### 1f3d81e · P0 rakip bulunamadığında bot gerçek maç sonucu
- **TEST BEKLİYOR** · QA / rapor · Ajan 5 · 2026-12-10 22:45:51 UTC
- Dal: `dot/phase28-p0-online`; commit: [`1f3d81e0a8a91af23cd6423507868c911aa00405`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/1f3d81e0a8a91af23cd6423507868c911aa00405).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun HTML’i yok.
- Test: gerçek kullanıcı düğmeleri, tek yerel kuyruk istemcisi, 10,026 sn bot geçişi, 14,55 sn oynanabilir. 46 sn doğal bot zaferi/11 kart; +25 kupa/+375 kredi yalnız yerel; eşleşme odası, gerçek kupa veya sunucu RPC yok. 60 sn kuyruk TTL ayrı. Canlı ve Android açık.
- Özel Drive kanıtı SHA-256 `6fc4bc7d7199a148a8dc93d5cd45d0ca38054ed92beb44616cc9829aa0b5b4c9`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/P0-BOT-SONUC.md`.

### 71e346e · P0 rakip bulunamadığında bot test sürücüsü
- **TEST BEKLİYOR** · QA / rapor · Ajan 5 · 2026-12-10 22:45:49 UTC
- Dal: `dot/phase28-p0-online`; commit: [`71e346e10c8fcdf6c5090a12dc6bd937fc2c2ebe`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/71e346e10c8fcdf6c5090a12dc6bd937fc2c2ebe).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun HTML’i yok.
- Test: gerçek kullanıcı düğmeleri, tek yerel kuyruk istemcisi, 10,026 sn bot geçişi, 14,55 sn oynanabilir. 46 sn doğal bot zaferi/11 kart; +25 kupa/+375 kredi yalnız yerel; eşleşme odası, gerçek kupa veya sunucu RPC yok. 60 sn kuyruk TTL ayrı. Canlı ve Android açık.
- Özel Drive kanıtı SHA-256 `6fc4bc7d7199a148a8dc93d5cd45d0ca38054ed92beb44616cc9829aa0b5b4c9`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/verify_bot_p0.py`.

### a63b35f · P0 Doruk Kulesi doğal kat zaferi
- **TEST BEKLİYOR** · QA / rapor · Ajan 4 · 2026-12-10 22:41:16 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`a63b35fa379759ff5e6cd6f00f88bf73dade76fb`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/a63b35fa379759ff5e6cd6f00f88bf73dade76fb).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`.
- Test: gerçek 740×360, normal ilk kat girişi, doğal 27 sn zafer ve altı kart. +244 kredi/+1 Kule Mührü kayıtta, 1→2, kupa aynı, iki açılış ve 0 sayfa hatası. Sonuç resmi kat ve krediyi doğrular; mühür kalıcı kayıtta. 800, fiziksel ve tüm sonuç türleri açık. Oyun yaması yok.
- Özel Drive kanıtı SHA-256 `75536a441c3820ac24c78da4d347537f142c4a38510b92136df72c3623ec164f`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-nine-mode-qa/README-05.md`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-05.json`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/tower.py`.

### 2ef9d43 · P0 Gizli Bölge ve Gökyüzü doğal zaferleri
- **TEST BEKLİYOR** · QA / rapor · Ajan 4 · 2026-12-10 22:38:29 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`2ef9d43e0ab8f52a474cc654c09f82d450fbdbeb`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/2ef9d43e0ab8f52a474cc654c09f82d450fbdbeb).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; oyun yaması yok.
- Test: 740×360 Gizli Bölge gerçek kilit/açma, 37 sn doğal zafer, +1 mühür/+32 kupa ve sonraki aşama. Gökyüzü 46 sn doğal zafer, +265 toplam kredi/+2 Gök Kristali. İki açılışta kayıt korundu. Gizli Bölge üç aşamalı haftalık tam tur, 800 ve fiziksel açık.
- Özel Drive kanıtı SHA-256 `7e0b4f84ae4dd87edb8b706d0c19896f28ff7e8ae83c1e1f268769052fab6403`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-nine-mode-qa/README-04.md`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-04.json`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/secret.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/sky.py`.

### 8d55509 · P0 Karanlık Geçit doğal mağlubiyet
- **TEST BEKLİYOR** · QA / rapor · Ajan 4 · 2026-12-10 22:32:22 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`8d55509bc00f4f6b4b275df60c8773149eb26996`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8d55509bc00f4f6b4b275df60c8773149eb26996).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; oyun adayı yok.
- 740×360 gerçek kilit/açma; açıklanmış test profili; 49 sn doğal yenilgi, −10 kupa, mod jetonu yok, tek makbuz ve iki açılış. Galibiyet ve 800 bu kayıtta yok.
- Özel Drive kanıtı: `9c12c3ef1199e513441e759e4dfc7338659051aecc7fb7b8336f5673c75eb2e7`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-nine-mode-qa/README-03.md`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-03.json`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/dark.py`.

### 49499ed · P0 yerel Sancak gerçek maç kanıtı
- **TEST BEKLİYOR** · QA / rapor · Ajan 5 · 2026-12-10 22:29:40 UTC
- Dal: `dot/phase28-p0-online`; commit: [`49499ed7afba4710c30b2297ab2a3e8c1412fc6a`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/49499ed7afba4710c30b2297ab2a3e8c1412fc6a).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday HTML yok.
- Test: iki yerel 740/800 istemci, doğal bayrak sonucu 66,09 sn ve 90,03–69,60; iki portal 0 iken maç doğru biçimde devam etti. 607/607 ağ durumu eş, kişi başına bir makbuz, iki açılış. Kupa servisi benzetimli; canlı, Android ve 2v2 açık.
- Drive: özel sahip kanıtı SHA-256 `7999417bab3bae052a88c107252034bbabba90781cc2539bce012701bb7fa294`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/P0-SANCAK-SONUC.md`.

### ff6b5a7 · P0 yerel Sancak test sürücüsü
- **TEST BEKLİYOR** · QA / rapor · Ajan 5 · 2026-12-10 22:29:38 UTC
- Dal: `dot/phase28-p0-online`; commit: [`ff6b5a7dac4406a6f7bd7d1a3269bce3af6299a1`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/ff6b5a7dac4406a6f7bd7d1a3269bce3af6299a1).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; aday HTML yok.
- Test: iki yerel 740/800 istemci, doğal bayrak sonucu 66,09 sn ve 90,03–69,60; iki portal 0 iken maç doğru biçimde devam etti. 607/607 ağ durumu eş, kişi başına bir makbuz, iki açılış. Kupa servisi benzetimli; canlı, Android ve 2v2 açık.
- Drive: özel sahip kanıtı SHA-256 `7999417bab3bae052a88c107252034bbabba90781cc2539bce012701bb7fa294`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/verify_sancak_p0.py`.

### 74ea83f · P0 tam Yankı ve solo Kolosus maç sonuçları
- **TEST BEKLİYOR** · QA / rapor · Ajan 4 · 2026-12-10 22:27:37 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`74ea83fb4dbb332656cd9b324f6003fec413799c`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/74ea83fb4dbb332656cd9b324f6003fec413799c).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun yaması yok.
- Test: Yankı 800’de dört doğal dalga zaferi, +38 kredi/+2 Yankı Özü; solo Kolosus 740’ta 21 sn doğal boss zaferi, +200 kredi/+1 Titan Çekirdeği kayıtla doğrulandı. İkişer yeniden açılış ve tek ödül. Titan’ın sonuç ekranında tamamlanmış animasyonu, diğer çözünürlükler, gerçek 2v2 ve fiziksel açık.
- Drive: özel sahip yedeği SHA-256 `c0b410c24a9657a5d83d0929be599808ba544d4179e3a0e59d802cede659f0d9`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-nine-mode-qa/README-02.md`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME-02.json`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/checkpoint.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/colossus.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/echo-full.py`.

### 940c654 · P0 yerel Kupa Savaşı sonuç kanıtı
- **TEST BEKLİYOR** · QA / rapor · Ajan 5 · 2026-12-10 22:17:36 UTC
- Dal: `dot/phase28-p0-online`; commit: [`940c654f4ce8781befcc4931c77a1d76a57f1d7d`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/940c654f4ce8781befcc4931c77a1d76a57f1d7d).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun HTML’i yok.
- Test: iki yerel 740/800 istemci, aynı oda/koltuk geri dönüş 0,437 sn, doğal portal sonucu 42,67 sn, kişi başına tek makbuz ve iki açılış; kupa servisi benzetimli, canlı ve gerçek 2v2 açık. Aynı paket sıra damgası 386/386 eş (dönüş sonrası 305/305).
- Drive: özel sahip kanıtı SHA-256 `b2f51904eab8444de8c75404b4b17976d01efb6c3ac00b375c150f7cac178bcd`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/P0-KUPA-SONUC.md`.

### 0cfb8a4 · P0 yerel Kupa Savaşı test sürücüsü
- **TEST BEKLİYOR** · QA / rapor · Ajan 5 · 2026-12-10 22:17:28 UTC
- Dal: `dot/phase28-p0-online`; commit: [`0cfb8a4854bd58e0dde337efe86798d9c7f1af85`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/0cfb8a4854bd58e0dde337efe86798d9c7f1af85).
- Kaynak HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun HTML’i yok.
- Test: iki yerel 740/800 istemci, aynı oda/koltuk geri dönüş 0,437 sn, doğal portal sonucu 42,67 sn, kişi başına tek makbuz ve iki açılış; kupa servisi benzetimli, canlı ve gerçek 2v2 açık. Aynı paket sıra damgası 386/386 eş (dönüş sonrası 305/305).
- Drive: özel sahip kanıtı SHA-256 `b2f51904eab8444de8c75404b4b17976d01efb6c3ac00b375c150f7cac178bcd`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-online/verify_arena_p0.py`.

### cd99853 · Dokuz yamalı kesin tabanda Sefer ve Yankı QA
- **TEST BEKLİYOR** · QA / rapor · Ajan 4 · 2026-12-10 22:15:19 UTC
- Dal: `dot/phase28-p0-nine-mode-qa`; commit: [`cd99853a951fc7d4e4c9b7abe74c1df2a001ab69`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/cd99853a951fc7d4e4c9b7abe74c1df2a001ab69).
- Kaynak: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`; yeni oyun adayı yok, test aynı baytlarda.
- Test: 740/800 tam doğal Sefer kayıp → tekrar → zafer, gerçek +282/+100/+120, iki açılış; Yankı doğal 800 ilk dalga → ikinci, 740/800 panel, tam dört dalga ve sonuç henüz yok. Dokuz mod kabulü değil.
- Drive: özel, sahip erişimli kanıt SHA-256 `b5102272bd686b7550693121a04fe76fbc41de44e4d4f8c6c1a925eead9bd9df`.
- Dosyalar: `qa/v317-full-audit/phase28-p0-nine-mode-qa/MATRIX.md`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/README.md`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/RUNTIME.json`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/apply_profile_epoch.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/compose.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/manifest.json`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/merge_season.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/merge_sky.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/merge_trophy.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/merge_verified.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/prior_compose.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/echo.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/sefer-740.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/smoke/sefer-800.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/social_session.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/state_epoch.py`, `qa/v317-full-audit/phase28-p0-nine-mode-qa/state_order.py`.

### dbfc346 · Karanlık Geçit doğal sonuç QA
- **TEST BEKLİYOR** · QA / rapor · 5 / Çevrim içi ve modlar · 2026-12-10 21:47:40 UTC
- Dal: `dot/phase28-online-modes`; commit: [`dbfc346ddb1c0517d4f0ce4fed95b000157ba7fe`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/dbfc346ddb1c0517d4f0ce4fed95b000157ba7fe).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML yok.
- Test / entegrasyon: 740×360 doğal 55,63 sn zafer; +550 kredi/+32 kupa/+2 mühür, iki açılışta tek kayıt. 800 ve doğal kayıp açık; oyun yaması yok.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-online-modes/KARANLIK-GECIT-STOK.md`.

### 4fb1432 · Özel telefon testi ve paket teslim planı
- **TEKNİK ENGEL** · QA / rapor · 6 · Android paket kapısı · 2026-12-10 21:42:06 UTC
- Dal: `dot/phase28-android-package-gate`; commit: [`4fb143286310f47726e18bd989f34ca43b5004fc`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/4fb143286310f47726e18bd989f34ca43b5004fc).
- Kaynak HTML: `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: Ücretsiz önceki açık CI ve temiz test doğrulandı; özel kaynak oraya yüklenmez. Yeni APK/AAB yok.
- Drive: Ayrı doğrulanmış yedek bildirilmedi.
- Dosyalar: `qa/v317-full-audit/phase28-android-package-gate/ANDROID-DELIVERY.md`.

### 0c202f0 · Gökyüzü rehberi yamasının test kaydı
- **ENTEGRASYONA HAZIR** · QA / rapor · 5 · Çevrim içi / modlar · 2026-12-10 21:38:49 UTC
- Dal: `dot/phase28-online-modes`; commit: [`0c202f06bd2d0032591fc09d9f3d0813c88595b9`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/0c202f06bd2d0032591fc09d9f3d0813c88595b9).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `4e8cafa816ce7e49b669c9ebf019a65e85eb73ecfa8e1adee29e581ad2c6d5e7`.
- Test / entegrasyon: İki genişlik doğal maç ve kayıtta başarılı; bu commit yalnız rapor.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-online-modes/sky-guide/README.md`.

### 9fc6ce1 · Android paket ön kontrolü
- **TEKNİK ENGEL** · Paket aracı · 6 · Android paket kapısı · 2026-12-10 21:37:45 UTC
- Dal: `dot/phase28-android-package-gate`; commit: [`9fc6ce1c731d1f41fd4be23497972394d0369806`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/9fc6ce1c731d1f41fd4be23497972394d0369806).
- Kaynak HTML: `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 6/6 kaynak testi; yanlış HTML ve eski etiket reddedildi. İmzalı APK/AAB ve gerçek Android testi yok.
- Drive: Ayrı doğrulanmış yedek bildirilmedi.
- Dosyalar: `qa/v317-full-audit/phase28-android-package-gate/README.md`, `qa/v317-full-audit/phase28-android-package-gate/STREAM.json`, `qa/v317-full-audit/phase28-android-package-gate/gate.py`, `qa/v317-full-audit/phase28-android-package-gate/test_gate.py`, `qa/v317-full-audit/phase28-android-package-gate/verify-stream.py`.

### 135f6ad · Kalkanla maskeleme önerisi; M01 örtüşme QA
- **REDDEDİLDİ** · QA / rapor · 1 · M01 / hareket · 2026-12-10 21:35:08 UTC
- Dal: `dot/phase28-m01-motion`; commit: [`135f6adff6d8f80a4e8ebbe36f2cf73b42dd6057`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/135f6adff6d8f80a4e8ebbe36f2cf73b42dd6057).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `1347c016f28520b7bf8cb04e5c398020544728da2fbe8b6ef35d479ce1a9c436`.
- Test / entegrasyon: 67 aynı-X çift; 800’de baş-başa örtüşme, kalkan dönüşü çözmüyor. V3 ayak yaması bu kayıtla değiştirilmedi.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/p28-m01-motion/SILHOUETTE-RESULT.json`, `qa/v317-full-audit/p28-m01-motion/SILHOUETTE.md`, `qa/v317-full-audit/p28-m01-motion/prepare-silhouette.py`, `qa/v317-full-audit/p28-m01-motion/silhouette-live-assess.py`, `qa/v317-full-audit/p28-m01-motion/silhouette-offline.py`.

### 1573ca2 · Gökyüzü Adaları stok QA
- **TEST BEKLİYOR** · QA / rapor · 5 · Çevrim içi / modlar · 2026-12-10 21:35:05 UTC
- Dal: `dot/phase28-online-modes`; commit: [`1573ca2ce630a586e40abfc855541659ea78282f`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/1573ca2ce630a586e40abfc855541659ea78282f).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 740 doğal zafer 41 sn, +265 kredi/+2 kristal, iki yeniden açılış; rehberde +65 bonus belirsiz.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-online-modes/SKY-STOK.md`.

### 614c344 · Sefer + Yankı doğal birleşik regresyonu
- **ENTEGRE EDİLDİ** · QA / rapor · 6 · Entegrasyon görevi · 2026-12-10 21:28:14 UTC
- Dal: `dot/phase28-verified-merge`; commit: [`614c344bb0937d5ad77a66c4d878a809a9b5d7c6`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/614c344bb0937d5ad77a66c4d878a809a9b5d7c6).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `dc9d0b224eb436cb062794b463ead9ab18cde58fd3bb3b8871e84929d0422d2b`.
- Test / entegrasyon: 740/800 Sefer, Yankı dalga ve panel geçti; 14 kare denetlendi. Play/ortak işaretçi değil.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-verified-merge/README.md`, `qa/v317-full-audit/phase28-verified-merge/RUNTIME.json`, `qa/v317-full-audit/phase28-verified-merge/RUNTIME.md`, `qa/v317-full-audit/phase28-verified-merge/summarize-runtime.py`, `qa/v317-full-audit/phase28-verified-merge/verify-echo-stream.py`, `qa/v317-full-audit/phase28-verified-merge/verify-sefer-740-stream.py`, `qa/v317-full-audit/phase28-verified-merge/verify-sefer-800-stream.py`.

### 991ba6c · Portal canı ve takipçi minyon rakamı ayrımı
- **TEST BEKLİYOR** · QA / rapor · 5 · Çevrim içi / modlar · 2026-12-10 21:22:12 UTC
- Dal: `dot/phase28-online-modes`; commit: [`991ba6c7f9208600faccf4e93607d6190d5aae54`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/991ba6c7f9208600faccf4e93607d6190d5aae54).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: Aynı gözlemci Sancak’ta takipçi çizimini görüyor; portal rakamı ev sahibine özel. Kod yok.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-online-modes/PORTAL-MINYON-YAZISI.md`.

### 2787f4d · Kupa Savaşı yerel doğal sonuç QA
- **TEST BEKLİYOR** · QA / rapor · 5 · Çevrim içi / modlar · 2026-12-10 21:16:53 UTC
- Dal: `dot/phase28-online-modes`; commit: [`2787f4d06e013fbc94fe7281e0bdd4baf0150fe1`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/2787f4d06e013fbc94fe7281e0bdd4baf0150fe1).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 47,42 sn, portal yıkımı, tek makbuz; ikinci istemci sayı gözlemi bu testte açık.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-online-modes/ARENA-SONUC.md`.

### fdc2a65 · V2 geçiş denemesi
- **REDDEDİLDİ** · QA / rapor · 1 · M01 / hareket · 2026-12-10 21:04:35 UTC
- Dal: `dot/phase28-m01-motion`; commit: [`fdc2a652f82429b35221d2db2e05f824418068e9`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/fdc2a652f82429b35221d2db2e05f824418068e9).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `efd46f6bfe8f363057e465a830e6a69a7f77f7a2515385c8dc7b84c7d0061d37`.
- Test / entegrasyon: 101 eş savaş adımı; ayak kalkışı ve salınım eşiği aşılmış.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/p28-m01-motion/README.md`, `qa/v317-full-audit/p28-m01-motion/RED-v2.json`, `qa/v317-full-audit/p28-m01-motion/transition-unit.cjs`.

### 80e51c0 · Yankı Canvas ve eski CSS teşhisi
- **TEST BEKLİYOR** · QA / rapor · 6 · Android / performans · 2026-12-10 21:03:03 UTC
- Dal: `dot/phase28-android-performance`; commit: [`80e51c00103852a76b0f834eb2e3f78a2555fb7e`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/80e51c00103852a76b0f834eb2e3f78a2555fb7e).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 4/4 masaüstü tarayıcı açılışı; gerçek Android WebView, GPU ve cihaz performansı yok.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-android-performance/SONUC.json`, `qa/v317-full-audit/phase28-android-performance/TARAYICI.md`, `qa/v317-full-audit/phase28-android-performance/probe.py`, `qa/v317-full-audit/phase28-android-performance/summarize.py`.

### 8af8342 · Sancak yerel tam maç; bot açılışı
- **TEST BEKLİYOR** · QA / rapor · 5 · Çevrim içi / modlar · 2026-12-10 21:01:44 UTC
- Dal: `dot/phase28-online-modes`; commit: [`8af83424be51853edf394737aa21c020ec51820f`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/8af83424be51853edf394737aa21c020ec51820f).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 51,29 sn, iki yerel istemci, kopuş/dönüş ve tek sonuç. Bot başlangıcı 14,84 sn, tam Arena maçı değil.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-online-modes/README.md`.

### 0252f21 · G02–G09 savaş QA
- **TEST BEKLİYOR** · QA / rapor · 3 · Savaş motoru · 2026-12-10 20:55:34 UTC
- Dal: `dot/phase28-combat`; commit: [`0252f21d0ccf52ac2f2c4359122ab1cf80ce43a6`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/0252f21d0ccf52ac2f2c4359122ab1cf80ce43a6).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 360 eşli adım; solo Kolosus 52/52 temas karesi. G02 eski 88/89 doğrulanmadı, G09 sıçrama RED.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/phase28-combat/README.md`, `qa/v317-full-audit/phase28-combat/g05-g07-stocks.py`, `qa/v317-full-audit/phase28-combat/g08-stock-mutation.cjs`, `qa/v317-full-audit/phase28-combat/probe.js`, `qa/v317-full-audit/phase28-combat/run.py`, `qa/v317-full-audit/phase28-combat/source-gate.py`.

### 75dac31 · A03 doğal görsel okunabilirlik denetimi
- **REDDEDİLDİ** · QA / rapor · 2 · Görsel · 2026-12-10 20:54:26 UTC
- Dal: `dot/phase28-art`; commit: [`75dac3112dd8661c5ee0c43b0d937adbb5696a24`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/75dac3112dd8661c5ee0c43b0d937adbb5696a24).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 740’ta 5/5 zemin etiketi ve gerçek 30 hasar; portal önünde etiket örtülüyor. 800 tam test yok.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/dot-phase28-art/NATURAL-RESULT.md`, `qa/v317-full-audit/dot-phase28-art/README.md`, `qa/v317-full-audit/dot-phase28-art/inventory.json`, `qa/v317-full-audit/dot-phase28-art/motion-intake.py`, `qa/v317-full-audit/dot-phase28-art/natural-a03.js`, `qa/v317-full-audit/dot-phase28-art/natural-a03.py`, `qa/v317-full-audit/dot-phase28-art/rig-inventory.py`, `qa/v317-full-audit/dot-phase28-art/summarize-a03.py`.

### 477b2f8 · Android eski paket kimliği ön kontrolü
- **TEKNİK ENGEL** · QA / rapor · 6 · Android / performans · 2026-12-10 20:44:50 UTC
- Dal: `dot/phase28-android-performance`; commit: [`477b2f8a9ccd585857c09889ed697d1ed6cb9b9c`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/477b2f8a9ccd585857c09889ed697d1ed6cb9b9c).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: Wrapper 309; yerel eski paket V316, Phase 28 HTML’si değil. Doğru APK/AAB yok.
- Drive: Ayrı doğrulanmış yedek bildirilmedi.
- Dosyalar: `qa/v317-full-audit/phase28-android-performance/RAPOR.md`, `qa/v317-full-audit/phase28-android-performance/preflight.py`, `qa/v317-full-audit/phase28-android-performance/test_preflight.py`.

### e6d5843 · Takipçi kart çekme kaynak testi
- **TEST BEKLİYOR** · QA / rapor · 5 · Çevrim içi / modlar · 2026-12-10 20:43:48 UTC
- Dal: `dot/phase28-online-modes`; commit: [`e6d584315850cbe095d65b5bdbf9997f6354df38`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/e6d584315850cbe095d65b5bdbf9997f6354df38).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 4/4 kaynak, canlı/gerçek ödeme değil; sonrakiler ayrı kayıt.
- Drive: Ayrı doğrulanmış yedek bildirilmedi.
- Dosyalar: `qa/v317-full-audit/phase28-online-modes/source_guard.cjs`.

### 3a90ae1 · A03 toplu varlık/rig denetimi
- **TEST BEKLİYOR** · QA / rapor · 2 · Görsel · 2026-12-10 20:43:31 UTC
- Dal: `dot/phase28-art`; commit: [`3a90ae1b08bccca07883d2fcaeabd5d8916c0f8e`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/3a90ae1b08bccca07883d2fcaeabd5d8916c0f8e).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: yok (oyun kaynağı değişmedi).
- Test / entegrasyon: 1.212 atlas karesi; statik envanter, doğal kabul değil.
- Drive: Ayrı doğrulanmış yedek bildirilmedi.
- Dosyalar: `qa/v317-full-audit/dot-phase28-art/README.md`, `qa/v317-full-audit/dot-phase28-art/inventory.json`, `qa/v317-full-audit/dot-phase28-art/natural-a03.js`, `qa/v317-full-audit/dot-phase28-art/natural-a03.py`, `qa/v317-full-audit/dot-phase28-art/rig-inventory.py`, `qa/v317-full-audit/dot-phase28-art/visual-batch.py`.

### e8a1220 · Ayak basışı V1; V2 ön hazırlığı
- **REDDEDİLDİ** · QA / rapor · 1 · M01 / hareket · 2026-12-10 20:43:11 UTC
- Dal: `dot/phase28-m01-motion`; commit: [`e8a12201872eaebc1e06608aa4d82910ca687465`](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/e8a12201872eaebc1e06608aa4d82910ca687465).
- Kaynak HTML: `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; aday HTML: `bc929432c662bfc850d07e2c4d0e1a249bf385eca7c75b8a76ccfdb45317eaea`.
- Test / entegrasyon: 354 eş adım, 714 basış; 800 özel ayak kalkışı 3,65 → 6,42 px.
- Drive: Özel sahip yedeği doğrulandı.
- Dosyalar: `qa/v317-full-audit/p28-m01-motion/README.md`, `qa/v317-full-audit/p28-m01-motion/RED-v1.json`, `qa/v317-full-audit/p28-m01-motion/assess.py`, `qa/v317-full-audit/p28-m01-motion/capture.cjs`, `qa/v317-full-audit/p28-m01-motion/make-videos.sh`, `qa/v317-full-audit/p28-m01-motion/p28-motion.py`, `qa/v317-full-audit/p28-m01-motion/p28-v1-red.py`.

Kupa Yolu 800×360 QA kanıt ZIP'i: 310.576 B; özel Drive kopyası SHA-256 `cf277706af99136a6e2aea26500c7290ce6f12cc1f41a5ae7f863d53b5760b73`, sahip erişimi ve içerik özeti doğrulandı.
