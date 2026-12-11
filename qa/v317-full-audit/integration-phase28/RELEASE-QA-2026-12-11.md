# Faz 28 · yayın QA · 11.12.2026

- R1.2 rehberi uyarınca kopma yarışı ve son durum kapısı, sabit kaynakla önce/sonra karşılaştırıldı. Relay tabanı `6be25e5`, QA yamaları `7ba3cff` ve `1ae9312`. Başlangıç 16/16, kopma kuyruğu 10/10, ödeme kapısı 10/10, odaklı WebSocket 6/6. Kolosus M01 pilotu `9bf06f6` ile 13/13. Kopuk koltuk aynı boss sonucunu ve durum özetini aldı.
- Doğal Arena maçı 41,88 sn. Exact HTML `80796b2f86ad073f2c23bc89f34491804bd0152e46c4d9590aaa6f8933eb130d` ile iki Chromium istemcisi (740×360 / 800×360), yerel gerçek relay ve test kimlik/kupa adaptörü kullanıldı. Aynı koltuğa dönüş 0,45 sn, eşleşen 374 snapshot, dönüş sonrası 290. Bir zafer, bir mağlubiyet, kişi başına bir makbuz, +25/−20 kupa, iki yeniden açılışta kayıt aynı, sıfır JS hatası. Sonuç ekranları gözle incelendi. Bu akış sunucunun istemci sonuçlarını uzlaştırmasını test eder.
- Android `e4ae10d`, Gradle 8.13/JDK 17/SDK 36, Fragment 1.0.0→1.2.1. Özel QA AAB 64.201.308 bayt, SHA-256 `6a2078242e89428925490446d561d3da9c65195c77b506065ed3397214415884`. Bundletool ve ZIP CRC geçti. Paket `com.arenaforgepro.game`, sürüm kodu aday HTML ile aynı 316, min SDK 24/target 36, gömülü HTML özeti exact, imzasız. Geri dönüş için önceki SHA pimi ve kaynak Git geçmişinde.
- Açık yayın kapıları arasında bağımsız sunucu simülasyonu, güvenilir oyuncu ilerlemesi üreticisi, tam motorla dört gerçek Kolosus istemcisi ve fiziksel Android bulunuyor. Canlı, ana dal ve Play Store işlemi yapılmadı.

## Son P0 geçişi

- `2c8392b` ayrı sunucu rolüyle profil yayımlama, DB tarafından hesaplanan SHA-256 ve sürüm çakışması denetimi ekledi. PostgreSQL 17 üzerinde beş yetkisiz rol reddi, sürüm ve tekrar doğrulaması, biçim reddi ve iki eşzamanlı değişiklikten yalnız birinin kabulü geçti. PostgreSQL 16 GitHub Actions 48725260605 başarılı. Profil yayımlama canlı ilerleme üreticisine bağlanmadı.
- `bc32c97` sabit 40 ms adımla, exact HTML motorunda iki ayrı Chromium oturumunda aynı başlangıç profili ve 12 hamleyi oynattı. Farklı beyan edilen kazanana rağmen iki çalıştırmada 2.588 adım, 100–0, 16 boss pulse ve aynı `66d500f1` sonuç özeti. Bu koşu başlangıç profili sınırında ve yapay maç günlüğüyle yapıldı. İleri seviye iki profil simetrisi, üretim sonuç defterine yazma ve ödeme kapsam dışı kaldı.
- `4344324` dört gerçek loopback WebSocket istemcisinde M01 kart hamlesi, boss hasarı, dördüncü koltuğun dönüşü ve koltuk başına tek sonucu doğruladı. Tam 2v2 oyun istemcisi ve ödül akışı açık. ADB cihaz listesi boş olduğundan fiziksel Android, FPS ve Google giriş ölçülmedi.
- `bc32c97` üzerinden imzasız AAB yeniden üretildi. SHA-256 ve 64.201.308 baytlık içerik önceki doğrulanmış QA paketiyle aynı. Bundletool, ZIP CRC, paket manifesti ve exact HTML özeti geçti. Kod 316; dosya özel Cloud çalışma alanında, Play yüklemesi yapılmadı. R1.2 kanıtları ve önceki QA sürümü Git geçmişinde.

## Bağımsız sonuçtan kupa defterine

- İsteğe bağlı QA entegrasyonu, sonraki maç için sunucu kupa defterindeki kupa/galibiyet/mağlubiyet/beraberlik değerlerini profil anlık görüntüsünün hash’ine bağlar. Deste, kart seviyeleri ve ekipman yalnız yetkili profil yayımlayıcısından gelir. Eski istemci bulut kayıtları bu kaynağa aktarılmaz.
- Ayrı verifier rolü, onaylı aynı başlangıç profiline sahip iki koltuk için exact motoru iki kez çalıştırır. PostgreSQL uçtan uca testinde istemci günlüğü ikinci koltuğu kazanan gösterdi. Motor ilk koltuğu 103,52 sn’de kazanan buldu, sonuç kaydı ve iki kupa satırı bir kez yazıldı (100→125 ve 100→80), ikinci ödeme çağrısı bakiyeyi değiştirmedi. Geç gelen relay yazımı bağımsız sonucu değiştiremedi.
- QA’da kupa tüketimi `AFP_KOLOSUS_VERIFIED_TROPHIES_QA=1` ve ilgili izole SQL kurulumu ile açılır. Şampiyon eşya ödülü, gelişmiş hesap ilerlemesi ve dört koltuklu tam 2v2 akışı bekliyor. Exact HTML iki koltuk dışında bağlantı kurmuyor. Bu turda Android testi veya canlı dağıtım yapılmadı.

