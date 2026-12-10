# V320 / G15 — İlk Yankı savaşı, soğuk giriş CPU
Kaynak SHA256 `585578e4e04d746909a44728a166be4e791f5e76d378fc198f5c67d84a1cd777`. Tarayıcıya stok HTML birebir verildi; kaynak, sanat veya ayarlar değiştirilmedi. Chromium 142.0.7444.59, çevrimdışı, mobil dokunmatik görünüm, 1× DPR. Her genişlik için yeni tarayıcı sürecinde ilk Yankı ve ana üsse dönülünce bir tekrar. Gerçek Başla dokunuşu → motorun varlık ve ilk kare hazır bayrakları → doğal ilk düşman. İlk düşman zamanı ayrı tutuldu: dalga zamanlaması, açılış yükü değildir. 4/4 giriş ve dönüş tamamlandı; sayfa hatası yok, iki genişliğin gerçek ilk savaş kareleri incelendi.

| Boyut | İlk/tekrar hazır olma (duvar ms) | Renderer süreç CPU (ms) | CDP main-task thread CPU (ms) | CDP script CPU (ms) |
| --- | --- | --- | --- | --- |
| 740×360 | 259.52 / 103.44 | 280 / 110 | 193.88 / 78.38 | 72.61 / 14.31 |
| 800×360 | 346.10 / 119.97 | 410 / 140 | 257.81 / 94.11 | 103.62 / 15.68 |

İlk sayfanın yerel gezinmeden açılış kapısına kadar süresi 740'ta 4.685 ms, 800'de 3.885 ms; ilk savaş yükleme aralığından belirgin uzun. Misafir giriş görünümünün kapanması 928/891 ms (ayrı safha). Hazır olma sonrası ilk doğal düşman iki genişlikte 1.842–1.950 ms aralığında. Renderer süreç CPU toplamı paralel iş parçacıklarını içerdiği için duvar süresini aşabilir. CDP script ve layout değerleri süreç CPU'su ile toplanmaz.

İlk savaşın ek maliyeti iki genişlikte ölçüldü; tek çift/çözünürlük ve tek paylaşımlı makine sebebiyle güven aralığı yok. Script CPU artışı öne çıktı, ancak hangi hazırlık fonksiyonu veya decode'un neden olduğu bu sayaçlarla belirlenmedi. Sonraki bağımsız iş: ilk sayfa bootstrap/parse, decode ve ilk yerleşimi ayrı profil; ondan sonra alternatif ön yüklemeyi aynı kaynak/varlıklarla tekrarlı doğrula. Mevcut çizim/animasyon kalitesinde indirim yapma. Dört koşu stok yazılım WebGL algısından **Canvas** yedeğine geçti. Bu fiziksel Android, C55, WebView 83, gerçek GPU, FPS veya leak ölçümü değildir.

## Native Echo CSS kapısı neden açık
Önceki [iki kuralın legacy CSS kanıtı](V320-ECHO-ANDROID-INSET-PARITY.md) aynen duruyor; 12 tarayıcı matrisi tekrarlanmadı. Bu yürütücüde /dev/kvm, Android SDK/emülatör ve ADB yok. Mevcut V317 workflow'u hem tetik hem görev düzeyinde recovery dalına bağlı ve arşivden V317 kuruyor; bu QA dalındaki V320 adayıyla güvenli yeniden çalıştırılamaz. V320'nin stok ve CSS aday SHA'larını debug APK içinden doğrulayan ayrı, yetkili WebView 83 emülatör girişi gerekiyor. Canlı, Play, recovery ve paketler değiştirilmedi.

[QA koşucusu](bench-v320-cold-echo.py) · [Dört koşunun ham özetleri](v320-cold-echo-results.json)

Özel [Drive kanıt ZIP'i](https://drive.google.com/file/d/1b4Mx3W_zEfV4H_-8mbrG90S6mdiC4AWS/view): 2.159.865 B, SHA256 `ba9a00cf07d70d6176f6061554d2852c428f377f62b61c273291ec611da03cfd`, dört kare, ham JSON ve koşucu. ZIP CRC ve Drive owner-only hash eşleşmesi doğrulandı.
