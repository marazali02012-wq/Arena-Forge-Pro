# V317 · Hazır V310 paketinin son dokuz kartı, tek aktarım

Kaynak: `228d032538938460a4bc9d321f2f8081afe55c32:qa/v310/`. Arşivdeki dokuz özgün efekt çizicisi ve FBX örnek tabloları bir dönüştürücüyle tek HTML adayına alındı. Yeni model veya GIF üretilmedi; iptal edilen M1 GIF/2.5D denemesi geri gelmedi. Eski savaş motoru, bağımlılıklar ve etiket/başlık değişiklikleri alınmadı.

- M49: şimşek çekirdeği ve temasla doğrulanan zincir; M50: ayaz dalgası ve gerçek tempo/yavaşlatma; M51: fener ve gerçekten gerçekleşen can artışı.
- M52: portal tamiri veya dost kalkanı; M53: buz ipi ve gerçekten bağlanan hedef; M54: gerçek fırlatma/çekişte kukla ipi.
- M55: çalışan saat alanı, sersemleme veya yavaşlatma; M58: gerçekleşen ısırık/yutma; M59: kanca ve gerçekleşen isabet/emiş.

M51 sıraya alınmış iyileştirmede görsel, mevcut kuyruğun gerçek dönüş değerine bağlandı. M49–M55, M58–M59 özel yetenek efektleri, tam gövde animasyonu değildir. İlk 50 kartın önceki aktarımına dokunulmadı. Arşivin 59 kartı en az bir hazır hareket/ekipman/efektle temsil ediliyor; 59 tam FBX iskeleti, Play sürümü veya 59 kartın her animasyonunun tamamlanması anlamına gelmez.

Yeniden üretim: `python apply.py ARSIV_KOKU ONCEKI_ADAY.html ADAY.html`; `ARSIV_KOKU` arşiv commit'indeki `qa/v310` dizinidir. `CHROMIUM=... EXPECT_FX=0 python verify.py ONCEKI_ADAY.html before`; `CHROMIUM=... python verify.py ADAY.html after`; `python compare.py before/checks.json after/checks.json`; `python gallery.py before after GORSEL.webp`. Testteki motor adımı kontrolü yalnız yerel Chromium ve sabit yerleşimlerdir; doğal çevrim içi maç, fiziksel cihaz veya FPS onayı değil. [Karşılaştırma](SONUC.json), [görsel](GORSEL.webp). Geri dönüş: `6339f1af97f3014286e9439fe1a676c17cc54fe7` tabanını koru, bu yamayı uygulama. Ana dal, canlı ve Google Play değiştirilmedi.

Doğrulanan aday HTML: `062050b4000508e7c4c70ec2810befee77bd2f858d78136fafa43d203092700a`. 18 eşli karşılaşmada 2160 adım, iki boyutta 9/9 efekt.
