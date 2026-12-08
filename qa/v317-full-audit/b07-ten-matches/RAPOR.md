# V317 B07 · 10 savaş oturumunda tekrarlanabilir RAM artışı

- Aday SHA256 12d636f784a7066e60343449644082c2339015c1b60e4d62a5ac3a33245656dc. Ağ dışarıya kapalı masaüstü Chromium. Aynı süreçte 800×360 gerçek menüden Yankı'ya 10 giriş, kart sürükleme ve onaylı menü çıkışı; ilk oturum 38 sn, diğer dokuzu yaklaşık 16 sn. Tam maç sonucu/ödül için değil, savaş kaynaklarının bırakılması için kontrollü çıkış testi. 740×360 ayrıca 40 sn savaş ve çıkış. İki çözünürlükte sayfa hatası 0.
- Çöp toplama sonrasında 800×360 2.→10. çıkış: renderer RSS 619.94→722.66 MiB (+102.72 MiB); JS heap 62.76→63.40 MiB (+0.64 MiB). Önceki altı maç artışı yeniden görüldü; bu ölçüm gerçek Android RAM veya FPS değildir.
- 2.→10. çıkışta DOM düğümü ve dinleyici sayısı RSS kadar artmadı. Önceki native iz raster önbelleğini öne çıkarmıştı; bu sonuç tek başına kesin kaynak, sızıntı türü veya çözüm kanıtı değildir.
- Gerçek ekran görüntüleri 740×360 ve 800×360: sol sütun savaş, sağ sütun menü. Düzen ve görüntü korundu. Ayrı Canvas/texture/bitmap/timer sayaç koşusu başlatıldı. Bu aşamada kalite, oyun kodu veya Play değişmedi.
