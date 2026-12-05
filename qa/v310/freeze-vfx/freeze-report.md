# Sonsuz Ayaz · hacimli birim donması (V310 izole görsel aday)

**Kök neden.** Aktif `af332DrawFxExtra()`, `frozenUntil` açık her hedefin tüm gövdesine beyaz konturlu yarı saydam poligon boyuyordu. Bu, sadece kaynakta kalan yedek değildi: eski Chromium savaşında her geçerli hedefte çizildi. `_af264Ice` kalkanı, soğuk yavaşlatma ve boss parşömeninin 8 karelik atlası ayrı yollardır.

**Seçim.** Yalnız alfa/çizgiyle oynamak hacim sorununun kökünü çözmez. Çalışma zamanında 3D motor eklemek bu işaret için gereksiz yük ve bağımlılık getirir. Seçilen yöntem, açık/koyu kırılma yüzeyli özgün, transparan WebP buz tasarımı ve kontrollü ölçek hareketidir. Oyun karakteri 2D kalır. Kristaller 0,16 sn içinde yere basarak yükselir, son 0,18 sn yumuşar; çizim ancak gerçek donma sürüyorsa yapılır. Yeni ağ bağımlılığı/blur/parçacık yok, donan hedef başına bir texture çizimi. Varlık yüklenemezse eski görsel kalır. Raid'in mevcut atlası ve çizim yolu korunur.

**Yeniden üretim.** Önceki doğrulanmış zincirin `shared-ward.html` çıktısını kullan. Yama geri çıkarıldığında HTML baytları birebir aynı.
- Girdi SHA256: `41926fad6c64f0a6ef54f20f8c533fdee3d766c8820bf111b821651f5113e2bc`
- Aday SHA256: `0b38ca3b82f51253755e9fd3b213489e2320388ea37be38bcc6329f6f975612f`
- Buz görseli 7016 bayt, özgün üretim; SHA256 `b810348e9c628fe3c7326575bc797b562683d4e9a950cda7a4521bfb79298c69`
- `python patch-freeze.py shared-ward.html freeze.html`; Playwright ve Chromium sağlayıp `B=/path/to/headless_shell VIEW_W=740 node freeze-test.cjs <html> <output>` ile iki varyantı ve ayrıca `VIEW_W=800` ile ikisini çalıştır. `python compare-freeze.py <before> <after>`; `node freeze-fallback.cjs freeze.html`. `freeze-proof.py` 740 px ekranlardan pano üretir.

**Görsel denetim.** Gerçek motor kareleri: hazırlık/oturma, tek ve çok hedef, dost ve rakip ve üç koridor. Hacimli alt buz katmanı görünür, eski tam gövde beyaz çerçeve kalktı, ünite yüzünü örten kutu yok. Çok hedefte test kayıtları her donan ayak noktasının ayrı çizildiğini gösterir. Rakip atışındaki daha geniş altın/kırmızı hazırlık geometrisi gözlendi ama bu yamada değişmedi; büyü hazırlığı ve hasar geri bildirimi ayrı maddeler. `freeze-proof.webp`: gerçek eski/aday kare kesiti, sol/sağ. Tam pano SHA256 `e6b0328802def4346698c9073bff10317bb26bc267699ea3cf9da793e05aba61`.

**Test.** 740×360 ve 800×360: her ölçüde 4 eşli senaryo × 122 sabit adım, toplam 976 eşli adım. Lv1 tek hedef 2,5 sn; Lv4/Lv7 dört hedef 3,2 sn. Süre, sersemleme, hedefleme, konum, can ve iki portal izleri aynı; 40 taban hasar Lv1/4 için 60, Lv7 için 100; bekleme 24 sn. Başlangıç/bitiş dışında kristal yok. Her açılan hedef için eski tek poligon, adayda tek kristal çizimi. Yüklenmemiş/bozuk asset, raid ayrımı ve çizici alfa geri yükleme testi ayrı geçti. Eşleştirme sırasında rakip sıra yönü farklı olduğu için önce görsel sıra assertionı başarısız oldu; koordinata göre eşleştirme ile düzeltildi, üretim kodu/test sayacı oynanmadı.

**Sınır.** Bu, kontrollü yerel Chromium savaşıdır, tam online maç veya fiziksel Android değildir. Cihaz FPS/ısı, zayıf donanımda geniş kalabalık, raid oynanışı, ayrı kök göstergesi ve portal kalkanı açık. Yalnız görsel yama, üretim kaynağı/ana dal/Play/canlı değişmedi.
