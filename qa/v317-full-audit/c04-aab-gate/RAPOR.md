# C04 | Android paketi içerik doğrulaması — V317

- Play Console canlı yayına hazırlık raporu ve Android vitals bu oturumda okunamadı: bulut tarayıcı denetimi mevcut oturumu açmadı. Buradan Play durumu veya performans sonucu çıkarılmaz.
- Önceki C02 kaynak ön kontrolü, Gradle'ın eski oyun HTML'sini içerebileceğini gösterdi. Çözüm: arşiv adı veya sürüm etiketi yerine AAB'nin gerçek `base/assets/www/index.html` girdisini onaylı kaynak özetiyle karşılaştır. ZIP'i diske açmaz; yanlış/eksik/çift girdide ve okunamayan pakette çıkış kodu 2.
- RED: işlev öncesi 6/6 kontrollü kontrol beklenen nedenle başarısız. GREEN: `python -m unittest -v`, 6/6 geçti. C02 testi ilk yerel çağrıda kaynak yolu verilmediğinden 5 fixture hatası verdi; `AFP_PREFLIGHT_SOURCE` ile doğru kaynak dizininde 5/5 geçti.
- Gerçek negatif örnek: önceki yerel V316 AAB, V317 aday özeti ile karşılaştırılınca reddedildi (çıkış 2, `eski-paket-red.json`). V317 aday HTML özeti diskte tekrar hesaplandı. Pozitif test yalnız sentetik arşiv örneğidir, gerçek V317 AAB üretimi veya kabulü değildir.
- Kullanım: `python verify.py <paket.aab> <onayli-kaynak-html-sha256>` (Python 3.11+). Son entegrasyonda onaylanan yeni HTML'nin özeti kullanılmalı.
- Bu kontrol yalnız HTML içeriğini doğrular: paket kimliği, versionCode, imza, bağımlılık, 16 KB, fiziksel Realme, görsel denetim ve Play raporu yerine geçmez. Oyun dosyası değişmedi; yeni AAB yok; Play'de işlem yok.
- Geri alma: QA dizinini ekleyen commit geri alınabilir; istemciye veya Android derleme akışına bağlanmadı.
