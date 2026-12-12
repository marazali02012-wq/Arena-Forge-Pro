# Astra RC1 sunucu geçişi

> 3.60.325 için [RC1.3 geçiş planını](RC13-GECIS.md) kullanın. Aşağıdaki işlemler eski 322 sürümüne aittir.

**Karar beklemede.** RC1 549a61a, oyun 3.60.322 ve çevrim içi servis 6be25e5. R1.2, komut merkezi, X10, olumsuz senaryolar ve kök neden kontrolü uygulandı. Görseller değişmedi. Canlıya yazılmadı.

## Özel paket ve prova

Node 24, PostgreSQL 17 istemci araçları, Chromium ve tek yazıcılı kalıcı disk gerekir. Gizli dosyaları GitHub'a eklemeyin. Özel paketi açtıktan sonra paket kökünde çalıştırın. PGSERVICE tanımlarını şifre içermeyen servis adlarıyla önceden ayarlayın. rc1_stage üretimden ayrı, anonimleştirilmiş Supabase kopyası olmalı.

```bash
set -euo pipefail
umask 077
sha256sum -c --quiet SHA256SUMS
PGSERVICE=rc1_stage psql -X -v ON_ERROR_STOP=1 -f check.sql
PGSERVICE=rc1_stage psql -X -v ON_ERROR_STOP=1 -f apply.sql
export AFP_FOUR_HTML="$PWD/referee.html"
export AFP_FOUR_DB=/var/data/rc1/journal.sqlite
export AFP_FOUR_MAX=1 CHROMIUM=/usr/bin/chromium
unset AFP_LOCAL_QA
mkdir -p "$(dirname "$AFP_FOUR_DB")"
cd server
npm ci --ignore-scripts
npm run check
npm start
```

Render gizli değişkenleri SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY ve SUPABASE_SECRET_KEY aynı izole projeye ait olmalı. Chromium sandbox etkin, servis ayrıcalıksız çalışmalı. GET /health altında colossusCapacity.blocked sıfır olmalı. Engellenmiş oturum varsa yazmayı durdurun, diski ve SQLite WAL dosyalarını birlikte koruyun. Aynı hakem hash'i ile yeniden başlatın. Eşleşmeyen tekrar kaydını silmeyin veya sonuç ödemeyin.

## Üretim kapısı

Yetkili Google hesapları ve gerçek profil üreticisi, dokuz modda hak üretimi ve istemci talebi, eski sürüm yazma geçişi, iki kişilik bağımsız hakem, canlı kapasite ve geri yükleme provası açık. Sunucuya devredilmemiş profillerde istemci ekonomisine güvenmeyin. server_managed yalnızca doğrulanmış geçişten sonra açılabilir. Eski doğrudan kayıt çağrıları cloud.sql ile kapanır. Dört kişilik RC1 kuralları ödülsüzdür. Şampiyon ve sosyal SQL ayrı önkoşullar nedeniyle pakette etkin değildir.

Aşağıdaki üretim adımları yalnızca kapılar geçilip kullanıcı onayı alındıktan sonra uygulanır. Bakım penceresinde bütün yazıcıları durdurun, odaları boşaltın. Render otomatik dağıtımı açık olduğu için main dalına doğrudan göndermeyin. Bağımsız veritabanı yedeğini ve sağlayıcı geri yükleme noktasını koruyun.

```bash
set -euo pipefail
umask 077
backup="$(mktemp -d)/public.dump"
echo "$backup"
PGSERVICE=afp_prod pg_dump -Fc --schema=public -f "$backup"
pg_restore -l "$backup" >/dev/null
PGSERVICE=afp_prod psql -X -v ON_ERROR_STOP=1 -f check.sql
PGSERVICE=afp_prod psql -X -v ON_ERROR_STOP=1 -f apply.sql
```

Sıra kupa, profil, dört koltuk sonucu, ödül hakları. check.sql işlemi geri alır. apply.sql tek işlemde tamamlanır. Hata durumunda psql bağlantısı kapanır ve açık işlem geri alınır. Başarı sonrası onaylı özel servis sürümünü yukarıdaki başlangıç komutlarıyla üretim değişkenlerinde başlatın. Yazmayı açmadan önce yetki ve sağlık kontrolü yapın.

## Geri dönüş

Yazma açılmadan önce sorun çıkarsa sağlayıcı yedeğini ayrı projeye geri yükleyin. Hesap, kayıt, kupa, makbuz ve izinleri karşılaştırıp bağlantıyı doğrulanmış kopyaya yönlendirin. Yazma açıldıysa yeni makbuz ve oyuncu değişikliklerini uzlaştırmadan eski yedeği devreye almayın. Public şema dökümü tek başına Auth verisini içermez. Önceki servis kaynağı için paket kökünde çalıştırın.

```bash
mkdir previous
tar -xf previous.tar -C previous
cd previous
unset AFP_FOUR_HTML AFP_FOUR_DB AFP_FOUR_MAX
npm ci --ignore-scripts
npm start
```

## Doğrulama kaydı

Son test edilen sunucu kodu 76c19a2ff721d7ff0e71d0ef668af359041971cf. RC1 HTML ve hakem SHA-256 manifestle eşleşti. İki yerel Chromium hakemi ve sekiz simüle bağlantı, üçüncü oda reddi, süreç sonrası sekiz koltuk dönüşü geçti. Ayrı yerel WebSocket testinde dört koltuk, bot devri, disk hatasında sıfır sonuç, süreç yeniden başlatma ve aynı koltuğa dönüş geçti (39,3 sn). Sahte kimlik servisi kullanıldı. PostgreSQL 17.12 yerel şema örneğinde dokuz mod, mükerrer talepler, on yasak kayıt değişikliği, yetki sapması ve atomik geri alma geçti. Üretim şemasının sütun ve kısıtları salt okunur kontrol edildi. Yedekten tam geri yükleme, gerçek hesaplar, Play kodu ve gerçek Render kapasitesi doğrulanmadı.
