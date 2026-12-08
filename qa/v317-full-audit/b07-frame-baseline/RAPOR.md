# V317 B07 | Açılış ve 20 saniye savaş çerçeve süreleri

- Dal: recovery/v317-full-audit; önceki baş 0bfd568aabc6615baaba0c368ddce3731769c4af. Aday: 0dde31cb378ed2854b4117b7c0f2b1490bbdc8c30cfd96a86f2b07e25b8d2bce.
- İki yeni masaüstü Chromium bağlamı, gerçek menüden Yankı İstilası, ağ kapalı, doğal zaman; kartlar elle kullanılan sürükleme yolundan oynandı. Satır içi işaret yalnız testte çizim başlangıcını kaydetti. Fiziksel Android FPS/RAM veya canlı ölçüm değil.
- 740×360: sayfa load 4630 ms; Savaşa Başla → ilk saha görseli 156 ms. 20.1 sn boyunca saniyede 55.18 çizim çağrısı, p95 26.0 ms, en uzun 125.9 ms, 16 aralık 50 ms üstünde, 14 uzun görev, 16 tepe birim ve 5 kart sürükleme.
- 800×360: sayfa load 3722 ms; saha görseli 188.3 ms. 20 sn boyunca 57.43 çizim çağrısı/sn, p95 23.0 ms, en uzun 83.3 ms, 11 aralık 50 ms üstünde, 10 uzun görev, 13 tepe birim ve 4 kart sürükleme.
- Saha açılışı ile maç ortasındaki takılma ayrıldı. Yük ve örnek sayıları farklı; genişlikler arasında hız artışı sonucu çıkarılmaz. Takılma doğrulandı; işlev kökü bu sayaçlarla doğrulanmadı. Bu kayıt oyun kodu değiştirmez. Canlı, Play ve ana dal değişmedi.
- Sırada aynı akışın ayrı CPU profili: uzun işlerin zamanında JS/çizim kodunu tanımla; düşük kaliteye düşmeden ufak hedefli değişikliği eş yükte önce/sonra doğrula. Fiziksel Realme C55, RAM ve uzun maçlar açık.
