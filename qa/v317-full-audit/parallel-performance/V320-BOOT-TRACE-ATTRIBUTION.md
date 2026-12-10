# V320 — İlk sayfa boot yükü: parser, script ve bitmap
Kaynak: 84.499.818 B stok V320, SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Chromium 142.0.7444.59; tam gövde yerel RAM HTTP ve `no-store`, dış ağ kapalı, kaynak baytları hizaya alındı. Her genişlikte yeni tarayıcı ve aynı tarayıcı/renderer sürecinde yeniden yükleme. 4/4 iz tamam; sayfa hatası yok. Bu WebView/telefon, fiziksel depolama veya FPS ölçümü değildir.

| Boyut | İşlem | Trace boot ms | Sadece ParseHTML aralığı | Sadece script/çağrı/derleme aralığı | Örtüşme | Parser veya script (tek sayım) | Ana thread bitmap decode |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 740×360 | Yeni | 5444 | 2241 | 1486 | 882 | 4609 (%84,67) | 188 ms |
| 740×360 | Aynı süreç tekrar | 4167 | 1521 | 1318 | 397 | 3236 (%77,65) | 192 ms |
| 800×360 | Yeni | 4053 | 1311 | 1426 | 637 | 3374 (%83,26) | 182 ms |
| 800×360 | Aynı süreç tekrar | 3807 | 1708 | 1081 | 407 | 3196 (%83,96) | 156 ms |

Sayaçlar CPU örneklemesi değil, trace etkinlik aralıkları. Geniş script grubuna function/event callback ve derleme dahildir; nested stil/layout aralıkları kısmen bunun içindedir. Main Style/Layout union 625–740 ms; parser/script ile toplanmaz. İşçi bitmap olayları thread başına ayrıca listelendi; paralel değerleri süreye veya kritik yola ekleme. Trace üst yükü var; [izsiz önceki ~3,9–4,7 s ölçümü](V320-COLD-ECHO-CPU.md) ayrı kalır. Yeniden yükleme HTTP disk önbellek testi değildir: 4/4 gövde tekrar 84.499.818 B. Browser/JIT/decoder ve paylaşımlı bulut zamanlaması ayrıştırılmış sayılmaz.

Kaynakta boot perdesinin kalkması `DOMContentLoaded` → iki `requestAnimationFrame` → ağ/motor varlık kontrolü; gözlenen DOMContentLoaded→boot 131–220 ms. Tam stok dosyada tanınan inline görüntü Base64 grup toplamı 78.467.788 B (%92,86, 1.014 blok); kesin tekrar eden görüntü metni yalnız 39.328 B. Düşük kalite/kaldırma yerine, başlangıç dışı grup ve çağrıları yerelde paketlenmiş aynı baytlarla ilk kullanımına erteleme adayını ölç. Cache/HTTP taşımayı tek başına suçlama; stream ve ana thread zamanları örtüşebilir. Ortak kaynak ve paket değiştirilmedi.

İlk trace RED: bir iframe/ikincil `navigationStart` ana zaman aralığını kısalttı; ana belge `performance.now/timeOrigin` ile en yakın marker doğrulamasına geçildi. Düzeltmeden sonra marker sapması 0.066–0.55 ms. Union/exclusive ve nested B/E olay eşleştirmesi olumsuz/örtüşmeli sentetik örnekle ayrıca geçti.

- [Koşucu](bench-v320-boot-trace.py), [özet ve ham SHA256](v320-boot-trace-summary.json).
- Ham, URI/args çıkarılmış trace'ler: [740 ilk](boot-trace-740-fresh.json.gz.b64), [740 tekrar](boot-trace-740-same-process-reload.json.gz.b64), [800 ilk](boot-trace-800-fresh.json.gz.b64), [800 tekrar](boot-trace-800-same-process-reload.json.gz.b64). `base64 -d dosya | gzip -dc` ile açılır.
- [Özel Drive arşivi](https://drive.google.com/file/d/1BnCINcF9j7b0W1ilSI8h4zkpu2e6P2ho/view), 389.564 B, SHA256 `825c2deb027bc9d00976a22902c6ca6f1151f092d606dfe4cad91f917a7424f2`; CRC ve Drive owner-only hash doğrulandı.
