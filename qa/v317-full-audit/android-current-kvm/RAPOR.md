# V317 Android · KVM hızlandırmalı yeni açılış deneyi

Yazılım emülatöründe kurulu APK doğrulandı, ancak Android sistem uyarısı kaldı. Aynı Android penceresinde Wait eylemine 30 saniyede yanıt gelmedi ve oyun girişi kabul edilmedi.

Yeni yol: depodaki eski, özeti doğrulanmış V316 Actions girdisinden eski V317 anlık görüntüsü yeniden yapılır. 147 konumlu kaynak farkı ve depoda zaten bulunan, özetleri kontrol edilen beş atlas ile 488f27a7… adayı üretilir. Ardından 19 kaynak adımının her biri tam girdi/çıktı ve yama SHA256 kontrolüyle çalışır. Yerelde son HTML 84.512.492 bayt ve APK içindeki 1f422eaca8033a59f7fcd5c8632d0110d4acd091fde3580c7fb80e6aa5353dd2 içeriğiyle bayt bayt aynı. Yanlış girdi reddedildi; çıktı yazılmadı. Tam HTML, APK ve AAB depoya eklenmedi.

Yalnız recovery dalında iki ayrık KVM emülatörü çalışır: 740×360 ve 800×360. Her biri test APK'sının gömülü SHA'sını, çevrimdışı koşulu, giriş ve gerçek misafir dokunuşundan sonraki ekranı sınar. APK dışarı gönderilmez. Android sonucu iş tamamlanana kadar açık; bu fiziksel cihaz veya mağaza testi değil.
