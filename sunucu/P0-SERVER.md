# Astra sunucu adayı · 12 Aralık 2026

Son doğrulanmış kod b382c19. Önceki 5f7ac1b kanıtı P0-DURUM.md içinde. Render kaynağı marazali02012-wq/arena-forge-online-server 6be25e5bbb3471ef68896626e134787d7fda77de. Otomatik dağıtılan main dalı ve üretim DB değiştirilmedi.

## Özel paket

- Android com.arenaforgepro.game, 321 / 3.60.321, SDK 24/36. 321 yerel aday kodu. Play Console son kodu bilinmiyor.
- İmzasız AAB SHA-256 9cb0b40f3065367593e6c681386326fb6931306085655707bb0cd3640433af51
- Paket içi HTML SHA-256 97d33cea4ab4a94aa06f7cacb268b18431f11a487640fc2b310318221f8f0206
- Hakem HTML SHA-256 3bfe19833296499819f5057551fcde50c48cc0dfc334bfd8da416dd43ebb16ea. Android için yalnız meta ve başlık sürümü farklı.
- Gradle release, Fragment 1.2.1, bundletool 1.18.3 validate, manifest, CRC, HTML ve açılış görseli eşleşmesi geçti. Özel paket GitHub'a yüklenmedi.

## Yeniden üretim

Depo kökünde özel kaynak ve yeni hedef klasörlerle çalıştır.

```sh
node sunucu/build-p0.cjs nine.html p0.html
node sunucu/compose-online.cjs p0.html referee.html
node sunucu/stage-server.cjs /private/online /private/server
python sunucu/qa/android.py referee.html /private/android 321
```

Android kopyasında app/src/main/assets/www/index.html başlangıçta bulunmamalı. Gradle bundleRelease sonrasında android.py çağrısına bundletool JAR ve AAB yollarını ekle. Sunucuda Node 24, npm ci, Chromium, CHROMIUM, AFP_FOUR_HTML (referee.html), kalıcı AFP_FOUR_DB ve mevcut Supabase sunucu ayarları gerekir. AFP_LOCAL_QA yalnız yalıtılmış test içindir. Varsayılan kapasite bir 2v2 oda. Yatay ölçek ve yeniden başlatma sonrası devam eden maç kurtarma doğrulanmadı.

## Kanıt ve açıklar

- Canlı GET health 3.60.106, verifiedResults false, arena/secret/dark/flag. Google sağlayıcısı aktif. Mevcut tablo, RPC ve yetkiler okundu. Dört kişilik servis ve SQL yamaları canlıda yok.
- Yerel gerçek sunucu giriş noktası, dört Chromium hesabı, örnek Supabase kimliği ve farklı deste sıraları, üçüncü koltuk dönüşü geçti. Ayrı soket testinde 25 saniye sonrası bot devraldı. Önceki tam maç eski pin üzerindeydi. Canlı Google, gerçek hesap, sunucu profili ve tüm dokuz modun son sürüm kabulü açık. Canlı savaş profili tablosu boş. Dört profil yoksa eşit başlangıç destesi, kısmi kadroda ret. Ayrı komutan yetenekleri ve tam ekipman eşliği açık.
- PostgreSQL yerel testleri geçerli. Üretim geçişi öncesinde cloud.sql eski istemci yazma uyumu, sosyal RPC sürümü, yetkili profil üreticisi, turnuva önkoşulları ve bağımsız sonuç doğrulayıcısı gerekir. Taslak SQL dosyaları topluca çalıştırılmamalı.
- İki kişilik rölede terminal ve makbuz kontrolleri var. Tam sunucu simülasyonu yok. Yerel istemci ekonomisi hâlâ güvenilir envanter kaynağı sayılamaz. rewards.sql onaylı hakları tek sefer uygular. Tüm modların hak üreticileri ve istemci talep geçişi tamamlanmadı. 2v2 mevcut kurala göre ödülsüz. Takım ödemesi için onaylı dereceli sonuç gereklidir. Şampiyon işçisi ayrı turnuva şemasına bağlı. Üretim ödeme testi yapılmadı.
