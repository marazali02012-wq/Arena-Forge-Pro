# V317 B01 | 7 enerjili Taş Devi ve ön koridor çizim sırası

- Dal: recovery/v317-full-audit. Önceki commit: df74b3afd0dded77afab368b7461e63d58bff325.
- Kök neden: Canvas atlası önce basılıyor, arkadaki WebGL gövdesi toplu birleştirme yüzünden üzerine geliyordu. B01 düzeltmesi arşivde vardı ama B04–B06 ile üretilen güncel adayda af316DepthCuts bulunmuyordu.
- Arşivdeki apply-depth-v2.py yalnız giriş hash'i güncellenerek B06 adayına uygulandı. Örtüşen arka WebGL katmanı, öndeki Canvas atlasından önce birleştiriliyor. Dev boyu, HP, menzil, çarpışma ve yürüyüş değerleri değiştirilmedi.
- Giriş SHA256: fcc98a7e5134d8525cf8a0696497c68dc5b2eb91b48cc797ed9a2328b39c708a. Çıkış: 079f61e819dc092b8c477b8905e3f77a7a8d575f1d398502a57fc284d42eedd8.
- Dört Chromium çalışması: önce/sonra 740×360 dost dev ve 800×360 rakip dev; Canvas/WebGL ve ön/arka. Ön WebGL/Canvas örtüşmesinde yanlış sıra önce 11 ve 7 karede vardı, düzeltme bu karelerde sırayı tersine çevirdi. Diğer 6 karşılaştırmada sıralama aynı; HP, dünya konumu, koridor ve çizim boyu eşleşti. Gerçek sahne çizimi, kontrollü yerleşim, SwiftShader; doğal maç ve fiziksel telefon testi değil.
- Araçlar: bir üst dizindeki test-depth-v2.cjs, test-depth-mirror.cjs ve verify-layers.py. SONUC.json ve DEV-KATMAN-KONTROL.webp kanıt. Görselde öndeki minyonun üstünden geçilmesi giderildi; arkadaki minyonun doğal örtülmesi korunuyor.
- Geri dönüş: giriş hash'li B06 adayına dön. Tam saklı arka minyonun okunurluğu, diğer dev kartları, fiziksel FPS ve bağımsız darbe/ayak kayması işleri açık. Canlı, Play ve ana dal değişmedi.
