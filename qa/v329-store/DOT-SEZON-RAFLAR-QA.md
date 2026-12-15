# V329 R4 — Sezon Bileti ve doğru raflar

Kullanıcı geri bildirimi: Sezon Bileti'ne basınca yalnız 5.000 kredi görünüyordu; önceki R3 taslak TL etiketini yanlışlıkla yalnız Gelişim sekmesinde gösteriyordu. Kullanıcı ayrı Gelişim sekmesinin kaldırılmasını da istedi.

- Kaynak R3 SHA-256 `2b8b3d5925c645e7a47655540fc81ded38392a23878df7b6ae4db411abb997d7`; R4 QA HTML SHA-256 `4456cd6539ec88785d30b8b02dfaed7b92dcc25580e20c1002e8b28b32db5d02`. Ters yama R3 ile byte-byte aynı.
- Sezon Bileti'nde SKU kataloğundan gelen 99,99 TL açıkça taslak, düğme kapalı; 5.000 oyun kredisi ayrı etiketli, mevcut işlev değişmedi. Yeni TL düğmesi satın alma işlemi bağlamıyor.
- Gelişim sekmesi çıkarıldı. Küçük / orta / büyük / efsanevi dört paket Öne Çıkan altında; Premium mağaza rafından çıkarıldı. Görünümler, Yadigârlar, Etkinlik sekmeleri doğal yoldan açılıyor.
- Önce R3 Chromium 740 doğrulanmış RED: gerçek Sezon Bileti ekranında kapalı TL düğmesi yok. R4 Chromium 740×360 ve 800×360 gerçek menü dokunuşları GREEN: doğru ürün, her kapalı taslak fiyat, dört raf, Premium tekrar yok, düğmeler örtüşmüyor, 0 sayfa hatası. Fiziksel Android ve gerçek ödeme testi yok. Satış bayrakları, ödül ve fiyat değerleri, V328 Alpha ve canlı değişmedi.
- Görsel referans: [Heroic UI mağaza ve bilet ekranı](https://dreamaze.artstation.com/projects/lVmZYe), [Clash Royale Pass ürün sayfası](https://store.supercell.com/clashroyale/product/pass-royale/2acabf79). Yalnız ürün-fiyat hiyerarşisi alındı; dış varlık kopyalanmadı. Özel kaynak ve ekranlar public depoya eklenmedi.
