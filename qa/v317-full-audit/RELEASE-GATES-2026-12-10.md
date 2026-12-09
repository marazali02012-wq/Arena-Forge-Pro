# V317 — 10 Aralık gerçek yayın kapıları

Bu kayıt bir yayın onayı değildir. Kesin şartname, 10 saniye eşleşme ve mevcut rakip sunumu korunur.

## Doğrulanmış adaylar (birbirine karıştırılmaz)
- İstemci: exact kaynak 8ab9a46be3ffccbc6dfd37722615e394261fc040514dbc74e58a2369b30ae7bd; giriş gövdesi zaman aşımı onarım adayı 17d59af408a1982f982f7ea31e32511f4cf7d5eb983779e14ceb86f834877d68. [CI 48416936490](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48416936490) 6/6 kontrollü kaynak testi, gerçek Google hesabı veya Android kabulü değil.
- Özel çevrim içi sunucu kurtarma dalı: kod + mevcut regresyon [CI 48416363960](https://github.com/marazali02012-wq/arena-forge-online-server/actions/runs/48416363960) geçti; canlı dağıtım yok.
- Aynı maç kimliğinde ayrı oyuncu çiftlerinin eşzamanlı kupa yazımı, aynı çiftin retry ve çelişkili beraberlik: [PostgreSQL 17 CI 48417518476](https://github.com/marazali02012-wq/arena-forge-online-server/actions/runs/48417518476) başarılı. Gerçek canlı fonksiyonun salt okunur tanımıyla izole veritabanında önce/sonra. Canlı SQL değiştirilmedi. Gerekli güvenli dağıtım ve canlı test açık.
- Hesap silme: canlı RPC var, anon execute=false, authenticated=true, auth.uid ve SIL doğrulaması var. Dört sayımda mevcut sahipsiz kayıt 0; bu gerçek silme testi değildir. Şikâyet target_user, maç JSON kimlikleri ve veri saklama kapsamı açık. Gerçek hesap silinmedi.
- Ork/Bronz prototip 24 koşu: [rapor](orc-ual-retarget/UC-KORIDOR-VURUS.md). Görsel kabul RED/açık; üretim varlığı değil.

## Sıradaki iş sırası
1. Son istemci + gerçek sunucu adayının birlikte doğal maç/bağlantı/ödül testleri; gerçek Kolosus 2v2 halen ayrı entegrasyon engeli.
2. Son adayda hesap ve kayıt, dokuz mod, ekonomi; gerçek Google ve cihaz yükseltme.
3. Fiziksel düşük cihaz kararlılığı; minyon görselleri en sonda.
4. Tek adaydan APK/AAB, Console sürüm kodu ve kullanıcı onayı. Üretim erişimi var, yayın yok.

Kısıtlar: canlı veritabanı/sunucu/Play değişmez, reklam ve mağaza kapalı. Kontrol/QA başarısı tek başına yayın kabulü değildir.
