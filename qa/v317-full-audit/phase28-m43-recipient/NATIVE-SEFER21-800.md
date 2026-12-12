# M43 — Işık Şifacısı / Sefer 21 / 800×360

Durum: **stok sürümde aynı takım için yanlış efekt konumu doğrulandı; aday onayı bekliyor.** Bu commit yalnızca QA kaydıdır.

- Stok HTML SHA-256: `bb5644046840fb34c8e6b80e56da323f2a600efae54ccd616020b8229d93eef9`.
- Gözlem aracı eklenmiş HTML SHA-256: `43a70ddfd855708745f50b04ce317272de8faaccdf7a4ac1dc27966cbc181ae5`. Yalnız gözlem aracı çıkarılınca stok SHA-256 geri alındı.
- Çevrimdışı, yeni yerel misafir, yazılmış Sefer 21 destesi; savaşta yapay can/konum/kadro verilmedi. Arayüzde 18 oyuncu sürüklemesi, 10 BOT hamlesi, 69,063 sn doğal zafer; JS, çizim ve savaş döngüsü hatası yok.
- 56,980 sn / koridor 2: UID 22 kendi canını 51'den 68,46'ya çıkardı. FX kare 4 yanlışlıkla aynı takımdaki UID 16'nın konumuna çizildi. Gerçek x/y: 637,005 / 205,186; alıcının x/y: 638,483 / 201,987; yaklaşık 3,52 CSS piksel fark.
- Kontrol: 43,330 sn / koridor 0, rakip UID 26 can 52 → 70,54; efekt doğru konumda.
- Rakip birimin yanlış bağlandığı doğal vaka görülmedi. Düzeltme adayı bu koşuda çalıştırılmadı; gerçek maç karşılaştırması, başka boyutlar/koridorlar ve Android açık. Birleştirme yapılmadı.
- Özel kanıt arşivi: 577.962 bayt, CRC 8/8, SHA-256 `816402b67d1d13f09db99d1e72a37c9d01f340cfa77695666bf82dec3687d601`. Depoda özel görseller veya oyun kaynakları yok.
