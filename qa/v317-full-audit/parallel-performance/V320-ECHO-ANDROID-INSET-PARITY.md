# V320 / G15 — Yankı katmanlarının eski WebView CSS uyumu
**Aday:** Sadece `#af203Intro` ve `#af203Choice` kurallarında `inset:0` önüne `top:0;right:0;bottom:0;left:0;` ekle. Stok inceleme SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`, iki kurallık tam HTML aday SHA256 `cc08f2aa4f66155dbbb968de10e59b5f821368bc0371718110bc9f7ca23a649f`. Aday yalnız beklenen iki tam eşleşme üzerinde üretildi. Yayın HTML/APK veya ortak dal değiştirilmedi.

Önceki V317 Android emülatör CI'da (Actions 48125466961, artifact 16196673284) Android 11 WebView Chrome 83.0.4103.106 iki genişlikte `insetSupported=false` raporladı; o kayıt eğitim katmanıydı. Bu yeni V320 çalışması ise Chromium 142.0.7444.59'da sadece seçilen CSS kısaltmasının yok sayılmasını taklit etti. Diğer legacy CSS özelliklerini, APK'yı veya gerçek WebView'ı test etmedi. Birinci ekran gerçek Yankı arayüzü; ikinci ekran gerçek savaşta UI-only dalga bildirimiyle açıldı. Doğal dalga temizleme, ödül, gerçek WebView veya telefon performansı kabulü değildir. Baseline modern stok, legacy simülasyonu ve dört kenarlı eşdeğer fallback; 2×2×3 = 12 gözlem.

| Ekran | Boyut | Kısaltma yok sayılırsa | Dört kenarlı fallback |
| --- | --- | --- | --- |
| Yankı giriş | 740×360 | 740×368; Başla +4 px; düğme hâlâ vuruluyor | 740×360, modern stok düğme kutusu |
| Yankı giriş | 800×360 | 800×368; Başla +4 px; düğme hâlâ vuruluyor | 800×360, modern stok düğme kutusu |
| Dalga temizlendi | 740×360 | 724×141, sol üst; 4 köşenin yalnız 1'i modal alanında | 740×360, 4/4 köşe, modern stok Devam kutusu |
| Dalga temizlendi | 800×360 | 724×141, sol üst; 4 köşenin yalnız 1'i modal alanında | 800×360, 4/4 köşe, modern stok Devam kutusu |

Dalga düğmesi bozuk senaryoda da vurulabiliyor; hata düğmenin çalışmaması değil, çerçeve merkezlemesi ve savaş alanının açık kalması. Arka HUD'ın gerçekten komut aldığı test edilmedi. İki genişliğin dalga önce/sonra karelerini ve 740 girişini gözle kontrol ettim; düşman, atlas, yetenek veya sayı değerleri değiştirilmedi. Legacy simülasyon üzerindeki ilk QA şartı yalnız köşe açığı bekledi ve giriş taşmasını yanlış reddetti; koşul taşmayı da ayıracak biçimde onarıldı ve matris baştan tekrar koşuldu.

**Entegrasyon adayı, yayın kabulü değil:** İki CSS kuralını hedef dalda tekrar birebir eşleştir. İlk olarak adayın normal/tam sayfa modern ekranını ve ikinci olarak gerçek eski WebView emülatöründe Yankı menüsü → başlat → doğal dalga → Devamı doğrula. Geri dönüş: iki kurala eklenen dört fiziksel kenar değerini kaldır. Chrome83 olmayan cihazı ve bu simülasyon sonuçlarını Realme C55 sonucu olarak sunma.

- [Yeniden çalıştırılabilir probe](bench-echo-inset.py) · [12 kayıt ve kare SHA256](v320-echo-inset-results.json).
- [12 kare + ölçümler, özel Drive ZIP](https://drive.google.com/file/d/12yjFD15t3RcaJWqINqZEEml35w_drs8a/view), 3.541.514 B, SHA256 `2d6027462b30526b5e8b05c956c5d81fc218b25fb80076f1003f31195722920c`; CRC, kare hash'leri, manifest ve Drive owner-only checksum eşleşmesi doğrulandı.
