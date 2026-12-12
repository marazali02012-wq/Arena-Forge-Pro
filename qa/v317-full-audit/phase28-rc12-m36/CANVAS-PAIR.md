# RC1.2 · M36 Alev Silahçısı: saldırı yönü

Taban `40c5bc0017bde06d0f73fe704282cc500dd4f326236685a88f81dd2e55e6888e`, izole aday `4543881850ff68212aad10f90068236b953becde210ddb9a47ff04148574c9c7`, +24 bayt. İlk hedef koninin arkasına geçtiğinde isabet anında yön yeniden kontrol edilmiyordu. Aday var olan yön toleransını kilitli hedefe de uygular; normal hedef seçimi ve değerleri korunur.

96 eşli kontrollü Chromium Canvas: 740×360/800×360, iki takım, üç koridor, sekiz durum. 12 arkaya yanlış hasar iptal; önde geçerli hedef olan 12 durumda mevcut kuralla ön gruba döndü; 72 kontrol aynı. 192 alev konisi kare örneği eski ve yeni sayım, yön, sınır ve piksel özeti eşit. Ön koni gerçek hasar olmasa da çizilmeye devam eder. RC temizleyicisi yanık izi çizimini zaten kapatıyor; bu çalışma onu açmadı, yalnız isabet/yanık kayıtları karşılaştırıldı. 0 sayfa hatası.

JSON SHA-256 `31ae783e1c7f67d4441928421217d0d13171162bda0daeee1790aa8d6ca0843e`. Kontrollü hedef geçişi/hasar adaptörü, gerçek efekt çizicisi. Test kaydıdır. Tam maç, cihaz, performans ve yayın onayı yok.
