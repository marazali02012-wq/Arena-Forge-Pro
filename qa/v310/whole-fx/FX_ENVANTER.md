# Arena Forge Pro · Oyunun tamamı için görsel efekt envanteri

Kaynak: gerçek Chromium kayıtları. 59 aktif kart, 5 kahramanın 25 büyüsü ve 10 ana arena görsel anahtarı. Bu sayılar kaynak keşfidir; hepsi maç testinden geçmiş değildir. Test dalı; fiziksel Android, Play ve canlı ayrı.

## Kapsam

**5 Aralık kapsam kararı:** Minyon çizimleri 2D kalır. Büyüler, portallar, savaş sahası ve çevresi, mod görselleri ve ekran geri bildirimleri 3D görsel denetim kapsamındadır. Her varlık için kaynak türü (gerçek geometri, 3D kaynaktan atlas veya mevcut 2D), kullanımda olan yol ve test durumu ayrı kaydedilir. Önceden işlenmiş atlas, gerçek zamanlı 3D sayılmaz. Sahne ve portal adaylarının ayrı gerçek 3D geometrisi mevcut kamera, 3 koridor, isabet, HUD ve mobil güç sınırlarıyla doğrulanır; görsel denetimi geçmeyen aday mevcut çizimi değiştirmez.

| Aile | Kapsam ve durum |
|---|---|
| Kartlar | Her kartta doğma, normal saldırı/atış, isabet, hasar tepkisi ve özel hazırlık/temas/toparlanma. Ölüm: 59 ayrı mezar taşı, iki taraf yerel doğrulama. Aşağıdaki 59 satır ayrı kabul ister. |
| Büyüler | Hazırlık uyarısı, yol/mermi, alan çizimi, temas, kalıcı iz ve yedek çizici; seviye varyantları. 25 ayrı satır aşağıda. |
| Ortak durumlar | Emici kalkan, bağışıklık, yavaşlatma, güçlendirme, büyüme, zayıflatma, donma, sersemleme, kök, ateş/zehir, şifa, engelleme, yansıtma, diken, kaçınma; her biri ayrı okunmalı. Sonsuz Ayaz birim donması yerel Chromium testinde doğrulandı; raid/kök ve diğer aşamalar ayrı. |
| Vuruş ve görsel yığılma | Kritik, element teması, beyaz flaş, hasar sayılarının yüzleri örtmesi; etkinin tarafı ve şiddeti. Yoğun savaş açık. |
| Bosslar | Kolosus, Örümcek Kraliçe, lonca bossu, sefer/kule bossları: giriş, hedef uyarısı, saldırı alanı, faz ve ölüm. Açık. |
| Portallar | İki takımda giriş halkası, portal kalkanı, hasar, onarım, yıkılma, normal ve yedek çizim. Birim kalkanından ayrı, açık. |
| Saha ve çevre | Her arena, parçacık, ışık, geçit ve arka plan; ekran sınırı ve büyü alanları. 10 görsel anahtar kayıtta; Echo ve mod özel yolları dahil denetim açık. |
| Oyun modları | Arena, Bayrak, Yankı, Kolosus (solo/2v2), Doruk Kulesi, Hikâye Seferi, Gökyüzü, Son Kahraman Ayakta, Lonca Bossu, etkinlik ve eğitim. Tam maç ve alt mod koşumları açık. |
| Ekran geri bildirimi | Kart koyma, büyü hedefleme, sayaç/uzatma, zafer/yenilgi, ödül/bildirim ve maç dışı görsel geri bildirim. Giriş ve HUD yerleşimi korunur. |
| Düşük cihaz | Görsel fallback, düşük güçte yoğun maç ve kare süresi. Fiziksel Android açık. |

Kabul kapısı: iki taraf, 3 koridor ve küçük ekran gerektikçe; gerçek kareler, doğru zaman/mesafe, değişmeyen oyun hasarı/ödülü, ters kaynak denetimi ve uzak commit. Başarılı mevcut VFX korunur; kullanılmayan yedek kod aktif sorun sayılmaz.

## 59 aktif minyon

