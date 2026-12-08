# V317 B07 | Bellekte kalan görsel önbelleği

- Dal: recovery/v317-full-audit; önceki baş 798a92980b2eca39164e565d95550753818683cc. Aday SHA256 f40a88522aaf61d7d2bf76bfecb7f52e3b3c297ac94b69c9ce43ec0cc76556a6.
- İlk dört maçlık döküm koşusunda RSS/JS örnekleri alındı ancak tarayıcı-genel iz bağlantısı dışa aktarma akışı döndürmedi (native-browser-scope-red.log); tahsis kabulü yok.
- Yeniden deneme: aynı Chromium sekmesinde oyun menüsünden 800×360 üç 12 sn maç açılıp çıkıldı. Sayfa CDP oturumunda dört ayrıntılı menü dökümü alındı. Çağrı kimlikleri 1–4 ve iz dosyası sıralı kimlikleri 0–3; analiz sayının ve zaman sırasının birebir eşleşmesini zorunlu tutuyor. Geçiş aralıkları 14.65/14.41/14.16 sn.
- Birinci maç sonu menü → üçüncü maç sonu menü: Chromium renderer cc/image_memory 96.105→117.324 MiB (+21.219); bunun içindeki at_raster 37.434→57.785 MiB (+20.352). Üst ve alt tahsis satırları birbirine eklenmez. Renderer RSS 584.77→614.75 MiB, JS 63.44→63.82 MiB. Bu koşudaki en büyük ölçülen artış görsel raster önbelleğinde; tüm RSS farkı ona atfedilemez.
- Kaynak nezdinde henüz hangi görsellerin önbelleği büyüttüğü veya uzun süreli sızıntı olup olmadığı doğrulanmadı. Sonraki adım, maç tekrarı sırasında görsel atamalarını ve bitmap üretimi/serbest bırakılmasını kod satırı düzeyinde saymak; ancak aynı görsel işinin gereksiz tekrarı doğrulanırsa düzelt. Görsel kaliteyi düşürme.
- Oyun kodu ve görseller değiştirilmedi. Masaüstü Chromium, fiziksel cihaz değil. Ana dal, Play ve canlı değişmedi. Özet native-result.json; kullanılan ölçüm native-dump.py ve analyze-native.py.
