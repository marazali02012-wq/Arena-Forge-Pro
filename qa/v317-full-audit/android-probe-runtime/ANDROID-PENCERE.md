# V317 Android 11 · Kurulu paket ve ilk pencere

- Kurulu `base.apk` SHA256 ca09805400627e57672a745e2fc94dbc3c65ab4cd063cba88f349bd9e9ae9fd6, yerel exact debug paketiyle aynı. API 30, WebView 83, uçak modu ve etkin varsayılan ağ yok.
- Önceki 12 saniye beklemeli çağrı zaman aşımı sonrası Activity ayrı başlatıldı. Android ActivityTaskManager V317 GameActivity penceresini `Displayed … +15s888ms` olarak kaydetti. Bu yazılım emülatörü açılış zamanı; girişin hazır olduğu an veya telefon ölçümü değil.
- 740×360 ilk görüntüde açılış perdesi üzerine Android'in `Process system isn't responding` uyarısı geldi. Etkilenen pencere paketi android. Bu gözlem tek başına oyunun çöktüğünü de sorunun kesin olarak yalnız emülatörden kaynaklandığını da kanıtlamaz. Giriş henüz kabul edilmedi.
- Devam eden aynı çalışma, yalnız o sistem uyarısında bir kez Wait seçip gerçek giriş ekranını/uygulama günlüğünü sınar. Canlı, APK kaynak değişikliği, AAB ve Play yok.
