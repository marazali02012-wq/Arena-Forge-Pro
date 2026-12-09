# V317 — herkese açık yayın öncesi kesin çalışma sırası (08.12.2026)
Kullanıcı kararı: GIF/FBX gösterim deneylerini durdur; pürüzlü minyonları mevcut 2.5D oyunda düzelt, sonra yayın hazırlığı ve kalan eksikleri tamamla. 28 Aralık hedef, zorunlu tarih değil. Ana dal, Play, canlı servis, reklam ve mağaza değiştirilmez. Üretim erişimi başvurusu gerçek yayın değildir. Yeni işlev ekleme.
## Son kullanıcı kararı — 08.12.2026: minyonlar sona
**Bu bölüm önceki sıralamayı ve A01 bitmeden A02/diğer işe geçme şartını geçersiz kılar.** Görsel minyon yeniden çizimleri durduruldu. A01 Gece Yırtıcısı V13, SHA256 5e10935e09fc7e85b8c3e3fd439bce89586c6460132cdf172afe9e1d8591134f, [son denetim](A01-V13-TEMAS-QA.md) ile ayrı aday olarak korunur; üretime onaylanmış değildir. Diğer minyonlar değiştirilmez. Yeni öncelik:
1. B02 çevrim içi eşleşme, bot yedeği, bağlantı kopması, çift zafer ve tek sonuç.
2. B03 kupa, ödül, sıralama, sandık, Pass, etkinlik, Kupa Yolu ve minyon parçaları.
3. B04 dokuz mevcut mod, özellikle 2v2 Kolosus.
4. B05 giriş, kayıt ve senkronizasyon.
5. B06 sosyal sistemler.
6. B01 yalnız işlevsel savaş engelleri, B07 kararlılık ve performans; estetik minyon kusurları A aşamasına ertelenir.
7. C01–C04 yayın ön hazırlığı.
8. A01–A16 görsel onarım ve ilgili görsel kontroller toplu regresyonla.
9. B08 tek aday, son cihaz testleri, AAB ve C05 kullanıcı yayın onayı.
**Sıradaki aktif iş B04.** B02/B03 yerel geçişleri kapandı; canlı/cihaz/görsel kabul ayrı açık. B04 ilk kayıt: [Kolosus görünürlüğü ve gerçek 2v2 sınırı](b04-kolosus-visibility/RAPOR.md). Dokuz mod ve doğal maçlar açık. A01 için yeniden çizim/tekrar test yok. Gerçek üretim sürümü V316 korunur. Reklam/mağaza kapalı; ana dal, Play, canlı servis değiştirilmez. Önceki A/B/C ayrıntıları kabul koşulu olarak korunur, aşağıdaki eski sıra bağlayıcı değildir.