| Minyon | Özel hareket | Atlas girdisi | Yerel kapsam |
|---|---|---:|---|
| Büyücü | Büyü Mührü | 1 | Oynanış örneği bekliyor |
| Alize Bıçaklı | Rüzgâr Kesiği | 0 | Onaylı V2 ve giriş korundu; özel rüzgâr ve normal hançer 3D kaynaklı yerel atlas |
| Ayaz Kalkanlısı | Ayaz Kabuğu | 0 | Oynanış örneği bekliyor |
| Bulut Dalgıcı | Bulut Dalışı | 1 | Onaylı dalış korundu; normal 3D kaynaklı hava izi ve ortak giriş yerel |
| Buz Zurnacısı | Ayaz Ezgisi | 1 | Oynanış örneği bekliyor |
| Donuk Mızrakçı | Delen Buz Mızrağı | 2 | Oynanış örneği bekliyor |
| El Arabalı Topçu | Ağır Top Atışı | 1 | Oynanış örneği bekliyor |
| Fırtına Bağlayıcı | Zincir Yıldırım | 0 | Oynanış örneği bekliyor |
| Gece Yırtıcısı | Gölge Çenesi | 1 | Oynanış örneği bekliyor |
| Kapı Ustası | Kapı Tamiri | 1 | Oynanış örneği bekliyor |
| Kar Fenercisi | Kar Feneri | 0 | Oynanış örneği bekliyor |
| Kehribar Şövalye | Kehribar Muhafaza | 1 | Oynanış örneği bekliyor |
| Kırağı Dokuyucusu | Kırağı Düğümü | 1 | Oynanış örneği bekliyor |
| Kırık Kuklacı | Kırık İp | 1 | Oynanış örneği bekliyor |
| Kırık Saat Efendisi | Kırık Saat Alanı | 1 | Oynanış örneği bekliyor |
| Kök Titanı | Kök Kuşatması | 1 | Oynanış örneği bekliyor |
| Kutup Kırıcısı | Kutup Çatlağı | 0 | Oynanış örneği bekliyor |
| Mantar Davulcusu | Spor Ritmi | 1 | Oynanış örneği bekliyor |
| Ocak Dövücüsü | Ocak Kıvılcımı | 0 | Oynanış örneği bekliyor |
| Sedef Pervane | Sedef Saptırması | 1 | Oynanış örneği bekliyor |
| Sıçrayan Koçbaşı | Koçbaşı İnişi | 0 | Özel iniş ve normal boynuz teması 3D kaynaklı yerel atlas; orijinal giriş; 3D gerçek zamanlı değil |
| Toprak Yarıcı | Toprak Çıkışı | 0 | Normal temas ve dost tünel kabarması 3D kaynaklı yerel; çıkış ve rakip gizliliği korundu |
| Zincir Kıran | Zincir Kancası | 0 | Oynanış örneği bekliyor |
| Kılıçlı Asker | Yan Yana | 0 | Yan Yana FBX, normal çelik, sahaya giriş ve mezar taşı yerel testte geçti; fiziksel cihaz ve çevrim içi açık |
| Orman Okçusu | Donduran Ok | 1 | Donduran Ok ve sıcak tonlu normal ok yerel doğrulandı; orijinal giriş ve isabet korunur |
| Gölge Suikastçı | Gölge Kesiği | 0 | Özel atlama 3D kaynaklı yerel; mevcut X, görünmez giriş ve mezar korundu; normal temas açık |
| Mavi Büyücü | İkiz Kıvılcım | 1 | Oynanış örneği bekliyor |
| Işık Şifacısı | İlk Işık | 0 | Oynanış örneği bekliyor |
| Cüce Savaşçı | Kısa Çekiç | 1 | Oynanış örneği bekliyor |
| Ağır Zırhlı | Çelik Siper | 1 | Çelik Siper, normal temas, mavi kalkan ve mezar taşı yerel testte geçti; kullanıcı kararıyla orijinal giriş parlaması |
| Kızıl Düellocu | Düello İmzası | 1 | [3B hedef işareti ve özel temas yerel denetimi](../m10-fbx-duel/REPORT.md) |
| Keşifçi | İz Oku | 0 | Oynanış örneği bekliyor |
| Ateş Büyücüsü | Kor Çemberi | 1 | Oynanış örneği bekliyor |
| Nekromancı | Ruh Payı | 1 | Oynanış örneği bekliyor |
| Buz Şövalyesi | Kar Hattı | 1 | Oynanış örneği bekliyor |
| Alev Bekçisi | Köz Zırhı | 0 | Oynanış örneği bekliyor |
| Gece Büyücüsü | Kesilen Soluk | 0 | Oynanış örneği bekliyor |
| Mühendis Nişancı | Zırh Delen Mermi | 1 | Oynanış örneği bekliyor |
| Dövüş Ustası | Asa Karşılığı | 0 | [Gerçek karşı hamle, asa teması ve okunabilirlik](../m11-fbx-staff/REPORT.md) |
| İskelet Savaşçı | Son Kemik | 0 | [FBX sol el ve tek son darbeye bağlı 3B kemik](../m16-fbx-bone/REPORT.md) |
| İskelet Kalkanlı | Kemik Duvarı | 1 | [FBX kalkan kaldırma ve gerçek korumaya bağlı 3B kemik açılışı](../m17-fbx-ward/REPORT.md) |
| Ork Savaşçı | Omuz Darbesi | 0 | [FBX omuz hareketi, kısa 3B taş temasları ve balta; kontrollü gerçek motor](../m15-fbx-orc/REPORT.md) |
| Kristal Golem | Kristal Kabuk | 0 | Oynanış örneği bekliyor |
| Lav Golemi | Lav Havuzu | 1 | Oynanış örneği bekliyor |
| Ateş Elementali | Alev Dalgası | 1 | Oynanış örneği bekliyor |
| Buz Elementali | Kırılgan Buz | 1 | Oynanış örneği bekliyor |
| Orman Ruhu | Taze Filiz | 0 | Oynanış örneği bekliyor |
| Taş Devi | Yer Sarsıntısı | 0 | Oynanış örneği bekliyor |
| Ruh Çağırıcı | Ruh Askerleri | 0 | Oynanış örneği bekliyor |
| Zehirci | Zehir Şişesi | 0 | Oynanış örneği bekliyor |
| Gölge Avcı | Yaranın Peşinde | 0 | Oynanış örneği bekliyor |
| Elit Kadın Savaşçı | Orak Geçidi | 0 | Oynanış örneği bekliyor |
| Buz Muhafızı | Buz Siperi | 1 | Oynanış örneği bekliyor |
| Altın Muhafız | Altın Nöbet | 1 | Oynanış örneği bekliyor |
| Samuray | Karşı Kesik | 1 | Oynanış örneği bekliyor |
| Mızrak Ustası | İkinci Basış | 0 | Oynanış örneği bekliyor |
| Arbaletçi | Çifte Nişan | 1 | Oynanış örneği bekliyor |
| Alev Silahçısı | Köz Yelpazesi | 0 | Oynanış örneği bekliyor |
| Savaş Mühendisi | Patlayıcı Mermi | 2 | Oynanış örneği bekliyor |

