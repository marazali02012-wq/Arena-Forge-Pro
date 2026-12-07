# V315 eski WebView savaş göstergesi
- İlk VS adayı iki geçişte eski paneli ayrı karede göstermedi. Ancak kontrol ve aday 740×360 WebView kaydında kartlar ve üst savaş paneli görünmedi; ilk imzasız aday teslim edilmeyecek.
- Öncelikli neden hipotezi: eski WebView `inset` özelliğini desteklemediğinde, aynı mutlak konumlu HUD kökü dört kenarını kaybediyor. Dört kenar doğrudan belirtildi; eski ve yeni görünümde amaçlanan geometri eşdeğer. Başlık skoru da aynı uyumsuzluğa karşı ele alındı.
- Kontrol ve aday: gerçek görünüm, HUD sınırları, kart sayısı/merkezinde girdi, büyü ve başlık. Saha ve oyun kuralları değiştirilmez. Sonuç bekleniyor.