## Doğrulanmış başlangıç
- Dal: recovery/v317-full-audit; denetlenen HEAD 81542fe6db8d5f9d706bdd909c1b93ef8a2847f6. V316 kurtarma tabanı 84ec443cd74ae404b43943601959121bdfb31df3. V316 exact HTML SHA256 28ea48b8149f5c5ecfdde43f1691c644cb443b01943e432bf5fc33eb597e4687.
- [59 saha denetimi](P1-59-MINYON-SAVAS-GORSEL-SONUC.md): 472 kontrollü ekran, 118 satır, 117 hatasız kayıt ve 1 RED. Bu normal/özel saldırı, gerçek maç veya tüm minyonların kabulü değildir.
- [Darbe](P0-DARBE.md), [dev çizim sırası](P0-DEV-KATMAN.md), [Taş Devi V8 üç yerel maç](stone-v8-full-match/RAPOR.md), [M01 WebGL](m01-havada-vurus-webgl/RAPOR.md) ayrı adaylar; tek paket veya fiziksel Android kabulü yok.
- Önceki komut merkezi okundu. Son kullanıcı kararı GIF deneylerini kapsam dışı bırakır; gerçek oyundaki görsel ve mekanik kabul devam eder. M01 deneysel atlası otomatik entegre etme; stok M01 korunabilir, gerçek maç ve cihazda doğrula.
## A — Görsel onarım (sona ertelendi)
| No | Minyon | Mevcut durum / sıradaki iş |
|---|---|---|
| A01 | Gece Yırtıcısı | V2 saldırı adayı var; atlas/patch binary GitHub'da yok; kurtar veya yeniden üret, doğal savaş ve pençe teması. |
| A02 | Kök Titanı | V2 saldırı adayı var; binary yok; kabuk/yüz/pençe ayrımı ve gerçek saldırı. |
| A03 | Toprak Yarıcı | V2 aday, binary yok; normal saldırı ve Toprak Çıkışı/dalma testi. |
| A04 | Kehribar Şövalye | V7–V12 yürüyüş RED; başarısız raster yöntemini tekrarlama; güvenli stok veya üstün tutarlı aday. |
| A05 | Sıçrayan Koçbaşı | Boynuz, bacak, gövde kenarları; özgün 2.5D, özel sıçrama korunur. |
| A06 | Ateş Elementali | Konsept mevcut, atlas yok; Lav Golemi ile silüet farklı olmalı. |
| A07 | Buz Elementali | Önceki aday var; uzun fixture ve üretim kabulü açık. |
| A08 | Zincir Kıran | Metal/zincir ayrımı, kenar netliği. |
| A09–16 | Kırık Kuklacı, Kırık Saat Efendisi, Donuk Mızrakçı, Kapı Ustası, İskelet Savaşçı, İskelet Kalkanlı, Taş Devi, Orman Ruhu | İkinci öncelik kontrast/silüet. Taş Devi V8 mevcut; yeniden çizmek yerine kanıtla. |
- Gölge Suikastçı ayrı RED: rakipte 3 karede görsel çıpa yok. Gizlilik, fixture ve gerçek çizim koşulunu ayır; davranış kanıtlanmadan mekanik değiştirme.
- 43 diğer kart için yeni tasarım zorunlu değil; gerçek saldırı, özel yetenek, yürüyüş, ölüm ve iki takım/üç koridor kontrolü yapılır.
- Kabul: gerçek savaşta aynı tohum/ölçek/ekran, iki yön, 740/800x360, Canvas/WebGL, ayak teması, silah/uzuv, silüet, doğru isabet, hasar/menzil/hız değişmezliği, mezar taşı ve cihaz performansı. RED aday dışarıda kalır. GIF teslimi yok; gerçek kare ve motor kaydı yeterli kanıt parçaları, tek başına tam hareket kabulü değil.
## B — Yayını engelleyen kritik sistemler (tamamı açık, önceki kısmi testler korunur)
- [ ] B01: P0 darbe, dev örtüşme, ayak kayması, kesilen animasyon, M01 ve 59 kart gerçek isabet/yetenek/ölüm regresyonu; tek aday paketinde doğrulama.
- [ ] B02: Gerçek iki Android cihaz online; eşleşme, bot fallback, bağlantı kopması, tekrar giriş, tek sonuç/tek ödül; çift zafer yok.
- [ ] B03: Kupa, sıralama, sandık, Pass, Kupa Yolu, etkinlik ve minyon parçaları; sunucu verisi, tekrar ödül/yarış/hile koruması.
- [ ] B04: Dokuz mevcut modda doğal tam maç; Kolosus 2v2 boss, Yankı, Bayrak ve diğer mevcut modlar; zafer/yenilgi ve sonuç ekranı.
- [ ] B05: Google giriş, misafir, eğitim, profil/yükleme/senkron/yeniden kurulum ve kayıt kalıcılığı; çalışan giriş/ana üs korunur.
- [ ] B06: Sohbet/arkadaş/PM gerçek iki hesap; gerekli sunucu SQL/politika ve erişim testleri.
- [ ] B07: Fiziksel Realme C55 ve ikinci cihaz; FPS/frame-time, RAM, sıcaklık, uzun maç, uygulama arka plan/dönüş, HUD ve WebView. Düşük cihaz hedef 30 FPS; ölçüm olmadan kabul yok.
  - Açık kalacak: tarayıcıda Tekrar Oyna saldırı atlası temizliği geçti; bu toplam RAM çözümü değil. Realme C55'te art arda en az 10 gerçek maçta toplam RAM/kare süresi/donma ölçülmeden B07/H16 kapatılmaz.
  - Son birleşik aday: [10 tam Doruk maçı, aynı Chromium işleyicisi](b07-latest-ten/RAPOR.md). Tarayıcıda toplam çizim süreci belleği artmaya devam etti (+149,43 MiB ilk–son); fiziksel RAM kabulü yapılmadı. B07/H16 açık.
