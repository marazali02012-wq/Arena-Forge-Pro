# Android 11 · V317 kurulumu geçti, açılış açık

APK SHA256 ca09805400627e57672a745e2fc94dbc3c65ab4cd063cba88f349bd9e9ae9fd6. Temiz API 30 AOSP yazılım emülatörü, uçak modu açık, Wi‑Fi kapalı, etkin varsayılan ağ yok. Gerçek APK kurulumu `Success`, versionCode 317, versionName 3.60.317-test.

GameActivity için Android'in beklemeli açılış komutu `Status: timeout` (12.172 ms, bu emülatörde). İlk başlatıcı test bu noktada durduğu için ekran ve ilgili Android uygulama logları alınmadı. Bu ne başarı ne de uygulama çöküşü kanıtıdır. İkinci ölçüm açılış isteğini Android sabit bekleme eşiğinden ayırır, işlemi/aktif Activity'yi, kritik logu, yükleme/giriş görselini ve davranışını örnekler. Kurulu APK kopyasında da SHA aranır. Test başlamıştır; fiziksel cihaz, açılış, FPS ve AAB kabulü açık.
