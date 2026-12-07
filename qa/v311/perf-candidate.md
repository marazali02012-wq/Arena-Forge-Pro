# V311 çizim performansı adayı (yayına alınmadı)

- Aday, [V311 paket oyununa](./fps-report.md) uygulanan sürüm numarasını değiştirmeyen yama. Çıktı SHA-256 `a6ddc692526e443cb32f1603100862bb07e0187f45c7c1b90e703bb4bcd4ba8a`.
- WebGL sürücü adı açıkça yazılım çizicisini gösteriyorsa mevcut Canvas çizimi kullanılır; gerçek donanım hızlandırması devre dışı bırakılmaz. Düşük ayarda çözünürlük üst sınırı DPR 1.25, uyarlamalı alt sınır 1.0. Eskiden 1.5 altına inemiyordu. Savaş/hasar, minyon sayısı ya da efekt mekanikleri değiştirilmedi.
- İlk deneme farklı script kapsamındaki sabite erişti ve açılmadı. Sabit seçim çağrı noktasından parametre olarak iletildi; tekrar denemede giriş ve gerçek savaş açıldı.
- 36 minyon, 740×360, 2 × 7 s ölçüm. Düşük: 4.29 FPS, çizim p95 7.7 ms, kare aralığı p95 255.5 ms. Normal: 4.14 FPS, çizim p95 9.0 ms, kare aralığı p95 335.1 ms. İki örnekte 36 canlı minyon ve 216/230 gerçek vuruş, sayfa/döngü hatası 0. [Gerçek savaş ekranı](perf-candidate.jpg).
- Çizimin JS süresi belirgin düştü, fakat FPS ve kare aralıkları tutarlı iyileşmedi. Bu aday APK/AAB veya Play yayını değildir; 30 FPS hedefi kanıtlanmadı. Fiziksel Android ölçümü ve tam regresyon olmadan yayın adayına taşınmadı.
