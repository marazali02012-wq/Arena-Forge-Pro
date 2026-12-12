# Astra RC1 izole entegrasyon adayı

Yalnız test ortamında kullanın. RC1 tabanı 549a61a, çevrim içi sunucu tabanı 6be25e5. Yeni Android paketi üretilmedi. client.bin orijinal özel RC1 girdisidir. Doğrudan açmayın. Test istemcisi aşağıdaki komutla üretilir. Kaynaklar ve geri dönüş için sources.tar ile previous.tar paket içindedir. Depoya özel HTML veya anahtar eklemeyin.

## Kurulum

Boş bir izole Supabase şema kopyası kullanın. Önceki Astra SQL paketini uyguladığınız veritabanına tekrar uygulamayın. PostgreSQL 17, Node 24, Chromium, ayrı hizmet anahtarları ve izole Render adresi gerekir. PGSERVICE tanımını ve ortam değişkenlerini önceden ayarlayın. Anahtarları komut satırına yazmayın.

```bash
set -euo pipefail
umask 077
sha256sum --quiet -c SHA256SUMS
PGSERVICE=rc1_stage psql -X -v ON_ERROR_STOP=1 -f check.sql
PGSERVICE=rc1_stage psql -X -v ON_ERROR_STOP=1 -f apply.sql
: "${AFP_STAGE_REF:?}" "${AFP_STAGE_RENDER:?}" "${AFP_STAGE_PUBLISHABLE:?}"
node stage-client.cjs client.bin index.html
```

AFP_STAGE_REF izole Supabase proje kimliği, AFP_STAGE_RENDER yalnız test servisinin onrender.com alan adı, AFP_STAGE_PUBLISHABLE o projenin yayımlanabilir anahtarıdır. İstemciye yalnız index.html verin. Google sağlayıcısı ve yönlendirme adresi test projesinde tanımlanmalı.

## Hesap ve hakem

Sunucu tarafında afp_server_combat_profiles tablosu, afp_kt_publish_combat_profile fonksiyonu ve rol izinleri gerekir. Test şemasında fonksiyon eksikse gerekli roller ve tablo hazırlandıktan sonra profile-publisher.sql uygulanabilir. service_role için bu tabloda SELECT gerekir. İçe aktarma işçisi yalnız bağımsız olarak doğrulanmış eski kayıt ve savaş profiliyle çalışır. İmza Ed25519 ile payload metninin UTF-8 baytları üzerinden hesaplanır. Kaynak örnek qa/import.test.cjs içindedir. Çevrim içi uygulamaya veritabanı sahibi yetkisi vermeyin.

```bash
set -euo pipefail
: "${AFP_APPROVAL_PUBLIC_KEY:?}" "${AFP_IMPORT_SCOPE:?}" "${SIGNED_APPROVAL_FILE:?}"
node import.cjs "$SIGNED_APPROVAL_FILE"
```

İçe aktarma komutu pg modülü ve izole PGHOST, PGDATABASE, PGUSER, PGPORT ayarlarını kullanır. Geçiş sonrasında istemcide doğru hesaba buluttan geri yükleme gerekir.

```bash
set -euo pipefail
: "${SUPABASE_URL:?}" "${SUPABASE_PUBLISHABLE_KEY:?}" "${SUPABASE_SECRET_KEY:?}"
test "$SUPABASE_URL" = "https://${AFP_STAGE_REF:?}.supabase.co"
test "$AFP_STAGE_REF" != lvjivtnnclaotayncavj
export AFP_DUEL_HTML="$PWD/referee.html"
export CHROMIUM=/usr/bin/chromium
unset AFP_LOCAL_QA
cd server
npm ci --ignore-scripts
npm run check
npm start
```

## Kanıt ve açık işler

- R1.2 ve komut merkezi kontrol edildi. Dokuz modda 63 koleksiyon kaydı RC1 fonksiyonuyla eşleşti. Onaylı sonuçlar tekrar gönderilince ikinci hak oluşmadı. Boss etkinlik ödülü ayrı kalır. Kolosus 2v2 ödülsüzdür.
- Arena, Gizli Bölge, Karanlık Geçit ve Bayrak için yerel Chromium hakemi doğal sonuca ulaştı. İki Chromium istemcisi, hızlandırılmış sunucu saati, yerel kimlik taklidi ve PostgreSQL 17.12 ile Arena makbuzları içe aktarıldı. Gerçek Google ve Render yük testi yapılmadı.
- İki kişilik hakem tek oda ve kart komutlarıyla sınırlıdır. Tam komutan becerileri, kopma sonrası kurtarma, kalıcı ödeme tekrarı, kupalar ve kredi/XP eşitliği için ek çalışma gerekir. Diğer beş modun güvenilir maç üretimi ve istemci akışı açıktır. Önceden devredilmemiş hesaplar otomatik güvenilir sayılmaz.
- Şampiyon sırası turnuva tabloları, champion-reward-outbox.sql, wallet.sql ve champion-reward-delivery.sql şeklindedir. Yerel makbuz ve sıra testleri geçti. Operatör onayı ve ödeme politikası olmadan etkinleştirmeyin.
- Geri dönüş için test sunucusunu durdurun, test veritabanını geçiş öncesi izole yedekten ayrı projeye geri yükleyin. Sonraki kayıtları uzlaştırmadan eski yedeği devreye almayın. check.sql kendini geri alır. Geçiş sonrası yeni ödeme varsa afp_cancel_enrollment reddeder. Üretim geçişi açık değildir.
