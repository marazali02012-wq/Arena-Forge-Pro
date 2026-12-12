# P0 · Dokuz mod · exact 79f029f5

Referans HTML: `79f029f565ecaa8003cb22eedad205d3660765b777c1d5c57626faabf07ddd73`, 87.515.930 bayt, Git `6337026eb12f6d9a9464bce14c4f6d1e4b1bbc28`. İki önceki entegrasyon adayından farklı; eski test sonucu sayıya eklenmez. Doğal sonuç = mevcut giriş/hamle/sonuç motoru, HP/bitirme/ödül enjeksiyonu yok. Yerel misafir seviye/kapı önkoşulu fixture ise ayrı belirtilir.

| Mod | En küçük kabul | Açık ayrım |
| --- | --- | --- |
| Hikâye Seferi | 740 ve 800: bir kartla aktif doğal kayıp, aynı aşama tekrar, gerçek zafer; ekran=cüzdan/TP/XP, kayıt iki açılışta aynı | 740 sandık kimlikleri; 800 önceki sürücü sandık kimliği toplamaz |
| Yankı İstilası | Doğal ilk dalga, düğmeyle 2/4, 740/800 örtü, tam mod için tüm dalgalar ve sonuç | İlk dalga/2. dalgaya geçiş tam maç değil |
| Gökyüzü Adaları | Gerçek ada girişi, bir doğal sonuç, ilerleme ve tek ödül, yeniden açılış | Sky 740/800 ayrı |
| Doruk Kulesi | Normal mod sayfası ve başlat düğmesi, doğal kat sonu, kat ve bakiye saklanır | İç başlatıcı bypass kullanılmaz |
| Karanlık Geçit | Kilitli önce geçmez; misafir önkoşul fixture, gerçek Aç ve Başla/bot seçimi, doğal sonuç | Yerel PvE, gerçek online değil |
| Gizli Bölge | Mevcut ekranda kilitli önce geçmez, geçmiş kazanım fixture; gerçek Aç ve Başla, doğal sonuç / Gölge Yolu | Önceki ilerleme fixture; üç mod ziyareti ayrıca gerekiyor |
| Kolosus Uyanışı | Mod sayfasında normal tek oyuncu başlat; boss görülsün, doğal bitiş, ayrı kademe ve Titan defteri | Tek oyuncu 2v2 sayılmaz |
| Kupa Savaşı | Ajan5: iki ayrı tarayıcı yerel WSS, doğal maç, tekrar bağlantı, aynı oda/koltuk ve hak edilmiş tek sonuç | Gerçek sunucu veya fiziksel cihaz değil |
| Sancak Hâkimiyeti | Ajan5: yerel iki istemci veya ayrı bot fallback; puanlı, doğal bayrak sonucu ve kayıt | Başlangıç/fallback tek başına tam maç değil |

**Ek 2v2:** Git 964715b dört ayrı Chromium ve kontrollü SQLite/HP senaryosunu eski `591a4bb8…` girdisinde sınadı. Exact dokuzda veya canlı dört insanla kabul sayılmaz. İki koltuklu yerel WSS harness 2v2 kanıtı değil. Statik exact dokuz sadece `startModeQueue('colossus','duel')` ortak uç tanımını sunar; dört koltuk yetkinliği doğrulanmadı.
