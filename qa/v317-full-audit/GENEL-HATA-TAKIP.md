# Arena Forge Pro — tek genel hata ve denetim takip kaydı
10.12.2026 | Dal: `recovery/v317-full-audit` | Bu dokümantasyon güncellemesinden önce doğrulanan oynanabilir kurucu: `1f7b3f077bce6f75121e30c3dc412b132d8f8daa`.

Bu dosya ana şartnameyi DEĞİŞTİRMEZ. [Ana liste](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/restart/v310-original-baseline/yayin/v310-SIFIRDAN-LISTE.md), [komut merkezi](https://github.com/marazali02012-wq/Arena-Forge-Pro/blob/control/v310-command-center/AGENTS.md), [devralma](DEVRALMA.md), [darbe](P0-DARBE.md), [dev katmanı](P0-DEV-KATMAN.md), [V319/V320](v319-visual-candidate/RAPOR.md) birlikte okunacak. Her yeni hata benzersiz kimlik, sürüm, mod, zaman/kare, çözünürlük, yeniden üretim, kök neden (bilinmiyorsa açık), aday, test, geri dönüş ve commit ile kaydedilecek. Hata kaydı silinmez; doğrulanınca durum değiştirilir. Görsel örnek veya JS hatası olmaması kabul değildir. Kullanıcı onayı gereken görsel iş kapatılmaz. Ana üs/giriş korunur; yalnız denetim ve kayıt, izinsiz tasarım değişikliği yok. Reklam ve mağaza askıda. Her ilerlemede bu dosya ve orijinal liste kontrol edilir. Başka dalı körlemesine birleştirme.

## Tek oynanabilir geliştirme kaynağı

- **Güncel ortak geliştirme, Faz 28:** [Kurucu](shared-playable/build_shared.py) Faz 27 + A03. HTML SHA-256 `c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c`, 87.510.104 bayt. [Oynanabilir özel ZIP](https://drive.google.com/file/d/1D7FV30zMPuEFTc9gP0ZRIeLbVdyos0w1/view) · [Savaş, görsel kapsam ve geri dönüş](a03-earth/RAPOR.md). A04 mevcut ortak sürümde stok savaş denetimine geçti.
- **Önceki ortak geliştirme ve geri dönüş, Faz 27:** [Kurucu](shared-playable/build_shared.py) doğrulanmış Faz 26, G04 ve A02'yi sırasıyla kurar. HTML SHA-256 `30124655affe6ff9f81e7338875607e980b59d7849b8352999ae0c5dbb6bd9f3`, 87.508.335 bayt. [Özel oynanabilir ZIP](https://drive.google.com/file/d/1-dEaaxVVBMsb5ISUbrC28c1l5CDicUyU/view) ve [800×360 savaş videosu](https://drive.google.com/file/d/1rzAUWC12KAdQkcLEWvlwVr8Aub-5zqUW/view). Geri dönüş için aşağıdaki Faz 26 kurucusu hazır. Ayrı A02 cihaz/görsel kabulü ve paralel işler açık.
- **Önceki ortak geliştirme ve geri dönüş (Faz 26):** [kurucu ve güncel işaretçi](shared-playable/build_current.py) / `1f7b3f077bce6f75121e30c3dc412b132d8f8daa`. Oynanabilir HTML SHA256 `a371fe8b3441e6c64cf68823df2ab179a1d80e7a20766c500293b1cb0599abb8`, 86.452.625 bayt. Son eklenen: Deste panelindeki kalan başvuruların kapanış ve maça girişte bırakılması; bir önceki oynanabilir faz 25 `3431e70d77d682509dd8bb276f784a2d243b0be80d29bb82c6e909ff7d6e5b63` (bayt eşit geri dönüş). Önceki adımlar aşağıda kendi kanıt kapsamıyla saklanır. Dağıtım veya ikinci güncel aday yok.
- A01 öncesi aynı 10 yama `8980d308e030e182d8d7ef7cdd3a08aac540cdc9cd06c2fd108dfb4c768c0351` ve özgün V320 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777` geri dönüş için erişimi kapalı Drive'da, bayt eşitliği doğrulandı. GitHub'da yalnız kurucu/yama var; özel oyun paketi herkese açılmadı.
- **A01 V2 önceki adayın testi**: yerel Chromium 740×360 misafir, doğal Gizli Bölge mağlubiyeti 33 sn, sonuç düğmesi açık, kılavuz 1/4 geri; bir kayıp ve profil yeniden açmada aynı. A01 yürüyüşü ayrıca gerçek çizici ve iki ekran boyutunda kontrol edildi. 3 görünen pati ≤0,842 CSS px/144 ms, dördüncü örtülü. Atağa geçişte ≈6,1 CSS px üst silüet sıçraması sürüyor. Piksel/performans açıkları geliştirmeye alındı diye kapanmaz.
- **Önceki 10 yama adayıyla sınırlı**: 800 Gizli gerçek kayıp/çıkış; [Sefer](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/5a782556301b42a8aaa3eaeb8077c27a38f5ef77) 740 41 sn gerçek ilk zafer, 2 Ruul parçası + tek H1 iki yeniden açılışta korunmuş; [Arena](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/03d7ae2e1fd605a9d93778baf65c289bb37918e4) iki ekran boyutunda ayrı gerçek maç/tek ödül. Bunlar son HTML'nin bütün modlar doğrulaması değildir.
- **Önceki G10 adayının testi**: yerel Chromium 800×360 misafir, doğal 30 sn Gizli Bölge kaybı, tek sonuç, rehber dönüşü, yeniden açılış profili eşit, sıfır JS hatası. Altın kubbe etkisi iki çözünürlükte 580 eş adım + 290 ayrı tek kalkan kontrolü; hasar/iyileştirme/emilim değişmedi. A01 sonrası önceki `c4e51660…` birebir geri alınabiliyor. G06 karışık sürüm 441 yerel snapshot QA eski A01 tabanındaki ayrı kanıt.
- **Önceki G06 adayının testi:** yeni G10 tabanında 147 yerel snapshot; eski kimliksiz gönderici → yeni alıcı 740'da 9/9 uçuş (düzeltmesiz 0/9), yeni → yeni 800'de 9/9 ve gerçek yay pivotu; hedef HP ve tekrar reddi eşit; sarı çizgi geri gelmedi. 740 ayrı doğal maç 37 sn; gerçek kayıp/çıkış/yeni açılış aynı profil, tek sonuç, sıfır JS. Önceki `0fd1a8f3…` birebir geri alınabiliyor. Gerçek soket, paket kaybı ve üretim PvP kabulü açık.
- **Önceki adımda sandık kabulü**: 740/800 Basit, Usta, Delüks gerçek düğmeden 6/6 açıldı. Kapalı kapak dizisi kaldırıldı; önceki açık sandık ilk karede, kartlar altında. Kredi/öğe/yuva/sayaç ve kayıt reddi davranışı değişmedi; her açılış bir kez. Özgün pre-Q04 gösterim işlevi birebir, eski zamanlayıcı/ödül işlemine dönülmedi. Donanım veya doğal sandık kazanma testi değil. Önceki `c5c6bc98…` aynen geri alınabilir.
- **Önceki G14 kabulü**: 740/800 yerel Canvas Kule 5; 96 mekanik adım eşit, yaşayan Kadim Dev gölgesi 2→1, ayrı elips yedeği ve ölüm/normal minyon gölgeleri korundu. Son adayda 740 gerçek Delüks +350/3, tek ödül/kayıt/yeniden açılış doğrulandı; eski görünüm işlevi birebir. Önceki `556fbd30…` aynen geri alınabilir. Kolosus/diğer bosslar ve WebGL kapsam dışı, G14 tümü kapalı değil.
- **Önceki A02 kabulü**: 740 dost/üst ve 800 rakip/alt; 8 çift x 76 = 608 eş mekanik adım. Yanlış dosta sarmaşık çizimi 48→0; gerçek kökün hedefi ve oynanış aynı. Ayrı 800 Basit sandık +75/1, sayaç ve kayıt reddi güvenli, kaydedilen ödül ve sonraki yuva yeniden açışta aynı. G14 önceki `fdba4d5f…` aynen geri alınabiliyor. A02 yeni çizim veya bağlantı kabulü değil.
- **Önceki A01 geçişi, geliştirme geçişi:** `b90fb6d3cacba143abf5703cb13ddccb772a1447`, tam `19865bae4dbfaa2938ab7c476e9dae027c40a937164dc224d4afb28c1f81db29`. Geliştirme kodu üst gövde ilk 96 ms, yalnız yürüyüşten normal/özele. 740/800 dört eşli 740 adım: -26/-16 hasar, faz ve konum değişmedi; alt çizim aynı. Yalnız altı 16 ms çizimde tek ek üst/alt ayırma çağrısı, diğer çizimler eş. 112 varlığın baytı aynı. En son 740 Usta gerçek sandık +175/2 bir kez ve kaydı aynı; önceki `11a5f25f…` aynen geri alınabilir. [Bağımsız görsel kanıt](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/76d554fc976315911fe074f43e17ca49b4194cd2). Tam çizim kabulü açık: kuyruk/kalça ve palet eşlenmiş kaynak kareleri, daha doğal gövde ve örtülü uzak arka pati; fiziksel/GPU ve sıcaklık/FPS ayrı. Mezar taşına dokunulmadı.
- **Önceki faz 18 ödül penceresi temizliği (0685df29…, 8afced1d…):** 740 gerçek Basit sandık +75/1, tek kayıt ve yeniden açılış eşit. Pencere değiştirme testinde eski Escape dinleyicileri 1→6 birikimi yerine hep 1; Devam/Escape/arka plan kapanışında 0. Eski sandık çizimi ve ödeme/sayaç aynı. A01 önceki `19865bae…` byte geri dönüş. İz SHA `7e83eaae…`.
- **Ayrı ilerleme testleri (`19865bae…`)**: Kupa Yolu Nekromancı hak kilidi/başarısız kayıt/yeniden dene ve geri aç (`44dede6`), Gece Büyücüsü 800 eşiği 1400→1399 yeniden aç→1400 tek hak (`c9adf55`), gerçek ücretsiz günlük +100/1 parça aynı gün iki yeniden açmada tekrar verilmedi (`719d50e`). Bunlar eski geliştirilen HTML'deki dar alan kanıtıdır, son adayın bütün ekonomi testi değildir.
- **Yayın kapıları açık:** fiziksel Realme C55 30 FPS, gerçek WebGL çizimi, uzun RAM kararlılığı, A01 son görsel kabulü, dört gerçek oyunculu Kolosus, canlı PvP/ödül/hesap, dokuz modun son HTML regresyonu, imzasız nihai AAB. G02 özgün 88/89 yeniden üretilemediği için açık; G01'in dar yaması bütün örtüşme sorununu kapatmaz. G09 genel yazı/yoğun savaş denetimi açık. Q08'in sınanan sonuç-düğmesi örtüşmesi ve ayrı yanlış “ilk zaferin” metni geliştirmede düzeltildi; bu kapsam dışı modları/cihazı kapatmaz.

## Kanıt kapsamı
- Saniye bazlı CSV: V318 00–35 (36 kayıt), V319 00–56 (57 kayıt); toplam 93 örnek. Tam doğal maçın tüm ara kareleri değildir; VS giriş görüntüsü ayrı. Önceki notlarda görsel örnek olduğu, kesin ayrı hata kaydı olmayan kareler de var. 40 ms örneklemeli dar ekran ve özel efekt fixture'ları ayrı tutulur.
- M01: V319/V320 800×360, 120+120 kare, 40 ms, iki takım/üç koridor; kontrollü fixture, iki birimin HP'si 1'e ayarlanmış. Her iki trace errors=[]; 50. indeks, motor zamanı 2.040 s: rakip lane 2 HP 88/89, aynı X 0.5338400000000011. Neden henüz kanıtlanmadı. Bütün kareler kaydedildi; her pikselin ve tüm hareketlerin insan gözüyle tek tek onaylandığı iddia edilmez.
- V320 SHA256 585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777. M03 farklı taban; hash koruması kaldırılmaz. V318–V320 yalnız ayrı adaylar; üretim onayı yok.

## Hata günlüğü (açık / aday düzeltme / test bekliyor)
| ID | Öncelik | Somut bulgu veya risk | Durum ve kanıt |
|---|---|---|---|
| G01 | P0 | M01 yakın dövüş gövdelerinin aşırı örtüşmesi | AÇIK; 1.56–1.76 s seçili kareler. Genel çarpışma kuralını değiştirme; özel sıçrama korunur. |
| G02 | P0 | V319/V320 M01 rakip alt koridor HP farkı 1 | AÇIK/BLOKER; 2.040 s, 50. indeks. Aynı X, 88/89 HP. Determinizm ve görsel RNG ayrımı araştırılacak. |
| G03 | P0 | Dev gövdesi öndeki yan koridor minyonunu yanlış örtebiliyor | AYRI V316 aday testi var; V320 2D/GL regresyon açık, dev küçültülmez. |
| G04 | P0 | Darbe tepkisi fazla savrulma/normal saldırı kesintisi | AYRI V316 aday testi var; tüm 59 ve doğal savaş doğrulanmadı. |
| G05 | P0 | FBX atlas ölçüsü, taban hizası, saldırıya geçişte boy değişimi | V318 ADAY; beş atlas için ölçü normalizasyonu, tüm hareketler kabul edilmedi. |
| G06 | P0 | 2D iskelette uzuv/silah ayrılması ve katman sırası | V318/V319 ADAY; ağırlıklı mesh ve parçalı sprite yolu. CPU yükü, tutuş ve geçişler açık. |
| G07 | P0 | Ayak kayması, havada asılı durma, yürüyüş/saldırı geçişleri | AÇIK; her minyonun basış, zıplama ve dönüş fazını ayrı denetle. |
| G08 | P0 | Ölümde yanlış iskelet/mezar regresyonu | AÇIK; M01 1.56 s mezar görülmüş, 59/59 doğrulanmadı. |
| G09 | P0 | Hasar yazıları portal önünde üst üste | V319 ADAY; V318 12–35 s örnekleri, iki portal ve yoğun savaş yeniden test. |
| G10 | P0 | Kalkan gövdeyi kapatıyor | V319 ADAY; V318 29–33 s, V319 30/47 s okunurluk artışı; 38/48 s yoğun efektler açık. |
| G11 | P1 | Yetenek başlığı HUD'a fazla yaklaşıyor | V319 ADAY; 53 s Toprak Çıkışı. |
| G12 | P1 | 740×360 üst koridor yetenek başlığı/HP çubuğu/hasar metni çakışması | V320 ADAY; 60+60 karelik 40 ms kıyas. Boş slot yoksa başlık saklanabilir; yeni risk, açık. |
| G13 | P1 | M03 Donduran Ok hazırlık/salım FBX pozu ve uçuş görünümü | Ayrı M03 adayında hazırlık/salım test edilmiş; gerçek ok uçuşu/yay ucu ve V320 entegrasyonu açık. |
| G14 | P1 | Çift gölge ve görsel çizim katmanları | V318 ADAY; yoğun 2D/GL, iki taraf üç koridor açık. |
| G15 | P1 | CPU mesh, eski WebView, yoğun savaş FPS/GC/bellek | RİSK, ölçülmedi; fiziksel C55 hedef 30 FPS, 740/800 çözünürlük. |
| G16 | P1 | M01 eski sarı çizgi kullanıcı reddi ve M07 eski görsel RED | AÇIK; önceki reddi kabul sayma. |
| G17 | P0 | M07 yerden çıkış fazında mevcut FBX karelerinin seçilmemesi | Ayrı V317 adayında onarım ve test raporu var; V320 entegrasyonu/görsel kabul açık. |

## 10.12.2026 — G02 yeniden denetim ve commit eşitleme

- Güncel dal başı denetim başında [07cc369](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/07cc369d3f396e5db67760e0c16e7a38d81bd81b); önceki liste başı 779e267 ile GitHub compare: +1 commit, -0, 7 ek QA dosyası. 110 uzak dal adı sayfalı olarak listelendi. [Önceki çapraz dal envanteri](DALLAR.tsv) 110 satır; tüm tarihî commitlerin yeni yerel klonu değildir (Git DNS engeli). Aktif eski liste başı e19bc23033c7a80d22f2b4ec084283a6674b4b91 ve komut merkezi yeniden okundu. Eski üretim/deney dalları değiştirilmedi.
- G01: önceki 1.24–2.20 s yakın plan M01 kareleri tekrar gözle denetlendi. Özellikle 1.56–1.76 s iki yüz/gövde yaklaşması, 1.80 s ayrılması açık. Saldırı çiziminde geçici lunge ve poz kayması olası etken; hangisinin gerçek kök neden olduğu kanıtlanmadı. Genel temas/menzil/hasar kuralını değiştirme. G01 AÇIK.
- G02: [gerçek kaynak statik kontrol kodu](v319-visual-candidate/g02_static.py) ve [çalıştırılmış çıktı](v319-visual-candidate/G02_STATIC_RESULT.txt), commit 8c2c82a ve 0578ab6, readback eşit. Tam V319 ve V320 SHA doğrulandı. Kaynak diff 7 değişiklik bloğu; attack, af323ApplyHit, af327AttackMods, tick ve af330SeedRng/af330Rand blokları birebir. Yeni doğrudan RNG çağrısı yok. İzole Node: aynı seed 12345 için 1000/1000 RNG değeri eşit; 12346 farklı. Bu savaş eşitliği değil. Gerçek Chromium fixture localhost açılışı ERR_BLOCKED_BY_ADMINISTRATOR; yerel HTML içerik yükleme denemesi de iz üretmeden sonlandırıldı. G02 AÇIK/BLOKER; ilk 88/89 HP farkı silinmez. Aynı seed, 40 ms sabit motor zamanı, aynı başlangıç, iki takım üç koridor ve 740/800 çözünürlük ile tekrar yapılacak; RNG durumunu ve her hasar olayını kaydet. Başarısız veya başlatılamayan testi PASS sayma.
- G17 (P0, ayrı dal adayı): [M07 Toprak Yarıcı çıkış FBX fazı](fbx59-m05-m07/RAPOR.md) eski toplu adayda null; 30–39 mevcut atlas kareleri başarıyla tamamlanan tünelin toparlanmasına bağlanmış. GitHub raporu: 60 eşli senaryo, 4.440 adım, HP/konum/faz/tünel/isabet/portal eşit; 12 çıkış, 12 normal, 12 kesinti, M05 ve M06 12'şer regresyon. Kaynak 7dab89d... -> 71e7ef1...; V320'den farklı. Rapor ve yama okundu; bu oturumda yeniden çalıştırılmadı. G17 ENTEGRASYON VE GÖRSEL KABUL BEKLİYOR. M03 uçuş oku ve M07 dev örtüşmesi açık. M01, M03, M07 çalışmalarını çakışmadan birleştir; SHA korumasını kaldırma.
- Drive G02 kaynak ve sonuç yedekleri: https://drive.google.com/file/d/1_YJyZymt8y5ufbVomEsFedtHn9yTne8O/view ve https://drive.google.com/file/d/14WiDoQecz-7emEuD1QiZZ6gUwgsOh1Ca/view . Bu tur oyun HTML, ana dal, Play, ödül/denge ve sunucu değiştirilmedi.

## G12 alt bulgusu — üst bildirim çakışması (10.12.2026)

- V320 gerçek kaynakta `af310AvoidArenaPills` boş alternatif bulamadığında çakışan x koordinatını geri verebiliyor. Çağıran `afV320CaptionSlot` bunu boş yer sanıyor. Ayrı, tek satırlık QA adayı gerçek dikdörtgen kesişimini ayrıca reddediyor. Oyun mekaniği ve ortak yerleştirme yardımcısı değişmedi.
- [Yama ve test](v319-visual-candidate/g12_pill_guard.py), [çalıştırılmış sonuç](v319-visual-candidate/G12_PILL_RESULT.txt): 8/8 zorlanan RED→GREEN; 1000 sentetik geometri senaryosunda 34 eski çakışma, adayda 0; kalan 966 konum birebir aynı. 740/800/1110/1200 genişlikleri. Gerçek fonksiyonlar Node'da izole çalıştırıldı; doğal maç veya görsel kabul değil. Taban SHA256 585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777; aday 95a75541c67c76be8139445e9b009274d0335c5ce89443a2a6895158946929e7; ters dönüş PASS. Commitler 1f2c47e ve adc7db5. Drive yedekleri: https://drive.google.com/file/d/1-VSlW6rL6QRCfty3IfA0pKM9QwBVQSqR/view ve https://drive.google.com/file/d/1pUkDcQFS0bvN_-YWYN_AfmrYzqEeoIZF/view .
- G12 AÇIK/ADAY: gerçek HUD, dar ve yoğun savaşta görsel kabul, performans ve G02 eşli savaş testi gerekli. G01/G02 açık kalır. Dot ajanlarıyla çakışmamak için üretim HTML değiştirilmedi; entegrasyon ajanı onayı ve doğru taban zorunlu.

## Paralel entegrasyon kapısı — 10.12.2026

- **G01 — AÇIK / Canvas adayı:** V320’de karşılıklı M01 normal saldırı çizimi için birleşik adayda iki takım × üç koridor × iki çözünürlük, 12/12 kontrollü vaka ve 1.320 mekanik adım eşit. Görsel baş ayrımı +7,137–7,732 CSS px; kılıç/efekt örtüşmesi ve fiziksel cihaz kabulü açık. SwiftShader denemesi Canvas’a düştü; WebGL geçişi değil. [Ajan yaması](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/b4f50883b227636578ff3fa8e5775fe9cd2c6b7a) · [Birleşik kanıt](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/968bb467fa626df4a0aa56b34520c0bfdd840b7c).
- **G02 — AÇIK:** Aynı seed/HP=1 kontrollü V319/V320 yeniden yapımında 120/120 iz eşit, ölüm 2,080 sn; eski 88/89 farkının orijinal kurulum ve olay sırası yok, kapanmadı. [Yeniden yapım kanıtı](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/bdf504315e721b5bde609997d65dae986e1a57d5).
- **G12 — AÇIK / V2 şartlı aday:** İlk V1, Canvas gerçek DOM panelinde etiket kutusunu 41+41 kez kapatmaya devam ettiği için reddedildi. V2, QA’da özellikle büyütülen panelde 740×360 ve 800×360 gerçek render ile 82→0 gerçek kutu kesişimi; eksilen etiket yok. 640 ayrı +128 birleşik fixture adımında mekanik izler eşit. Doğal yoğun savaş, WebGL, performans ve fiziksel cihaz açık. [Önce/sonra ve test](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/968bb467fa626df4a0aa56b34520c0bfdd840b7c).
- **G18 — AÇIK / ayrı görsel hata:** 800×360 doğal V320 maçında HUD 02:45 civarında yerleştirme kılavuzu rozeti/saha üstü okunurluk. G12 beceri başlığı/panel çakışmasından ayrı. [İlk gerçek kare](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/3e10474c740d36fdb0821435c2e85fe8b4356d1f); iki çözünürlükte kontrollü doğrulama ve aday testi bekleniyor.
- **Sistemler / kart çekme — şartlı aday:** Karanlık Geçit’te yerel iki gerçek Chromium istemcisi ile ikinci koltuğun çekmeme hatası yeniden üretildi, ayrı V320 adayında 71,86 sn tam maç, dört yeniden yükleme, iki tarafta tutarlı kazanan ve birer yerel fiş. Test yerel sunucu taklidinde; diğer sekiz mod/canlı hesap ve birleşik aday açık. [Kanıt](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/906f4a131a7223fb5a00bc49467736d54fc2fff6).

Bu kayıt üretim HTML, oyun dalı çalıştırma paketi, ana dal, canlı servis veya Play’i değiştirmez. V320 bütünleşik minyon kabul sayısı ve sürüm kapısı değişmedi.

### Dörtlü V320 yerel uyum kapısı (test adayı, ürün değil)

- [Ayrı entegrasyon dalı / çalışmış kanıt](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/6d4e3042a247715631e07f1d82c8d27dd67608b3). HTML SHA256 866ca6b6d535eb203047b46f1b79b0dc05895fbb500a4e681e266f16ff51f249; G01, G12 V2, ikinci koltuk kart çekme ve G18. Çakışmayan çıpalar, ters dönüş birebir. 740/800 gerçek Canvas: G01 1.320 eşit mekanik adım, G12 128 eşit adım ve 82→0 kesişim, G18 204 yerleşim koordinatı ve 4 gerçek bırakma. Bunlar aynı aday üzerinde ayrı testler. [G12+G18 aynı kare kontrolü](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/5a4d2b335769b96ab47f317f882390151dd7c76e) ayrıca yapıldı: 128/128 mekanik, 1.920 yerleşim probu eşit; başlık/panel 82→0, başlık/rozet 0→0. Kasıtlı 115 px stres paneli ÜST’ü iki sürümde de örtüyor; doğal panel görülme sıklığı, GL ve cihaz açık. ORTA/ALT gerçek karede okunur.
- Karanlık Geçit iki Chromium istemcisi, izole yerel test sunucusu: 87,83 sn doğal maç, 20/20 geçerli kart, 18/19 çekiş, tek fiş her oyuncu, 4/4 yeniden açma, sıfır JS hatası. Canlı hesap/veritabanı, diğer modlar, fiziksel telefon, doğal WebGL veya G02'nin kapanması değil. G03/G15/FBX eklenmedi. Üretim HTML/Play/canlı servis değişmedi.

### Ek bağımsız kapsam kanıtları — G başlıkları kapanmadı

- **G08 açık:** [Exact V320 Canvas M02/M03](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/f226cecb46e1e97575b7e1fa907f6eb9c6cc7df3), iki takım × 740/800, orta koridor, 8 vaka/912 adım. Gerçek normal son isabet, tek mezar, canlı/ölü rig ve eski iskelet kalıntısı yok. M02 sonrası geçici kalkan biçimli efektin kökeni araştırılmadı. Diğer minyonlar, kalabalık/özel ölüm/boss/online/WebGL/cihaz açık; oyun yaması yok.
- **G09 açık:** [Exact V320 yoğun üst portal](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/948433d8f864e8a32cb6b36f12428cc4a8bb2fcf), iki takım × 740/800, 4 vaka/432 adım. Vaka başına 25 gerçek portal hasarı, 12.507 HP farkıyla eşit; sayı-sayı kesişimi ve ekran dışı kesilme 0. Doğal eski V318 aynı maç değil; sayının gövdeyi örtmesi, diğer arenalar/koridorlar, WebGL ve telefon açık; yama yok.
- **G10 açık:** [Altın Nöbet flaş tek çağrı adayı](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/2110be73760312d57edd99e39a43ea4fafc580f0) ve [ayrı beşli QA HTML uyum kontrolü](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/1d56324c39b5cff0bb057ce79688087760620663). Dörtlü kodla çakışmayan tek ankraj, exact geri dönüş; 740/800, iki takım, 640 eşit Canvas mekanik adımı. Yaşayan 28 flaş çağrısı alfa 1→en çok .43; mevcut kubbe, ölüm, mezar ve kısa pasif kalkan değişmedi. G08’deki geçici şekil bu izole ölüm kanıtında savunma sonucunun kısa görsel etkisidir, ceset değil. Kalabalık, diğer kalkanlar, WebGL, gerçek Android ve bütün sistemler tekrar koşulmadı; oyun/dörtlü paket, canlı ve Play'e aktarılmadı.
- **G14 açık:** [Taş Devi rig + Zincir Kıran atlas](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/6c3432d02e84b5fbc60ecca5a1e7e0056d37dcce), iki takım/üç koridor/740–800’de 288 Canvas yürüyüş adımında iki aktöre tam iki gölge, ikisi de gövdeden önce; test kontrolde 0 ve bilerek 4. Ölüm, uçuş, boss, kalabalık GL ve fiziksel cihaz açık; yama yok.
- **G15 açık:** [V320 Yankı eski inset simülasyonu](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/927e80ac17b3a8aaf4d78e58bd38af529fe09904), 12 gözlem; iki CSS kuralında dört kenar fallback adayı, görünüm düzeliyor ve modern düğme geometrisi korunuyor. Eski WebView özelliği önceki V317 emülatörde ölçüldü, V320 düzeltmesi yalnız modern Chromium simülasyonudur (gerçek V320 eski WebView/APK/telefon değil). Ayrı Canvas scheduler maliyet riski nedeniyle HOLD, yama birleştirilmedi.
- **Sistemler ayrı kapsam:** Exact kart-çekme adayı 205362b2… üzerinde [üç yerel iki Chromium PvP](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/c94c91d5eb3d2cfc1a88bc0d07f547e27101d6f9) (Karanlık Geçit, Sancak Hâkimiyeti, Gizli Bölge) ve **ayrı iki kısıtlı çevrimdışı senaryo**: [solo Kolosus](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/a3d49b22f5e04fe7c7101c1d1e7fe872e4ea60fa) gerçek boss/tek ödül, 2v2 değil; [Yankı İstilası ilk kademe](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/c94c91d5eb3d2cfc1a88bc0d07f547e27101d6f9) gerçek dört dalga ve tek ödül, tam 30 kademe değil. 3+2 sonucu 5/9 çevrimdışı sayılmaz; canlı hesap/veritabanı, dört gerçek oyuncu, tam mod matrisi ve fiziksel cihaz açık. Dörtlü adaya ek diğer modlar taşınmadı.

### Altılı exact V320 QA — ürün HTML’si değil

[Seri sınırlı sonuç](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/958f16e3defe2744680836d49bf411970fe82695) · [Sabit kaynak tarifi](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/949e1c681c7c7e5162d4d117a5bb1b1fe4e9a070) · [Yalnız sahibi erişebilen ham kanıt](https://drive.google.com/file/d/1Ws9u03dhAITNNfPJjxpTZqMWBWSwcugp/view), SHA256 8fbf7e8792295ea5ff15658664b10a338dc70977e7d4b38b451f435459c43adf. Dörtlü 866ca6b6… + G10 ve A08 → exact 0be1f941d3a0b38c77e9f0865f9e782530087061f9527f5baeee6029da8e2bd4. İki sıralama aynı, tam tersine dönüş dörtlüye birebir. G10 640 eş motor adımı ve 28 bursta alfa 1→en çok .43 (kubbe/HP/mezar aynı); A08 36 vaka/3.024 eş adım, 72→0 geriye kanca, gerçek 27 HP ve kesilme/kaçışta 0. İki çözünürlükte gerçek Canvas, ayrı düzenekler ve sırayla; tüm modlar veya eşzamanlı doğal maç değil. A09 ayrı aday ve uygulanmadı; A07 devam ediyor. G02/GL/cihaz/canlı açık, hiçbir runtime veya yayın kabulü verilmedi.

### Mod sonucu ve Q08 tekilleştirme

- [Exact 205362b2… adayında yerel mod kapsamı](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/2be6711f01860ba8b351930b02a7e5ecfb7adf2c): **5 çevrimdışı ilk-kademe doğal zafer** (solo Kolosus, Yankı, Doruk, Hikâye Seferi, Gökyüzü Adaları) + **1 ayrı çevrimdışı ilk-kademe doğal mağlubiyet** (Gizli Bölge). 740/800 testleri tüm modun tüm kademeleri veya 6 zafer değildir. 3 gerçek yerel iki istemci PvP modu ayrı; canlı ve 4 gerçek oyunculu Kolosus yok. Gizli mağlubiyette 1 kayıt, kupa −10, kredi +375, 1 sandık, 0 mühür ve kademe aynı. Görsel +6 minyon parçasının envanter kalıcılığı ölçülmedi; zafer ve ileri kademeler açık.
- **Q08 — tarihî RED: sonuç rehberi; ayrı G kimliği yok.** 740×360 gerçek Gizli mağlubiyet sonu ders/sandık rehberi `Moda Dön` düğmesinin sol ucuna taşıyor; 800×360 aynı olayda düğmeden ayrı. [Eski aynı tip sonuç-üstü sandık rehberi](q08-result-guide/RAPOR.md) Bayrak örneğinden, farklı exact HTML’de rehberi sonuç süresince saklayan aday. Yeni bulgu G18 saha yerleştirme rozeti değil; Q08 ailesine bağlı. Bu önceki RED kaydıdır; sonra sonuç süresince rehber/düğme çakışması için ayrı doğrulama yapıldı ve çözüm geliştirmenin temel zincirine alındı. Düğmenin çalışmadığı, fiziksel cihaz veya yeni onarım iddia edilmez.

### Yedili QA — A09 ayrı teknik kapı

[Exact kaynak ve ortak yardımcı denetimi](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/de7eec29c5f4b103ab62bc0f86afbf6c2eeb7ccf) · [Seri A09 eş sonuç](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/c88b823022133c133031a34f7c0ca8966c998bf0) · [Yalnız sahibi erişen ham iz/ekran](https://drive.google.com/file/d/1DuGL8vr7RpSNUP8lMNltiQ8GhbeR_q2s/view), SHA256 0c5df5c958604e9d01435f51d7aabb28e710f0eb22fe366e70a7289090e68524. Altılı 0be1f941… + A09 üç görsel ankrajı → QA-only exact d159429acc5be36a690835a61e3078fb202228d044fbcb36a0536284ba33daa8. Temel caster ve A08 yardımcıları birebir, ters dönüş exact. 740/800 iki yön/üç koridorda 36 A09 vaka, 3.024 eş motor adımı; 12 gerçek .063 çekiş aynı, 12 kaçışta çekiş yok, sersemlemede sahte örgü/işaret 108/12→0/0. Bu aynı anda doğal A08/G10/A09 savaşı değil; diğer kapsamları ve cihazı doğrulamaz. Recovery ürün HTML’ye uygulanmadı.

**A07 ayrı kanıt artık mevcut:** [Buz Elementali tekil render düzeltmesi](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/5405937686f5c94db38eaa9f1811b8720d0425e5), exact yerel 1f31e9cb…, 48/4.032, boş hedefte 480→0 yanlış atlas, 12 gerçek yedek hedefi izler; eski stok FBX anahtarları korundu. Bu yediliye eklenmedi. Ortak çizim kancası çakışma ve aday test kapısı ayrı; yeni A07 çizimi veya kabulü yok.

- **Q08 bağımsız düzeltme adayının gerçek sonucu:** `316bdfee24c82bacf102ddae5821e3a9e87e9c895d191e0a18eba1346dbef63f` ayrı HTML. [740 diskten aday](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/27661ce8f735791672b31fc3ab7d2b73d1122776) ve [800 diskten ayrı koşu](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/60e493c9285c00934f47d26ac3b9b790137174e8). İki gerçek Gizli PvE portal mağlubiyetinde sonuç üstü rehber/düğme kesişimi 0; Moda Dön + Geri ile 1/4 rehber geri geliyor, sonuç/dönüş/yeni sayfa aynı profili koruyor. Sonuca sonradan JS takılması değil; çalıştırılabilir exact aday. Bu bağımsız koşuda “ilk zaferin” metni değiştirilmemişti; o metin daha sonra ayrı faz 20’de düzeltildi. Düğme örtüşmesi düzeltmesi geliştirme zincirinde korunuyor. Buradaki iki sonuç testi diğer modları, fiziksel Android’i veya canlı sistemi doğrulamaz.

### Ayrı yerel kanıt — G06 ve Karanlık Geçit ilk boss

- **G06 açık:** [M03 Donduran Ok alıcı örneği](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/f19dcfb75544f672ab043870a036bf0cc87dc458), exact ayrı ayna adayı 5283f97c… . 740 RED (yerel ev 9 gerçek uçuş karesi/alıcı 0); aday 740/800 gerçek ev ve alıcı 9/9, 49 snapshot örneği, aynı yay pivotu/tek ok/tek olay, HP 2983→2971, tekrar snapshot reddedildi. İki gerçek Chromium sayfası ama snapshot tarayıcılar arasında test koduyla verildi; WebSocket/canlı/gerçek gecikme/kayıp/fiziksel cihaz/GL geçişi değil. Kendi ayrı kaynak adayı, başka adayla birleştirilmedi.
- **Karanlık Geçit ilk boss resmi açık / şartlı aday:** [573b48ad gerçek yerel Canvas](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/573b48ad746c21a2c62242059fadd4f302479f94), ayrı SHA 73a997fb…, tek yerel ilk-rotasyon atlas isteği. Stokta 740 portal tetik ve 800 timer tetikte ilk kare bir yanlış golem; iki aday ilk karede doğru Küllerin Hükümdarı idle atlası (2/2). Gerçek motor saati ve sürükleme, zorla doğum yok; moda göre HP/timer/zorluk/başka rotasyon korunuyor, iki doğal koşunun portal canı/koridoru birebir değil. Uçurum Ejderi/Boşluk İmparatoru, ağ, Chrome83/Android ve decode performansı açık. Ayrı QA, varsayılan kaynak değil, A01/diğer adaylarla birleştirilmedi.

## Ana geliştirme listesi — tüm oyun kapsamı
Bunlar henüz test edilmemiş kapsam maddeleridir; doğrulanmış yeni hata olarak sayılmaz. Orijinal liste sırası ve önceki kullanıcı kararları geçerli.
- [ ] 01: 59 minyon; hedefleme, gerçek isabet/HP, normal/özel saldırı, yürüyüş, hasar, ölüm, silah/ayak, iki takım üç koridor. M01 açık; G01/G02 önce.
- [ ] 02: Savaş giriş VS/geri sayım, kart yerleştirme/enerji, üç koridor, 10 saha, kamera, portal, HUD, sayaç, efektler, ses, bitiş/sonuç. Menü/giriş/eğitim/ana üs yalnız gözlem; korunacak.
- [ ] 03: İki gerçek cihaz online eşleşme, bot fallback, tek sonuç, kupa/ödül/sıralama; bağlantı kopması ve hile koruması.
- [ ] 04: Dokuz mevcut modda baştan sona doğal maç, Kolosus/2v2 boss, Yankı, Bayrak ve diğer modların koşul/sonuçları.
- [ ] 05: Sandık, Pass, Kupa Yolu, minyon parçası, etkinlik ödülü, ekonomi/kayıt; reklam/mağaza askıda.
- [ ] 06: Sohbet, arkadaş, PM, canlı sosyal SQL ve yetkilendirme.
- [ ] 07: Fiziksel Android, FPS, frame-time, GC/RAM, yükleme, WebGL/Canvas, 740×360 ve 800×360, C55.
- [ ] 08: Ölüm/yanlış iskelet, mezar taşı, tüm minyonlar ve boss.
- [ ] 09: Özgün 2.5D/FBX görsel kalite, ışık/gölge, rol/boy, silah, özel efekt ve ses; varlık kimlikleri korunur.
- [ ] 10: SDK, Google giriş, kayıt/senkron, fiziksel cihaz, dokuz mod tam regresyon; APK/AAB/yayın en son.

## 59 aktif kartın denetim sayacı (V320 kaynak AF59_SELECTED_IDS)
Kaynak kimlik sırası M numarası değildir. Her satır tüm bireysel kabul koşulları geçince işaretlenir; önceki ayrı dal onaylarını geçersiz kılmaz. V320 bütünleşik kabul 0/59.
- [ ] `af37_agir_zirhli`
- [ ] `af37_alev_muhafizi`
- [ ] `af37_alev_silahcisi`
- [ ] `af37_altin_muhafiz`
- [ ] `af37_arbaletci`
- [ ] `af37_ates_buyucusu`
- [ ] `af37_ates_elementali`
- [ ] `af37_buz_elementali`
- [ ] `af37_buz_muhafizi`
- [ ] `af37_buz_sovalyesi`
- [ ] `af37_cuce_savasci`
- [ ] `af37_dovus_ustasi`
- [ ] `af37_dovus_ustasi_ii`
- [ ] `af37_elit_kadin_savasci`
- [ ] `af37_golge_avcisi`
- [ ] `af37_golge_buyucusu`
- [ ] `af37_golge_suikastci`
- [ ] `af37_isik_sifacisi`
- [ ] `af37_iskelet_kalkanli`
- [ ] `af37_iskelet_savasci`
- [ ] `af37_kesifci`
- [ ] `af37_kilicli_asker` — M01: 240 kayıt, G01/G02 açık
- [ ] `af37_kizil_duellocu`
- [ ] `af37_kristal_golem`
- [ ] `af37_lav_golemi`
- [ ] `af37_mavi_buyucu`
- [ ] `af37_muhendis_nisanci`
- [ ] `af37_nekromanci`
- [ ] `af37_ork_savasci`
- [ ] `af37_orman_okcu` — ayrı M03 adayı var, entegrasyon açık
- [ ] `af37_orman_ruhu`
- [ ] `af37_ruh_cagirici`
- [ ] `af37_samuray`
- [ ] `af37_savas_muhendisi`
- [ ] `af37_tas_devi`
- [ ] `af37_zehirci`
- [ ] `afn_alize_bicakli`
- [ ] `afn_ayaz_kalkanlisi`
- [ ] `afn_bulut_dalgici`
- [ ] `afn_buz_zurnacisi`
- [ ] `afn_donuk_mizrakci`
- [ ] `afn_el_arabali_topcu`
- [ ] `afn_firtina_baglayici`
- [ ] `afn_gece_yirticisi`
- [ ] `afn_kapi_ustasi`
- [ ] `afn_kar_fenercisi`
- [ ] `afn_kehribar_sovalye`
- [ ] `afn_kiragi_dokuyucusu`
- [ ] `afn_kirik_kuklaci`
- [ ] `afn_kirik_saat_efendisi`
- [ ] `afn_kok_titani`
- [ ] `afn_kutup_kiricisi`
- [ ] `afn_mantar_davulcusu`
- [ ] `afn_ocak_dovucusu`
- [ ] `afn_sedef_pervane`
- [ ] `afn_sicrayan_kocbasi`
- [ ] `afn_toprak_yarici`
- [ ] `afn_zincir_kiran`
- [ ] `mage`

### A09 Kırık Kuklacı simgesi — paylaşılan geliştirme faz 19

- Kaynak `6e26ac4cc279ac200da13fb597947418659ec1ca`; oynanabilir HTML SHA256 `b837987d6893b283f7c65cd35db5b783bed51216c685c0e4f23e2e18c54c7c52`. 740/800 kontrollü gerçek oyun 10 eş / 860 aynı mekanik adım. Gerçek çekiş işareti onaylı hedefte; iptal, boşa çıkma ve yakın başka hedef kontrollerinde hatalı 232 kare → 0. En uzak sapma 42,336 → 0 CSS px. Mevcut görsel atlas, ip, hareket, HP, kupa ve kayıt kuralları değişmedi. Uygulama paket kaydı yerelde test edildi, canlı hat değildir.
- Tam bu adayda 740×360 Delüks: eski açık sandık görseli, 3 kart, tek +350, sonraki yuva ve açılan kayıt korundu. [Oynanabilir özel ZIP](https://drive.google.com/file/d/1O-AREcDGCS7aFI7RRud0OnN-TUYiPpx9/view) · [Önceki birebir sürüm](https://drive.google.com/file/d/1n0jF9caak6ywnIQH61vzSzlLIY_qEEFN/view) · [Test kanıtı](https://drive.google.com/file/d/1Dc5pfP1t6ceagcoj_2931SWrg_OTM3yX/view). Bu bir A09 çizim kabulü, fiziksel cihaz/WebGL onayı veya yayın değildir.

### Q08 yanlış ilk zafer ifadesi — paylaşılan geliştirme faz 20

- Kaynak `62f820608736e6f6564bb9ad95e89a93a35dd557`; oynanabilir HTML SHA256 `6126d7f6fd8ab65e4aff34c9d8a9db792c734f34588bd4aac4bf7c7dde8af930`. Tek metin: “Sandığını açmak için SANDIKLAR'a gir.” Eski sandık görünümü, A01, ödül, rehber koşulu ve sonuç mantığı değişmedi. Bu, önceki Q08 düğme örtüşmesi düzeltmesinden ayrı bir metin değişikliğidir.
- Tam bu sürüm 740×360 yerel Gizli Bölge 29 sn gerçek yenilgi: sonuç düğmesi açık, çıkışta rehber 1/4 doğru metin, +325 kredi/−10 kupa, tek yenilgi ve bir uygun sandık kaydı yeniden açınca aynı, sıfır JS hatası. Bağımsız önceki metin denetimi 740/800 `6623dcdd883e85f0440dc3f625900efb13709157`, bu kesin sürüm 740.
- [Güncel özel oyun ZIP’i](https://drive.google.com/file/d/1yLfdWJ5hLiaGqT7NS-HSnjoysSllxdLj/view) · [Birebir eski A09](https://drive.google.com/file/d/1O-AREcDGCS7aFI7RRud0OnN-TUYiPpx9/view) · [Yerel test kanıtı](https://drive.google.com/file/d/1kUhK5rDEbCq2dC7NBRZO4ZWdzIQlhvom/view). Canlı/Play değişmedi.

### G14 çevrimdışı solo Kolosus gölgesi — paylaşılan geliştirme faz 21

- Kaynak `94f49cea020f98cd014a7c3694c9056f2987951f`; oynanabilir HTML SHA256 `fc9cc97f08b2367dcee6b1a9ff73ab2024545d75ae69bcfc1265d166092c06bb`. Yerel gerçek savaş motoru 740×360 ve 800×360 Canvas A/B: Kolosus gölgesi 2→1, olağan iki birim gölgesi aynı. Dört canlı atlasın biri yüklenmezse genel gölge kalır; genel katman kapalıysa aynı atlas gölgesi kalır. 164 mekanik kayıt, vuruşlar, dizilim, ölüm ve sonuç eşit; sıfır JS hatası.
- [Güncel özel oyun ZIP’i](https://drive.google.com/file/d/12M-1x0zsKg9aG6fgTBwdXyQoosm1DnLF/view) · [Birebir önceki Q08](https://drive.google.com/file/d/1yLfdWJ5hLiaGqT7NS-HSnjoysSllxdLj/view) · [Test kareleri ve ölçüm](https://drive.google.com/file/d/1p6LG52AfSXFrRu_8EYLaMxXdndE0I-Cd/view).
- Daha önceki Kadim Dev düzeltmesi korunuyor. Yakın dövüş gövde örtüşmesi, gerçek 2v2, donanım WebGL ve fiziksel Android bu kapsamda değildir. Canlı/Play değişmedi.

### G03 çevrimdışı solo Kolosus–M01 teması — paylaşılan geliştirme faz 22

- Kaynak `2537935ff43f68565a9c0d7b52ebaf6d83842d53`; oynanabilir HTML SHA256 `bdf9f635a041ec7b407bfb97e6718c877b184823abbc0e52303129c9e923c7c8`. Yalnız M01 gerçekten aynı koridorda, menzil içinde ve doğrudan hedefi Kolosus ise var olan iki bitişik gövdenin çizim sırası değişiyor; yeni efekt, hasar, menzil, HUD ya da gölge değişikliği yok.
- Gerçek yerel Canvas 740×360 ve 800×360: kaskın tamamen kapandığı örnek kareler sırasıyla 10→0 ve 3→0; yeni görüntüler gözle kontrol edildi. 334 eş adım, gerçek 3×23 M01, 5×18 normal boss, 21 slam ve kontrollü bitirici hasar aynı. Sıfır JS hatası. Yakın çevrede başka minyonlar, WebGL, gerçek 2v2 ve fiziksel Android açık.
- [Güncel özel oyun ZIP’i](https://drive.google.com/file/d/1E-YvDPSNmdTBxITyYBg_YKkX82x5qkfV/view) · [Birebir önceki G14](https://drive.google.com/file/d/12M-1x0zsKg9aG6fgTBwdXyQoosm1DnLF/view) · [Önce/sonra kareler ve ölçüm](https://drive.google.com/file/d/1wIqOsrV1e2aDrPqNhMUbR79HIWDfCOhE/view). Canlı/Play değişmedi.

### A10 Kırık Saat Efendisi sahte mor parlama — paylaşılan geliştirme faz 23

- Kaynak `6f07423b9a7acbe69252ba73f00938a00dfe9d19`; oynanabilir SHA256 `3e2aed20a61e7880b29fc126fbcddd3564f0d23cc95be18b99d441dfc7fb749c`. Yalnız #18 mor parlama gerçek Kırık Saat Alanı yaratılmışsa çiziliyor. Yeni çizim/rig, hasar, etkilenme, süre, atlas veya ağ şeması değişmedi.
- Tam güncel kaynakta gerçek Canvas kontrollü 740×360 üst dost / 800×360 alt rakip: 10 çift, 1.550 eş adım; iptal sonrası hatalı parlama 80→0, gerçek 320 aynı. Pozitif, alan kurulmadan çıkış, bağışık, alan sonrası çıkış ve geç bağışıklık denendi. İki boyutta bağımsız gözle görsel kontrol geçti. Tam 60 çift/9.300 önceki exact fc9 için ayrı kanıt `db5e6d2276b35aff840a3f37d5f5279b2a11af51`.
- [Güncel özel oyun ZIP’i](https://drive.google.com/file/d/1-dPRFa3Bqxb3vkEDrhzz58PxvNVVOfYp/view) · [Birebir önceki G03](https://drive.google.com/file/d/1E-YvDPSNmdTBxITyYBg_YKkX82x5qkfV/view) · [Karşılaştırma kanıtı](https://drive.google.com/file/d/1FZagPiaXeYOlMglSf2WtQ8WqLQhlDqO6/view). Tam A10 çizim kabulü, Android/WebGL/canlı doğrulaması ve yayın değildir.

### Sefer Tekrar Oyna mod kapsamı — paylaşılan geliştirme faz 24

- Kaynak `73616a1c30bfa0caf7362bdd2a5ec247c0cba586`; oynanabilir SHA256 `9d635e082656b0492e4b5ce394fe8e695b53ae11c01520406441d3d647fee666`. Tekrar artık eski Gökyüzü/Bayrak modu yerine son oynanan maçın gerçek modunu kullanır. Yalnız üç sonuç/tekrar koruması değişti; ödül ve oyun mekanikleri değişmedi.
- Tam bu değişiklikle 800×360 gerçek yerel iki maç: önce Sky ve Sefer birer kez kazanıldı, Tekrar eski sürümde Gök Adası 2, yeni sürümde Sefer Aşama 2; iki tarafta 697 kredi, maç başına bir kayıt, sıfır JS hatası. Önceki kesin bdf9→ebed69 ikilisiyle 740 da kapsamı doğruladı. Süreler doğal maç, eş olmak zorunda değil. `0325b8393b8aece2136955da11343a5dbde624fb`.
- [Faz 24 özel oyun ZIP’i](https://drive.google.com/file/d/1Qan1Ty44ClvVgHUsmZ1nU64x5c8sRuMO/view) · [Birebir önceki A10](https://drive.google.com/file/d/1-dPRFa3Bqxb3vkEDrhzz58PxvNVVOfYp/view) · [800 önce/sonra kanıtı](https://drive.google.com/file/d/1-DlkKZZvKgjgyQH8HnzZCNpoau12PiAX/view). Canlı/Play değil.

### Haftalık ve başarım ödüllerinde başarısız yerel kaydı geri al — paylaşılan geliştirme faz 25

- Kaynak `c1606d033e5624ee0edddbbf104e9f0611bce4a3`; oynanabilir SHA256 `3431e70d77d682509dd8bb276f784a2d243b0be80d29bb82c6e909ff7d6e5b63`. Başarısız kayıt sonrasında kredi/belge artırılmış gibi görünmez; buton tekrar alınabilir. Başarılı kayıt bir kez çalışır. Denge, diğer ödüller ve Sefer Tekrar değişmedi.
- Doğrudan gerçek yerel 740/800 menü kanıtı haftalık reddetme/+150/yeniden açma `6ca68c795181034ee8fb685e14d9c9b80a3ee923`; başarım reddetme/+50/yeniden açma `70b61d6fd02a04f6ac8508d7be8ff8707daa4b2c`. Bu iki tarayıcı testi önceki kesin yalnız-kapsam yapılardadır; son birleşikte ilgili tüm `af328Claim` işlevi aynı SHA `2ee3df882befb2a51f22726ffd448ff19656d188bf9c6ed424bd7a8f96da93b1` ve dört kontrol (iki reddet/tekrar, tavan, kilitli/bilinmeyen) geçti. Doğal görev tamamlaması değil; hakkı test profiline hazırlayıp gerçek AL düğmesi kullanıldı. Kontrollü yerel V19 kota hatası, canlı sunucu değil.
- [Güncel özel oyun ZIP’i](https://drive.google.com/file/d/1oDh88VO2TxsbkYMOarYi0szwr-C-DgOg/view) · [Birebir bir önceki Sefer Tekrar](https://drive.google.com/file/d/1Qan1Ty44ClvVgHUsmZ1nU64x5c8sRuMO/view) · [Başarım kanıtı](https://drive.google.com/file/d/1bTI1MgBvx0e-tQHl5gmZ0AjTD1_l0Zr-/view). AAB, fiziksel Android ve Play kabulü yok.

### B07 Deste kapanış ve savaş başlatma referans temizliği — paylaşılan geliştirme faz 26

- Üç ankraj: Deste kapanışı ve gerçek savaş başlatma aynı dar temizleyiciyi çağırır; kaldırılmış yuvalardaki gözlemci ve bekleyen iş bırakılır. Atlas, kartlar, ödül, kayıt, denge ve savaş davranışı değişmedi.
- Tam 3431→a371, 740×360 ve 800×360: iki yuvayı gerçek sürükleyle değiştir, kapat, tekrar aç ve dizilimi geri al; doğal yerel savaşı düğmeyle başlat, kartı orta koridora koy, gerçek destek büyüsünü sürükle ve bekleme süresini doğrula. Dört koşu sıfır JS hatası; 12 kart kimliği/sırası ve portre boyutu eşit, ekonomi aynı. Yeni sürümde eski ekranın pointer/render sahibi hem kapanış hem başlatmada bırakıldı. Görseller iki çözünürlükte gözle aynı; animasyon nedeniyle ekran pikseli birebir demek değil. QA özet SHA `546c85456e6c24cf9653e36111bee636e4dda790b7083a8aaa9b43bf9370dc98`.
- [Bağımsız 740 kapsamlı 4/4 eski panel tutma kontrolü](https://github.com/marazali02012-wq/Arena-Forge-Pro/commit/016dd9a90a370db238af6d666cf1111eafdd3281). Özel ZIP'ler, geri dönüş ve guest test kanıtı sahibine özel tutulur; ham heap paylaşılmaz. Fiziksel cihaz FPS/RAM, tüm modlar ve yayın açık.

### G04 · 6.2 Sol Faz 26 darbe tepkisi adayı

- Doğrulanan Faz 26 üzerinde kaçınma, bağışıklık ve tam kalkan emilimindeki sahte hasar tepkisi giderildi. 144 eşli kontrollü Canvas vakasında HP ve kalkan tüketimi aynı. [Yama, sınırlar ve geri dönüş](q06-hit-truth/RAPOR.md). Aday ayrı dalda, ortak kurucu işaretçisi entegrasyon değerlendirmesinde Faz 26'da.


### 10.12.2026 — G04 / Faz 28 kaynak regresyon kapısı (GPT)
- Taban: Faz 28 Drive HTML SHA256 `c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c`. G04 önceki Faz 27 entegrasyonunda mevcuttur; oyun HTML değiştirilmedi.
- [Kaynak regresyon testi](q06-hit-truth/g04-source-regression.cjs), commit `4c7aa9744cf73a51cb89d0b6b553ac640c58a99f`: `node qa/v317-full-audit/q06-hit-truth/g04-source-regression.cjs index.html` — yerelde 360/360 geçti, eski koşulsuz hitFlash yazımını geri getiren mutasyon 72/72 emilim vakasında reddedildi. İki takım, üç koridor, üç hasar değeri, iki HP değeri, beş savunma durumu, iki eski tepki değeri. Gerçek kaynak af323ApplyHit, af327Incoming ve af330Rand Node VM içinde çalıştırıldı; diğer bağımlılıklar stub. HP, hitFlash, hasar olayı, isabet efekt çağrısı ve ally hasar istatistiği denetlendi.
- REGRESSION-GATE / mutation RED-TEST: FAYDALI (izole kaynak kapsamı); COMBAT-LAB ve FRAME-AUDIT: BLOKE, Chromium localhost ERR_BLOCKED_BY_ADMINISTRATOR. Git CLI DNS hatası; GitHub bağlayıcısı yazma/okuma çalıştı. Tam savaş, görsel önce/sonra, cihaz FPS/RAM, süre kazanımı ölçülmedi. G02/G03/G07 açık; yeni oyun düzeltmesi veya yayın kabulü yok. Faz 28 mevcut Drive ZIP korunuyor; yeni oyun paketi üretilmedi.

### 10.12.2026 — G02 kaynak hareket ayrışması / GPT
- Faz 28 exact SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c. Birçok spawn alanı phase:Math.random()*7 kullanır; moveUnitWithSpacing ve tick içindeki melee flank seçimi orta koridorda phase paritesine bağlıdır. Bu nedenle görsel faz salt görsel değildir.
- [İzole kaynak testi](v319-visual-candidate/g02-phase-trace.cjs), commit 3dca37e51906479211402de43610383421ecbbc2: iki takım üç koridor. Node VM gerçek moveUnitWithSpacing, stub geometri ve aynı öncü yan-slot girdisi; phase .05/.15. Dış koridor 4/4 eşit; orta koridor 2/2 yan-slot ilk adımda ve X ikinci adımda farklı. Dost X .42/.41, rakip .38/.39; HP aynı 100. Bu doğal maç veya orijinal alt koridor 88/89 HP farkının kökü değildir. G02 açık. DESYNC-FINGERPRINT ve META-TEST kısmi; tam COMBAT-LAB/FRAME-AUDIT bloke. Kullanıcı genel temas işini kapattığı için çarpışma/oyun kodu değişmedi; minyon animasyon fazını oyun yön seçiminden ayıran aday ancak gerçek savaş ve görsel kıyasla değerlendirilecek.
- Alternatif erişim: eski Actions 47939475564 bundle ve Android job başarıları okundu; son önceki HEAD 0f60d401 için push workflow yok. Bağlayıcıda yeni workflow dispatch aracı bulunmadı. Drive Faz 28 okunuyor; yerel ADB yok, Chromium politika engeli sürüyor. Üretim, ana dal, canlı ve Play değişmedi.

### 10.12.2026 — G08 / ölüm sınırı adayı (GPT)
- Faz 28 exact tabanda units.filter içindeki echo/guild dost minyon x>=.99 çıkışı HP kontrolünden önce çalışır. Kontrollü ölü normal minyon sınırında mezar ve death/kill çağrıları atlanır. Doğal maçta bu sınırın oluşma sıklığı henüz ölçülmedi.
- [SHA korumalı test ve aday üretici](g08-edge-death.cjs), 8a84be04f37e0e473c05c794001852fd4c3c80fc. Node VM gerçek cleanup ve af311UsesGrave; bağımlılıklar stub. 3 mod x 2 takım x 3 koridor x 3 konum x 3 HP x 5 sınıf = 810 vaka. Önce geniş hp>0 adayında 36 fark (boss/expired dahil) RED. Dar adayda 12/12 ölü normal minyon mezar ve ölüm çağrısı geri geldi, 798/798 eş; canlı çıkış, boss, bariyer, komutan, expired korunur. Death callback'lerinin gerçek yetenek/istatistik etkisi tam motor testinde doğrulanmalı.
- Çalıştırma: node qa/v317-full-audit/g08-edge-death.cjs faz28.html aday.html. Aday SHA256 cccf26177b0c4f8651bc491b7ed3a4eab517917fcb93d40caab535fefbfcdf0b. Ters değişiklik exact Faz 28'e eşit. FRAME-AUDIT, doğal Echo/guild maçları ve cihaz açık; ortak build/HTML/Drive oyun ZIP değiştirilmedi. G08 ADAY, kabul değil; G02 açık. REGRESSION-GATE/META-TEST kısmi, RED-TEST geniş aday reddi.

### 10.12.2026 — G07/G09 A01 yürüyüş metadata adayı (GPT)
- Faz 28 exact SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c; HEAD ön kontrol 0fc20ff2. R1.2, AGENTS ve P0 belgelerinin blobları değişmedi. Uzun ana listenin tamamı bu tur okunmadı; açık görsel görev sırası genel tracker'dan.
- Kök neden: gerçek A01 1920x960/32 kare atlas seçiliyor, ancak drawFrame dönüşündeki top eski 8 karelik metadata. PIL gerçek atlasında tüm 32 karede üst alfa eşiği 16/32/64 için 67, taban eşik 32'de 183. Mevcut taban 61*3 doğru. Yeni aday yalnız pawWalk koşulunda top=67/3, çizim ve taban aynı. 23 atlasın geometri verisi kontrol edildi; genel alfa alt sınırı ayak temasına eşit sayılmaz (ör. kalkan, doğal havada süzülme); toplu düzeltme RED.
- [Test ve aday kurucu](g07_paw_metadata.py) 67a552b572f6d14881b7fdaa5ebced9ea37e61d5. Node VM gerçek drawFrame, stub Canvas ve gerçek geometry. 1536 A01 yürüyüş karşılaştırması, en büyük top farkı 4.553495934959358 CSS px (80px gövde parametresi) -> hesap toleransı 1e-9; çizim çağrıları ve diğer dönüş alanları eş. 1856 diğer atlas durum karşılaştırması eş. Aday SHA b2dc8dad33ad775d33ee13e49c63562cf14dc1cfccdc580df23497278fd1fde5; tek değişikliği geri alma exact taban. Python/Pillow + Node ile çalıştır: python qa/v317-full-audit/g07_paw_metadata.py faz28.html aday.html .
- ASSET-GATE / META-TEST kısmi yararlı; DISTANCE-STRIDE mevcut A01 tabanı korundu; FRAME-AUDIT ve gerçek savaş açık. Bu HP çubuğu gerçek video kabulü değildir, yatay pati kayması veya saldırıya geçişi onarmaz. Ortak HTML/build/Drive oyun ZIP, ana dal ve Play değişmedi; aday ayrı. G07/G09 açık.

### 10.12.2026 — Yöntem pilotu / gerçek kaynak QA kapısı (GPT)
- Faz 28 SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c. R1.2 ve AGENTS blobları değişmedi; uzun ana liste bu tur tamamen okunmadı. Mevcut dört test tekrar çalıştı. Yeni [G03 depth decision probe](g03-depth-gate.cjs) 0154ec56: gerçek af316DepthOrdinary/af316DepthCuts, stub geometri, 2160 vaka, 32 kesme, eşik kaldıran mutant 8 vakada yakalandı. Bu çizim kararıdır, piksel/GPU testi değil; G03 açık.
- [Kaynak QA kapısı](run_source_gate.py) bf13a502: python3 qa/v317-full-audit/run_source_gate.py faz28.html --output rapor.json. 5/5 probe, G04 360/72 mutant; G02 4 eş, 2 ayrışma (AÇIK); G08 810/12 değişim; G07 3392 kıyas; G03 2160/8 mutant. Ölçülen alt süreç toplamı 8.075 s. Yanlış G07 aday SHA ile giriş reddi exit=1. Kapı yalnız Faz 28 exact tabanı ve mevcut test sonuçlarını doğrular; yeni sürümde yeniden bağlama gerekir, G02 ayrışmasını düzelmiş saymaz. Visual NOT_RUN, release NOT_APPROVED. GitHub Actions'a otomatik bağlanmadı.
- REGRESSION-GATE ve RED-TEST kaynak iş akışında kullanılabilir; META-TEST, ASSET-GATE ve DESYNC-FINGERPRINT sınırlı pilot; COMBAT-LAB fonksiyon düzeyi; FRAME-AUDIT bloke. Rehberin diğer yöntemleri tek tek sınanmadan onaylanmadı. Yeni oyun HTML veya yayın değişmedi.
- Özel Drive test paketi (oyun değil): https://drive.google.com/file/d/1jpA9w4Y-OdMdTOCEQZShHhE967A3-2Ag/view . ZIP SHA256 84357c2bc2c5ff25e8eb68d3c8d475dfea91aaf5664c2622389d3a5d4d19cbc4; yerel zip integrity geçti, Drive yükleme başarı döndürdü; uzaktan tekrar indirme/hash yapılmadı.

### 10.12.2026 — R1.2 ayrı yöntem pilotları (GPT)
- Faz28 exact SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c. HEAD 1b884caf1; R1.2/AGENTS/P0 blobları değişmedi. Uzun ana liste tamamen okunmadı. [Pilot](method_r12_pilot.cjs) 1a709ab1 ve [6 gruplu QA kapısı](run_source_gate.py) 2abc1ed3; GitHub blob SHA yerel test dosyalarıyla birebir.
- DELTA-DEBUG KISMİ: önceki G02 kontrollü pozisyon imzasına 4 sıfır hareketi eklenmiş 7 eylem, tekli silme ile 3 eyleme (move, block, move) düşürüldü. 16 oracle çağrısı; her bir kalan eylemin çıkarılması aynı imzayı bozuyor. Yapay padding pilotudur, özgün 88/89 HP hatası değil. G02 açık.
- DISTANCE-STRIDE KISMİ/MEVCUT: gerçek A01 paw phase bloğu, iki yön, 3 ölçek, 4 mesafe, 6 bölme =144 eş frame/faz karşılaştırması; en büyük faz farkı 8.88e-16, 24 durma/teleport/yön kontrolü seti. Mevcut uygulama korunur. Gerçek dünya pati kayması/video kabulü değil.
- INERTIAL-BLEND KISMİ: gerçek A01 bridge bloğunda 32 geçiş koşulu ve ölüm/yeniden giriş iptal kontrolü. Mevcut 96 ms doğrusal üst sprite sıkıştırması, gerçek poz/hız inertialization değildir; yeni blend uygulanmadı. Görsel kabul açık.
- PERF-BUDGET KISMİ: Node VM gerçek moveUnitWithSpacing, tek hareket eden, diğer birimler kontrollü. 70.000 çağrı (ısınma dahil). 2/31/91/181 birimde son kapı p95 ortalama çağrı süreleri 0.004009/0.004805/0.006734/0.009179 ms; 30 adet 500 çağrılık örnek, fiziksel FPS/GC/RAM değil. Mobil kabul eşiği konmadı. 6/6 probe gate, visual NOT_RUN, release NOT_APPROVED. Yeni yöntemler kaynak QA'ya eklendi; ortak oyun HTML, canlı, ana dal ve Play değişmedi.
- [Özel Drive pilot ZIP](https://drive.google.com/file/d/1ZTEr4OkZvt54k5foqG5rXLlFL7XwFwnO/view), yerel SHA256 0de59af42e0d3ef341ac8665aceb024052f1e7d355e2904280161a4272f58383; zip integrity geçti, yükleme başarılı, uzak hash yeniden ölçülmedi. Önceki yedek ve kaynak korunuyor. Sonraki yöntemler ayrı pilot; tam savaş/FRAME-AUDIT bloke.

### 10.12.2026 — R1.1 hedefleme / durum / çift kapsam / trace pilotları (GPT)
- Faz28 exact SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c. HEAD ön kontrol c4f89520; AGENTS/R1.2/P0 blobları değişmedi. Uzun ana liste tamamen okunmadı. [Pilot](method_r11_pilot.cjs) b686f46b ve [7 gruplu kaynak QA](run_source_gate.py) d5d9903a; yerel test dosyalarıyla Git blobları birebir. 7/7 kaynak probe geçti, toplam alt süreç 9.578 s; visual NOT_RUN, release NOT_APPROVED.
- SPATIAL-GRID RED runtime: gerçek af327Targets fonksiyonu, 432/432 sıralı hedef ID eşit, eski indeks ile koridor değiştiren birim kaçıyor (1/1 yakalandı), yeniden indeks sonrası eşit. Son koşuda 180 birim/180 sorgu p95 0.4362→0.3348 ms fakat 1 sorgu 0.00576→0.01434 ms; indeks kurulumu dahil, VM, yapay snapshot, tam motor değil. Sürekli indeks veya oyun kodu eklenmedi.
- STATE-MACHINE KISMİ: gerçek af285Step/Begin/Cast/Cancel/Finish/Drop/Impact/Free/Retarget/Phase, kontrollü yetenek etkisi ve stub çevre, 192/192 normal/sersemletme/ölüm/hedef kaybı. İlk fixture hatalarında init ve tekrar cast koşulları düzeltildi; bunlar oyun hatası değildir. Minyonlara özel 59 yetenek kabulü değil.
- PAIRWISE-TEST FAYDALI kaynak pilotu: 6 faktör, 192 tam matris, 92/92 ikili değer kombinasyonu 12 seçilmiş vaka ile (93.75% daha az vaka). Tam 192 ve seçilmiş 12 ayrıca geçti. Üçlü/çoklu kapsam garantisi değil; tam matris korunur.
- TRACE-DEBUG KISMİ: hazırlık kesilmesi kasıtlı mutantı ilk tick (20 ms) durum/olay farkıyla saptandı; normal 0, mutant 1 isabet. Gerçek kaynak izleme, tarayıcı Playwright trace ve mobil görsel kayıt yok. Yeni yöntemler test kapısına bağlandı, motor/ana dal/Play değişmedi.
- [Özel Drive test yedeği](https://drive.google.com/file/d/1P0taGCtVJwUlhpVojgwVPR2HgKRz03y6/view) ZIP SHA256 96e6821211a3b488b2519cd3e87a0f75e4da8d4bcf27c30cb0fd5634d750864e; yerel integrity geçti, yükleme başarı, uzak hash yeniden ölçülmedi. G02/G03/G07/G08 açık; görsel engel sürüyor.

### 10.12.2026 — TEXTURE-COMPRESS / MOTION-SELECT / AI-EXPLORER / SELF-PLAY pilotları (GPT)
- Faz28 exact SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c; ön kontrol HEAD 43791847, AGENTS/R1.2/P0 blobları önceki okumayla eş. Uzun ana liste tamamen okunmadı. [Varlık pilotu](method_asset_pilot.py) f271ed76, [keşif pilotu](method_explorer_pilot.cjs) ceb49760, [9 gruplu QA kapısı](run_source_gate.py) 696de043; tümü test edilen yerel Git bloblarıyla birebir. 9/9 kaynak probe geçti, alt süreç toplamı 14.913 s. Visual NOT_RUN, release NOT_APPROVED.
- TEXTURE-COMPRESS KISMİ: A01 gerçek altı atlas 1.620.214→1.574.926 bayt, 45.288 bayt (2.8%) kayıpsız RGBA tasarrufu; PNG/WebP karşılaştırıldı. Android RAM, decode ve render ölçülmedi, oyun dosyası değiştirilmedi.
- MOTION-SELECT RED runtime: 32x8=256 gerçek atlas silüeti karşılaştırması; en yakın kare seçimi 22/32 durumda başlangıç dışı saldırı karesi, hazırlık/isabet sırasını atlama riski. Yeni runtime uygulanmadı.
- AI-EXPLORER KISMİ/FAYDALI: gerçek deste fonksiyonları ve bağımsız oracle; üç açık kartta 90 erişilebilir durum/8.190 geçiş, ayrıca 64 sabit-seed bölümde 10.240 geçiş, 59/59 kart denenip destede görüldü, 3.858 dolu deste ziyareti, 1.536 kilitli kart girişimi reddedildi. 12 kart sınırı, nadirlik kopya limiti, izinli kart ve kayıt çağrısı kontrol edildi. UI/persist stub; bütün olası 59 kart kombinasyonları veya gerçek profil kaydı değil.
- SELF-PLAY KISMİ: gerçek komutan karar fonksiyonu 240 ayna kıyası, 120 aktif karar, eşleşti; cast stub. Bot vs bot maç, kazanma oranı veya denge ölçümü YAPILMADI. Tam SELF-PLAY ve FRAME-AUDIT açık.
- [Drive özel QA yedeği](https://drive.google.com/file/d/1bKS8_l9N4rleFK_MYdUFC9eeu0FuYoz1/view) ZIP 25.396 bayt, SHA256 928685c31fd2e7ba14ca57d0152b205f30f455fa4f8e97b537f341dcf8ebb072, yerel integrity geçti ve yükleme başarı; uzak hash yeniden ölçülmedi. Ortak Faz28 HTML, oyun kuralları, ana dal, canlı ve Play korunuyor. G02/G03/G07/G08 açık.

### 10.12.2026 — NETCODE-SYNC / ECONOMY-SIM ödül yönlendirme pilotları (GPT)
- Faz28 exact SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c; ön kontrol HEAD 7cfb39ad, AGENTS/R1.2/P0 blobları önceki okumayla eş. Uzun ana liste tamamen okunmadı. [Ağ ve ekonomi pilotu](method_network_economy.cjs) 9c468954, [ödül yönlendirme](method_reward_routing.cjs) 9b723fec, [11 gruplu QA kapısı](run_source_gate.py) 579fc5a0. GitHub blobları test edilen yerel dosyalarla birebir. 11/11 source probe geçti, alt süreç toplamı 15.399 s; visual NOT_RUN, release NOT_APPROVED.
- NETCODE-SYNC KISMİ: gerçek istemci finish/acceptTrophy/onServerResult/finishConcededReceipt fonksiyonları, 48 mesaj sıra ve tekrar senaryosu, 4 kayıt hatası rollback, 2 sonuç uyuşmazlığı; stub motor/kayıt. Socket/sunucu/gerçek RTT/fiziksel iki cihaz testi değil.
- ECONOMY-SIM KISMİ/FAYDALI: gerçek mod defteri 9000 yapay sonuç ve 9 token tavanı; ayrıca 1008 yönlendirme koşulu (774 null), dokuz bağımsız sabit bonus senaryosu, 72 diğer defter izolasyonu, 7 Gizli Bölge aşama sınırı. Yankı İstilası ayrı etkinlik defteri bu testte çalıştırılmadı; boss genel mod tokeni sıfır mevcut kurala uygun. Gerçek maç ve persist yok. Bu kapsamda yeni hata bulunmadı, oyun kodu değiştirilmedi.
- GIT-BISECT: Git CLI DNS engeli önceki denetimde; gerçek tarihsel iyi/kötü maç replay'i de eksik. GAME-FEEL tam görsel kabulü FRAME-AUDIT ile birlikte açık. QD-MAP, GPU-BAKE, WORKER-RENDER için gerçek altyapı/ölçüm ön koşulu mevcut değil. Kaynak kapısı GitHub Actions'a bağlanmış değil; G02/G03/G07/G08 açık.
- [Özel Drive QA yedeği](https://drive.google.com/file/d/1AW4G1fx89lkMGusx4YrWBXSI6E9mAyJe/view), 31.987 bayt, SHA256 bafc41a5b1de8862abd89c79fa03198f424be5781ae65a68fa9bd1aec7e716b7, yerel ZIP integrity geçti, yükleme başarılı; uzak hash yeniden ölçülmedi. Ortak Faz28 HTML, kurallar, canlı, ana dal, Play değişmedi.

### 10.12.2026 — G08 bağımsız onarım adayı / geniş regresyon (GPT)
- Ön kontrol HEAD eec5a119, AGENTS/R1.2/P0 blobları önceki okumayla eş; 128.750 bayt ana listenin tamamı bu tur okunmadı. Exact Faz28 SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c. G07 ayrı tutuldu; shared build değiştirilmedi.
- [Aday kurucu ve test](g08_candidate_verify.cjs) 3a12c165, [aday regresyon kapısı](verify_g08_candidate.py) 79afa606; GitHub blobları yerel çalıştırılan dosyalarla birebir. Gerçek HTML'de tek çıkış koşulu değişti: mezar kullanan ölü dost birimleri Echo/lonca sahanın sonundaki erken silmeden çıkarır, mevcut ölüm işleyicisine bırakır. Aday SHA cccf26177b0c4f8651bc491b7ed3a4eab517917fcb93d40caab535fefbfcdf0b; ters yama exact taban; değişen inline JS parse geçti.
- 59 roster ID x 3 mod x 2 takım x 3 koridor x 3 konum x 3 HP = 9558 kontrollü önce/sonra; 1416 senaryoda mezar, ölüm/kill callback sırası ve alliesLost kaydı geri geldi, 8142 eş. 180 özel birim karşılaştırması eş; 18 mezar kuyruğu sınırı geçti. Roster durumları yapay ve callback/çevre stub; 59 gerçek animasyon veya doğal maç değildir. G08 tam kapanmadı.
- Aday HTML üzerinde önceki 10 ilgisiz kaynak test grubu 10/10 geçti (14.325 s alt süreç toplamı); geçici test kopyalarında sadece exact giriş SHA değişti, eski G08 probe yerine yeni doğrudan aday testi koştu. G04 SHA kontrolü içermediği için ilk harness çalışması assertion ile durdu, harness düzeltildi ve yeniden çalıştırıldı. Resmi Faz28 kapısı değiştirilmedi. G02'nin kontrollü ayrışması ve G07 metadata hatası açık kalıyor.
- [Drive özel yama/QA yedeği](https://drive.google.com/file/d/1SA0AVwGQIAeCDGUxtwfcGdAr3NhFgfz8/view), 31.295 bayt SHA256 6e3f43396f0e8a188723843e65f851296a79db217b8fd4b9f3931494b8e439b5. ZIP integrity geçti, yükleme başarılı; uzak hash tekrar ölçülmedi. Çalıştırma: python verify_g08_candidate.py index.html --output report.json --candidate g08.html. Tam oyun ZIP'te yok. Visual NOT_RUN, release NOT_APPROVED. Gerçek Echo/lonca maçında callback etkisi, mezar görünürlüğü ve cihaz kabulü açık. Faz28, canlı, ana dal, Play korunuyor.

### 10.12.2026 — G07 A01 bağımsız aday / gerçek HUD kaynak zinciri (GPT)
- Ön kontrol HEAD 1384e216, AGENTS/R1.2/P0 blobları önceki okumayla eş; 128.750 bayt ana liste bu tur tamamen okunmadı. Exact Faz28 SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c. A01 32 kare yürüyüş atlasının gerçek üst sınırı 67/3, önceki G07 adayının aynı tek satırı; aday SHA b2dc8dad33ad775d33ee13e49c63562cf14dc1cfccdc580df23497278fd1fde5. Ters yama exact taban; değişen inline JS parse geçti. G08 ayrı, shared build değişmedi.
- [Aday kurucu/HUD test](g07_hud_verify.cjs) eaa736ba, [aday regresyon](verify_g07_candidate.py) 54c8328c; GitHub blobları yerel test edilen dosyalarla birebir. Gerçek drawFrame, afpDrawAtlasUnit, af320PrepareHudOffsets, af320DrawHud ve afp297ShowHealth, stub Canvas ve sabit fixture koordinatları. 288 dizi x32=9216 eşli kare hesabı; iki ekran genişliği parametresi 740/800, iki takım, üç koridor, 3 ölçek, eski/yeni atlas, tam/eksik HP, yerleşim açık/kapalı. 4608 yeni atlas metadata düzeltmesi, 4608 eski atlas tam eş; sprite çizim çağrıları ve muzzle değerleri eş; HP ve bar genişliği/yüksekliği, tam HP gizleme aynı. En büyük metadata hatası 4.5535 px -> sayısal tolerans 1.42e-14; sabit konumda bar düşey salınım aralığı en çok 6.5054 px -> 0. Bunlar gerçek ekran görüntüsü veya doğal yürüyüş değil; yatay pati teması ve attack geçişi onarılmadı.
- Aday HTML'de 10/10 diğer kaynak grup geçti (11.345 s alt süreç toplamı), geçici test kopyalarında yalnız giriş SHA güncellendi, eski G07 probe yerine doğrudan aday testi koştu. Resmi Faz28 kapısı değişmedi. G02/G03/G07/G08 gerçek maç/görsel kabulü açık; Visual NOT_RUN, release NOT_APPROVED.
- [Drive özel yama/QA yedeği](https://drive.google.com/file/d/1qLgZ8dwsjp9sZ6F1mFtyz8Cc87fDL8Oa/view), 32982 bayt, SHA256 4ec65b1ae2532cbc1b89504a93adf56b43fe809560785cbff97bcb6251a06f07. ZIP integrity geçti, yükleme başarılı; uzak hash tekrar ölçülmedi. Çalıştırma: python verify_g07_candidate.py index.html --output report.json --candidate g07.html. Tam oyun pakette yok. Ortak Faz28 HTML, ana dal, canlı, Play korunuyor.

### 10.12.2026 — G05 Toprak Yarıcı atlas gömülme metadata adayı (GPT)
- Ön kontrol HEAD 6a4a7142, AGENTS/R1.2/P0 blobları önceki okumayla eş; uzun ana liste bu tur tamamen okunmadı. Faz28 exact SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c; shared build değişmedi.
- [Aday ve gerçek kaynak testi](g05_sink_candidate.cjs) 0afa8641, [asset + regresyon kurucu](verify_g05_candidate.py) 1e321e7c. GitHub blobları yerel çalıştırılan dosyalara eş. Aday SHA 4599accc079a80719d9641d0da3cac36f1950f0fe8f8cf42c52447c2865a25ff. Ters yama exact tabana eş, değişen inline script parse geçti. G07/G08 ayrı kaldı.
- A03 drawFrame candidateAtlas.sink ile gövde kırpılırken top metadata tam gövde yüksekliğini bildiriyordu. Tek satırda görünen yüksekliği (1-sink) ile çarpar; lift, ölçek, kaynak/dest çizim komutları, muzzle, frame ve mekanik kod değişmez. 5 gerçek gömülü FBX atlası SHA kontrolü, 224 kayıtlı kare Pillow alfa>32 ile ölçüldü. 6 Alize karesi sınıra temas ediyor; bbox farkı en çok 5 kaynak piksel, diğer dört atlas en çok 1. Sınıra temas kırpılmanın kesin kanıtı değildir; varlıklar değiştirilmedi.
- Gerçek afBulkDrawAtlas ve drawFrame, Canvas spy ve metadata: 606 hazırlık saat örneği (1 sn normalize, 3 ölçek, 2 takım), 282 sink>0, 6 tam sink. Bildirilen top ile kayıtlı silüet kutusunun projeksiyonu farkı en çok 81.6327 px (tam sink, 80px parametresi) -> 2.84e-14; bu bir piksel ekran ölçümü değil. 1344 sink=0 atlas kare çizim kıyası, 240 selector durum kıyası, 240 fallback kıyası tam eş; çizim komutları ve muzzle eş. Gömülme sırasında HP yerleşiminin görsel kabulü ve doğal hareket açık; gerçek FBX yeniden üretimi yok. İlk iki test denemesinde JSON ayrıştırma/VM nesne realm kontrolü düzeltildi, oyun hatası değil.
- Aday üzerinde 11/11 önceki kaynak grup geçti (17.127 s alt süreç toplamı), yalnız geçici test kopyalarında giriş SHA değişti; resmi Faz28 QA kapısı korunuyor. Visual NOT_RUN, release NOT_APPROVED. [Drive yama/QA yedeği](https://drive.google.com/file/d/15LIOugcw9rIXF8zQ-I2_CSF6iwyj-emg/view), 33621 bayt SHA256 9b9fdfd6bc3478414ec99a9d3c4ef96ee7abdfeed20792e86fbbef752eeacca0, yerel ZIP integrity ve yükleme başarılı; uzak hash tekrar ölçülmedi. Tam oyun pakette yok. Çalıştırma: python verify_g05_candidate.py index.html --output report.json --candidate g05.html. G05/G07/G08 kabul bekliyor; ortak HTML, canlı, ana dal, Play değişmedi.

### 10.12.2026 — G06 aktif tutuş WebGL→2D yedek çizim adayı (GPT)
- Ön kontrol HEAD b710b727, AGENTS/R1.2/P0 blobları önceki okumayla eş; uzun ana liste bu tur tamamen okunmadı. Faz28 exact SHA c6d1b0db05a27bb5708ed4a031a57b2329aa3764f269d197eafea76148106e2c. Ortak HTML/build değişmedi; G05/G07/G08 ayrı.
- [Aday ve kaynak testi](g06_grip_candidate.cjs) 870be6b6, [regresyon kurucu](verify_g06_candidate.py) ae2c5f8a. GitHub blobları yerel testle birebir. Aday SHA b655f686b303eaf6cea2b667121abd8a8dd47e62d5c888860577c21945642151, 3 dar kaynak değişikliği; ters yama exact taban, iki değişen inline script parse geçti.
- WebGL push canlı minyon çağrısında bulkGrip/m03Grip bilgisi tutulmuyordu; drawQueued2D doğrudan rijit fallback kullanıyordu. Aday kuyrukta aktif grip bayrağını saklar ve yalnız o durumda mevcut af317BowCanvas yolunu dener; cache hazır değilse/exception olursa önceki rijit yol korunur. Normal GL çizimi, kemik hesaplaması, asset, saldırı kuralı değişmez.
- 30 ilk AF321_RIGS tanımı (dinamik eklenen rigler dahil değil), 720 kontrollü geçiş: aktif tutuş destekli bir gerçek ID M03, iki takım ve düşük güç bayrağıyla 4 durumda parçalı yol; 716 eş. Gerçek push/drawQueued2D/af317BowCanvas; parçaların üretimi ve Canvas spy stub, matrisler yapay. Gövde/üst kol/ön kol/silah çizim sırası, kopyalanan matris, eski fallback çağrısı ve save/restore kontrolü. Gerçek WebGL context kaybı, piksel tutuşu, CPU/FPS, 59/59 görsel animasyon ve doğal savaş kabulü yok; G06 açık. Başarısız çizim sırasında kısmi raster üzerine tekrar çizim ihtimali ayrıca gerçek görüntüde sınanmalı.
- Aday HTML üzerinde 11/11 önceki kaynak grubu geçti (16.094 s alt süreç toplamı), geçici test kopyalarında yalnız giriş SHA değişti. Resmi Faz28 QA kapısı değişmedi. Visual NOT_RUN, release NOT_APPROVED. [Drive yama/QA yedeği](https://drive.google.com/file/d/1MF1A-S__vNV83YTDuAZgYASfS9824sOh/view) 32524 bayt SHA256 16f17c97fc8e749d9cd835437c4862e45f1de6ded5482598bcde5bbccea1213f; yerel ZIP integrity ve yükleme başarılı, uzak hash tekrar ölçülmedi. Tam oyun ZIP'te yok. Çalıştırma: python verify_g06_candidate.py index.html --output report.json --candidate g06.html. Ana dal, canlı, Play korunuyor.
