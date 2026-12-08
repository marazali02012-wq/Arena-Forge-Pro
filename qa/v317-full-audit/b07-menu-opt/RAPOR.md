# V317 B07 | Savaşta gereksiz menü taramasını beklet

- Dal: recovery/v317-full-audit. Önceki baş 66684ae407e93ccf7bdfcc5a8d43e7ba49af89a8. Kaynak SHA256 0dde31cb378ed2854b4117b7c0f2b1490bbdc8c30cfd96a86f2b07e25b8d2bce; aday f40a88522aaf61d7d2bf76bfecb7f52e3b3c297ac94b69c9ce43ec0cc76556a6.
- Kök neden: afp-v37843-reference-art-runtime tüm DOM eklemelerinde, maçta bile menü görsellerini tarıyordu. İş yalnız savaş sürerken bekletildi; menü geri döndüğünde yenileme yeniden çalışır. Varlıklar, çözünürlük, HUD, denge ve maç çizici değişmedi.
- Bir geri döndürülebilir kaynak değişikliği; Node sözdizimi ve sıra/yarış testi 5/5. Gerçek yerel Chromium Yankı menü → maçta 740 px önce 71, sonra 0 tarama (iki koşu da 5 kart sürükleme, 11 tepe birim). 800 px aday 0 tarama, gerçek duraklat/çık/onay işleminden sonra ana menüde yenileme gözlendi.
- 740 px denemede 50 ms üstü çizim aralığı 10'dan 5'e indi. Tek A/B ve birebir aynı olay dizisi olmadığından FPS iyileşmesi garantisi değil. 800 px adayda 80.6 ms tepe aralık kaldı; takılmaların tamamı giderilmedi. Fiziksel Realme, RAM ve uzun maç ölçümleri açık.
- B07-MENU-KONTROL.webp: gerçek oyundan aynı sahne/HUD ve geri dönüş ekranı; farklı maç anları, piksel eşitliği iddiası yok. Canlı, Play ve ana dal değişmedi.
