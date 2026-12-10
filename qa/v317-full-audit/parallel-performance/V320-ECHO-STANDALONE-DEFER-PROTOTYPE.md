# V320 — Tek dosyalık Yankı varlık erteleme prototipi (HOLD)
**Karar:** Varlığın ilk kullanılan ekrana taşınması mümkün göründü; güvenilir boot hızlanması yok. Bu bir QA prototipidir, oyun adayına veya Android paketine girmedi.

Stok SHA `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. İzleme yaması hariç prototip SHA `017d97df7c61ac5c2b543da3b4ed0b9374196b3d8ab66d2cf1b2c6b412ad2239`. `#af203-art-preload` başlangıçta `Image` üreten tek açık Yankı haritası sahibi. Aynı inline WebP dosyası (347.118 B, SHA `339028cb03ce850d8cf59fdc1330edfca975f180af2537391ed5a4be493826dd`) korunup ilk istek Yankı giriş ekranı açılırken oluşturuldu; doğrudan renderer kullanımında talep güvenlik ağı var. Yeni dosya/ağ isteği, aşama davranışı veya varlık boyutu yok. HTML tek dosyalık kalır; URL literal tam olarak korunur. Yerel loopback QA koşusu, gerçek Android paketi ya da `file://` sonucu değildir.

| Boyut | Stok / aday boot ready | Stok / aday giriş ekranı→ilk dokulu saha | Dokusuz ön kare (stok / aday) |
| --- | --- | --- | --- |
| 740×360 | 4788 / 4542 ms | 284,9 / 192,3 ms | 0 / 0 |
| 800×360 | 4211 / 4742 ms | 268,3 / 244,5 ms | 0 / 0 |

4/4 ayrı Chromium sürecinde gerçek Yankı Başla dokunuşu ve doğal ilk düşman; sayfa hatası yok. Stok Image boot'ta gerçek 1536 px genişlikle var; aday boot'ta Image nesnesi yok. Başlangıç varlığı her koşuda aynı SHA ile çizildi. Gerçek Canvas sahaları dört karede görsel olarak kontrol edildi. HUD ve düşman hariç sabit merkez alanında piksel eşitliği 740'ta %99,98; 800'de %99,97. Tam savaş karesi piksel eşitliği iddia edilmez; kart sırası/zaman göstergesi farklı olabilir.

Önemli kaynak riski: stok `drawBackground` Yankı dalında, `af203DrawField` tamamlanmamış görüntüde düz arka plan çizse bile ArtReady ve FrameReady alanlarını koşulsuz true yapıyor. O yüzden test başarıyı hazır bayraklarından değil gerçekten tamamlanan dokulu saha çiziminden aldı. Hızlı/doğrudan motor girişi ve eski WebView yavaş decode doğrulanmadan uygulama. Burada loader davranışı değiştirilmedi.

[Büyük boot trace](V320-BOOT-TRACE-ATTRIBUTION.md) ile uyumlu statik sahiplik: inline art metninin 35.267.848 B'si `afp_motor.js`, 17.128.384 B'si `af_new_minions.js`, 5.498.736 B'si `afp_veri1.js` bloklarında. Tek Yankı ertelemesi parser'ın gördüğü 462.824 Base64 karakterini kaldırmıyor. Sonraki yüksek getirili iş: bu büyük grupların giriş/panel/savaş tüketicilerini çıkar, kritik olmayan veriyi kalite kaybı olmadan ancak offline/tek dosya uyumlu adayda dene. Bu kanıt genel V320 optimizasyonu veya yayın onayı değildir.

[Koşucu](probe-v320-echo-defer-art.py) · [Ham ölçüm ve kare SHA kayıtları](v320-echo-defer-prototype-results.json) · [Özel Drive QA ZIP](https://drive.google.com/file/d/1vZigI4iJ0boGTceVDTz7aMPYoPNqhlkc/view), 2.157.333 B, SHA256 `8681b16d697243cc5008182ea2df7bfa782179ac2c477738474c879a65d5b5a9` (CRC ve owner-only Drive checksum doğrulandı).
