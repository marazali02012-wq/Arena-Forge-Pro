# Astra P0 · 12 Aralık 2026

Son çalışan kod dc88c13, dal astra/phase28-p0. Faz 28 kaynak 6337026, Dot çevrim içi fdf7d81 ve dokuz mod 13e8ad6. Sol c1c2a6e ile ortak QA 7f14d3e incelendi. Yalnız şampiyon işçisi ve hak/teslim SQL dosyaları ortak QA adayından alındı. Atlas budamaları alınmadı.

Özel dokuz yama HTML SHA-256 79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73. Üç özel ZIP içindeki phase28-part dosyaları sırayla birleştirildi. Depo kökünden `node sunucu/build-p0.cjs nine.html p0.html` ile 87.522.434 bayt, SHA-256 345b71040e8859850ba5beacf18626a6066fb2fdb05974b0d9683eb3571b9393. Git içindeki eski Android HTML'si bu sürüm değildir.

- P0-01. Dört ayrı Chromium bağlamı, yerel WebSocket, ayrı tarayıcı hakemi, deneme hesapları ve ortak başlangıç destesi. Programlı kart girdisi dört koltukta kabul edildi. Koltuk 3 yeniden bağlandı. Boss, hedef, hasar, can ve takım puanları denetlendi. 180,1 oyun saniyesinde dört istemci aynı A zaferini aldı. Sayfa hatası yok. SQLite tek makbuz ve yeniden başlatma testi geçti. Ayrı kuyruk yönlendiricisi dört soketle sınandı. Aktif sunucunun kimlik doğrulama ve normal lobi bağlantısı, gerçek hesap desteleri, bağımsız kahraman yetenekleri ve fiziksel ağ testi açık. Yerel test 1v1 kupası vermez.
- P0-02. PostgreSQL'de aynı maça 20 istekten bir uygulama. 16 cüzdan isteğinde tek makbuz. Hak kaydı, onay, bakiye, sürüm ve teslim işçisi birlikte geçti. Testte doğrulanmış sonuç tablosu örnek veridir. Canlı hakem ve servis bağlantısı doğrulanmadı. Cüzdan yalnız sunucunun onayladığı kredi tutarını işler. Canlı ödül politikası ve şema doğrulaması açık. Ortak QA turnuva tabloları önkoşuldur. İki kişilik turnuva, dört kişilik takım ödülü sayılmaz.
- P0-03. Geç Web/Android PKCE cevabı, hesap değişimi, eşit seviyede eski kayıt ve ödeme sonrası eski yazma testleri geçti. Gerçek Google girişi ve Supabase kabulü açık. cloud.sql doğrudan yazmayı kapattığı için eski istemcilerle uyum denetimi ve sürüm geçişi olmadan uygulanmamalı. Sürüm bilgisi olmayan cihazdaki yerel ilerlemeyi yedeklemeden geri yükleme yapma.
- P0-04. Birleşik adayda eksik 800×360 Gökyüzü, Kule ve Gizli Bölge sonuçları iki açılışta korundu. Diğer modların önceki kanıtı dokuz yama tabanına ait. Tüm modlar için aynı sürümde cihaz onayı yok.
- P0-05. Gradle kaynak ayarları com.arenaforgepro.game, min 24, hedef ve derleme 36, versionCode 309. Play'deki son kod, imza, AAB, bundletool ve cihaz doğrulanmadı. Canlıya çıkılmadı.

## Testler

Node 24, ws, pg, Playwright ve Chromium kullanıldı. PostgreSQL testi yalnız boş, geçici kümede çalıştırılır. Bağlantı ayarlarını PGHOST, PGPORT ve PGDATABASE ile ver.

```sh
cd sunucu
AFP_HTML=/private/nine.html node --test google.test.cjs patch-cloud.test.cjs
node --test kolosus/{queue,session,receipt}.test.cjs champion/champion-payout-worker.test.cjs
AFP_DISPOSABLE_DB=yes node --test qa/postgres.cjs
AFP_HTML=/private/p0.html node kolosus/native.test.cjs
# 13e8ad6 nesnesi yerel Git geçmişinde bulunmalı.
python qa/run-mode.py sky /private/p0.html /private/sky800
```
