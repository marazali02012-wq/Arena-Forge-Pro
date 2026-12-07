# Arena: düşük grafik / Canvas renk önbelleği deneyi

Temel oyun SHA-256: `fe31047ab0a43fda3ce35fa0c3e3dd493fb8eb7b9fdd8e90da47acc061fd408e`.
Yeni kaynak SHA-256: `d4f3db35f3f2214f6e640c58426fa7650805f0f2213cdb60f2f8405338cf0f02`.
Sürüm üretim adayı değil; AAB/Play ve canlı sunucu değişmedi.

## Kök neden ve karar
Aynı 24 birim, sabit tohum, 740×360 CSS, DPR 1.5, düşük grafik ve GPU/WebGL kapalı Chromium, sentetik 2× işlemci yavaşlatması. İlk ölçümlerde (yalnız 9–14 kare aralığı örneği) filtresiz olmayan V313 ve sonraki adayda 1 saniyenin üzerinde p95 aralık görüldü. Yalnız Arena renk filtresi devre dışı bırakılınca (QA müdahalesi) 83.4 ms p95, 191 örnek. Tüm filtreleri veya gölgeyi kapatmak teşhis içindir; kullanıcıya sunulan değişiklik değildir. Ölçüm fiziksel Android FPS'i değildir.

Üç seçenek: (1) renklendirmeyi kaldırmak görseli değiştirir; (2) kare başı boyama yerine aynı renk dönüşümünü kaynak atlasında önbelleğe almak; (3) yeni çizim altyapısı daha geniş regresyon riski taşır. Bu dal (2)'yi dener. Yalnız düşük grafikli Arena Canvas iskelet yolunda; normal renk filtresi önbellek başarısızlığında tekrar kullanılır. Parıltı/gölge komutları, WebGL, 2D karakterler, savaş ve diğer modlar değiştirilmedi. İşlem alfa ve ölçekten önce gerçekleştiği için piksel eşitliği iddia edilmiyor. `visual.webp` aynı tohumlu oynanıştan örnek kareler; iki ayrı ısınma koşusu nedeniyle hasar sayıları birebir aynı kare değildir.

Nominal kaynak önbelleği 8 MiB, en eskiye göre tahliye; mevcut animasyon WebP havuzunun ayrı 6 MB sınırı değişmedi. Bu değerler toplam Android RAM ölçümü değildir. İlk prototipte çizim motoru ayrı kapsamdan cihaz ayarını okuyamadı; `ReferenceError` ve güvenli çizim duruşu günlüğe alındı, ayar çağıran tarafından aktarıldı. Son ilk ölçümde 206 örnekte p95 66.7 ms, 0 çizim/oyun hatası: ağır sahnede kararlı 30 FPS eşiği (33.4 ms) halen geçilmedi.

Önceki HTML için `matrix-verified.json`: 9×20 kontrollü maç, iki API 30 emülatör giriş ekranı. Bu sonuç yeni HTML'e devredilemez; bu dalda ayrı CI aynı testi yeniden çalıştırır. Fiziksel Realme C55, iki fiziksel cihazla canlı eşleşme ve AAB kapıları açık kalır.

Yöntem: Playwright/headless Chromium yerel kontrollü çizim (ağ istekleri kapalı); GitHub Actions testleri; kaynak SHA, arşiv SHA/CRC ve test raporu denetimi. Geri üretim: `bash qa/arena-canvas-tint/reconstruct.sh /tmp/arena-tint`.
