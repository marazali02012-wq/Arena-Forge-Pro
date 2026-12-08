# V317 B07 | Aynı minyon portresini yeniden atama

- Dal: recovery/v317-full-audit; önceki baş a0a4c5500c104da25d129ede23b312b09a869464. Kaynak f40a88522aaf61d7d2bf76bfecb7f52e3b3c297ac94b69c9ce43ec0cc76556a6; aday 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc.
- Kök neden: renderAllHeroStats her yenilemede mevcut HTMLImageElement'e aynı görsel adresini atıyordu. Yeni kaynak farklıysa veya portre ilk oluşturuluyorsa atama sürüyor. Tek, geri döndürülebilir kaynak değişikliği; varlık, çözünürlük, klasman ve oyun dengesi aynı.
- 800×360 gerçek Yankı menü → iki kısa maç → menü testinde bu satırdan 118+118→0 gereksiz atama, iki tarafta 0 tarayıcı hatası. Tarayıcının her atamayı ayrı çözümlediği veya 21 MiB raster artışının tamamının bundan geldiği iddia edilmez. Dört koşullu birim kontrolü ve Node sözdizimi geçti.
- 740×360 ve 800×360 gerçek Minyonlar ekranı: 66 kayıt içinde 59 portre, önce/sonra aynı sıra/adres SHA256, ekran görüntüsü PORTRE-KONTROL.webp. Görsel denetimde aynı kart ve Kılıçlı Asker detay paneli.
- RED: ilk görsel denetim komutu toplam kayıt sayısını 59 kabul ediyordu; gerçek listede 66 kayıt, 59 portre var. Son ölçüm iki sayıyı ayrı doğrular. İlk iz koşusunda başlangıç betiğindeki eksik ayırıcı düzeltildi. RED logları saklanıyor.
- RAM/FPS yararı ayrı tekrar ve gerçek Android ölçümü gerektirir. Canlı, Play veya ana dal değiştirilmedi. Bu ölçüm yayın kabulü değildir.
