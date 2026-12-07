# 36 minyonlu FPS karşılaştırması

Bulut Linux, Intel Xeon Platinum 8370C, Chromium 158, WebGL SwiftShader (CPU), 740×360, CSS DPR 1 (oyun içi DPR 1.5). Fiziksel Realme veya Android APK değil. Sayılar oyun döngüsünün çizim çağrıları/saniye; ekran paneli sunumu değil. İlk 2.3 saniye sayılmadı. 7 saniyelik 8 ölçüm, aynı üç koridor/36 savaşçı, sıralama ters çevrildi. Birliklerin test canı yüksek tutuldu; gerçek vuruş ve zamanlama. Kaynak SHA-256 betikte sabit. Hata 0.

| Sürüm | Ayar | FPS | Kare aralığı p95 (ms) | Gerçek vuruş |
| --- | --- | ---: | ---: | ---: |
| V310 | Normal | 1.86 | 833.1 | 225 |
| V311 | Normal | 4.71 | 245.8 | 213 |
| V311 | Düşük | 4.71 | 247.0 | 228 |
| V310 | Düşük | 4.71 | 270.2 | 210 |
| V311 | Normal | 5.00 | 227.6 | 213 |
| V310 | Normal | 4.29 | 318.4 | 213 |
| V310 | Düşük | 4.71 | 239.9 | 213 |
| V311 | Düşük | 2.43 | 826.0 | 213 |

Normalde V311 daha hızlı çıktı; düşük ayarda sonuç tutarsız. Bütün koşullarda 30 FPS hedefi karşılanmadı ve fiziksel telefon performansı bilinmiyor. İlk ayrı başlatma, SwiftShader kitaplıkları çözülmeden yapılan 2B pilotu ve minimum örnek sayısı uyarısını içeriyordu; tabloya katılmadı. [Gerçek savaş karesi](fps-scene.jpg).
