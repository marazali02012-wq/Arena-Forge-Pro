# Faz 28 · Yankı giriş / Canvas / düşük grafik · 4/4

R1/R1.2 FRAME-AUDIT, TRACE-DEBUG ve PERF-BUDGET; ürün kodu değişmedi. Exact HTML d47d0712bc03cea9b444bca08b0cf5f73362c9354a095b83a5c0df52d84bb39b localhost'tan bayt bayt servis edildi. Chrome for Testing 142.0.7444.59 headless, dış ağ ve service worker kapalı, 740/800×360, DPR 1 (oyunun ana Canvas geri ölçeği 1,5); navigator gözleminde testi ayırmak için 8 çekirdek / 6 GB değerleri enjekte edildi. Varsayılan ile AYAR düşük kalite aynı özel test profili değil, her satır temiz konteks. Eğitim devre dışı QA bayrağıyla yerel misafir → oyunun mevcut Yankı açma yolu → gerçek Başla → doğal ilk düşman → kart sürükleme. Tam maç değil.

| CSS boyut × grafik | Açılış kapısı (tek koşu) | Ana Canvas çizimi olan RAF sayısı | Canvas RAF aralığı p50 / p95 | Ana Canvas drawImage |
| --- | ---: | ---: | ---: | ---: |
| 740 × otomatik | 5627 ms | 101 | 33,3 / 66,7 ms | 1111 |
| 740 × düşük | 4089 ms | 52 | 33,3 / 33,5 ms | 539 |
| 800 × otomatik | 3716 ms | 101 | 33,3 / 50,1 ms | 1318 |
| 800 × düşük | 4027 ms | 53 | 33,3 / 50,1 ms | 784 |

Pencere: 100 RAF aralığı veya 4 saniye tavanı, soğuk savaş girişi sonrası. Satırlar farklı duvar-zamanı, kare yükü ve kartın oluşturduğu birim sayısına sahip; süre/FPS hız sıralaması ve adil A/B mekanik eşitliği çıkarılamaz. 4/4 gerçek kareler gözle incelendi, savaş HUD ve sahalar görünür, 0 sayfa/çizim hatası. Bu gözlem etkileşim, kare/renk eşitliği veya tüm minyon testi değil. Chromium SwiftShader, uygulama tarafından `software-webgl-canvas` ile reddedildi; dört satırda GL draw çağrısı 0, gerçek Canvas çizildi. Android native sunum FPS/PSS/GC/ısınma ve gerçek donanım GL açık. Kaynakta düşük grafik eşiği simülasyon güncellemesinden de önce; eşli HP/zaman mekanik testi yapılmadan hata veya iyileşme iddiası yok.

## Legacy inset, iki opt-in UI teşhisi

Auto/740 ve auto/800 üzerinde, sadece o anda açık Echo panelindeki CSSOM `inset` kaldırılarak eski WebView'ın tek bir CSS desteği yokluğu taklit edildi, sonra dört fiziksel kenar 0 eklendi ve orijinal CSSOM geri kondu. Giriş gerçek ekrandır; dalga ekranı doğal tamamlanma değil, savaş sırasında UI-only mevcut dialog işlevi ile açıldı.

- Giriş: iki boyutta 360→368 piksel boy; dört kenarla 360'a döndü. Bu testte köşe tıklaması giriş için oracle değildir.
- Dalga: iki boyutta tam ekran ve 4/4 köşe → 724×141 ve 1/4 köşe → dört kenarla tam ekran ve 4/4. Kök neden: exact kaynakta `#af203Intro` ve `#af203Choice` için tek başına `position:fixed;inset:0`, fiziksel kenar fallback yok. Aynı kapsamda `top:0;right:0;bottom:0;left:0;` önce, `inset:0` sonra aday yoludur; bu çalışma ürün HTML yamasını uygulamaz.
- Önceki V317 Android/WebView83 inset desteği yokluğunu farklı HTML'de raporladı. Bu Phase28 deneyinin kendi ortamı modern masaüstüdür. Önce modern stock/aday ve sonra gerçek WebView83 doğal dalga/DEVAM + eski kayıt dönüşü doğrulanmalıdır; Android gate açık.

Yeniden üretim: `CHROMIUM=/path/to/chrome-headless-shell python probe.py /private/exact.html /private/out`; `python summarize.py /private/out`. Sonuç JSON'unda yalnız güvenli metrikler ve özel PNG hash'leri; ham ekranlar GitHub'a eklenmedi. Geri dönüş: bu QA-only kayıtları revert et; üretim kaynağı zaten değişmedi. Fiziksel C55, yeni Android paket, Play, sunucu ve Google girişi yapılmadı.
