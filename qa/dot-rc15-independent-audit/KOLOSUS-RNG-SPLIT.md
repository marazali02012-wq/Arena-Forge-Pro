# RC1.5 Kolosus tarayıcı ↔ VM · RNG ayrımı bağımsız kabul

2026-12-13: Duet `678dc0d5`, RNG init Git blob `3e702c2d6acb7e5fbe982a2a1ff63de59d135e9f`, exact referee 35ebb6a9, four pack 88a04e19. Gerçek Chromium ve üretim şekilli VM; iki tarafta adayın gerçek `refereeInit`, ek RNG sargısı yok. Seed 4321, aynı adaydan Chromium'un kabul ettiği 30 olağan hamle donduruldu; tape SHA `4ce4f89c782639f2be16c0e2ad7f532c45871159db0f7190c8a1d1b9795ef19b`.

- Her iki tarafta aynı 30/30 hamle (8/8/7/7). 391 örnek boyunca gözlenen portal HP, canlı birim ve hedefler, boss HP/maxHP/sahip/skor, hakem istatistiği ve elde/ekonomide fark yok. Aynı A kararı 390. adım ≈39 sn; en çok 14 birim, 317 hedefleme adımı, minimum boss HP 2,8.
- Bu **tek sabit aday senaryosunda mekanik GREEN**. Tam snapshot hash'i eşit değil (ilk katı fark kontrol adımı 0 işaretli sıfır); doğrudan savaş RNG telemetrisi yok. Önceki RED 40/30 farklı eski kuralın yasal tapesiydi; iki sürümün hamle sayıları birebir A/B düzeltme ölçüsü değildir.
- İkinci bağımsız tohum, diğer modlar, gerçek yerel WebSocket/PG kurtarma ve Render kapasitesi ayrı. Canlı, yayın, APK veya telefona onay yok. Oyun kaynağı değiştirilmedi; özel girdiler depoda yok.