## 25 aktif büyü

| Kahraman | Büyü | Çizim | Yerel kapsam |
|---|---|---|---|
| Korvayn | Kızıl Kuyruk | meteor | Oynanış örneği bekliyor |
| Korvayn | Kor Yemini | buff | Güçlendirme göstergesi geçti; diğer aşamalar açık |
| Korvayn | Kül Çemberi | zone | Oynanış örneği bekliyor |
| Korvayn | Alev Geri Tepmesi | wave | Oynanış örneği bekliyor |
| Korvayn | Can Külleşmesi | curse | Oynanış örneği bekliyor |
| Vaelor | Fırtına Tokmağı | bolt | Oynanış örneği bekliyor |
| Vaelor | Rüzgâr Siperi | shield | Oynanış örneği bekliyor |
| Vaelor | Gök Yarığı | wave | Oynanış örneği bekliyor |
| Vaelor | Gök Zırhı | shield | Ortak emici kalkan iki alıcıda yerel testte doğrulandı; portal ayrı |
| Vaelor | Fırtına Siperi | shield | Oynanış örneği bekliyor |
| Theryn | Yeşil Şifa | heal | Oynanış örneği bekliyor |
| Theryn | Dallanan Şimşek | chain | Oynanış örneği bekliyor |
| Theryn | Kök Bereketi | buff | Oynanış örneği bekliyor |
| Theryn | Kök Çekimi | vortex | Oynanış örneği bekliyor |
| Theryn | Kök Sarsıntısı | stone | Oynanış örneği bekliyor |
| Elyvara | Ayaz Soluğu | ice | Oynanış örneği bekliyor |
| Elyvara | Kırağı İğneleri | ice | Oynanış örneği bekliyor |
| Elyvara | Buz Çatlağı | ice | Lv4 yavaşlatma göstergesi geçti; diğer aşamalar açık |
| Elyvara | Kış Barikatı | ice | Oynanış örneği bekliyor |
| Elyvara | Sonsuz Ayaz | ice | Lv1/4/7 birim donması iki tarafta geçti; hazırlık/alan/raid ayrı açık |
| Saelith | Gölge Dikilitaşı | stone | Oynanış örneği bekliyor |
| Saelith | Gölgeli Kudret | grow | Büyüme ve güçlendirme göstergesi geçti; diğer aşamalar açık |
| Saelith | Gece Kanadı | wave | Oynanış örneği bekliyor |
| Saelith | Karanlık Boynuz | stone | Oynanış örneği bekliyor |
| Saelith | Karanlık Yankı | summon | Oynanış örneği bekliyor |

