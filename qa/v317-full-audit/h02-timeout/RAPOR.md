# H02: İki portal ayaktayken Arena süre sonu

Exact V317 HTML `d93bc45a35d05f3785d9d2450fa7a459cb93ae616edce052f7460b402f1e37c3`. 740×360 ve 800×360 iki ayrı tarayıcı, tam yerel WebSocket sunucu adayı, deneme hesapları ve sahte SQL. Mevcut kuyruk, ardından mevcut Kızıl Kuyruk düğmesi ve sahaya gerçek dokunuş. Yapay hasar veya zaman verisi yazılmadı.

- Tek büyü 1.111 gerçek portal hasarı verdi. Sonuçtan önce iki portal ayakta: 39.819 ve 38.708. Normal süre tamamlandı; uzatma/pes/portal yıkımı olmadı.
- Sunucu aynı odadaki iki koltuğa karşıt tek sonuç verdi: daha yüksek kalan canlı taraf kazandı, diğer taraf kaybetti. Kupa makbuzları 100 → 125 ve 100 → 80; yerel sahte SQL istek sayısı bir. [Ölçüm](SONUC.json) · [Son 5 saniye ve sonuç ekranları](SURE-KANIT.webp).
- Fiziksel Android, canlı maç ve gerçek sunucu veritabanı bu koşunun kapsamı değil. İstemci ve canlı ayarlar değiştirilmedi.
- Tekrar: önceki H02 tam yerel sunucu fixture'ı ile `CHROMIUM=… python verify.py V317.html`; `collect.py` özgün karelerden görsel ve sayısal kanıtı çıkarır.
