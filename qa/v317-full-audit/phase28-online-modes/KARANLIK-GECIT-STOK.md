# Faz 28 · Karanlık Geçit doğal tam maç ve kalıcı kayıt
Stok exact HTML SHA-256 `d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b`; ortak kaynak commit `0a96060e5b0e71154d6b59b8fd9bb3dffce12a8b`. Eski 740/800 tam maçlar `35afa5…`, `25614b…`, `e36c50…` ile farklı sürümler; bu exact kabulde sayılmadı. AGENTS, R1, Faz 28 README ve önceki kanıt kullanıldı.

- 740×360 Chromium/loopback. Kilitli gerçek düğme savaşı başlatmadı ve ödül/kayıt değiştirmedi. Ayrı test misafirine yalnız 400 kupa, Doruk Kulesi en iyi kat 5 ve 5 toplam zafer başlangıç verisi olarak verildi; bu şartlar normal oynayarak kazanılmış sayılmaz. Gerçek KİLİDİ AÇ ve GEÇİDE GİR düğmeleri kullanıldı. Kilit açma ödeme veya mod ilerlemesi vermedi. Oyun, yerel zor düelloyu kendi yolu ile başlattı; kart seviyesi, hasar, HP, enerji, sonuç ve ekonomi test tarafından değiştirilmedi.
- 55,63 saniyede doğal portal zaferi; 14 gerçek kart yerleşimi, hata yok. Rehber +32 kupa ve ×1,25 ödül diyor; sonuçta +32 kupa, +550 kredi, +2 Karanlık Mühür, +1 sandık ve +9 kart parçası göründü. Kayıtta kupa 400→432, kredi 250→800, +2 mühür, 0→1 geçit zaferi, bir makbuz. Gizli Bölge aşaması ilerlemedi. İki yeniden açılışta aynı kayıt. Rehber ve gerçek sonuç arasında yama gerektiren bir çelişki saptanmadı.
- Ayrı kaynak kontrollü test: her eksik önkoşulda kilit kapalı/yazım yok, eşiğe ulaşınca açık tıklaması gerekiyor, ikinci açma yazmıyor; zor düello, +32/-10/0 kupa, ×1,25 ödül ve yalnız zaferde geçit ilerlemesi. Kayıp/beraberlik doğal tam maç değil, bu turda yalnız kontrollü kaynak kapsamı.

Bu iş kolunda **4/9 doğal tam maç**: Sancak, Arena, Gökyüzü Adaları, Karanlık Geçit. 800×360 bu yeni koşuda, cihaz, gerçek çevrim içi, Play ve diğer modlar ayrı. Oyun/canlı/ortak kaynak değiştirilmedi; geri alma gerekmez.

Tekrar: `python verify_dark_source.py STOCK.html` ve `python verify_dark.py STOCK.html KANIT 740` (Playwright ve headless Chromium, sadece loopback). İlk yerel girişte geri seçicisi iki DOM düğmesine uydu; denetim seçicisi gerçek GERİ düğmesine daraltıldı. Oyun kodu değiştirilmedi.

Özel kanıt ZIP SHA-256 `1f469cf0275cfe51ce4fff55f319fa860a4d0ab080df0c574a3454c017210a83`; 1.408.455 bayt, CRC temiz ve yalnız sahip izinli Drive geri okuması eş. Ham kanıt Git dışındadır.
