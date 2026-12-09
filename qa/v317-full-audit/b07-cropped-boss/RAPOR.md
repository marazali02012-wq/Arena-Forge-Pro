# V317 B07 · Boss başlangıç alfa ölçümünde yalnız ilk atlas karesi

Boşluk İmparatoru, Küllerin Hükümdarı ve Uçurum Ejderi'nin ilk ayak/çizim kutusu için yalnız ilk kare gerekiyor. Önceki kod 4×2 atlasın tamamını CPU'ya okuyordu. Kırpılan yalnız geçici ölçüm tuvali; boşluk, görsel kaynak ve bekleme/saldırı/ölüm atlasları değişmedi. Dokuz tek görsel boss'un okuması olduğu gibi duruyor.

- 740×360 ve 800×360, yerel gerçek oyun tuvali. Her iki boyutta üç atlasın toplam RGBA okuması 3.538.944 → 442.368 bayt (%87,5 daha az); dokuz diğer boss'ta 5.387.884 bayt eş.
- Her boyutta 12/12 alfa kutusu ve tabanı eş; dört boss'un yürüyüş ve saldırı poz ölçümleri, dört saldırı kırpımındaki RGB pikseller birebir. İlk eşli koşuda HUD yerleşimi sayfalar arasında 2 px kaydı ve RED kaldı; ikinci koşuda yalnız QA fikstüründe panel sınırı sabitlendi. Oyundaki panel davranışına yama yapılmadı. Ekran görüntüleri kontrollü; doğal Karanlık Geçit ve fiziksel cihaz ayrı.
- Bu miktar okumaların toplamıdır, ölçülen toplam cihaz RAM'i değildir. B07/H16 açık.
- Önceki iskelet yaması altında iki doğal Doruk maçı 1→2→3 geçti, görünür Tekrar Oyna 5.004.096 → 0 bayt atlas, +244 ve +148 kredi yalnız birer kez, JS hatası yok. Bu önceki 78d8… adayının sonucu, yeni 7c745… boss adayına atfedilmez.
- Geri dönüş: SHA-korumalı apply.py adımını atlayarak bir önceki 78d8cf28… adayını kullan. Canlı, ana dal, Play ve AAB değişmedi.