## Çalışma zamanı kayıtları

- Ana arena anahtarları (10): aftower0, aftower1, aftower2, aftower3, aftower4, afboss0, afboss1, afboss2, afboss3, afboss4.
- Minyon efekt kayıtları: 24 hazırlık/durum ve 40 çizici anahtarı. Boş bırakılan eski efektler JSON içinde noop olarak işaretli. Bunlar kart sayısı değildir.
- Çizici aileleri: hit, death, portal, spell, shot, power, draw, clear, stats, travel, resolved, pulse, spear, portalShield, barrier, ready.
- whole-fx-registry.json gerçek çalıştırılan kaynaktan; inventory.cjs ağsız yerel Chromium denetiminden.

- M08 Gölge Suikastçı: normaldeki genel hançer damgası yalnız sonraki gerçek normal vuruşta kısa, yönlü 3D kaynaklı parçalara değişti. Özel atlayış/X ve pasif ilk vuruş korundu. [Yerel rapor](../m08-needle/REPORT.md); fiziksel Android, tam maç ve online açık.

- M09 Cüce Savaşçı: etkin v2.98 atlasındaki geniş özel temas parlaması, 3D kaynaklı kısa köz ve taş kırılmasına geçildi. Önceki devre dışı çizici değiştirilmedi. [Yerel rapor](../m09-hammer/REPORT.md); normal/giriş/ölüm bir sonraki kayıt; cihaz açık.

- M09 normal temas: ortak heavy_impact yerine kart özel kısa 3D çelik/bakır atlas; iki taraf giriş ve mezar aynı. [Yerel rapor](../m09-metal-contact/REPORT.md). 9/59 yerel; fiziksel Android/tam maç/online açık.

M04 FBX uyarlaması: [ayrı normal kafa / özel iniş](../m04-fbx-ram/REPORT.md). Önceki 3D kaynaklı atlaslar korundu; motor yalnız 2D minyon hücresi seçer.

M05 FBX uyarlaması: [çift hançer Stab ve Slice](../m05-fbx-daggers/REPORT.md). 2D çizim, normal gümüş-mor ve özel V2 rüzgâr atlası korunur.

M06: [Gerçek Glub FBX](../m06-fbx-dive/REPORT.md) ile 2D dalgıç çizimi. Normal hava kesişi, onaylı Cloud V2, hedef alınmama ve iniş korunur.

M07: [Gerçek KayKit pençe ve yerden çıkış FBX](../m07-fbx-earth/REPORT.md). Dost tünel izi, gizlilik, normal taş teması ve özel çıkış aynen.

M08: [KayKit FBX normal saplama ve Gölge Kesiği](../m08-fbx-shadow/REPORT.md). Öne iniş, görünmezlik, 3D kaynaklı iz/obsidiyen teması ve X korunur; hazırlıkta atlasın eski ikinci mor yayını oynatmaz.

M09: [Çapraz normal ve iki elle Kısa Çekiç FBX](../m09-fbx-hammer/REPORT.md). Normal çekiç başı kaynaklı 3D pahlı parçalar, düşük efektte eski atlas; özel köz/stun ve giriş/mezar korunur.

M01: [Yan Yana/hasar yazısı çakışması](../m01-video-caption/REPORT.md), yalnız etiket yerleşimi. Eski 2D, FBX, iki 3D temas ve hasar aynı.

M1–M10 video denetimi: [envanter ve bulgular](../video-audit-m01-m10/TAKIP.md). [M02/M10 ikincil başlıkları](../m02-m10-video-caption/REPORT.md) hasardan ayrıldı; gerçek etkiler ve oynanış değişmedi.

Fırtına Siperi: [gerçek portal hasar yansımasının iki taraflı teması](../portal-storm-reflect/REPORT.md). Korumanın mevcut kalkan atlası korunur; başka koridorda ve gerçek HP kaybı yokken yeni yansıma yok.

Zırh açığı: [ortak savunma zayıflığı rozeti](../shared-vulnerability-badge/REPORT.md). Sonsuz Ayaz’ın asıl buz görseli/hasar durumu ve diğer kartların özel efektleri korunur.

Sersemletme: [ortak işaretin buz ve Cüce Savaşçı yıldızlarından ayrılması](../shared-stun-spark/REPORT.md). Gerçek stun süresi ve özel efektler korunur.
