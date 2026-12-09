# V317 · Android açılış hikâyesi ve çekim arızası

Actions 48254164972: 740×360 ve 800×360 kurulum ve girişten misafir dokunuşuyla yerel hikâye ekranına geçti. Artifact 16260916080 ve 16259668119 ZIP SHA256/CRC doğrulandı ve iki son ekran gözle incelendi. İkisi de kırmızı sonuç olarak korunuyor, çünkü henüz gerçek armağan düğmesine ve eğitime gelmeden çekim aracı kapandı.

Kök: uiautomator hikâye animasyonu sırasında dosya bırakmadığında, adb exec-out cat hata metni döndürdü ve bu sahte XML parse edilince script sonlandı. Test artık Android'deki dosyanın varlığını kontrol eder, ancak gerçekten parse edilebilen hierarchy'yi yayınlar, eksik/bozuk çekimi tekrar dener. 3/3 yok / başarısız metin / gerçek XML ve kabuk sözdizimi geçti. Oyun/APK kaynağı değiştirilmedi. Eğitime giriş ve fiziksel cihaz açık, AAB/Play yok.