## Otomatik bağımsız doğrulama kuyruğu

- `verified-queue.sql` bitmiş maçtan onaylı iki başlangıç profili ve temiz hamle günlüğü arar. Doğrulayıcı rolü, sıradaki maçı üç dakikalığına alır. Başarısız çalıştırma bu süre dolunca yeniden alınabilir. Doğrulanmış maç kuyruğa dönmez.
- Ayrı QA işleminde `node verified-queue-worker.cjs` kullanılır. Ortamda PostgreSQL için `pg`, Python için Playwright ve sandbox destekli Chromium gerekir. `AFP_KT_VERIFIER_DATABASE_URL` yalnız doğrulayıcı rolünün bağlantısıdır. `AFP_KT_ASSET` exact HTML yoludur, `AFP_KT_APPROVED_STARTER_SHA256` güvenilir başlangıç profilinin onaylı hash’idir. Kurulum için önce önceki izole SQL dosyaları, sonra `verified-queue.sql` uygulanır. Ödemeyi mevcut ayrı relay tüketicisi yürütür.
- PostgreSQL’de rol ayrımı, uyumsuz profil, etkin süre kilidi ve yeniden alma sınandı. Ardından gerçek Chromium/DB koşusunda bozuk doğrulama ödül üretmedi, süre sonunda aynı maç yeniden alındı, bağımsız sonuçla tur ilerledi ve +25/−20 kupa tek sefer işlendi. Üretim servisi, gelişmiş profil ve dört tam istemci açılmadı.

## Gelişmiş profil ve şampiyon hakkı

- Exact motor ön kontrolü iki koltuğun kilitli/geçersiz kartını, kopya sınırını, kart ve büyü seviyesini, yanlış ekipman yuvasını ve geçersiz sahipliği reddeder. Chromium QA savaşında 12. seviye ekipmanlı rakip kart iki birim doğurdu; 5. seviye Kızıl Kuyruk çarpanı 1,79916 ve bekleme süresi 16 sn idi. Beş olumsuz profil vakası reddedildi. Farklı gelişmiş profillerle tam maç paritesi ve ödeme henüz doğrulanmadı; otomatik sonuç kuyruğu onaylı başlangıç profillerinde kalıyor.
- Bağımsız final, şampiyon için bir adet kalıcı ödül hakkı kaydeder. PostgreSQL denetiminde doğrulanmamış final, yanlış hesap, istemci erişimi ve tekrar yazımı reddedildi. Ödül türü/miktarı ve yetkili bakiye teslimi ayrı açık.
- Kod 316 imzasız QA AAB yeniden derlendi. Bundletool ve ZIP doğrulandı, HTML exact `80796b2f…`, AAB SHA-256 `6a2078242e89428925490446d561d3da9c65195c77b506065ed3397214415884`. QA çalışma dosyaları pakete girmedi. Exact istemcide dört koltuklu savaş yolu hâlâ açık iş.

## Birleşik bağlantı, kupa ve ödül adayı

- `python3 build-p0-candidate.py TABAN.html ADAY.html`, exact `80796b2f…` üstüne Dot ödül sunumu ile iki yeniden bağlanma yamasını sırayla uygular. Son SHA-256 `a895baa2b0719caa742e584036c6670c51b11e06388f2e4f28f901652abb0e12`. İkinci üretim bayt eşit. Adayı tekrar yama ve mevcut hedefe yazma reddedildi. Geri dönüş özgün exact dosyadır.
- İki tam Chromium istemcisi (740×360/800×360), yerel WebSocket relay ve test kimlikleriyle 59,61 saniyede doğal Arena portal sonucu. Koltuk 2 aynı odaya 0,653 sn'de döndü. 411/411 ağ görüntüsü eş, dönüş sonrası 204 eş, JS hatası yok. Geçici PostgreSQL'de gerçek `afp_trophy_settle` +25/−20 uyguladı. İki oyuncu satırı sırasıyla 125 ve 80, kişi başına bir defter satırı. Bir soğuk açılış sonrası istemci makbuzları ve bakiyeler aynı. Ön koşu 45 sn sunucu eşiği altında kaldığı için PostgreSQL ödeme yapmadı. Eşik değiştirilmedi.
- Aynı HTML'de iki tam istemciyle yerel Kolosus yarı finali, test kimliği ve oda ataması. Boss hedefi 69,89 sn'de bitti. Koltuk 2 aynı odaya 0,595 sn'de döndü. 461/461 ağ görüntüsü eş, iki istemcide tek ve aynı objektif sonucu, JS hatası yok. İki hesap 100 kupada kaldı. Bu koşuda doğrulanmış turnuva ödülü ve dört koltuklu maç yok.
- `champion-payout-db.audit.cjs` iki eşzamanlı ödeme işçisini geçici PostgreSQL'e bağladı. Doğrulanmış finalde veritabanı tabanlı cüzdan düzeneği bir teslim ve bir makbuz yazdı. Üretim cüzdanı ile güvenilir kart/ekipman ilerleme kaynağı hâlâ açık.
