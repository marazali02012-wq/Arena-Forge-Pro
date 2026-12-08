# V317 B07 | 800 pikselde altı maç çıkışından sonra bellek

- Dal: recovery/v317-full-audit; önceki baş 93efb620009c6f3d799ed96705d4cf7b8a193697. Aday SHA256 f40a88522aaf61d7d2bf76bfecb7f52e3b3c297ac94b69c9ce43ec0cc76556a6.
- 800×360 masaüstü Chromium, tek sekme, gerçek ana menü → Yankı İstilası → kart oynama → gerçek maç çıkışı. 25 örnek, yaklaşık 114 sn toplam aktif savaş. Yerel ağ; canlıya dokunulmadı. Çöp toplama yalnız karşılaştırılan menü duraklarında.
- Menüde JS belleği (MiB), ilk ısınma 60.59→63.75; sonraki maçlar 63.72, 63.96, 63.98, 64.10, 64.09. 2→6 farkı +0.37 MiB; ArrayBuffer vb arka bellek farkı +0.42 MiB.
- İşleyici RSS (MiB), ısınma 505.44→599.77; sonraki maçlar 617.55, 624.39, 641.93, 654.67, 666.31. 2→6 farkı +48.76 MiB; aynı aralıkta DOM düğümü +6 ve dinleyici +12. Sürekli ek işlem RAM'i doğrulandı; önbelleğin mi yoksa yerel sızıntının mı sebep olduğu bu ölçümden çıkmaz. Bu Android RAM ölçümü değildir.
- 6/6 maç açılıp menüye dönüldü, 0 tarayıcı hata olayı. Oyun kodu değiştirilmedi. B07-ALTI-MAC.webp gerçek birinci maç ve altıncı dönüş; extended-result.json sonuç. Sırada işleyici ve grafik bellek kategorilerini yerel Chromium dökümleriyle ayrıştırma. Gerçek Realme ve Google Play kapıları açık.
