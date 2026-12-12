# RC1.3 — 3.60.325 sunucu ve PostgreSQL geçiş planı

**Beklemede.** Bu plan uygulanmadı. Canlı değişiklik için sistem sahibinin ayrı onayı gerekir. Eski RC1-OPS.md içindeki 322 komutları bu sürümde kullanılmaz.

## 1. Sürümü sabitle ve izole ortamda prova et

- Yayın sorumlusu oyun kaynağını `0994046d329baa2f7fc1700b9155242adbe82290`, çevrim içi servis tabanını `6be25e5bbb3471ef68896626e134787d7fda77de` olarak sabitler. [Manifest](../../yayin/rc1/RC1-MANIFEST.json) ve [325 kaydı](../qa/rc12/rc13-account-candidate.json) ile istemci ve hakemin tam SHA-256 değerlerini karşılaştırır. İstemci `f1fa8c40`, hakem `05426619` ile başlar.
- Sunucu sorumlusu sabit kaynaklardan prepare.sh ile çevrimdışı özel paket hazırlar. SHA256SUMS, game-commit ve hedef servis yapılandırmasını doğrular. Mevcut canlı servis imajını, sürümünü ve yapılandırmasını ayrıca saklar. previous.tar yalnızca kaynak tabanıdır.
- Veritabanı sorumlusu güncel şemanın anonimleştirilmiş bir kopyasında geri yükleme provası yapar. check.sql DDL çalıştırır ve kilit alır, sonunda ROLLBACK yapar. Ardından yalnız prova kopyasında apply.sql çalıştırılır. Beklenmeyen mevcut nesne, yetki farkı veya kilit zaman aşımında durulur. Tekrarlı uygulama varsayılmaz.
- QA sorumlusu izole Google hesabıyla giriş, kayıt, oturumu kapatma ve aynı hesapla yeniden giriş kanıtını kaydeder. Mevcut kayda yazılmaz. Yeni kayıt için boş bir QA hesabında benzersiz işaret, ilerleme, bakiye ve revizyon karşılaştırılır. Mevcut hesabın yalnız okunması yeni kayıt kanıtı değildir. Kimlik, anahtar ve oturum kodları günlüklerde tutulmaz.
- **Geçişi durduran koşullar** arasında eksik Google doğrulaması, yedekten geri yükleme veya kapasite provasının başarısız olması ve eski istemcilerin doğrudan profil yazmaya devam etmesi vardır. WebSocket sürüm sınırı tek başına bulut yazma uyumluluğunu sağlamaz. 325 istemcisi erişilebilir olmalı ve eski istemciler güncellemeye yönlendirilmelidir.

## 2. Yalnız onaylı bakım penceresinde

1. Operasyon sorumlusu otomatik dağıtımı ve yeni eşleşmeleri durdurur. Odaların doğal biçimde tamamlanmasını, sonuç ve ödül kuyruklarının boşalmasını bekler. Çözülemeyen oda veya makbuz varsa geçişi erteler. Profil yazıcıları, ödül işçileri ve eski servis durdurulur.
2. Veritabanı sorumlusu geri yükleme noktasını, tutarlı veritabanı yedeğini, rol ve RLS tanımlarını saklar. Sunucu sorumlusu kalıcı SQLite diski ve WAL dosyalarını birlikte yedekler. Profil sayısı, revizyonlar, bakiyeler, kupalar, bekleyen haklar ve makbuzlar için güvenli karşılaştırma kaydı alınır.
3. Hedef proje kimliği ikinci kez doğrulanır. Hata anında duran ayrı bağlantılarda önce check.sql, yalnız başarılı geri alma sonrasında apply.sql bir kez çalıştırılır. migration.cjs sırasıyla kupa, bulut profil, Kolosus sonuç, ödül, mod defteri, kayıt yetkilendirme ve düello sonuç SQL dosyalarını tek işlemde uygular. Sosyal ve şampiyon şemaları kapsam dışıdır.
4. Profil sayısı, mevcut ilerleme, altın ve kupa değerleri başlangıç kaydıyla karşılaştırılır. Yeni revizyonlar 1 olmalı. Güvenilir aktarım olmadan server_managed açılmaz. Anonim ödül talebi ve doğrudan profil yazımı kapalı kalmalı. Yetki veya veri sapmasında trafik açılmaz.
5. Node 24 ve Chromium sandbox ile ayrıcalıksız, tek yazıcılı servisi özel ağda başlatın. AFP_LOCAL_QA kapalı olmalı. AFP_DUEL_HTML ve AFP_FOUR_HTML aynı doğrulanmış hakeme, AFP_FOUR_DB kalıcı diske bakmalı. AFP_FOUR_MAX prova kapasitesini aşmamalı. Supabase proje adresi ve anahtarları aynı hedefe ait olmalı. Gizli anahtar yalnız sunucuda tutulur.
6. /health yanıtında colossusCapacity.blocked sıfır olmalı. Ağ protokolü 1, buildId v3.60.26, istemci kodu 325 olmalı. Yetkili test hesabıyla kontrollü erişimden sonra trafik kademeli açılır. Her aşamada oturum hataları, kayıt çatışmaları, sonuç kuyruğu, çift ödeme ve disk durumu izlenir. Tek bir veri kaybı, mükerrer ödeme veya takılı oda geçişi durdurur.

## 3. Geri dönüş

- COMMIT öncesi hata durumunda işlemi geri alın, şema ve eski servis uyumunu doğrulayın. Bağlantı COMMIT sırasında kesilirse işlemin sonucunu katalogdan doğrulamadan tekrar çalıştırmayın.
- COMMIT sonrası yazma açılmadıysa yedeği ayrı hedefe geri yükleyin. Yetki ve kayıt karşılaştırmasından sonra onaylı eski servis imajına ve eşleşen hakem ile diske birlikte dönün.
- Yazma başladıysa erişimi tekrar kapatın. Yeni kayıtları ve makbuzları koruyun. Kurtarma kopyasında hesap revizyonu, maç kimliği ve ödül makbuzuna göre farkları uzlaştırın. Yeni yazmaları kaybettirecek geri yükleme, toplu yeniden ödeme veya journal silme yapmayın. Veri sahibi ve operasyon sorumlusu mutabakatı onaylamadan trafik açılmaz.