- [ ] B08: Tüm değişiklikleri tek geri dönüşlü adayda birleştir, doğal maç/cihaz regresyonu ve temiz paketleme; kaynak diff/hash/CI ve gerçek kare kaydı. Reklam ve mağaza kapalı kalır.
## C — Google Play yayın kapısı (hesap durumu ayrıca doğrulanacak)
- [ ] C01: Play Console üretim erişimi başvurusu/kararını kontrol et; kapalı testi sürdür. Başvuruyu yayınla karıştırma.
- [ ] C02: Güncel hedef API ve Play Console uyarıları, sürüm kodu, imzalama/uyumlu AAB, güncelleme ve temiz kurulum.
- [ ] C03: Mağaza metni, gerçek oyun ekran görüntüleri, gizlilik politikası, veri güvenliği, içerik derecelendirmesi, hedef kitle, uygulama erişim talimatları; hesap oluşturuluyorsa hesap silme koşulları. Beyanları gerçek davranışla doğrula.
- [ ] C04: Play ön yayın raporunu ve çökme/ANR uyarılarını değerlendir, son test kullanıcılarından geribildirim topla.
- [ ] C05: A/B/C açık kritik iş kalmadığında kullanıcıya son yayın onayı için kanıt/özet sun. Kullanıcı onayı olmadan herkese açma.
## İlk yayın ve yayın sonrası gelir planı · 8 Aralık
- [ ] M01 (C05 son yayın kapısı): İndirme ücretsiz. İlk herkese açık sürümde reklam ve oyun içi mağaza kapalı. Üretim erişimi onayı, canlıya çıkma onayı yerine geçmez. Önce fiziksel Android performansı, canlı eşleşme ve güncel paketin regresyonu; sonra kullanıcıdan yayın onayı.
- [ ] M02 (yayın sonrası): 0,99 USD referans fiyatlı, yerel fiyatı Play Console'da ayrıca kontrol edilen, isteğe bağlı **tek seferlik kozmetik destek paketi**. İlk teklif: profil çerçevesi ve kart arkası. Hasar, kart gücü, kupa ve eşleşme avantajı satılmaz; reklam eklenmez.
- [ ] M03 (M02'nin açılış kapısı): Google Play Billing ve güvenli satın alma doğrulaması; test kanalıyla başarılı/iptal/başarısız/askıda işlem, tekrar işlemde tek teslim, yeniden kurulumda geri yükleme, iade ve hak kaldırma. Kullanıcı ve Play onayı olmadan mağaza veya ödeme açılmaz. [Dijital ödeme kuralları](https://support.google.com/googleplay/android-developer/answer/9858738) ve [fiyatlandırma](https://support.google.com/googleplay/android-developer/answer/6334373).
- Not: Bu kayıt yayımlama, fiyat değiştirme, mağaza açma veya Billing uygulamasını tamamlama değildir. Ücretsiz sunulan bir paket daha sonra ücretli indirmeye çevrilemez; oyun içi satış ayrı seçenektir.

## Heroic kıyası: H01–H17 · sistem ve ekran bazlı
[Derin kural/akış/ödül/kayıt kıyası ve mod ayrımı](heroic-gap/HEROIC-SISTEM-DERIN-DENETIM.md) · [Seferin 250 tanımı ve kaynak ayarları](heroic-gap/SYSTEM-COUNTS.json). Bayrak taşıma ile alan tutma aynı değildir; Heroic arşivindeki Kolosus iki rakipli, Arena dört koltuklu hedefi ayrıdır. Dokuz yerel test lonca raid, Son Kahraman veya gerçek 2v2'yi kapsamaz.
[Denetim ve sıralı iş listesi](heroic-gap/HEROIC-KARSILASTIRMA.md) · [Arena arayüzleri](heroic-gap/ARENA-EKRANLAR.webp) · [Arena savaş ekranları](heroic-gap/ARENA-SAVAS-KANIT.webp).
| No | Öncelik / durum | Yapılacak iş ve kabul kanıtı |
|---|---|---|
| H01 | Android emülatör geçti; fiziksel açık | Eğitim dokunuşu, kırpılmayan zafer ve erişilebilir Devam, tek ödül ve yeniden açma 740×360 ve 800×360’ta doğrulandı. [Kanıt ve aday](v317-android-ftue/victory-verified/RAPOR.md). Aynı akışı fiziksel cihazda doğrula. |
| H02 | P0 · B02 · sıradaki | İki gerçek hesap/cihaz aynı eşleşmede; kopuş ve dönüş; karşıt tek sonuç ve doğru tek kupa/ödül. Bot ayrı etiketli. [Tam yerel WebSocket dönüşü](b02-ws-late-reconnect/RAPOR.md) RED→GREEN; [V317 iki tarayıcıyla aynı oda, dönüş ve kupa göstergesi](h02-client-v317/RAPOR.md) yerel doğrulandı. [Onaylı Arena pesi](h02-concede-loss/RAPOR.md) tek mağlubiyet olarak kayda ve ekrana geliyor. [Pes olmadan portal yıkımı](h02-normal-match/RAPOR.md) iki V317 oturumunda karşıt tek sonuç ve tek yerel kupa isteğiyle geçti. [Arena uzatma sayacı ve tam süreli beraberlik](h02-draw/RAPOR.md) iki oturumla doğrulandı. [Ödülsüz normal sonuç](h02-no-reward/RAPOR.md) iki oturumda kupa, kredi, TP, sandık ve görev değişmeden geçti. [İki portal ayaktayken süre sonucu](h02-timeout/RAPOR.md) doğal tam maçta ve [kupa SQL'i](h02-pg-settlement/RAPOR.md) ayrı yerel PostgreSQL'de doğrulandı. [V317 maç → sunucu → PostgreSQL](h02-pg-match/RAPOR.md) tek yerel kupa işlemiyle doğrulandı; diğer modlar, gerçek hesaplar, fiziksel cihaz ve canlı açık. |
| H03 | P0 · B01 | Üç koridorda iki takım için dev örtüşmesi, ayak kayması, darbe ve atak/ölüm okunurluğu. Doğal maçta önce/sonra kanıtı; hasar ve menzil değişmez. |
| H04 | P1 · mevcut ana üs | Yeni oyuncu Arena, Hikâye ve etkinliği doğru bulabiliyor mu? Yanlış dokunma ve adım sayısını ölç; ancak sorun varsa var olan düzeni bozmadan girişleri sadeleştir. |
| H05 | P1 · mevcut deste | 12 kart ve iki farklı açık büyüyü koru. Eksik deste engeli, doğru desteyle savaşa giriş ve tekrar açılışta kayıt doğrulanır. |
| H06 | P1 · mevcut kahraman/büyü | Hedef, etki alanı ve bekleme göstergesi gerçek motorla eşleşir. Geçersiz atış enerji harcatmaz. |
| H07 | P1 · kart akışı; A01–A16 görselleri sona | Düşük enerji ve yanlış bırakma davranışı; geçerli bırakmada tek harcama ve doğru sıradaki kart. Minyon çizimlerine mevcut sıra gelmeden başlama. |
| H08 | P1 · mevcut 250 hikâye tanımı | Beş kitaptan hücum, savunma ve boss için 15 örnek, 50→51 sınırı, tekrar oynama/ödül. 250 tanım, 250 oynanmış aşama değildir. |
| H09 | P1 · mevcut kule ve Pass | Kat, boss, kilit, sezon kapanışı ve tek ödül. Yeni yükseliş ağacı yayın koşulu değil. |
| H10 | P0 · B04 ve ayrı 2v2 kabulü | Mevcut solo/düello Kolosus kurallarını koru. Gerçek 2v2’de dört bağımsız koltuk, ortak boss canı, kopuş ve tek ödül; bot veya 1v1 kabul değildir. |
| H11 | P1 · görev/maç geçmişi | Gerçek eylem maç detayına ve doğru görev sayacına geçsin; sonuç tekrar açılınca kazanım artmasın. |
| H12 | P0 · B03 | Kupa eşiği, dolu sandık sırası, tek kalıcı ödül; canlı sıralama ve gerçek kupa kaydı ayrı doğrulanır. |
| H13 | P1 · mevcut ekipman/yadigâr | Tak/çıkar, yuva değişimi ve tekrar giriş; PvE/PvP’de etkilenmemesi gereken moda katkı yok. Dengeyi değiştirme. |
| H14 | P1 · B06 · gerçek hesap gerekli | İstek/kabul, davet, özel mesajın gizliliği, bağlantı dönüşü ve engel iki gerçek hesapla. Kart bağışı ayrı fikir; şimdi uygulama. |
| H15 | P1 · mevcut 10 arena | Gerçek giriş/orta savaş/sonuç karelerinde zemin, portal, yazı ve örtüşme. Yalnız kanıtlanmış kusuru düzelt. |
| H16 | P0 · B07 · cihaz gerekli | Fiziksel Realme C55 sınıfında 10 maç, 30 FPS hedefi, kare süresi, RAM ve ısınma. Emülatör fiziksel kabul yerine geçmez. |
| H17 | Onaylı yayın tercihi | Ücretsiz ilk yayın; reklam/mağaza kapalı. Kozmetik paket yayın sonrası ve ayrı onayla. |

Uygulama sırası: **H02 → H03/H16’nın yapılabilir işleri**, mevcut B/C kritik kabulü ve H10/H12 korunarak; ardından mevcut sistemlere ilişkin H04–H15 kontrolleri. A01–A16 yeniden çizimleri sona kalır. Bayrak alan tutma kuralı korunur. Canlıya dağıtım, ana dal veya Play değişikliği yok; yeni ekonomi/oyun sistemi bu listeyle açılmaz.

## Ana üs: hareket, seviye ve yükseltme geri bildirimi
- [x] H04 görsel aday: kristal, kapı, meşaleler, sis; XP geçişi, tek seviye ışığı ve yalnız hazır sandığın ışığı. İki masaüstü tarayıcı boyutunda 45 erişilebilir düğme/konum değişmedi. [Test ve kaynak](h04-live-home/RAPOR.md) · [Önce/sonra](h04-live-home/KANIT.webp).
- [ ] H04a: gerçek maçtan sonra XP, profil seviyesi ve aynı seviyeyi yeniden açma; yanlış veya tekrar ışık yok.
- [x] H04b: Kahraman, minyon ve kale için kayıt sonrası kısa geliştirme ışığı ayrı adayda. Yetersiz kaynak üç tipte, minyon kayıt reddi ayrıca 740×360 ve 800×360’ta doğrulandı. [Test ve kareler](h04-growth-fx/RAPOR.md). Fiziksel Android ve doğal portal örneği açık. [Minyon kartı → Geliştir yolu](h04-minion-card-fx/RAPOR.md) ayrıca 740×360 ve 800×360’ta doğrulandı. [Deste kartı → Minyon Bilgisi → Geliştir](h04-deck-shortcut/RAPOR.md) gerçek kısayolda geçti; 740×360 alt mesaj taşması ayrı takip.
- [ ] H04c: [Basit ve Usta sandık açılış adayı](quality-chest/RAPOR.md) iki tarayıcı boyutunda tek ödül ve kayıt reddiyle geçti. [Delüks yerleşim düzeltmesi](quality-chest-deluxe/RAPOR.md) sonrası Basit, Usta ve Delüks iki boyutta kontrol edildi. Cihaz ve doğal maç zinciri açık. Bayrak hareketi ve kilitli durum simgesi ayrı.
- [ ] H04d: gerçek cihaz ve eski WebView, 740×360 ve 800×360 kontrolü, menüden savaşa geçiş, hareket azaltma. Fiziksel FPS/ısı ölçülmeden kabul yok.

## Oyun geneli kalite planı
[Q01–Q12: arayüz, savaş, minyonlar, arenalar, modlar, cihaz ve AAB](quality-deck/KALITE-PLANI.md). [Q01 portre odaklı yükseltme](quality-deck/RAPOR.md) yerel iki boyutta ayrı aday olarak geçti. Q04 sandık yerleşiminin yerel denetimi geçti; sırada Q05 savaş ekranı; kritik yayın kapıları açık.

## Bu oturumdaki engeller
GitHub bağlantı aracıyla dosyalar ve HEAD okunabildi; yerel Git DNS github.com çözümlenemedi. A01–03 yerel ZIP'leri bu oturumda bulunmadı, Drive isim sorgusu sonuç vermedi. Yeni minyon atlası veya oyun kodu değiştirilmedi ve fiziksel test yapılmadı. Bu belge mevcut gerçek raporların konsolidasyonudur, tamamlanmış onarım değildir. Önce B02 çevrim içi doğrulama; A01–A16 sona ertelendi.

## B04 son durum · 8 Aralık
- [Dokuz mod yerel tam maç matrisi](b04-mode-matrix/MOD-MATRISI.md): her mod en az bir kez, bazıları iki genişlikte. Savaş etiket düzeltmesi sonrası Karanlık/Gizli ve Arena regresyonu kayıtlı. B04 kapatılmadı; kalan doğal mağlubiyet, yeniden açılış, fiziksel Android, canlı eşleşme ve dört oyunculu Kolosus ayrı açık.

### 9 Aralık · V317 paket doğrulaması
- [Oynanmış profil tarayıcıda geçti](V317-OYNANMIS-MISAFIR-TARAYICI-GECIS.md): aynı exact V317 ile iki açılış; 50 TP, 300 kredi, 1 maç ve 1 zafer, misafir kimliği aynı; ilk eğitim tekrarlanmadı. Bu kontrol Android yükseltmesi değildir.
- [Yeni misafir Android emülatöründe geçti](android-release-upgrade/SONUC-48324268930.md): aynı geçici test anahtarı ile eski boş V316 kaydı korundu. [İlerlemiş V316 Android koşusu](V316-DORUK-ANDROID-GIRIS-KANITI.md) eski uygulama maç açmadan durduğu için V317 kurmadı; Android ilerleme aktarımı kapatılmaz.
- [Temiz V317 Android kurulumu ve ilk maç geçti](V317-TEMIZ-ANDROID-SONUC-48339163101.md): 800×360 emülatör, doğal ilk zafer, iki yeni açılışta aynı misafir ve 50 TP / 300 kredi / 1 zafer. Bu koşu V316 yükseltmesi değildir. İlerlemiş V316 Android kaydı, Play imzalı güncelleme ve fiziksel telefon ayrı.
- [İmzasız V317 AAB teknik kanıtı](c04-aab-gate/V317-QUARANTINE-48321002305.md): test amaçlı izole üretim biçimi, doğru paket/317/target 36 ve byte-exact V317 HTML doğrulandı. Bu sonuç aşağıdaki 8 Aralık tarihli “V317 AAB mevcut değil” notunun yerine geçer. AAB teslim edilmedi; kullanılabilir Play sürüm kodu ve fiziksel cihaz açık.
- [V316 → V317 Android güncelleme testi](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48324268930): aynı paket kimliği ve geçici CI anahtarı; gerçek Play anahtarının, fiziksel telefonun ve canlı hesabın yerini tutmaz. Sonuç doğrulanana kadar B05/C02 açık.
- A01–A16 görsel kabulü açık; Ork/Bronz denemeleri bu listeye veya V317 paketine dâhil değil. Diğer yayın kapıları kapanmadan paket teslim edilmez, Play’e yüklenmez.

## C01–C04 teyit edilen son durum · 8 Aralık
- **C01:** [Play Console kaydı](c01-console/RAPOR.md): Önceki V315 test kaydı korunuyor. Üretim erişimi başvurusu 8 Aralık 20.58 TSİ’de gönderildi; Play Console alındı ve incelemede gösterdi. Herkese açık yayın yapılmadı.
- **C02:** [Kaynak ön kontrolü](c01-preflight/RAPOR.md): hedef API 36 ve paket kimliği kaynakta doğrulandı. Depo sürüm kodu ve paketlenen eski HTML V317 adayı ile eşleşmiyor. [AAB içerik kontrolü](c04-aab-gate/RAPOR.md) eski V316 örneğini doğru reddetti; V317 AAB mevcut değil.
- **C03:** [Türkçe mağaza taslağı](c03-store-draft/MAGAZA-TASLAGI-TR.md) ayrı. [Play beyanları ve iki yasal URL](c03-live-legal/RAPOR.md) kontrol edildi. Gerçek hesap silme ve kişisel veri paylaşılmadan destek talebi açık; hazırlık hukukî/işlevsel kabul yerine geçmez.
- **C04:** [Lansman raporu ve vitals](c04-console-results/RAPOR.md) açıldı; V317 raporu yok, kilitlenme/ANR ekranındaki “Sonuç yok” V317’nin hatasızlığını kanıtlamaz. [Fragment teşhisi ve başarılı debug CI](c04-fragment-ci/CI-SONUC.md) eski V309 tabanında. [İki boyutlu Android emülatör koşusu](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48112379505) başladı; henüz kabul yok.
- **Yayın kapısı açık değil:** Fiziksel cihaz, V317 AAB, gerçek Play güncelleme ve canlı kabul açık. Bu kayıt üretimi veya eski test sürümlerini değiştirmez.

- [ ] Q05: [Maç sayacı](quality-battle-hud/RAPOR.md) açılıştan itibaren görünür; [kesilen komutan satırı](quality-battle-header/RAPOR.md) iki boyutta düzeldi. [Botlu savaş girişi](quality-entry-black/RAPOR.md) iki ölçüde 33 örnek karede tamamen kararmadı; fiziksel Android, diğer modlar ve canlı eşleşme açık.

## Q07 savaş ölçeği ilk görsel tarama

[59 minyon, 740×360 ve 800×360](q07-visual59/RAPOR.md): görünürlük bir çizim/animasyon kabulü değildir. M04, M07, M23, M24, M29, M30, M31, M38, M58 kalite incelemesi açık; 16 yenileme sırası değişmedi. Aynı görüntüyü büyütmek yerine kaynak ve sahne okunurluğu ayrı doğrulanır.
