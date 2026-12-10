# V317 · M05–M07 · Toprak Yarıcı’nın yerden çıkış FBX pozları

Toprak Yarıcı’nın 640×400 mevcut arşiv atlasında FBX kaynaklı **30–39. kareler** duruyordu; toplu adayda yerden çıkış fazı `null` olduğu için hiç seçilmiyordu. Yalnız başarıyla tamamlanan tünelin mevcut toparlanma aşamasına geri bağlandı. Kesilen, gömülü, ölü ve hayalet birim bu kareleri almaz. Atlas yeniden çizilmedi, baytları aynı (arşiv SHA256 `1e09fad0195941adea3e7b13408795c4f32725452b06d7eaf9655e0344aa11bc`). M03 özel yay pozu ve M01 önceki çalışmaları tabanda korunuyor.

- Taban SHA256 `7dab89d32344c5fd25ce786825126e145da5fbbd4ad4f1dab20b0f1a79ac161a`; aday `71e7ef104759e3c749576f60c3b3c0d0675f4dffa090b456370d126bb97f6b3b`. Ters yama bayt eşit.
- Yerel Chromium 740×360 ve 800×360, iki takım ve üç koridor: 60 eşli senaryo, **4.440 adımda** can, konum, faz, tünel durumları, isabet ve portal kayıtları aynı.
- 12 gerçek M07 çıkışı: RED 0 yeni kare; GREEN her vakada 26 gömülü adımda sıfır atlas çizimi, iki tarafta 24 gerçek hasar ve yalnız temas sonrası 12 çizim (10 farklı kaynak karesi). 12 normal vuruş aynı, hazırlıkta kesilen 12 vakada hasar ve çıkış yok.
- M05 Alize Bıçaklı ve M06 Bulut Dalgıcı özel hareketleri 12'şer regresyon vakasında aynı (bu dizilimde sırasıyla 15 ve 22 hasar). İkisi için yeni FBX veya tam kabul iddiası yok.
- [Tarayıcı kareleri](KANIT.webp) gözle incelendi. İlk çıkışta gövde yerden yükseliyor; Taş Devi yakınında gövde kısmen örtülmeye devam ediyor. İlk aday çizim kapsamları farklı IIFE'de olduğundan Toprak Yarıcı testinde çizim hatası verdi: reddedildi, yalnız gereken görsel sorgu açıklaştırıldı ve son testte hata yok.
- M03 buz oku: mevcut 20 numaralı atlası gözle kontrol ettim, buz çarpma kümeleri içeriyor, uçuş oku değil. Normal ok çizicisi de ayrı bir buz sprite'ı değil. Yanlış görseli tekrar kullanmadım; uçuş açık.
- Bu çalışma ayrı V317 QA zincirinde. V319/V320 görsel adaylarına veya kullanıcı ZIP’ine birleştirilmedi. Kalabalık doğal savaş, WebGL, fiziksel cihaz ve canlı doğrulama ayrı.

Yeniden üretim: önce M01 ve M03 QA tabanını kur, `python apply-m07-emerge.py base.html candidate.html`. `CHROMIUM=... python verify.py base.html before` beklenen RED; aynı komut aday ve `after` ile GREEN. `python compare.py before after` eşleştirir. Geri dönüş: yalnız bu küçük yamayı atla. HTML, AAB ve yayına yeni teslim yok.
