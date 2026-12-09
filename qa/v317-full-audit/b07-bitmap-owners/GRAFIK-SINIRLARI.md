# B07 · Şu ana kadar ölçülenler ve tamamen ayrı kalanlar

- **CPU piksel okuma:** minyon iskelet atlası 19–20 MiB toplam readback daha az; üç Karanlık boss'u 3.538.944→442.368 bayt; kaynak doku ve koordinatlar aynı. Bunlar toplam cihaz RAM'i değil.
- **Oyun bitmap sahipliği:** ayrı atak ve HD şerit aileleri gerçek çağrıda ölçüldü. Kalan HD bitmap boyutu hesaplandı ve Doruk menüsünde kapandı. Özel sonuç rotaları için ayrı kapsam tablosu var.
- **Tarayıcı iç belleği:** aynı süreç PSS/RSS, doğal bekleme ve zorlanan GC/basınç ayrı. Baskı altında bellek geri gelebilir; bu, işlemciye ya da Android'e dağıtılan bir çözüm değildir. Üç maçlık ayrıntılı CDP akışı dört/önceki koşudan farklı olarak dışarı aktarılmadı; bu ölçüm RED.
- **GPU ayrı:** `glKind(K)` doku, mip katmanları, vertex/indeks tamponu yaratıyor ve aynı bağlam/karakter için tekrar kullanıyor. Gerçek WebGL yolunda kaç farklı dokunun yaşadığı, ek bellek, context kaybından sonraki yineleme ve 10 savaş henüz doğrulanmadı. 2D yedek yolu GL kanıtı değildir.
- **UI ve olaylar:** testlerde DOM sayaçları alındı; dört maçta JS dinleyici sayısı 801→819 ölçüldü ama hangi kaynağın kalıcı tuttuğu kanıtlanmadı. Görünürlük, gerçek WebView, ses ve interval ömrü ayrıca ölçülmeli; düzeltmesiz garantilenmez.
- **Fiziksel Realme C55:** Android WebView/Surface/GPU ve arka plana atıp geri dönme, yük altında 30 FPS, açılışta kararma ve 10 maç açık. B07/H16 listeden çıkmaz; yayın, canlı veya AAB onayı değildir.
