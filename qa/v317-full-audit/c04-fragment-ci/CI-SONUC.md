# C04 | Android Fragment derleme sonucu ve açılış testi

- [GitHub koşusu 48111900202](https://github.com/marazali02012-wq/Arena-Forge-Pro/actions/runs/48111900202) başarılı. Android Gradle başlangıçta Fragment 1.0.0 seçti; izole değişiklikle 1.2.1 seçildi, app-update 2.1.0 korundu. assembleDebug tamamlandı; duplicate class ve AAR metadata kontrolleri geçti.
- Paket: com.arenaforgepro.game.v309test, versionCode 309. Gömülü HTML SHA256 8edc9f610065d675c80cc767d3268c0335927dd0fbc94965a21f341f4242a10c çalışma kopyasının HTML'si ile aynı. V317 aday HTML bu koşuda paketlenmedi. Yalnız tanı kayıtları yüklendi.
- Sonraki izole koşu APK'yı Android API 30 emülatöründe, ağ kapalıyken 740×360 ve 800×360 açacak. Beklenen: açılış başarılı, işlem yaşıyor, giriş arayüzü erişilebilir, fatal crash yok. Sonucu görülmeden başarı sayılmaz.
- Gerçek cihaz, Play Store üzerinden güncelleme ve V317 AAB açık. Uygulamanın bağlı kaynakları veya Play ayarları değiştirilmedi.
