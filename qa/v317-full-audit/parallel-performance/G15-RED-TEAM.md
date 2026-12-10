# G15 RED TEAM: değişen çizim sırası
İlk sırayla-döndürme QA adayı `f95eecd4…` **reddedildi**. 24 görünür anahtar her kare aynı kaldığı halde çizim sırası kaydırıldığında 2/4/8/20 kaydırmada sırasıyla yalnız 16/12/8/4 anahtara mesh çizimi geldi. İkinci, kimlikle sıralanan taslak `93be5979…` de 50 ms + 8 ms bake maliyetinde 21/24 kaldı: az sayıda hiç işlenmemiş anahtar varken daha eski anahtarlar listeyi doldurup tekrar öncelik alıyordu.

Son ayrı test adayı `1158c34158d6d7a89bada08845776cf3cd8080fcfd3211528eb9e13f9ce2c9b8`: bir önceki karede çizilen kimlikler, önce hiç işlenmemişler, sonra en uzun süredir işlenmemiş olanlar. Eski 4 bake tavanı, cache yenileme eşiği, render geometrisi ve 7 ms bütçe kuralı aynı. Dönüş bayt testinden geçti.

Gerçek kaynak fonksiyonu, sahte saat/raster 12 senaryo ×30 kare. 24/24 her senaryoda; 9 çizim sırası kaydırması dahil. 50 ms / 8 ms vakasında tek bake sınırı aynı. Test fiziksel değildir; seçim, çizim sırasındaki farklılıkların hepsini veya her kare değişen görünür seti garanti etmez. Güçlü anahtarlar en fazla iki karelik seçim/görünür setlerinde tutulur; daha büyük cache ve sıralama CPU/RAM maliyetini gerçek savaşta ölçmek gerekir. **Yayın/birleştirme bekliyor.** Ayrı `RENDERER-V320.md` ölçümleri yalnız mevcut stok V320.

Yeniden üretim: `python patch-cpu-skin-keys.py v320.html v320-fair-keys.html`, `node skin-keys.test.mjs v320-fair-keys.html fixed`. `stock` ve `ordinal` sırasıyla önceki kesin kaynak ve ilk QA deneyinin belgelediğimiz RED davranışını doğrular.
