# Arena takım konturu önbelleği (deney)
Kaynak `d4f3db35f3f2214f6e640c58426fa7650805f0f2213cdb60f2f8405338cf0f02`, deney HTML SHA-256 `080766af18f6946d2aa83358166610a353776f6d0f97cfd69b9f4d3eb6b2c27d`.

## Değişiklik
Profillemede en sık bulanıklık komutu temel AF321 Canvas gövde/silah geçişindeydi. Kullanıcının takım çizgisi istenildiği gibi korunuyor: düşük grafik / Arena / renk önbelleği etkin ve tam opak normal minyon için gövde ile varsa silah bölgesi kendi takım renginde, ölçek aralıklarıyla bir kez rasterize ediliyor. Hayalet yerleştirme, özel konturlar, WebGL, normal grafik, diğer modlar ve pişmiş saldırı kartlarının konturları değiştirilmedi. Başarısız önbellek aynı eski çizime düşüyor. Görünüm matematiksel olarak piksel eşit değil; filtreleme ve kesirli ölçek sırası değişti.

Bellek: 4 MiB nominal RGBA sınırı ve LRU tahliye. Bu, mevcut renk (8 MiB) ve saldırı görselleri (6 MB) havuzlarından ayrı, süreç/telefon RAM ölçümü değil. Savaş kuralları ve dosya sürümü aynı. Ölçüm cihazı: 24 birim, düşük Canvas, GPU/WebGL kapalı Chromium, 740×360, sentetik 2× işlemci kısıtı. Ölçüm gerçek telefon FPS'i veya GPU sunumu değildir. Kare çağrısı p95 için `paired.json`, bellek/kapsam için `pressure.json` ve iki örnek için `visual.webp` dosyalarına bakın. Ölçüm sıçramaları JSON kaydında korunmuştur. 

Reprodüksiyon: `bash qa/arena-outline-cache/reconstruct.sh /tmp/arena-outline`. Başlangıç ve maç kontrolleri bu aday için yeniden gerekir. Android fiziksel C55, iki gerçek cihazda canlı eşleşme ve Play'e hazırlık hâlâ açık.
